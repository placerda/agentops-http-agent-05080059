from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def reply(message: str) -> dict:
    lower = message.lower()
    if "paris" in lower:
        text = "Paris is the capital of France and one of Europe's major cultural centers."
    elif "mars" in lower:
        text = "Mars is known as the Red Planet because iron-rich dust gives its surface a reddish color."
    elif "water" in lower or "h2o" in lower:
        text = "Water has the chemical formula H2O because each molecule contains two hydrogen atoms and one oxygen atom."
    elif "weather" in lower:
        location = "Paris, France" if "paris" in lower else "Tokyo, Japan"
        text = f"The weather lookup for {location} completed successfully."
        return {"text": text, "tool_calls": [{"type": "function_call", "name": "get_weather", "arguments": {"location": location}}]}
    else:
        text = "Hello, I can help with support questions."
    return {"text": text, "tool_calls": []}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("content-length", "0"))
        payload = json.loads(self.rfile.read(length) or b"{}")
        body = json.dumps(reply(str(payload.get("message", "")))).encode("utf-8")
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8787), Handler).serve_forever()
