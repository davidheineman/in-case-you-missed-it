import argparse
from calendar import month_abbr, month_name
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import escape, unescape
from html.parser import HTMLParser
from itertools import groupby
import json
from pathlib import Path
import re
from urllib.parse import parse_qsl, quote, urlencode, urlsplit, urlunsplit
from urllib.request import urlopen

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
CACHE = ROOT / ".cache"
PUBLIC = ROOT / "public"
YEAR = 2026
MARKDOWN_EXPORT = f"papers-{YEAR}.md"
ARXIV = re.compile(r"/(?:abs|pdf|html)/((\d{2})(\d{2})\.\d{4,5})(?:v\d+)?(?:\.pdf)?$")
ARXIV_VERSION = re.compile(r"(/(?:abs|pdf|html|format|src)/(?:\d{4}\.\d{4,5}|[a-z.-]+/\d{7}))v\d+((?:\.pdf)?/?)$", re.I)
LINK = re.compile(r"^[\s*⭐️☆➡→]*(?:\*\*)?\[(.+?)\]\**\((https?://[^\s)]+)\)")
TYPES = {
    "paper": ("Paper", None), "video": ("Video", "youtube"),
    "audio": ("Audio", "headphones"), "course": ("Class", "book"), "lecture": ("Lecture", "book"),
    "social": ("Tweet", "chat"), "repo": ("Repo", "github"), "blog": ("Blog", "link"),
    "model": ("Model", "cube"), "other": ("Other", "link"), "encyclical": ("Encyclical", "book"),
}
MODALITIES = {
    **{kind: TYPES[kind] for kind in ("paper", "blog")},
    "media": ("Media", "youtube"),
    **{kind: TYPES[kind] for kind in ("repo", "course", "social", "other")},
}
MODALITY_GROUPS = {
    "video": "media", "audio": "media", "podcast": "media",
    "model": "other", "resource": "other", "encyclical": "other", "lecture": "other",
}
TOPICS = {
    "report": ("Model reports", "cube", r"technical report|model card|open frontier intelligence"),
    "data": ("Data curation", "data", r"\bdata(set|sets| mixing| selection| curation| repetition)|deduplicat|corpus|web crawl"),
    "evals": ("Evals", "chart", r"benchmark|evaluat|leaderboard|\bevals?\b"),
    "multi": ("Multimodal", "image", r"multimodal|vision|video|image|speech|audio|spatial|visual|\bvlm"),
    "pre": ("Pretraining", "seed", r"pre[- ]?train|training data|chinchilla"),
    "post": ("Post-training", "tree", r"post[- ]?train|fine[- ]?tun|finetun|reinforcement|alignment|distill|\b(rl|rlvr|rlhf|sft|dpo|grpo)\b"),
    "systems": ("Systems", "chip", r"comput(e|ing)|efficien|latency|kernel|decoding|throughput|quantiz|parallel|systems|inference|gpu"),
    "agents": ("Agents", "branch", r"agent|autoresearch|automated (ai|research)"),
    "arch": ("Architecture", "layers", r"architectur|attention|state space|recurrent|mixture.of.experts|\bmoe\b|transformers|mamba"),
    "interp": ("Interpretability", "eye", r"interpret|steering|representation|mechanistic"),
    "methods": ("Research methods", "book", r"\bresearch methods?\b"),
    "society": ("AI & society", "chat", r"\bai and society\b"),
}
TOPIC_GROUPS = {"interp": "other", "methods": "other"}
DISPLAY_TOPICS = {
    **{tag: (label, glyph) for tag, (label, glyph, _) in TOPICS.items() if tag not in TOPIC_GROUPS},
    "other": ("Other", "book"),
}
TOPIC_FILTER_ORDER = ("data", "evals", "pre", "post", "multi", "report", "systems", "arch", "agents", "society", "other")
INSTITUTION_LOGOS = json.loads((SOURCE / "logo-sources.json").read_text())
INSTITUTION_ALIASES = {
    "Alibaba Group": "Alibaba",
    "Alibaba Group (China)": "Alibaba",
    "Allen Institute for Artificial Intelligence": "Ai2",
    "Carnegie Mellon University &": "Carnegie Mellon University",
    "École Polytechnique Fédérale de Lausanne": "EPFL",
    "ETH Zurich": "ETH Zürich",
    "Facebook": "Meta FAIR",  # Reuse the Meta logo without changing the affiliation label.
    "FAIR at Meta": "Meta FAIR",
    "FAIR at MSL Meta": "Meta FAIR",
    "FAIR, Meta Superintelligence Labs": "Meta FAIR",
    "Fudan University, China": "Fudan University",
    "Georgia Institute of Technology": "Georgia Tech",
    "Google": "Google Research",
    "Jingdong": "JD.com",
    "Language Technologies Institute, Carnegie Mellon University": "Carnegie Mellon University",
    "Large Language Model Department, Tencent": "Tencent",
    "LLM Department, Tencent": "Tencent",
    "LUMIA Lab, School of Artificial Intelligence, Shanghai Jiao Tong University": "Shanghai Jiao Tong University",
    "Massachusetts Institute of Technology": "MIT",
    "Meituan": "Meituan LongCat Team",
    "Meta": "Meta FAIR",
    "Meta (United States)": "Meta FAIR",
    "Meta AI": "Meta FAIR",
    "Meta Superintelligence Labs": "Meta FAIR",
    "Microsoft AI": "Microsoft",
    "Microsoft Research": "Microsoft",
    "Microsoft (United States)": "Microsoft",
    "Microsoft Research (United Kingdom)": "Microsoft",
    "MIT CSAIL": "MIT",
    "New York University": "NYU",
    "Nvidia": "NVIDIA",
    "Google Inc., Mountain View, CA": "Google Research",
    "Periodic Labs": "Periodic",
    "Qwen Team": "Qwen",
    "Recursive Superintelligence": "Recursive",
    "Stanford University, Stanford, CA, USA": "Stanford University",
    "Tencent (China)": "Tencent",
    "Tencent AMS, China": "Tencent",
    "Tencent Hunyuan Team": "Tencent",
    "The Hong Kong University of Science and Technology (Guangzhou)": "HKUST (Guangzhou)",
    "University of California San Diego": "UC San Diego",
    "University of California, San Diego": "UC San Diego",
}
SITE_INSTITUTIONS = {
    "aidemos.atmeta.com": "Meta FAIR",
    "alibabagroup.com": "Alibaba",
    "alignment.anthropic.com": "Anthropic",
    "alignment.openai.com": "OpenAI",
    "anthropic.com": "Anthropic",
    "cognition.com": "Cognition",
    "conjectures.claude.com": "Anthropic",
    "cs.columbia.edu": "Columbia University",
    "cursor.com": "Cursor",
    "datologyai.com": "DatologyAI",
    "engram.com": "Engram",
    "hazyresearch.stanford.edu": "Stanford University",
    "humansand.ai": "humans&",
    "labs.datologyai.com": "DatologyAI",
    "mercor.com": "Mercor",
    "minimax.io": "MiniMax",
    "microsoft.ai": "Microsoft",
    "mimo.xiaomi.com": "Xiaomi",
    "noeri.ai": "Noeri",
    "openai.com": "OpenAI",
    "openrouter.ai": "OpenRouter",
    "periodic.com": "Periodic",
    "physicalintelligence.company": "Physical Intelligence",
    "pi.website": "Physical Intelligence",
    "primeintellect.ai": "Prime Intellect",
    "qwen.ai": "Qwen",
    "recursive.com": "Recursive",
    "reflection.ai": "Reflection AI",
    "tencent.com": "Tencent",
    "thinkingmachines.ai": "Thinking Machines Lab",
    "together.ai": "Together AI",
    "vals.ai": "Vals AI",
    "wenhaochai.com": "Princeton University",
    "worldlabs.ai": "World Labs",
}
AFFILIATIONS = {
    "Ai2": r"Allen Institute for (?:AI|Artificial Intelligence)|\bAi2\b",
    "Stanford University": r"Stanford University|Stanford Law School",
    "Carnegie Mellon University": r"Carnegie Mellon University|\bCMU\b",
    "Princeton University": r"Princeton University",
    "University of Washington": r"University of Washington",
    "UC Berkeley": r"UC Berkeley|University of California,?\s*Berkeley",
    "Google DeepMind": r"Google DeepMind|\bDeepMind\b",
    "Google Research": r"Google Research",
    "Meta FAIR": r"Meta FAIR|FAIR at Meta|Meta Superintelligence Labs|Fundamental AI Research|Meta AI",
    "Microsoft": r"\bMicrosoft(?: Research| AI)?\b",
    "NVIDIA": r"\bNVIDIA\b",
    "Anthropic": r"\bAnthropic\b",
    "OpenAI": r"\bOpenAI\b",
    "DeepSeek": r"\bDeepSeek(?:-AI)?\b",
    "DatologyAI": r"\bDatology\s*AI\b",
    "Moonshot AI": r"Moonshot AI",
    "MiniMax": r"\bMiniMax\b",
    "Alibaba": r"\bAlibaba(?: Group| Cloud| DAMO Academy)?\b",
    "Qwen": r"\bQwen Team\b",
    "Tencent": r"\bTencent\b",
    "Mercor": r"\bMercor\b",
    "Periodic": r"\bPeriodic Labs\b",
    "Physical Intelligence": r"\bPhysical Intelligence\b",
    "Recursive": r"\bRecursive Superintelligence\b",
    "Reflection AI": r"\bReflection AI\b",
    "Together AI": r"\bTogether AI\b",
    "Vals AI": r"\bVals AI\b",
    "World Labs": r"\bWorld Labs\b",
    "MIT": r"Massachusetts Institute of Technology|(?-i:\bMIT\b)",
    "ETH Zürich": r"ETH (?:Zürich|Zurich)",
    "EPFL": r"\bEPFL\b",
    "Tsinghua University": r"Tsinghua University",
    "Peking University": r"Peking University",
    "Columbia University": r"Columbia University",
    "Cornell University": r"Cornell University|Cornell Tech",
    "University of Toronto": r"University of Toronto",
    "University of Oxford": r"University of Oxford|Oxford University",
    "University of Cambridge": r"University of Cambridge|Cambridge University",
    "Harvard University": r"Harvard University",
    "NYU": r"New York University|(?-i:\bNYU\b)",
    "Georgia Tech": r"Georgia Institute of Technology|Georgia Tech",
}


def host(url):
    return (urlsplit(url).hostname or "").removeprefix("www.")


def arxiv(url):
    return ARXIV.fullmatch(urlsplit(url).path) if host(url) == "arxiv.org" else None


def unversion_arxiv(url):
    if host(url) not in {"arxiv.org", "export.arxiv.org"}:
        return url
    parts = urlsplit(url)
    return urlunsplit(parts._replace(path=ARXIV_VERSION.sub(r"\1\2", parts.path)))


def strip_page_fragment(url):
    base, _, fragment = url.partition("#")
    return base if fragment.startswith("page=") else url


def key(url):
    if match := arxiv(url):
        return f"arxiv:{match[1]}"
    parts = urlsplit(strip_page_fragment(url))
    query = [(k, v) for k, v in parse_qsl(parts.query) if not k.startswith("utm_") and k != "linkId"]
    if host(url) == "openreview.net" and (forum := dict(query).get("id")):
        return f"openreview:{forum}"
    return urlunsplit(("https", host(url), parts.path.rstrip("/"), urlencode(sorted(query)), parts.fragment))


def plain(text):
    return " ".join(unescape(re.sub(r"</?u>|\*\*|`|\$", "", text)).split())


def kind(url):
    site, path = host(url), urlsplit(url).path.rstrip("/")
    if site in {"arxiv.org", "openreview.net", "aclanthology.org", "jmlr.org", "papers.ssrn.com",
                "proceedings.neurips.cc", "proceedings.mlr.press", "pmc.ncbi.nlm.nih.gov",
                "doi.org", "dl.acm.org", "pnas.org"} or path.endswith(".pdf") or "/papers/" in path:
        return "paper"
    if site in {"youtube.com", "youtu.be", "twitch.tv", "vimeo.com"}:
        return "video"
    if site in {"soundcloud.com", "open.spotify.com", "podcasts.apple.com"}:
        return "audio"
    if site in {"x.com", "twitter.com", "bsky.app"}:
        return "social"
    if site == "github.com":
        return "repo"
    if (re.search(r"/(?:blogs?|posts?)(?:/|$)|/(?:news|index|writing|log|research|institute|updates|p)/", path)
            or re.match(r"/(?:19|20)\d{2}/(?:\d{2}/)?[^/]+", path)):
        return "blog"
    return "other"


def read_json(path):
    return path.exists() and json.loads(path.read_text()) or {}


def entries():
    edits = read_json(SOURCE / "edits.json")
    items = {}
    for line in (SOURCE / "papers.md").read_text().splitlines():
        if not (match := LINK.match(line)):
            continue
        title, url = match.groups()
        if title.startswith("!"):
            continue
        slug = key(url)
        title = plain(title.strip("*"))
        if re.match(r"^(?:https?://|github\.com/)", title):
            title = (urlsplit(url).path.strip("/").split("/")[-1] or host(url)).replace("-", " ") if kind(url) == "repo" else host(url)
        item = items.setdefault(slug, {"title": title, "url": url})
        if (item["title"] == host(item["url"]) or not item["title"]) and title != host(url):
            item.update(title=title, url=url)
        item["pick"] = item.get("pick", False) or "⭐" in line[:match.start(1)]
        if identifier := arxiv(url):
            item["date"] = f"20{identifier[2]}-{identifier[3]}"
        elif date := re.match(r"/((?:19|20)\d{2})[-/](\d{2})(?:[-/](\d{2}))?", urlsplit(url).path.removeprefix("/blog")):
            item.setdefault("date", "-".join(part for part in date.groups() if part))
        elif date := re.match(r"\**\s*\([^)]*\b((?:19|20)\d{2})\b[^)]*\)", line[match.end():]):
            item.setdefault("date", date[1])
    imports = read_json(SOURCE / "rosinality-imports.json")
    for slug, record in imports.items():
        if record["rosinality_import"] == "added from rosinality":
            items.setdefault(slug, record.copy())
    for slug, edit in edits.items():
        if slug not in items and not edit.get("exclude"):
            if "url" not in edit:
                raise ValueError(f"Override has no matching entry: {slug}")
            items[slug] = {}
        if not edit.get("exclude"):
            items[slug].update(edit)
        else:
            items.pop(slug, None)
    for slug, record in imports.items():
        if record["rosinality_import"] == "exists but now with rosinality comment" and slug in items:
            for name, value in record.items():
                items[slug].setdefault(name, value)
    for item in items.values():
        title = item["title"].strip()
        item["url"] = strip_page_fragment(item["url"])
        item.setdefault("kind", kind(item["url"]))
        item.setdefault("tags", [tag for tag, (_, _, pattern) in TOPICS.items() if re.search(pattern, title, re.I)])
        if item["kind"] == "repo" and host(item["url"]) == "github.com":
            parts = urlsplit(item["url"]).path.strip("/").split("/", 2)
            if len(parts) >= 2 and all(parts[:2]):
                item["title"] = "/".join(parts[:2])
    return items


def citation_author(value):
    # Citation metadata commonly uses one author per tag in “Family, Given” order.
    if value.count(",") == 1:
        family, given = (part.strip() for part in value.split(","))
        if family and given:
            return f"{given} {family}"
    return value


class Citation(HTMLParser):
    def __init__(self):
        super().__init__()
        self.authors = []
        self.article_authors = []
        self.publisher = ""
        self.date = ""
        self.doi = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag != "meta" or not (value := attrs.get("content", "").strip()):
            return
        name = attrs.get("name", attrs.get("property", "")).lower()
        if name in {"citation_author", "dc.creator"} and any(char.isalnum() for char in value):
            author = citation_author(value)
            if author not in self.authors:
                self.authors.append(author)
        if name == "citation_doi":
            self.doi = value
        if name in {"author", "article:author"} and not value.startswith(("http:", "https:")):
            if value not in self.article_authors:
                self.article_authors.append(value)
        if name == "og:site_name":
            self.publisher = value
        if name in {"citation_publication_date", "citation_date", "citation_online_date", "article:published_time", "dc.date"} and not self.date:
            if match := re.match(r"(\d{4})(?:[-/](0[1-9]|1[0-2])(?:[-/]([0-2]\d|3[01]))?)?", value):
                self.date = "-".join(v for v in match.groups() if v)


def article_metadata(page):
    for raw in re.findall(r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', page, re.S | re.I):
        try:
            payload = json.loads(raw)
        except ValueError:
            continue
        nodes = payload if isinstance(payload, list) else payload.get("@graph", [payload]) if isinstance(payload, dict) else []
        for node in nodes:
            if not isinstance(node, dict):
                continue
            types = node.get("@type", [])
            if isinstance(types, str):
                types = [types]
            if not {"Article", "BlogPosting", "NewsArticle", "TechArticle"}.intersection(types):
                continue
            raw_authors = node.get("author", [])
            if not isinstance(raw_authors, list):
                raw_authors = [raw_authors]
            authors = [entry.get("name") if isinstance(entry, dict) else entry for entry in raw_authors]
            authors = list(dict.fromkeys(name for name in authors if isinstance(name, str) and name.strip()))
            date = re.match(r"\d{4}-\d{2}-\d{2}", str(node.get("datePublished", "")))
            publisher = node.get("publisher")
            return authors, date[0] if date else "", publisher.get("name", "") if isinstance(publisher, dict) else ""
    return [], "", ""


def fetch(url, limit=1_500_000):
    with urlopen(url, timeout=7) as response:
        if response.headers.get_content_type() not in {"text/html", "application/json", "text/plain"}:
            return ""
        return response.read(limit).decode("utf-8", errors="replace")


def affiliations(text):
    matches = [(match.start(), name) for name, pattern in AFFILIATIONS.items()
               if (match := re.search(pattern, text, re.I))]
    return [name for _, name in sorted(matches)]


def arxiv_affiliations(page):
    # Look only between the paper's title and abstract, not in prose, acknowledgments, or references.
    front = re.search(r"</h1>(.*?)<div\b[^>]*class=\"[^\"]*\bltx_abstract\b", page, re.S)
    if not front:
        return []
    text = unescape(re.sub(r"<[^>]+>", " ", front[1]))
    text = re.sub(r"\S+@\S+", "", text)
    return affiliations(text)


def crossref(doi):
    source = f"https://api.crossref.org/works/{quote(doi, safe='/')}"
    record = json.loads(fetch(source))["message"]
    authors = record.get("author", [])
    names = [" ".join(filter(None, (author.get("given"), author.get("family")))) or author.get("name") for author in authors]
    affils = [field["name"] for author in authors for field in author.get("affiliation", []) if field.get("name")]
    date_parts = (record.get("published-online") or record.get("published") or {}).get("date-parts", [[]])[0]
    result = {"citation_source": source}
    if any(names):
        result["authors"] = list(filter(None, names))
    if date_parts and all(date_parts):
        result["date"] = "-".join(f"{part:02d}" for part in date_parts)
    if affils:
        result["affiliations"] = list(dict.fromkeys(name for affil in affils for name in (affiliations(affil) or [affil])))
        result["affiliation_source"] = source
    return result


def lookup(pair):
    slug, item = pair
    url = item.get("citation_url", item["url"])
    result = {}
    if forum := item.get("openreview", slug.removeprefix("openreview:") if slug.startswith("openreview:") else ""):
        try:
            source = f"https://api2.openreview.net/notes?{urlencode({'id': forum})}"
            payload = json.loads(fetch(source))
            note = next(iter(payload.get("notes", [])), {})
            for field, value in note.get("content", {}).items():
                value = value.get("value") if isinstance(value, dict) else value
                if field == "authors" and isinstance(value, list):
                    result["authors"] = value
                if re.sub(r"[^a-z]", "", field.lower()) == "tldr" and isinstance(value, str) and value.strip():
                    result["openreview_tldr"] = plain(value)
            if stamp := note.get("pdate") or note.get("cdate"):
                result["date"] = datetime.fromtimestamp(stamp / 1000, timezone.utc).date().isoformat()
            if result:
                result["citation_source"] = source
        except (OSError, ValueError, TypeError):
            pass
    if identifier := arxiv(url):
        source = f"https://arxiv.org/abs/{identifier[1]}"
        try:
            meta = Citation()
            meta.feed(fetch(source))
            if meta.authors:
                result.setdefault("authors", meta.authors)
            if meta.date:
                result.setdefault("date", meta.date)
            if result:
                result.setdefault("citation_source", source)
        except (OSError, ValueError, TypeError):
            pass
        source = f"https://arxiv.org/html/{identifier[1]}"
        try:
            if names := arxiv_affiliations(fetch(source, limit=180_000)):
                result.update(affiliations=names, affiliation_source=source)
        except (OSError, ValueError, TypeError):
            pass
    elif (item["kind"] not in {"repo", "social", "video", "audio"} and not item.get("helpful_blog")
          and not urlsplit(url).path.endswith(".pdf") and host(url) != "openreview.net"):
        meta = Citation()
        page = ""
        try:
            page = fetch(url)
            meta.feed(page)
        except (OSError, ValueError, TypeError):
            pass
        if meta.authors:
            result.update(authors=meta.authors, citation_source=url)
        if meta.date:
            result.update(date=meta.date, citation_source=url)
        if item["kind"] == "blog":
            authors, date, publisher = article_metadata(page)
            if authors := authors or meta.article_authors:
                result.setdefault("authors", authors)
                result.setdefault("citation_source", url)
            if date:
                result.setdefault("date", date)
                result.setdefault("citation_source", url)
            if publisher := publisher or meta.publisher:
                result["publisher"] = publisher
        if doi := re.search(r"(?:^|/)(10\.\d{4,9}/[^?#]+)", meta.doi or urlsplit(url).path):
            try:
                for field, value in crossref(doi[1].rstrip("/")).items():
                    result.setdefault(field, value)
            except (OSError, ValueError, KeyError, TypeError):
                pass
    return slug, result


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="icons.svg#{name}"></use></svg>'


def date_label(date, month_year=False):
    if not date:
        return '<span class="entry-date"></span>'
    parts = date.split("-")
    caption = full = parts[0]
    if len(parts) >= 2:
        month = month_name[int(parts[1])]
        caption = month[:3]
        full = f"{month} {parts[0]}"
    if len(parts) == 3:
        day = int(parts[2])
        suffix = "th" if 11 <= day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
        caption = f"{day}{suffix}"
        full = f"{month} {day}, {parts[0]}"
    if month_year and len(parts) >= 2:
        caption = f"{parts[1]}/{parts[0]}"
    return f'<time class="entry-date" datetime="{date}" title="{full}"><span aria-hidden="true">{caption}</span><span class="sr-only">{full}</span></time>'


def byline(authors):
    if not authors:
        return ""
    if len(authors) <= 10:
        return f'<p class="authors">{escape(", ".join(authors))}</p>'
    first = escape(", ".join(authors[:3]))
    middle = escape(", ".join(authors[3:-3]))
    last = escape(", ".join(authors[-3:]))
    return (
        f'<p class="authors"><span>{first}</span><span class="author-middle" data-count="{len(authors) - 6}">, {middle}, </span>'
        f'<span>{last}</span></p>'
    )


def institution_marks(affils, limit=1):
    marks = {}
    for name in affils:
        canonical = INSTITUTION_ALIASES.get(name, name)
        if canonical not in marks and (logo := INSTITUTION_LOGOS.get(canonical)):
            marks[canonical] = (f'<img class="institution" src="{escape(logo["asset"], quote=True)}" '
                                f'alt="{escape(name, quote=True)}" width="18" height="18" loading="lazy">')
            if len(marks) == limit:
                break
    if marks:
        return "".join(marks.values())
    if affils:
        label_text = escape("; ".join(affils), quote=True)
        return f'<span class="affiliation-mark" role="img" aria-label="{label_text}">{icon("building")}</span>'
    return ""


def mark_details(affils, label, glyph, logo_limit=1):
    media = f'<span class="kind" role="img" aria-label="{label}">{icon(glyph)}</span>' if glyph else ""
    return f'<span class="mark-row mark-details">{institution_marks(affils, logo_limit)}{media}</span>'


def modality(item):
    kind = item.get("modality", item["kind"])
    return MODALITY_GROUPS.get(kind, kind)


def row(item, month_year=False):
    label, glyph = TYPES[item["kind"]]
    tags = dict.fromkeys(TOPIC_GROUPS.get(tag, tag) for tag in item["tags"])
    date = item.get("date", "")
    authors = item.get("authors", [])
    tldr = item.get("openreview_tldr") or item.get("notes", "")
    source = "OpenReview" if item.get("openreview_tldr") else "Reading notes"
    title, url = escape(item["title"]), escape(unversion_arxiv(item["url"]), quote=True)
    affils = list(item.get("affiliations", []))
    if "ai2" in item.get("institutions", []):
        affils = ["Ai2", *(name for name in affils if name != "Ai2")]
    details = mark_details(affils, label, glyph, item.get("institution_logo_limit", 1))
    categories = "".join(f'<span class="topic-mark" role="img" aria-label="{escape(DISPLAY_TOPICS[tag][0])}">{icon(DISPLAY_TOPICS[tag][1])}</span>' for tag in tags)
    picked = item.get("pick")
    pick_class = " entry-pick" if picked else ""
    pick_label = '<span class="sr-only">Personal pick</span>' if picked else ""
    names = byline(authors)
    if item.get("show_affiliations") and affils:
        names += f'<p class="authors">{escape(" · ".join(affils))}</p>'
    summary = f'<p class="summary" title="{source}" hidden>{escape(tldr)}</p>' if tldr else ""
    note = item.get("published_note")
    if note:
        summary = f'<div class="reading-note">{note}</div>'
    leader = '<span class="leader" aria-hidden="true"></span>' if date else ""
    return (
        f'<li class="entry{pick_class}" data-kind="{item["kind"]}" data-modality="{modality(item)}" '
        f'data-tags="{" ".join(tags)}" data-label="{label}" '
        f'data-host="{escape(host(item["url"]), quote=True)}" data-affiliations="{escape("; ".join(affils), quote=True)}" '
        f'data-publisher="{escape(item.get("publisher", ""), quote=True)}">\n'
        f'  <span class="marks">{pick_label}{details}<span class="mark-row mark-topics">{categories}</span></span>\n'
        f'  <div class="entry-body"><div class="entry-heading"><div class="entry-title-line">'
        f'<a class="entry-link" href="{url}" target="_blank" rel="noopener"><span class="entry-title">{title}</span></a>{leader}</div>'
        f'{date_label(date, month_year)}</div>{names}{summary}</div>\n'
        '</li>'
    )


def list_items(items, month_year=False):
    return '<ul class="entries">\n' + "\n".join(row(item, month_year) for item in items) + '\n</ul>'


def month_groups(items):
    ordered = sorted(items, key=lambda item: item.get("date", ""), reverse=True)
    return groupby(ordered, key=lambda item: item.get("date", "")[:7])


def month_label(date, include_year=False):
    if len(date) != 7:
        return date or "Undated"
    label = month_name[int(date[5:])]
    return f"{label} {date[:4]}" if include_year else label


def section(id_, title, items, by_date=True):
    if not items:
        return ""
    heading = f'<h2 id="{id_}-title">{title}</h2>\n' if title else ""
    if id_ == "came-back-to":
        heading += (f'<p class="reading-intro"><span data-section-count>{len(items)}</span> '
                    'more resources I discovered or found helpful to revisit</p>\n')
    sections = []
    if by_date:
        for date, month_items in month_groups(items):
            label = month_label(date, include_year=id_ != "published")
            level = 3 if title else 2
            sections.append(f'<section class="month" id="{id_}-{date or "undated"}">\n'
                            f'<h{level}>{label}</h{level}>\n{list_items(month_items)}\n</section>')
    else:
        ordered = sorted(items, key=lambda item: item.get("date", ""), reverse=True)
        sections.append(f'<div class="month">\n{list_items(ordered, month_year=True)}\n</div>')
    label = f'aria-labelledby="{id_}-title"' if title else 'aria-label="2026"'
    return (
        f'<section id="{id_}" class="collection" {label}>\n'
        + heading + "\n".join(sections) + "\n</section>"
    )


def contents(current, revisited):
    links = []
    for date, _ in month_groups(current):
        if len(date) == 7:
            month = escape(month_abbr[int(date[5:])])
            label = f'<span class="toc-month">{month}</span> &#39;{date[2:4]}'
        else:
            label = escape(month_label(date))
        links.append(f'<li><a href="#published-{date or "undated"}">{label}</a></li>')
    if revisited:
        links.append('<li><a href="#came-back-to">more</a></li>')
    if not links:
        return ""
    items = "\n".join(links)
    return ('<aside class="reading-toc"><nav aria-label="Table of contents">\n'
            f'<ol>\n{items}\n</ol></nav></aside>')


def blog_panels(items):
    if not items:
        return ""
    panels = []
    for item in items:
        name = ", ".join(item.get("authors", [])) or item["title"]
        url = escape(unversion_arxiv(item["url"]), quote=True)
        affils = item.get("affiliations", [])
        panels.append(f'<li class="entry" data-kind="blog" data-tags="" data-label="Blog" data-host="{escape(host(item["url"]))}" '
                      f'data-affiliations="{escape("; ".join(affils), quote=True)}">'
                      f'<a class="entry-link" href="{url}" target="_blank" rel="noopener">'
                      f'<span class="entry-title">{escape(name)}</span></a></li>')
    return ('<section id="blogs" class="collection" aria-labelledby="blogs-title">'
            '<div class="month"><h2 id="blogs-title">Helpful Blogs</h2>'
            '<ul class="blog-panels">' + "\n".join(panels) + "</ul></div></section>")


def markdown_text(text):
    return re.sub(r"([\\`*_\[\]<>])", r"\\\1", " ".join(text.split()))


def markdown_date(date):
    if not date:
        return ""
    year, *parts = date.split("-")
    return "/".join((*parts, year[-2:])) if parts else year


def render_markdown(items):
    ordered = sorted(
        (item for item in items.values() if not item.get("helpful_blog")),
        key=lambda item: item.get("date", ""),
        reverse=True,
    )
    blocks = []
    for month, entries in groupby(ordered, key=lambda item: item.get("date", "")[:7]):
        label = month or "Undated"
        if len(month) == 7:
            year, number = month.split("-")
            label = month_name[int(number)]
            if year != str(YEAR):
                label += f" {year}"
        blocks.append(f"## {label}")
        for item in entries:
            title = markdown_text(item["title"])
            url = re.sub(r"[()<>\s\\]", lambda match: quote(match[0], safe=""), unversion_arxiv(item["url"]))
            heading = f"### [{title}]({url})"
            authors = ", ".join(markdown_text(name) for name in item.get("authors", []))
            date = markdown_date(item.get("date", ""))
            byline = " -- ".join(filter(None, (date, authors)))
            if byline:
                heading += f"\n{byline}"
            blocks.append(heading)
            if caption := item.get("published_markdown"):
                blocks.append(caption)
    return "\n\n".join(blocks) + "\n"


def render(items, template=None, revisited_title="Reads I came back to"):
    groups = {"current": [], "blogs": [], "revisited": []}
    for item in items.values():
        date = item.get("date", "")
        if item.get("helpful_blog"):
            groups["blogs"].append(item)
        elif date[:4] == str(YEAR):
            groups["current"].append(item)
        else:
            groups["revisited"].append(item)
    topic_buttons = []
    for tag in TOPIC_FILTER_ORDER:
        label, glyph = DISPLAY_TOPICS[tag]
        topic_buttons.append(
            f'<button type="button" data-topic="{tag}" aria-pressed="false">{icon(glyph)}<span>{escape(label)}</span></button>'
        )
    available_modalities = {modality(item) for item in items.values()}
    modality_filters = "".join(
        f'<button type="button" data-modality="{name}" aria-pressed="false">{icon(glyph or "file")}<span>{label}</span></button>'
        for name, (label, glyph) in MODALITIES.items() if name in available_modalities
    )
    sections = [
        section("published", "", groups["current"]),
        section("came-back-to", revisited_title, groups["revisited"], by_date=False),
    ]
    download = filter_reveal = toc = ""
    if template is None:
        template = (SOURCE / "template.html").read_text()
        download = (f'<footer class="reading-intro reading-download">'
                    f'<a href="{MARKDOWN_EXPORT}" download>download this list</a></footer>')
        filter_reveal = ('<button type="button" class="filter-reveal" aria-controls="filters" hidden>'
                         '<span aria-hidden="true">[+]</span> filters</button>')
        toc = contents(groups["current"], groups["revisited"])
    reading_count = len(groups["current"]) + len(groups["revisited"])
    for placeholder, value in {"TOPICS": "".join(topic_buttons), "MODALITIES": modality_filters, "BLOGS": blog_panels(groups["blogs"]),
                               "SECTIONS": "\n".join(sections), "COUNT": str(reading_count), "DOWNLOAD": download,
                               "FILTER_REVEAL": filter_reveal, "CONTENTS": toc}.items():
        template = template.replace(f"<!-- {placeholder} -->", value)
    return template


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Fetch citation metadata and OpenReview TL;DRs")
    args = parser.parse_args()
    items = entries()
    published_notes = read_json(CACHE / "published-notes.json")
    path = CACHE / "metadata.json"
    metadata = read_json(path)
    if args.refresh:
        with ThreadPoolExecutor(max_workers=4) as pool:
            for i, (slug, fields) in enumerate(pool.map(lookup, items.items()), 1):
                if fields:
                    metadata.setdefault(slug, {}).update(fields)
                if i % 25 == 0 or i == len(items):
                    print(f"Checked metadata for {i}/{len(items)} entries", flush=True)
        path.write_text(json.dumps(metadata, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for slug, item in items.items():
        if note := published_notes.get(slug):
            if isinstance(note, str):
                item.update(published_note=note, published_markdown=note)
            else:
                item.update(published_note=note["html"], published_markdown=note["markdown"])
        fields = metadata.get(slug, {})
        for name, value in fields.items():
            if name == "date" and value.startswith(item.get("date", "") + "-"):
                item[name] = value
            else:
                item.setdefault(name, value)
        site = host(item["url"])
        if site.endswith(".humansand.ai"):
            site = "humansand.ai"
        if not item.get("affiliations") and (institution := SITE_INSTITUTIONS.get(site)):
            item["affiliations"] = [institution]
    (PUBLIC / MARKDOWN_EXPORT).write_text(render_markdown(items), encoding="utf-8")
    (PUBLIC / "index.html").write_text(render(items))
    print(f"Built {len(items)} entries; {dict(Counter(item['kind'] for item in items.values()))}")
    print(f"{sum(bool(i.get('authors')) for i in items.values())} bylines; "
          f"{sum(bool(i.get('openreview_tldr') or i.get('notes')) for i in items.values())} TL;DRs")


if __name__ == "__main__":
    main()
