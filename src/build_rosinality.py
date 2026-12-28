# /// script
# dependencies = ["tqdm>=4.67,<5"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from html import escape
from html.parser import HTMLParser
import json
import re
import shutil
from subprocess import TimeoutExpired, run
from unicodedata import normalize
from urllib.parse import urlencode
from urllib.request import urlopen

from tqdm import tqdm

import build


AFFILIATIONS_CACHE = build.CACHE / "rosinality-affiliations.json"
PAPERS = build.CACHE / "rosinality_2026.csv"
SELECTION = build.SOURCE / "rosinality-selected.txt"
TOPIC_OVERRIDES = build.SOURCE / "rosinality-topics.json"
ORG = re.compile(r"\b(?:university|université|universität|academy|institute|college|laborator(?:y|ies)|research|labs?|inc|ltd|corporation)\b", re.I)
COUNTRY_SUFFIX = re.compile(r" \((?:Canada|China|Russia|South Korea|Sweden|United Kingdom|United States)\)$", re.I)
ALIASES = {
    "Allen Institute for AI": "Ai2",
    "Google LLC": "Google",
    "Meta Platforms": "Meta",
    "Meta Platforms, Inc.": "Meta",
    "Microsoft Corporation": "Microsoft",
    "NVIDIA Corporation": "NVIDIA",
    "University of California, Berkeley": "UC Berkeley",
}
PDF_AFFILIATIONS = {
    "2612.39594": ["NVIDIA"],
    "2612.37542": ["Tencent"],
    "2612.11463": ["KlingAI Research"],
    "2612.00568": ["Meta AI"],
    "2611.36205": ["Meituan LongCat Team"],
    "2611.34276": ["Meituan"],
    "2611.07232": ["UC San Diego", "Carnegie Mellon University"],
    "2608.17286": ["Luma AI"],
    "2608.01662": ["Meituan LongCat Team"],
    "2607.13095": ["Xiaomi"],
    "2504.05118": ["ByteDance Seed"],
    "2607.04751": [
        "The Hong Kong University of Science and Technology (Guangzhou)",
        "The Hong Kong University of Science and Technology",
        "Shanghai Xingyunzhili Artificial Intelligence Institute",
    ],
    "2606.26091": ["Mila", "Université de Montréal", "Meta FAIR", "CIFAR AI Chair"],
    "2605.26842": ["Meituan"],
    "2605.25704": ["Ant Group"],
    "2605.21654": ["Mohamed bin Zayed University of Artificial Intelligence", "Independent"],
    "2605.12715": ["Apple", "IT University of Copenhagen"],
    "2605.06216": ["Apple"],
    "2604.27043": ["Tencent", "Fudan University"],
    "2604.26256": ["Meituan LongCat Team"],
    "2604.24432": ["Kuaishou"],
    "2604.13977": ["Hugging Face", "University of Sheffield", "National Institute of Informatics"],
    "2604.03044": ["JD.com"],
    "2603.18297": ["Apple", "Google"],
    "2602.22437": ["ByteDance Seed"],
    "2602.21193": ["NVIDIA"],
    "2602.04417": ["University of Toronto"],
    "2602.03560": ["Xiaomi"],
    "2601.19895": ["ByteDance Seed"],
    "2601.14327": ["YuanLab.ai"],
    "2601.04890": ["Falcon LLM Team"],
    "2601.00671": ["Sakana AI"],
    "2512.24873": ["Alibaba Group"],
    "2512.24618": ["Youtu-LLM Team"],
    "2512.23966": ["Meituan"],
}
HTML_AFFILIATIONS = {
    "2601.00364": ["Nanyang Technological University", "University College London", "University of Waterloo", "NVIDIA", "National Institute of Informatics"],
    "2601.01569": ["Hong Kong University of Science and Technology", "Hong Kong Baptist University"],
    "2603.22283": ["Massachusetts Institute of Technology", "Adobe"],
    "2608.11859": ["FAIR at MSL Meta", "New York University"],
}


def canonical(name):
    name = " ".join(name.split()).strip(" ,;.")
    return next((alias for value, alias in ALIASES.items() if value.rstrip(".").casefold() == name.casefold()), name)


def institutions(names):
    return list(dict.fromkeys(name for raw in names if (name := canonical(raw))))


def openalex(rows):
    found = {}
    for start in tqdm(range(0, len(rows), 40), desc="OpenAlex batches", unit="batch"):
        ids = [row["arxiv_id"] for row in rows[start:start + 40]]
        filter_value = "|".join("10.48550/arxiv." + id_ for id_ in ids)
        query = urlencode({"filter": f"doi:{filter_value}", "select": "id,doi,locations,authorships", "per_page": 50})
        try:
            records = json.loads(build.fetch(f"https://api.openalex.org/works?{query}", limit=6_000_000))["results"]
        except (OSError, ValueError, KeyError):
            continue
        for record in records:
            names = institutions(
                org["display_name"] for author in record.get("authorships", [])
                for org in author.get("institutions", []) if org.get("display_name")
            )
            if names:
                urls = [record.get("doi") or ""]
                for location in record.get("locations", []):
                    urls.extend(location.get(field) or "" for field in ("landing_page_url", "pdf_url"))
                for id_ in ids:
                    if any(re.search(rf"(?:arxiv\.|arxiv\.org/(?:abs|pdf)/){re.escape(id_)}(?:v\d+)?(?:\.pdf)?/?$", url, re.I)
                           for url in urls):
                        found[id_] = {"affiliations": names, "source": record["id"]}
    return found


class AuthorAffiliations(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tag = ""
        self.depth = 0
        self.names = []
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if self.depth:
            self.depth += tag == self.tag
        elif {"ltx_role_affiliation", "ltx_author_affiliation", "ltx_affiliation"} & set(dict(attrs).get("class", "").split()):
            self.tag = tag
            self.depth = 1
            self.parts = []

    def handle_endtag(self, tag):
        if self.depth and tag == self.tag:
            self.depth -= 1
            if not self.depth:
                self.names.append("".join(self.parts))

    def handle_data(self, data):
        if self.depth:
            self.parts.append(data)


def arxiv_html(id_, authors):
    url = f"https://arxiv.org/html/{id_}"
    page = build.fetch(url, limit=200_000)
    front = re.search(r"</h1>(.*?)<[^>]*class=\"[^\"]*\bltx_abstract\b", page, re.S)
    if not front:
        return []
    affiliations = AuthorAffiliations()
    affiliations.feed(re.sub(r"<sup\b[^>]*>.*?</sup>", "", front[1], flags=re.S))
    names = []
    for field in affiliations.names:
        field = re.sub(r"^\s*Affiliations?:\s*", "", field)
        field = re.split(r"\b(?:correspondence|e-?mails?)\s*:|https?://", field, maxsplit=1, flags=re.I)[0]
        field = re.sub(r"\S+@\S+", "", field)
        for name in re.split(r"[;\n]", field):
            name = name.strip(" ,.:∗*†0123456789")
            if name.casefold() not in authors and len(name) < 140 and (build.affiliations(name) or ORG.search(name)):
                names.append(name)
    return institutions(names)


def arxiv_pdf(id_):
    executable = shutil.which("pdftotext")
    if not executable:
        return []
    with urlopen(f"https://arxiv.org/pdf/{id_}", timeout=12) as response:
        pdf = response.read(25_000_001)
    if len(pdf) > 25_000_000 or not pdf.startswith(b"%PDF"):
        return []
    extracted = run([executable, "-f", "1", "-l", "1", "-", "-"], input=pdf, capture_output=True, timeout=10)
    text = normalize("NFKC", extracted.stdout.decode("utf-8", "replace"))
    parts = re.split(r"\bAbstract\b", text, maxsplit=1, flags=re.I)
    if len(parts) < 2:
        return []
    front = re.sub(r"\S+@\S+|https?://\S+", "", parts[0])
    return institutions(build.affiliations(front))


def arxiv_fallback(row):
    id_ = row["arxiv_id"]
    authors = {name.strip().casefold() for name in row["authors"].split(";")}
    for lookup, source in (
        (lambda: arxiv_html(id_, authors), f"https://arxiv.org/html/{id_}"),
        (lambda: arxiv_pdf(id_), f"https://arxiv.org/pdf/{id_}"),
    ):
        try:
            if names := lookup():
                return id_, {"affiliations": names, "source": source}
        except (OSError, ValueError, TimeoutExpired):
            continue
    return id_, {}


ARXIV_LINK_PREFIX = r"(?:https?://)?(?:www\.)?arxiv\.org/(?:abs|pdf|html)/"
LEADING_PAPER_LINK = re.compile(
    rf"\s*(?:(?:Paper|PDF)\b[: \t]+)?[<(\[]?[ \t]*{ARXIV_LINK_PREFIX}(\d{{4}}\.\d{{4,5}})(?!\d)",
    re.I,
)
DESCRIPTION_URL = re.compile(
    r"(?<![\w@./-])(?:https?://)?(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}"
    r"/[^\s<>()\[\]{}\"'…]*",
    re.I,
)


def linkify_description(line):
    parts = []
    cursor = 0
    for match in DESCRIPTION_URL.finditer(line):
        if line.startswith(("…", "..."), match.start() + len(match[0].rstrip("."))):
            continue
        label = match[0].rstrip(".,;:!?")
        href = label if label.lower().startswith(("http://", "https://")) else f"https://{label}"
        parts.append(escape(line[cursor:match.start()]))
        parts.append(f'<a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a>')
        cursor = match.start() + len(label)
    parts.append(escape(line[cursor:]))
    return "".join(parts)


def description_html(id_, text, tweet_url):
    if (leading := LEADING_PAPER_LINK.match(text)) and leading[1] != id_:
        return ""
    url = (
        rf"(?<![\w./-]){ARXIV_LINK_PREFIX}"
        rf"{re.escape(id_)}(?:v\d+)?(?:\.pdf)?/?(?![\w/-]|\.\d)"
    )
    link_line = re.compile(rf"(?:Paper|PDF)?[: \t]*{url}[.!]?", re.I)
    inline_link = re.compile(
        rf"[ \t]*\([ \t]*{url}[ \t]*\)|{url}[ \t]*,[ \t]*|,[ \t]*{url}(?=[ \t]*\))|{url}", re.I
    )
    lines = []
    for line in text.splitlines():
        if link_line.fullmatch(line.strip()):
            continue
        cleaned = inline_link.sub("", line)
        if cleaned != line:
            cleaned = re.sub(r"[ \t]+(?=[.,;:?!)]|$)", "", cleaned)
            cleaned = re.sub(r"[ \t]{2,}", " ", cleaned).lstrip()
        lines.append(cleaned)
    paragraphs = re.split(r"\n(?:[ \t]*\n)+", "\n".join(lines).strip())
    body = "".join(
        "<p>" + "<br>\n".join(linkify_description(line) for line in paragraph.splitlines()) + "</p>"
        for paragraph in paragraphs if paragraph
    )
    if body and re.fullmatch(r"https://(?:x\.com|twitter\.com)/rosinality/status/\d+/?", tweet_url, re.I):
        attribution = f'From <a href="{escape(tweet_url, quote=True)}" target="_blank" rel="noopener">Rosinality</a>:'
        body = body.replace("<p>", f"<p>{attribution} ", 1)
    return body


def display_affiliations(names):
    labels = []
    for raw in names:
        name = canonical(COUNTRY_SUFFIX.sub("", raw))
        if name != "Facebook" and build.INSTITUTION_ALIASES.get(name) == "Meta FAIR":
            name = "Meta FAIR"
        labels.append(name)
    return list(dict.fromkeys(labels))


def page_items(rows, verified, selected):
    existing = build.entries()
    curated_topics = build.read_json(TOPIC_OVERRIDES)
    invalid_topics = set(curated_topics.values()) - build.TOPICS.keys() - build.DISPLAY_TOPICS.keys()
    if invalid_topics:
        raise ValueError(f"Invalid Rosinality topics: {', '.join(sorted(invalid_topics))}")
    items = {}
    for row in rows:
        slug = f'arxiv:{row["arxiv_id"]}'
        old = existing.get(slug, {})
        tags = [tag for tag, (_, _, pattern) in build.TOPICS.items() if re.search(pattern, row["title"], re.I)]
        tags = old.get("tags", tags) or ([topic] if (topic := curated_topics.get(row["arxiv_id"])) else [])
        items[slug] = {
            "title": row["title"], "url": row["paper_url"], "date": row["published"], "kind": "paper",
            "authors": [name.strip() for name in row["authors"].split(";") if name.strip()],
            "affiliations": display_affiliations(verified.get(row["arxiv_id"], {}).get("affiliations", [])),
            "institution_logo_limit": 2,
            "tags": tags, "pick": row["arxiv_id"] in selected or slug in existing,
        }
        if row["published"][:4] == str(build.YEAR):
            items[slug]["published_note"] = description_html(
                row["arxiv_id"], row.get("tweet_text") or "", row.get("tweet_url") or ""
            )
    return items


def render(items):
    template = (build.SOURCE / "template.html").read_text()
    template = template.replace("David Heineman’s 2026 reading list", "Papers shared by rosinality in 2026")
    template = template.replace("In Case You Missed It · David Heineman", "Rosinality’s 2026 Paper List")
    template = template.replace(
        '<a href="https://davidheineman.com/">&larr; homepage</a>',
        '<a href="index.html">&larr; main reading list</a>',
    )
    template = template.replace("<h1>In Case You Missed It</h1>", "<h1>Rosinality’s 2026 Paper List</h1>")
    template = re.sub(r'    +<time datetime="2026-12-31">.*?</time>\n', "", template)
    template = template.replace(
        "It's getting harder to keep up with new work. This page has",
        'Browse <a href="https://www.teapaw.org/rosinality">rosinality’s picks</a>:',
    ).replace(" preprints, blogs and artifacts that I found helpful in 2026, in case you missed them!", " papers shared in 2026.")
    return build.render(items, template=template, revisited_title="Earlier papers").replace(
        "more resources I discovered or found helpful to revisit", "papers published before 2026"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Look up affiliations for papers without cached metadata")
    args = parser.parse_args()
    with PAPERS.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    selected = set(SELECTION.read_text().split())
    if missing_ids := selected.difference(row["arxiv_id"] for row in rows):
        parser.error("Selected IDs missing from the CSV: " + ", ".join(sorted(missing_ids)))
    saved = build.read_json(AFFILIATIONS_CACHE)
    verified = {row["arxiv_id"]: saved[row["arxiv_id"]] for row in rows if row["arxiv_id"] in saved}
    edits = build.read_json(build.SOURCE / "edits.json")
    metadata = build.read_json(build.CACHE / "metadata.json")
    for row in rows:
        id_ = row["arxiv_id"]
        slug = f"arxiv:{id_}"
        if names := PDF_AFFILIATIONS.get(id_):
            verified[id_] = {"affiliations": names, "source": f"https://arxiv.org/pdf/{id_}"}
        if names := HTML_AFFILIATIONS.get(id_):
            verified[id_] = {"affiliations": names, "source": f"https://arxiv.org/html/{id_}"}
        for local in (edits.get(slug, {}), metadata.get(slug, {})):
            if names := local.get("affiliations"):
                verified[id_] = {
                    "affiliations": names,
                    "source": local.get("affiliation_source") or local.get("citation_source") or "Main reading list",
                }
                break
    if args.refresh:
        verified.update(openalex([row for row in rows if row["arxiv_id"] not in verified]))
        missing = [row for row in rows if row["arxiv_id"] not in verified]
        with ThreadPoolExecutor(max_workers=6) as pool:
            for id_, result in tqdm(pool.map(arxiv_fallback, missing), total=len(missing), desc="arXiv author blocks", unit="paper"):
                if result:
                    verified[id_] = result
    AFFILIATIONS_CACHE.write_text(json.dumps(verified, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    items = page_items(rows, verified, selected)
    (build.PUBLIC / "rosinality.html").write_text(render(items))
    print(f'Built {len(items)} papers; {sum(bool(item["affiliations"]) for item in items.values())} with affiliations')


if __name__ == "__main__":
    main()
