#!/usr/bin/env python3
"""Local server for the trial: serves ~/Claude/CxgCases on 127.0.0.1:4185 and tells the browser never to cache,
so every reload shows the latest build."""
import http.server, functools, os
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
http.server.ThreadingHTTPServer(('127.0.0.1', 4185), functools.partial(H, directory=root)).serve_forever()
