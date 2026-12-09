"""Local stand-in for a REST API, used by every step in this lesson.

It speaks the same shapes a real API speaks (JSON body, status codes, paging,
429 with Retry-After, a flaky endpoint), but it runs on this machine so the run
is repeatable and the log is the same every time. The lesson says so on screen.
"""
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

TOTAL = 137
CITIES = ("Cairo", "Giza", "Alexandria", "Mansoura", "Aswan")
STATUSES = ("paid", "pending", "refunded")


def make_items():
    rows = []
    for i in range(1, TOTAL + 1):
        rows.append({
            "id": "IT-%04d" % i,
            "city": CITIES[i % len(CITIES)],
            "status": STATUSES[i % len(STATUSES)],
            "amount": round(100 + (i * 37) % 900 + (i % 100) / 100, 2),
        })
    return rows


ITEMS = make_items()
STATE = {}


def reset():
    STATE.clear()
    STATE.update({
        "flaky": 0, "always": 0, "ratelimit": 0, "post_flaky": 0,
        "hits": {}, "loop": 0,
    })


reset()


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def handle_one_request(self):
        try:
            super().handle_one_request()
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True

    def _hit(self, path):
        STATE["hits"][path] = STATE["hits"].get(path, 0) + 1
        return STATE["hits"][path]

    def _send(self, code, payload, headers=None):
        body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True

    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        p = u.path

        if p == "/reset":
            reset()
            return self._send(200, {"ok": True})

        if p == "/items":
            attempt = self._hit(p)
            limit = int(q.get("limit", ["50"])[0])
            offset = int(q.get("offset", ["0"])[0])
            if limit < 1 or limit > 100:
                return self._send(400, {"error": "limit out of range",
                                        "limit": limit, "max": 100})
            if offset < 0:
                return self._send(400, {"error": "offset must be >= 0"})
            fail_at = int(q.get("fail_offset", ["-1"])[0])
            if offset == fail_at:
                return self._send(500, {"error": "page failed", "offset": offset})
            page = ITEMS[offset:offset + limit]
            return self._send(200, {
                "data": page,
                "meta": {"total": TOTAL, "limit": limit, "offset": offset,
                         "returned": len(page)},
            }, {"X-Lab-Attempt": str(attempt)})

        if p == "/cursor":
            attempt = self._hit(p)
            limit = int(q.get("limit", ["40"])[0])
            after = q.get("after", [""])[0]
            start = 0 if not after else int(after.split("-")[1])
            page = ITEMS[start:start + limit]
            nxt = ""
            if start + limit < TOTAL:
                nxt = "pos-%04d" % (start + limit)
            return self._send(200, {"data": page, "next": nxt,
                                    "returned": len(page)},
                              {"X-Lab-Attempt": str(attempt)})

        if p == "/loop":
            STATE["loop"] += 1
            page = ITEMS[:20]
            return self._send(200, {"data": page, "next": "pos-0020"})

        if p == "/slow":
            attempt = self._hit(p)
            ms = int(q.get("ms", ["1500"])[0])
            time.sleep(ms / 1000.0)
            return self._send(200, {"slept_ms": ms}, {"X-Lab-Attempt": str(attempt)})

        if p == "/flaky":
            STATE["flaky"] += 1
            n = STATE["flaky"]
            if n <= 2:
                return self._send(503, {"error": "temporarily unavailable",
                                        "attempt": n})
            return self._send(200, {"ok": True, "attempt": n})

        if p == "/always503":
            STATE["always"] += 1
            return self._send(503, {"error": "down", "attempt": STATE["always"]})

        if p == "/ratelimit":
            STATE["ratelimit"] += 1
            n = STATE["ratelimit"]
            if n == 1:
                return self._send(429, {"error": "too many requests", "attempt": n},
                                  {"Retry-After": "1"})
            return self._send(200, {"ok": True, "attempt": n})

        if p == "/broken-json":
            self._hit(p)
            return self._send(200, b'{"data": [{"id": "IT-0001", ')

        if p == "/status/404":
            return self._send(404, {"error": "not found", "path": p})
        if p == "/status/500":
            return self._send(500, {"error": "server error", "path": p})

        if p == "/echo":
            return self._send(200, {"user_agent": self.headers.get("User-Agent", ""),
                                    "accept": self.headers.get("Accept", ""),
                                    "token": self.headers.get("X-Lab-Token", "")})

        if p == "/count":
            return self._send(200, {
                "hits": STATE["hits"],
                "flaky": STATE["flaky"],
                "always": STATE["always"],
                "ratelimit": STATE["ratelimit"],
                "post_flaky": STATE["post_flaky"],
                "loop": STATE["loop"],
            })

        return self._send(404, {"error": "unknown path", "path": p})

    def do_POST(self):
        u = urlparse(self.path)
        if u.path == "/submit":
            STATE["post_flaky"] += 1
            return self._send(503, {"error": "try later",
                                    "attempt": STATE["post_flaky"]})
        return self._send(404, {"error": "unknown path", "path": u.path})


def serve(port):
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    srv.daemon_threads = True
    return srv


if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8123
    print("serving on 127.0.0.1:%d" % port)
    serve(port).serve_forever()
