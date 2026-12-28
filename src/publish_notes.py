# /// script
# dependencies = ["markdown-it-py==4.0.0", "mdit-py-plugins==0.5.0", "latex2mathml==3.81.1"]
# ///

from html import escape
import json
import re
from xml.etree import ElementTree

from latex2mathml.converter import convert
from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin

from build import CACHE, SOURCE, entries


HEADER = re.compile(r"^## .+\n\n<https?://[^\n>]+>\n<!-- entry: ([^\n]+) -->\n", re.M)
MATHML = "http://www.w3.org/1998/Math/MathML"
ElementTree.register_namespace("", MATHML)


def underline(state, silent):
    marker = next((tag for tag in ("<u>", "</u>") if state.src.startswith(tag, state.pos)), None)
    if marker is None:
        return False
    if not silent:
        state.push("note_underline", "", 0).content = marker
    state.pos += len(marker)
    return True


def render_underline(tokens, idx, options, env):
    return tokens[idx].content


def render_math(tex, options):
    display = "block" if options["display_mode"] else "inline"
    try:
        math = ElementTree.fromstring(convert(tex, display=display))
        for element in math.iter():
            if not element.tag.startswith(f"{{{MATHML}}}") or element.tag.endswith("}annotation-xml"):
                raise ValueError("Unexpected MathML element")
            for attr in list(element.attrib):
                if attr.startswith(("{", "on")) or attr in {"href", "src", "style", "class", "id"}:
                    del element.attrib[attr]
        return ElementTree.tostring(math, encoding="unicode")
    except Exception:
        # Keep unsupported TeX visible instead of aborting the notes export.
        return f'<code class="math-source">{escape(tex)}</code>'


def published_notes(text, visible_ids):
    headers = list(HEADER.finditer(text))
    if not headers:
        raise ValueError("No entries found in notes-draft.md")
    if len({header[1] for header in headers}) != len(headers):
        raise ValueError("Duplicate entry IDs in notes-draft.md")
    markdown = MarkdownIt("commonmark", {"html": False}).disable("image")
    markdown.inline.ruler.before("html_inline", "note_underline", underline)
    markdown.renderer.rules["note_underline"] = render_underline
    markdown.use(dollarmath_plugin, allow_labels=False, allow_space=False, allow_digits=False, renderer=render_math)
    notes = {}
    for i, header in enumerate(headers):
        slug = header[1]
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        if slug in visible_ids and (body := text[header.end():end].strip()):
            notes[slug] = {"html": markdown.render(body).strip(), "markdown": body}
    return notes


def main():
    visible_ids = {slug for slug, item in entries().items() if not item.get("helpful_blog")}
    notes = published_notes((SOURCE / "notes-draft.md").read_text(), visible_ids)
    CACHE.mkdir(exist_ok=True)
    (CACHE / "published-notes.json").write_text(json.dumps(notes, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(f"Prepared {len(notes)} notes for the reading list")


if __name__ == "__main__":
    main()
