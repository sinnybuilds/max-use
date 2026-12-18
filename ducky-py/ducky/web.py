"""Tiny HTTP front end so Ducky can be deployed as a web service (stdlib only)."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .bot import Ducky, DuckyError
from .storage import Storage

PAGE = """<!DOCTYPE html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Ducky</title><style>body{font:15px system-ui;max-width:640px;margin:40px auto;padding:0 16px}
pre{background:#f3f4f8;padding:12px;border-radius:8px;white-space:pre-wrap;min-height:200px}
input{width:100%;padding:10px;font:inherit;box-sizing:border-box}</style></head><body>
<h1>Ducky 🦆</h1><pre id=o>Type help to start.</pre>
<form id=f><input id=i autofocus placeholder="todo read lecture 9"></form>
<script>f.onsubmit=async e=>{e.preventDefault();const r=await fetch('/api',{method:'POST',body:i.value});
o.textContent='> '+i.value+'\\n'+(await r.json()).reply;i.value=''}</script></body></html>"""


def make_handler(bot: Ducky):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self._send(200, PAGE.encode(), "text/html; charset=utf-8")

        def do_POST(self):
            if self.path != "/api":
                return self._send(404, b"not found", "text/plain")
            n = min(int(self.headers.get("Content-Length", 0)), 2000)
            line = self.rfile.read(n).decode("utf-8", "replace")
            try:
                reply = bot.handle(line)
            except DuckyError as e:
                reply = str(e)
            self._send(200, json.dumps({"reply": reply}).encode(), "application/json")

        def _send(self, code, body, ctype):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
    return H


def main() -> None:
    bot = Ducky(Storage(os.environ.get("DUCKY_DATA", "data/ducky.json")))
    port = int(os.environ.get("PORT", 8000))
    print(f"Ducky web on http://0.0.0.0:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), make_handler(bot)).serve_forever()


if __name__ == "__main__":
    main()
