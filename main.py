import http.server
import socketserver
import os

PORT = 8000
FOLDER = "path/to/files"  # <-- replace with the folder path

os.chdir(FOLDER)

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving files from {FOLDER} at http://0.0.0.0:{PORT}")
    httpd.serve_forever()
