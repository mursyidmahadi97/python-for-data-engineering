import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from make_data import add_mess, make_rows

ORDERS = list(add_mess(make_rows(1200, seed=99), seed=5))
calls = 0

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global calls
        calls += 1
        url = urlparse(self.path)
        args = parse_qs(url.query)
        if url.path != "/orders":
            return self.reply(404, {"error": "not found"})
        if calls % 4 == 0:
            return self.reply(503, {"error": "server busy, try again"})
        page = int(args.get("page", ["1"])[0])
        size = int(args.get("page_size", ["100"])[0])
        pages = (len(ORDERS) + size - 1) // size
        data = ORDERS[(page - 1) * size: page * size]
        self.reply(200, {"page": page, "pages": pages, "data": data})

    def reply(self, status, body):
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

if __name__ == "__main__":
    print("Mock API on http://localhost:8000/orders", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()