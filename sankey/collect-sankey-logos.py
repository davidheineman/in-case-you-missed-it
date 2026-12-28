from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from io import BytesIO
import json
from pathlib import Path
import subprocess
from urllib.parse import urljoin, urlsplit

from PIL import Image, ImageChops
from tqdm import tqdm


ROOT = Path(__file__).resolve().parents[1] / ".cache" / "sankey-logos"
SITES = {
    "Baidu Research": ("baidu", "https://research.baidu.com/", "https://www.baidu.com/favicon.ico"),
    "Chinese University of Hong Kong": ("cuhk", "https://www.cuhk.edu.hk/english/"),
    "ELLIS Institute Tübingen": ("ellis-tuebingen", "https://tue.ellis.eu/"),
    "Genmo": ("genmo", "https://www.genmo.ai/"),
    "Georgia Tech": ("georgia-tech", "https://www.gatech.edu/"),
    "HKUST (Guangzhou)": ("hkust-gz", "https://www.hkust-gz.edu.cn/"),
    "Harvey": ("harvey", "https://www.harvey.ai/"),
    "Huazhong University of Science and Technology": ("hust", "https://english.hust.edu.cn/"),
    "MATS Research": ("mats", "https://www.matsresearch.org/"),
    "METR": ("metr", "https://metr.org/"),
    "Meituan LongCat Team": ("longcat", "https://longcat.ai/", "https://s3plus.meituan.net/aigc-media-resources/longcat/yeqian-logo.svg"),
    "Peking University": ("pku", "https://english.pku.edu.cn/"),
    "Shanghai Jiao Tong University": ("sjtu", "https://en.sjtu.edu.cn/"),
    "Surge AI": ("surge-ai", "https://www.surgehq.ai/"),
    "The University of Hong Kong": ("hku", "https://www.hku.hk/"),
    "University of Arizona": ("arizona", "https://www.arizona.edu/"),
    "University of British Columbia": ("ubc", "https://www.ubc.ca/"),
    "University of Chicago": ("uchicago", "https://www.uchicago.edu/"),
    "University of Maryland, College Park": ("umd", "https://www.umd.edu/"),
    "University of Melbourne": ("unimelb", "https://www.unimelb.edu.au/"),
    "University of Oxford": ("oxford", "https://www.ox.ac.uk/"),
    "University of Southern California": ("usc", "https://www.usc.edu/"),
    "University of Tübingen": ("uni-tuebingen", "https://uni-tuebingen.de/en/"),
    "University of Virginia": ("virginia", "https://www.virginia.edu/"),
    "Zhipu AI": ("zhipu", "https://www.zhipuai.cn/", "https://z-cdn.chatglm.cn/z-ai/static/logo.svg"),
}


class Icons(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        href = attrs.get("href") or ""
        rel = set((attrs.get("rel") or "").lower().split())
        if tag == "link" and href and rel & {"icon", "apple-touch-icon", "apple-touch-icon-precomposed"}:
            self.urls.append(href)


def fetch(url):
    if urlsplit(url).scheme != "https":
        return b"", url
    result = subprocess.run(
        ["curl", "-fsSL", "--proto", "=https", "--max-time", "7", "--max-filesize", "5000000",
         "-A", "Mozilla/5.0", "-w", "\n%{url_effective}", url],
        capture_output=True, check=False,
    )
    if result.returncode:
        return b"", url
    data, _, resolved = result.stdout.rpartition(b"\n")
    return data, resolved.decode()


def logo(data):
    if not data:
        return None
    try:
        if b"<svg" in data[:1024] and b"<html" not in data[:1024].lower():
            data = subprocess.run(
                ["rsvg-convert", "--keep-aspect-ratio", "--width", "192", "--height", "192"],
                input=data, capture_output=True, timeout=5, check=True,
            ).stdout
        im = Image.open(BytesIO(data))
        if im.format not in {"ICO", "PNG", "JPEG", "WEBP", "GIF"}:
            return None
        im = im.convert("RGBA")
        white = Image.new("RGBA", im.size, "white")
        ink = ImageChops.difference(Image.alpha_composite(white, im).convert("RGB"), white.convert("RGB")).getbbox()
        if not ink or min(im.size) < 16:
            return None
        im = im.crop(ink)
        im.thumbnail((192, 192), Image.Resampling.LANCZOS)
        return im
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def collect(name):
    slug, site, *preferred = SITES[name]
    if name in {"Meituan LongCat Team", "Zhipu AI"}:
        for source in preferred:
            data, resolved = fetch(source)
            if (im := logo(data)) is not None:
                im.save(ROOT / f"{slug}.png")
                return name, {"asset": f"img/logos/{slug}.png", "source": resolved}
    page, resolved = fetch(site)
    parser = Icons()
    parser.feed(page.decode(errors="replace"))
    urls = [urljoin(resolved, href) for href in parser.urls]
    urls.extend([urljoin(resolved, "/favicon.ico"), *preferred])
    candidates = []
    for url in dict.fromkeys(urls):
        data, source = fetch(url)
        if (im := logo(data)) is not None:
            squareness = min(im.size) / max(im.size)
            candidates.append((min(im.size) * (0.5 + squareness * 0.5), im, source))
    if not candidates:
        return name, None
    _, im, source = max(candidates, key=lambda candidate: candidate[0])
    im.save(ROOT / f"{slug}.png")
    return name, {"asset": f"img/logos/{slug}.png", "source": source}


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=10) as pool:
        records = dict(tqdm(pool.map(collect, SITES), total=len(SITES), desc="Official institution marks"))
    (ROOT / "candidates.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n")
    for name, record in records.items():
        print(f"{name}: {record['source'] if record else 'MISSING'}")


if __name__ == "__main__":
    main()
