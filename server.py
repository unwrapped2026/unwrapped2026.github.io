#!/usr/bin/env python3
"""Runs "Your Year Unwrapped" on this laptop and saves every result to leaderboard.csv.
Start it, then the page opens in your browser at http://localhost:8765
Stop it with Ctrl+C (or by closing the window)."""
import csv, json, os, threading, time, uuid, webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "leaderboard.csv")
FIELDS = ["id", "time", "name", "daily_hours", "hours_per_year", "app", "version", "feel"]
PORT = 8765
LOCK = threading.Lock()


def read_rows():
    if not os.path.exists(CSV_PATH):
        return []
    with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def append_row(row):
    new = not os.path.exists(CSV_PATH) or os.path.getsize(CSV_PATH) == 0
    with open(CSV_PATH, "a", newline="", encoding="utf-8-sig" if new else "utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def board():
    out = []
    for r in read_rows():
        try:
            out.append({"id": r.get("id", ""), "name": r.get("name", ""), "hours": float(r.get("hours_per_year") or 0), "app": r.get("app", "")})
        except ValueError:
            pass
    return out


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)

    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith("/api/board"):
            with LOCK:
                return self.send_json({"rows": board()})
        if self.path.endswith(".csv") or self.path.endswith(".py"):
            return self.send_error(404)
        return super().do_GET()

    def do_POST(self):
        if not self.path.startswith("/api/board"):
            return self.send_error(404)
        try:
            n = min(int(self.headers.get("Content-Length", 0)), 4096)
            e = json.loads(self.rfile.read(n) or b"{}")
            row = {
                "id": uuid.uuid4().hex[:10],
                "time": time.strftime("%Y-%m-%d %H:%M:%S"),
                "name": str(e.get("name", "friend"))[:20],
                "daily_hours": float(e.get("daily", 0)),
                "hours_per_year": int(float(e.get("hours", 0))),
                "app": str(e.get("app", ""))[:12],
                "version": str(e.get("version", ""))[:1],
                "feel": str(e.get("feel") or "")[:8],
            }
        except (ValueError, TypeError):
            return self.send_json({"error": "bad entry"}, 400)
        with LOCK:
            append_row(row)
            return self.send_json({"id": row["id"], "rows": board()})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = f"http://localhost:{PORT}/"
    print(f"Your Year Unwrapped is running at {url}")
    print(f"Results are saved to {CSV_PATH}")
    print("Press Ctrl+C to stop.")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
