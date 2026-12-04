"""Serve only overlay assets on loopback, never the project directory."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--caption", default="caption.txt")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    assets = {"/": (Path(__file__).with_name("overlay.html"), "text/html"),
              "/caption.txt": (Path(args.caption), "text/plain")}
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path not in assets:
                self.send_error(404)
                return
            path, mime = assets[self.path]
            try:
                data = path.read_bytes()
            except OSError:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", mime + "; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
if __name__ == "__main__":
    main()
