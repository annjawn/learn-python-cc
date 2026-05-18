"""
Arjun's Coding Adventure — Dashboard Server
Run: uv run python start.py
Opens a live course dashboard at http://localhost:2025
"""

import json
import os
import subprocess
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

BASE_DIR = Path(__file__).parent
PROGRESS_FILE = BASE_DIR / "progress.json"
DASHBOARD_FILE = BASE_DIR / "dashboard" / "index.html"
PORT = 2025


class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # suppress request logs

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/progress":
            self._serve_progress()
        elif parsed.path == "/" or parsed.path == "/dashboard/index.html":
            self._serve_file(DASHBOARD_FILE, "text/html")
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/open-file":
            params = parse_qs(parsed.query)
            file_path = params.get("path", [""])[0]
            self._open_in_vscode(file_path)
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self._cors_headers()
        self.end_headers()

    def _cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def _serve_progress(self):
        try:
            data = json.loads(PROGRESS_FILE.read_text())
            body = json.dumps(data).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._cors_headers()
            self.end_headers()
            self.wfile.write(body)
        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(str(e).encode())

    def _serve_file(self, path: Path, content_type: str):
        try:
            body = path.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.end_headers()
            self.wfile.write(body)
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()

    def _open_in_vscode(self, file_path: str):
        if not file_path:
            self.send_response(400)
            self.end_headers()
            return
        abs_path = str(BASE_DIR / file_path)
        try:
            subprocess.Popen(["open", "-a", "Visual Studio Code", abs_path])
            self.send_response(200)
            self._cors_headers()
            self.end_headers()
            self.wfile.write(b"ok")
        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(str(e).encode())


def main():
    if not DASHBOARD_FILE.exists():
        print("ERROR: dashboard/index.html not found.")
        sys.exit(1)

    server = HTTPServer(("localhost", PORT), DashboardHandler)
    url = f"http://localhost:{PORT}"
    print(f"Dashboard running at {url}")
    print("Press Ctrl+C to stop.\n")

    webbrowser.open(url)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDashboard stopped.")
        server.server_close()


if __name__ == "__main__":
    main()
