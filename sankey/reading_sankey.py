# /// script
# dependencies = ["matplotlib>=3.10,<4", "pillow"]
# ///

from collections import Counter
from dataclasses import dataclass
from html import unescape
from html.parser import HTMLParser
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as PlotPath
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
FIGURES = PUBLIC / "img" / "figures"
PNG_DPI = 300
PNG_MAX_WIDTH = 7200
PNG_MAX_BYTES = 3_000_000
FONT_URL = "https://fonts.gstatic.com/s/sourceserif4/v15/vEFy2_tTDB4M7-auWDN0ahZJW3IX2ih5nk3AucvUHf6OAVIJmeUDygwjihdqrhw.ttf"
TOPIC_BUTTON = re.compile(r'<button\b[^>]*\bdata-topic="([^"]+)"[^>]*>.*?<span>([^<]+)</span>\s*</button>', re.S)
KINDS = {"encyclical": "Other", "lecture": "Other", "video": "Other", "repo": "GitHub Repo"}
LOGO_KEYS = {
    "Alibaba Group": "Alibaba",
    "Google": "Google Research",
    "MATS": "MATS Research",
    "Meituan": "Meituan LongCat Team",
}
SITE_GREEN = "#2f7048"  # --green in reading.css
BRAND_COLORS = {
    "Ai2": "#d45b16",
    "Anthropic": "#bd7257",
    "Carnegie Mellon University": "#c41230",
    "Google DeepMind": "#4285f4",
    "Meta FAIR": "#0866ff",
    "MIT": "#a31f34",
    "NVIDIA": "#639600",
    "NYU": "#57068c",
    "OpenAI": "#202123",
    "Princeton University": "#d87615",
    "Stanford University": "#8c1515",
    "UC Berkeley": "#003262",
    "University of Washington": "#4b2e83",
    "Other": "#999999",
}
ALIASES = {
    "Alibaba": "Alibaba Group",
    "Allen Institute for Artificial Intelligence": "Ai2",
    "Carnegie Mellon University &": "Carnegie Mellon University",
    "École Polytechnique Fédérale de Lausanne": "EPFL",
    "ETH Zurich": "ETH Zürich",
    "Fudan University, China": "Fudan University",
    "Georgia Institute of Technology": "Georgia Tech",
    "Google Brain": "Google",
    "Google Inc., Mountain View, CA": "Google",
    "Google Research": "Google",
    "Jingdong": "JD.com",
    "Language Technologies Institute, Carnegie Mellon University": "Carnegie Mellon University",
    "Large Language Model Department, Tencent": "Tencent",
    "LLM Department, Tencent": "Tencent",
    "LUMIA Lab, School of Artificial Intelligence, Shanghai Jiao Tong University": "Shanghai Jiao Tong University",
    "Massachusetts Institute of Technology": "MIT",
    "MATS Research": "MATS",
    "Meituan LongCat Team": "Meituan",
    "Microsoft AI": "Microsoft",
    "Microsoft Research": "Microsoft",
    "MIT CSAIL": "MIT",
    "New York University": "NYU",
    "Nvidia": "NVIDIA",
    "Qwen Team": "Qwen",
    "Stanford University, Stanford, CA, USA": "Stanford University",
    "Tencent AMS, China": "Tencent",
    "The Hong Kong University of Science and Technology (Guangzhou)": "HKUST (Guangzhou)",
    "The Hong Kong University of Science and Technology, Hong Kong, China": "Hong Kong University of Science and Technology",
    "University of California San Diego": "UC San Diego",
    "xLeaF Lab, The Hong Kong University of Science and Technology (Guangzhou)": "HKUST (Guangzhou)",
}
ACADEMIA = {
    "EPFL", "ETH Zürich", "Georgia Tech", "HKUST (Guangzhou)", "MIT", "NYU", "UC Berkeley", "UC San Diego", "Mila",
    "Chinese Academy of Sciences", "École nationale des ponts et chaussées", "King's College London",
    "Korea Advanced Institute of Science and Technology", "Purdue University West Lafayette",
}
INDEPENDENT = {"Ai2", "Open Athena", "Center for AI Safety", "ELLIS Institute Tübingen", "MATS", "METR", "Independent"}
INDUSTRY = {
    "Alibaba Group", "Anthropic", "Baidu Research", "ByteDance Seed", "Cerebras Systems",
    "Cognition", "Cursor", "DatologyAI", "DeepSeek", "Engram", "Google", "Google DeepMind",
    "Harvey", "Hugging Face", "humans&", "Mercor", "Meta FAIR",
    "Meituan", "Microsoft", "MiMo", "MiniMax", "Moonshot AI", "Noeri", "NVIDIA",
    "OpenAI", "OpenRouter", "Pangram", "Periodic", "Physical Intelligence", "Prime Intellect",
    "Qwen", "Recursive", "Reflection AI", "SemiAnalysis", "Tencent", "Thinking Machines Lab",
    "Genmo", "Surge AI", "Thoughtful Lab", "Together AI", "Vals AI", "World Labs", "Xiaomi", "Zhipu AI",
    "Adobe Systems", "Amazon", "Ant Group", "Apple", "Baidu", "ByteDance", "JD.com", "JPMorgan Chase & Co",
    "Kakao Corporation", "KlingAI Research", "Kuaishou", "Luma AI", "Netflix", "Sakana AI",
    "Xiaohongshu (Little Red Book)", "Yandex",
}


@dataclass(frozen=True)
class Artifact:
    topic: str | None
    kind: str
    institution: str
    sector: str


def institution_type(name):
    if name in ACADEMIA or re.search(r"\buniversit(?:y|é|ät)\b", name, re.I):
        return "Academia"
    if name in INDUSTRY:
        return "Industry"
    if name in INDEPENDENT:
        return "Independent"
    return "Other"


class ReadingList(HTMLParser):
    def __init__(self, topics):
        super().__init__()
        self.topics = topics
        self.artifacts = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        # Count the main reading list, not the separate Helpful Blogs panel.
        if tag != "li" or "data-modality" not in attrs:
            return
        topics = attrs["data-tags"].split()
        topic = next((self.topics[tag] for tag in topics if tag in self.topics), None)
        kind = attrs["data-kind"]
        name = attrs["data-affiliations"].split(";")[0].strip() or "Other"
        name = ALIASES.get(name, name)
        self.artifacts.append(Artifact(topic, KINDS.get(kind, kind.capitalize()), name, institution_type(name)))


def site_font():
    path = ROOT / ".cache" / "source-serif-4-v15.ttf"
    if not path.is_file():
        path.parent.mkdir(parents=True, exist_ok=True)
        with urlopen(FONT_URL, timeout=20) as response:
            path.write_bytes(response.read())
    return FontProperties(fname=path)


def ribbon(ax, x0, x1, y0, y1, height0, height1, color, alpha):
    bend = (x1 - x0) * 0.48
    points = [
        (x0, y0), (x0 + bend, y0), (x1 - bend, y1), (x1, y1),
        (x1, y1 + height1), (x1 - bend, y1 + height1), (x0 + bend, y0 + height0), (x0, y0 + height0),
        (x0, y0),
    ]
    codes = [PlotPath.MOVETO] + [PlotPath.CURVE4] * 3 + [PlotPath.LINETO] + [PlotPath.CURVE4] * 3 + [PlotPath.CLOSEPOLY]
    ax.add_patch(PathPatch(PlotPath(points, codes), facecolor=color, edgecolor="none", alpha=alpha))


def layout(counts, labels, scale, gap):
    height = sum(counts.values()) * scale + gap * (len(labels) - 1)
    top = (1 + height) / 2
    position = {}
    for label in labels:
        top -= counts[label] * scale
        position[label] = top
        top -= gap
    return position


def plot(artifacts, output, colors, logos, topics, font, total_label):
    rows = [(a.topic or "Untagged", total_label, a.sector, a.kind, a.institution) for a in artifacts]
    counts = [Counter(column) for column in zip(*rows)]
    labels = [sorted(column, key=lambda label: (-column[label], label)) for column in counts]
    labels[0] = [label for label in (*topics.values(), "Untagged") if label in counts[0]]
    labels[2] = [label for label in ("Academia", "Industry", "Independent", "Other") if label in counts[2]]
    if "Other" in labels[-1]:
        labels[-1].remove("Other")
        labels[-1].append("Other")

    fontsizes = (37, 37, 37, 37, 22)
    logo_size = 25  # Maximum logo dimension in points.
    base_height = max(5, len(labels[-1]) * 0.175 + 0.45)
    gaps = [0.034] * 4 + [0.125 / base_height]
    base_scale = min((0.96 - gap * (len(order) - 1)) / len(rows) for order, gap in zip(labels, gaps))
    institution_gaps = len(labels[-1]) - 1
    bottom, top = 0.012, 0.995
    ymin, ymax = -0.01, 1.025
    # Allow each institution label its font size plus 4 pt for padding and clearance.
    gap_inches = (fontsizes[-1] + 4) / 72 * (ymax - ymin) / (top - bottom)
    institution_inches = base_scale * base_height * len(rows)
    fig_height = max(base_height, (institution_inches + gap_inches * institution_gaps) / 0.985)
    fig_width = 4 / 3 * fig_height
    fig, ax = plt.subplots(figsize=(fig_width, fig_height), layout="none")
    fig.subplots_adjust(left=0.017, right=0.995, top=top, bottom=bottom)
    ax.set(xlim=(0, 1), ylim=(ymin, ymax))
    ax.set_axis_off()
    xs = [0.03, 0.22, 0.40, 0.58, 0.76]
    x_unit = 14 / fig_width  # Preserve the physical bar widths and logo spacing.
    node_width = 0.009 * x_unit
    institution_scale = base_scale * base_height / fig_height
    gaps[-1] = gap_inches / fig_height
    institution_span = (institution_inches + gap_inches * institution_gaps) / fig_height
    # The solid bars in each of the first four columns fill 70% of the institution stack's span.
    early_span = 0.70 * institution_span
    scales = [early_span / len(rows)] * 4 + [institution_scale]
    for i in range(4):
        gaps[i] = min(gaps[i], (0.97 * institution_span - early_span) / max(1, len(labels[i]) - 1))
    positions = [layout(column, order, step, gap) for column, order, step, gap in zip(counts, labels, scales, gaps)]

    for i in range(4):
        links = Counter((row[i], row[i + 1]) for row in rows)
        left, right = positions[i].copy(), positions[i + 1].copy()
        for source in reversed(labels[i]):
            for target in reversed(labels[i + 1]):
                if count := links.get((source, target)):
                    height0, height1 = count * scales[i], count * scales[i + 1]
                    color, alpha = (colors[target], 0.40) if i == 3 else (SITE_GREEN, 0.23)
                    ribbon(ax, xs[i] + node_width, xs[i + 1], left[source], right[target], height0, height1, color, alpha)
                    left[source] += height0
                    right[target] += height1
        assert all(abs(left[label] - positions[i][label] - counts[i][label] * scales[i]) < 1e-10 for label in left)
        assert all(abs(right[label] - positions[i + 1][label] - counts[i + 1][label] * scales[i + 1]) < 1e-10 for label in right)

    for i, (x, order, position, column) in enumerate(zip(xs, labels, positions, counts)):
        for label in order:
            y, height = position[label], column[label] * scales[i]
            ax.add_patch(Rectangle((x, y), node_width, height, color=colors[label] if i == 4 else SITE_GREEN, linewidth=0))
            if i == 4 and (logo := logos.get(label)) is not None:
                image = OffsetImage(logo, zoom=logo_size / max(logo.shape[:2]), interpolation="antialiased")
                ax.add_artist(AnnotationBbox(image, (x + node_width + 0.017 * x_unit, y + height / 2), frameon=False, pad=0))
            fontsize = fontsizes[i]
            pad = (1 if i == 4 else 2) / fontsize
            radius = 1.5 / fontsize
            ax.text(
                x + node_width + (0.036 if i == 4 else 0.006) * x_unit,
                y + height / 2,
                f"{label} ({column[label]})",
                ha="left", va="center",
                fontproperties=font, fontsize=fontsize,
                bbox={"facecolor": "white", "alpha": 0.88, "edgecolor": "none",
                      "boxstyle": f"round,pad={pad},rounding_size={radius}"},
            )
    save_png(fig, output)
    plt.close(fig)


def save_png(fig, output):
    # Cap the raster width while keeping the 300 dpi print resolution.
    fig.set_dpi(min(PNG_DPI, PNG_MAX_WIDTH / fig.get_figwidth()))
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = [text.get_bbox_patch().get_window_extent(renderer) for text in fig.axes[0].texts]
    assert all(0 <= box.x0 < box.x1 <= fig.bbox.width and 0 <= box.y0 < box.y1 <= fig.bbox.height for box in boxes)

    while True:
        size = fig.canvas.get_width_height()
        rgba = Image.frombuffer("RGBA", size, fig.canvas.buffer_rgba(), "raw", "RGBA", 0, 1)
        image = rgba.convert("RGB")
        with BytesIO() as png:
            image.save(png, format="PNG", dpi=(PNG_DPI, PNG_DPI))
            if png.tell() <= PNG_MAX_BYTES:
                output.write_bytes(png.getbuffer())
                return
        fig.set_dpi(fig.dpi * 0.85)
        fig.canvas.draw()


def main(page="index.html"):
    html = (PUBLIC / page).read_text(encoding="utf-8")
    topics = {tag: unescape(label) for tag, label in TOPIC_BUTTON.findall(html)}
    assert topics, f"No topic categories found in {page}"
    source = ReadingList(topics)
    source.feed(html)
    assert source.artifacts, f"No artifacts found in {page}"
    names = sorted({a.institution for a in source.artifacts})
    palette = plt.get_cmap("tab20").colors
    colors = {name: BRAND_COLORS.get(name, palette[i % len(palette)]) for i, name in enumerate(names)}
    assets = json.loads((ROOT / "src" / "logo-sources.json").read_text(encoding="utf-8"))
    logos = {
        name: plt.imread(PUBLIC / record["asset"])
        for name in names if (record := assets.get(LOGO_KEYS.get(name, name)))
    }
    font = site_font()
    FIGURES.mkdir(exist_ok=True)
    if page == "rosinality.html":
        plot(source.artifacts, FIGURES / "rosinality-sankey.png", colors, logos, topics, font, "Rosinality’s papers")
    else:
        plot(source.artifacts, FIGURES / "reading-sankey.png", colors, logos, topics, font, "All artifacts")
    tagged = sum(a.topic is not None for a in source.artifacts)
    print(f"Rendered {len(source.artifacts)} artifacts from {page}, including {tagged} with topic tags.")
    print(f"Used {len(logos)} existing institution logos.")


if __name__ == "__main__":
    match sys.argv[1:]:
        case []:
            main()
        case ["--rosinality"]:
            main("rosinality.html")
        case _:
            raise SystemExit("Usage: reading_sankey.py [--rosinality]")
