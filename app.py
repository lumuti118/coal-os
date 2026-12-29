"""COAL-OS - $0 gig audit agent (Fly.io Hack-mas 2026).
Stdlib only. Serves index.html in a Sprite; /healthz for checks.
Gate keras: fee>0, kartu wajib, atau KYC muka => SKIP.
"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).parent


def verdict(fee, card, kyc):
    if fee > 0 or card == "yes" or kyc == "face":
        return "SKIP"
    if card == "optional" or kyc == "id":
        return "CONDITIONAL"
    return "LAYAK"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            body = b"ok coal-os\n"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        page = ROOT / "index.html"
        body = page.read_bytes() if page.exists() else b"COAL-OS"
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    print(f"COAL-OS listening on 0.0.0.0:{port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
