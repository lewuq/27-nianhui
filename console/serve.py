import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
with ThreadingHTTPServer(('127.0.0.1', 8727), SimpleHTTPRequestHandler) as server:
    webbrowser.open('http://127.0.0.1:8727/')
    server.serve_forever()
