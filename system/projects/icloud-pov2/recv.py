# recv.py - tiny local receiver: the iCloud page (built-in browser) fetches Apple's own 1080p SDR rendition of a clip
# and POSTs the bytes here, so download links never have to pass through the chat. 127.0.0.1 only.
#   python recv.py   (port 5197, writes large/<name>)
import http.server, os, re
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "large")
os.makedirs(OUT, exist_ok=True)
class H(http.server.BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()
    def do_POST(self):
        name = re.sub(r"[^\w.-]", "_", self.headers.get("X-Name", "x.mp4"))
        n = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(n)
        open(os.path.join(OUT, name + ".part"), "wb").write(data)
        os.replace(os.path.join(OUT, name + ".part"), os.path.join(OUT, name))
        print("got", name, len(data), flush=True)
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", 5197), H).serve_forever()
