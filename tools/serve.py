#!/usr/bin/env python3
"""Serve the repo root on :8099 with no-store, for testing Custom CSS @import against a LOCAL throwaway Jellyfin."""
import http.server, functools, sys
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".css": "text/css", ".woff2": "font/woff2", ".webp": "image/webp", ".svg": "image/svg+xml"}
    def end_headers(self):
        self.send_header("Cache-Control", "no-store"); self.send_header("Access-Control-Allow-Origin", "*"); super().end_headers()  # fonts need CORS; jsDelivr sends this header too
    def log_message(self, *a): pass
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8099
http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(H, directory=".")).serve_forever()
