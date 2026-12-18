# A small local website that reuses the Step 7 chatbot from agent_v7.py.
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from agent_v7 import handle_message, start

ROOT = os.path.dirname(os.path.abspath(__file__))
HOST = "127.0.0.1"
PORT = int(os.environ.get("PORT", "8000"))
PAGES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}
chat_lock = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        page = PAGES.get(path)
        if page is None:
            self.send_json(404, {"error": "Not found."})
            return
        filename, content_type = page
        try:
            with open(os.path.join(ROOT, filename), "rb") as file:
                body = file.read()
        except OSError:
            self.send_json(404, {"error": "Not found."})
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path.split("?", 1)[0] != "/api/chat":
            self.send_json(404, {"error": "Not found."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > 10000:
            self.send_json(400, {"error": "Please send a short message."})
            return
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            message = str(payload.get("message", "")).strip()
        except (ValueError, UnicodeDecodeError):
            self.send_json(400, {"error": "Please send a valid message."})
            return
        if not message:
            self.send_json(400, {"error": "Please type a message first."})
            return
        try:
            with chat_lock:
                reply = handle_message(message)
        except Exception as error:
            print(f"Server error: {error}")
            self.send_json(
                500,
                {"error": "The assistant could not reply. Check the server terminal."},
            )
            return
        self.send_json(200, {"reply": reply})

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}")


def main():
    start()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Lab assistant is running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
