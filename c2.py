from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime
import os

os.makedirs("frames", exist_ok=True)

class H(BaseHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0))
        data = self.rfile.read(n)
        if self.path == '/frame':
            fn = f"frames/{datetime.now().timestamp()}.jpg"
            with open(fn, 'wb') as f:
                f.write(data)
            print(f"[FRAME] {fn} ({len(data)} bytes)", flush=True)
        else:
            print(f"[{datetime.now().isoformat()}] {data.decode('utf-8', 'ignore')}", flush=True)
        self.send_response(200); self.end_headers()
    def log_message(self, *args): pass

HTTPServer(('0.0.0.0', 8080), H).serve_forever()
