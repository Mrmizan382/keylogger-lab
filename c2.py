from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

class H(BaseHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0))
        data = self.rfile.read(n).decode('utf-8', 'ignore')
        print(f"[{datetime.now().isoformat()}] {data}", flush=True)
        self.send_response(200); self.end_headers()
    def log_message(self, *args): pass

HTTPServer(('0.0.0.0', 8080), H).serve_forever()
