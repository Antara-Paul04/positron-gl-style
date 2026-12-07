"""Serves this folder on http://localhost:8766 with permissive CORS headers,
so the hosted Maputnik editor (https://maplibre.org/maputnik/) can load the
style files from your machine.   Run:  python3 server.py
"""
import http.server, os, sys

PORT = int(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("PORT", 8766))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
    def log_message(self, *a): pass

print(f"serving on http://localhost:{PORT}", flush=True)
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
