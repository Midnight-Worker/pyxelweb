import mimetypes
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler


mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/javascript", ".mjs")
mimetypes.add_type("application/wasm", ".wasm")
mimetypes.add_type("application/zip", ".whl")


server = ThreadingHTTPServer(
    ("localhost", 3000),
    SimpleHTTPRequestHandler,
)

print("Pyxel Studio läuft auf http://localhost:3000/editor.html")
server.serve_forever()
