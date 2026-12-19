#!/usr/bin/env python3
"""
dashboard_server.py - live local dashboard.

Serves dashboard.html at http://127.0.0.1:<port>/ and regenerates it whenever
tracker/functions.csv changes (checked per request), with a browser
auto-refresh so an open page stays current. Localhost only, read-only.

Usage:
    python checker/dashboard_server.py [--port 8642] [--interval 30]
Then open http://127.0.0.1:8642/
"""
import argparse
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DASHBOARD = ROOT / "dashboard.html"
TRACKER = ROOT / "tracker" / "functions.csv"
DASHBOARD_PY = HERE / "dashboard.py"

_lock = threading.Lock()
_last_mtime = None


def ensure_fresh(force=False):
    """Regenerate dashboard.html when the tracker changed (thread-safe)."""
    global _last_mtime
    with _lock:
        try:
            mtime = TRACKER.stat().st_mtime
        except OSError:
            mtime = None
        if not force and mtime == _last_mtime and DASHBOARD.exists():
            return
        result = subprocess.run([sys.executable, str(DASHBOARD_PY)], cwd=str(ROOT),
                                capture_output=True, text=True)
        if result.returncode != 0:
            detail = (result.stderr or result.stdout or "").strip().splitlines()
            print(f"dashboard regeneration failed: {detail[-1] if detail else 'unknown'}",
                  file=sys.stderr)
        else:
            lines = [l for l in (result.stdout or "").splitlines() if l.strip()]
            if lines:
                print(lines[-1])
        _last_mtime = mtime


class Handler(BaseHTTPRequestHandler):
    interval = 30

    def do_GET(self):
        if self.path.split("?", 1)[0] not in ("/", "/index.html", "/dashboard.html"):
            self.send_error(404)
            return
        ensure_fresh()
        try:
            html = DASHBOARD.read_text(encoding="utf-8", errors="replace")
        except OSError:
            self.send_error(500, "dashboard.html missing")
            return
        if self.interval > 0 and 'http-equiv="refresh"' not in html and "<head>" in html:
            html = html.replace(
                "<head>", f'<head><meta http-equiv="refresh" content="{self.interval}">', 1)
        data = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        pass  # keep the console quiet


def main(argv):
    ap = argparse.ArgumentParser(description="Live local dashboard server")
    ap.add_argument("--port", type=int, default=8642, help="Port to listen on (default 8642)")
    ap.add_argument("--interval", type=int, default=30, help="Browser auto-refresh seconds (0 = off)")
    args = ap.parse_args(argv)
    Handler.interval = args.interval
    ensure_fresh(force=True)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"live dashboard: http://127.0.0.1:{args.port}/  (auto-refresh {args.interval}s, Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
