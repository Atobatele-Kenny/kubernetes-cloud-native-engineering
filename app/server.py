import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

lock = threading.Lock()
requests = 0

def response(path):
    global requests
    if path in ("/healthz", "/readyz"):
        return 200, "application/json", b'{"status":"ok"}'
    if path == "/metrics":
        with lock:
            count = requests
        return 200, "text/plain; version=0.0.4", f"# TYPE demo_requests_total counter\ndemo_requests_total {count}\n".encode()
    if path == "/":
        with lock:
            requests += 1
        return 200, "application/json", json.dumps({"service": "cloud-native-demo", "environment": os.getenv("APP_ENV", "local")}).encode()
    return 404, "application/json", b'{"error":"not found"}'

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, content_type, body = response(self.path)
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
