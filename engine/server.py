from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

os.chdir(os.path.join(os.path.dirname(__file__), "..", "web"))

class Handler(SimpleHTTPRequestHandler):
    pass

HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8080))), Handler).serve_forever()
