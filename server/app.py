import json
import math
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "python"))
from permutation_sort import permutation_sort

MAX_ITEMS = 9
MAX_BYTES = 4096


class Handler(SimpleHTTPRequestHandler):
    def reply(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path != "/api/sort":
            return self.reply(404, {"error": "Not found"})
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= MAX_BYTES:
                raise ValueError
            values = json.loads(self.rfile.read(size))["values"]
            if not isinstance(values, list) or len(values) > MAX_ITEMS:
                raise ValueError
            if not all(type(v) in (int, float) and math.isfinite(v) for v in values):
                raise ValueError
        except (ValueError, KeyError, TypeError, OverflowError, RecursionError):
            return self.reply(400, {"error": f"Send up to {MAX_ITEMS} numbers in 'values'"})
        self.reply(200, {"sorted": permutation_sort(values)})


if __name__ == "__main__":
    handler = partial(Handler, directory=str(ROOT / "web"))
    print("http://127.0.0.1:8000")
    ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()
