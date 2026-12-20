# Serves the Flight 16 tracker to this Mac and other devices on the same Wi-Fi, without caching.
import http.server, os, socketserver
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
    def log_message(self, *a): pass
socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(('', 8016), H) as s:
    s.serve_forever()
