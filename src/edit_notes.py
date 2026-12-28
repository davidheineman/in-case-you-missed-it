import argparse
from hashlib import sha256
from html import unescape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from threading import Lock

from build import CACHE, PUBLIC, ROOT, SOURCE, entries, unversion_arxiv


ASSETS = {
    "/": (SOURCE / "notes-editor.html", "text/html; charset=utf-8"),
    "/css/reading.css": (PUBLIC / "css" / "reading.css", "text/css; charset=utf-8"),
    "/site-layout": (PUBLIC / "index.html", "text/plain; charset=utf-8"),
    "/icons.svg": (PUBLIC / "icons.svg", "image/svg+xml"),
    "/fonts/inter-roman.woff2": (PUBLIC / "fonts" / "inter-roman.woff2", "font/woff2"),
}
TEXT = "text/plain; charset=utf-8"


def revision(data):
    return f'"{sha256(data).hexdigest()}"'


def reading_list():
    by_url = {
        unversion_arxiv(item["url"]): (slug, item.get("helpful_blog"))
        for slug, item in entries().items()
    }
    links = re.findall(
        r'<a class="entry-link" href="([^"]+)"[^>]*><span class="entry-title">([^<]*)</span>',
        (PUBLIC / "index.html").read_text(),
    )
    result = []
    for href, title in links:
        url = unescape(href)
        slug, helpful_blog = by_url[url]
        if not helpful_blog:
            result.append({"id": slug, "title": unescape(title), "url": url})
    return result


class NotesServer(ThreadingHTTPServer):
    def __init__(self, port, draft):
        super().__init__(("127.0.0.1", port), NotesHandler)
        self.draft = draft
        self.draft_lock = Lock()
        self.host = f"127.0.0.1:{self.server_port}"


class NotesHandler(BaseHTTPRequestHandler):
    def reply(self, status, data, content_type=TEXT, etag=None):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        if etag is not None:
            self.send_header("ETag", etag)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get("Host") != self.server.host:
            self.reply(403, b"Use the local editor URL.")
        elif self.path == "/draft":
            data = self.server.draft.read_bytes()
            self.reply(200, data, etag=revision(data))
        elif self.path == "/entries":
            try:
                data = json.dumps(reading_list()).encode()
            except (KeyError, OSError, ValueError):
                self.reply(500, b"Could not read the site's entry order. Rebuild the reading list and reload.")
                return
            self.reply(200, data, "application/json")
        elif self.path in ASSETS:
            asset, content_type = ASSETS[self.path]
            if asset.is_file():
                self.reply(200, asset.read_bytes(), content_type)
            else:
                self.reply(404, b"Not found.")
        elif re.fullmatch(r"/img/logos/[a-z0-9-]+\.png", self.path) and (asset := PUBLIC / self.path[1:]).is_file():
            self.reply(200, asset.read_bytes(), "image/png")
        else:
            self.reply(404, b"Not found.")

    def do_PUT(self):
        if (self.headers.get("Host") != self.server.host
                or self.headers.get("Origin") != f"http://{self.server.host}"):
            self.reply(403, b"Save from the local editor.")
            return
        if self.path != "/draft":
            self.reply(404, b"Not found.")
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            size = 0
        if not 0 < size <= 4_000_000:
            self.reply(400, b"Invalid draft size.")
            return
        data = self.rfile.read(size)
        if len(data) != size:
            self.reply(400, b"Incomplete draft.")
            return
        draft = self.server.draft
        with self.server.draft_lock:
            if self.headers.get("If-Match") != revision(draft.read_bytes()):
                try:
                    recovery_dir = CACHE / "notes-recovery"
                    recovery_dir.mkdir(parents=True, exist_ok=True)
                    with NamedTemporaryFile(
                        dir=recovery_dir, prefix="notes-recovery-", suffix=".md", delete=False
                    ) as recovery:
                        recovery.write(data)
                except OSError:
                    self.reply(500, b"Could not write a recovery copy. Keep this tab open.")
                    return
                name = Path(recovery.name).relative_to(ROOT)
                self.reply(412, f"Your edits were backed up to {name}. The draft on disk was not overwritten.".encode())
                return
            with NamedTemporaryFile(dir=draft.parent, delete=False) as temp:
                temporary = Path(temp.name)
                try:
                    temp.write(data)
                    temp.close()
                    temporary.replace(draft)
                finally:
                    temporary.unlink(missing_ok=True)
        self.reply(200, b"Saved to src/notes-draft.md.", etag=revision(data))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8877)
    cli = parser.parse_args()
    draft = SOURCE / "notes-draft.md"
    if not draft.is_file():
        parser.error("notes-draft.md is missing")
    with NotesServer(cli.port, draft) as server:
        print(f"Notes editor: http://{server.host}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
