"""Read-only loopback demo API; no shell, secrets, or external requests."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit
import json
from nexus import run_demo

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/status":
            data = {"service": "nexus-core", "version": "0.2.0", "mode": "demo"}
        elif path == "/api/demo":
            data = run_demo()
        else:
            self.send_error(404)
            return
        body = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        self.send_error(405)

if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8765), Handler) as server:
        print("Nexus demo API: http://127.0.0.1:8765", flush=True)
        server.serve_forever()
