"""Show the site on this computer only, at http://localhost:8000

Start it with:  python3 preview.py
Save a file, then refresh the browser to see the change. Press Ctrl+C to stop.
"""

import io
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 8000


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # The browser keeps no old copies, so a refresh always shows your last save.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_head(self):
        # Browsers ask for part of a file when you skip around in a video.
        part = re.fullmatch(r"bytes=(\d+)-(\d*)", self.headers.get("Range", ""))
        path = Path(self.translate_path(self.path))
        if not part or not path.is_file():
            return super().send_head()
        size = path.stat().st_size
        first = int(part[1])
        last = min(int(part[2] or size - 1), size - 1)
        if first > last:
            self.send_error(416)
            return None
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(str(path)))
        self.send_header("Content-Range", f"bytes {first}-{last}/{size}")
        self.send_header("Content-Length", str(last - first + 1))
        self.end_headers()
        with path.open("rb") as file:
            file.seek(first)
            return io.BytesIO(file.read(last - first + 1))

    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source, outputfile)
        except ConnectionError:
            pass  # the browser stopped a video early, which is normal


if __name__ == "__main__":
    site = partial(Handler, directory=Path(__file__).resolve().parent)
    try:
        # 127.0.0.1 means only this computer can open it, not others on the network.
        server = ThreadingHTTPServer(("127.0.0.1", PORT), site)
    except OSError:
        raise SystemExit(f"Port {PORT} is busy, so the preview may already be running. Try http://localhost:{PORT}")
    print(f"Your site is at http://localhost:{PORT}  (Ctrl+C to stop)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()
