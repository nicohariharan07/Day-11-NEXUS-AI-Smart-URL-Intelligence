
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import (
    Request,
    build_opener,
    HTTPRedirectHandler
)
from urllib.error import HTTPError, URLError
from html.parser import HTMLParser
from urllib.parse import urlparse
from datetime import datetime
import ipaddress
import socket
import json
import time


HOST = "127.0.0.1"
PORT = 8767
MAX_BODY_SIZE = 1024 * 1024
MAX_HTML_SIZE = 1024 * 1024
TIMEOUT = 12


# -------------------------------
# HTML INFORMATION EXTRACTOR
# -------------------------------

class WebsiteParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.title = ""
        self.description = ""
        self.links = 0
        self.inside_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)

        if tag.lower() == "title":
            self.inside_title = True

        if tag.lower() == "meta":
            if attrs.get("name", "").lower() == "description":
                self.description = attrs.get("content", "")

        if tag.lower() == "a":
            self.links += 1

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self.inside_title = False

    def handle_data(self, data):
        if self.inside_title:
            self.title += data


# -------------------------------
# URL VALIDATION
# -------------------------------

def validate_public_url(url):

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are supported")

    if not parsed.hostname:
        raise ValueError("Invalid website URL")

    if parsed.username or parsed.password:
        raise ValueError("URLs containing login credentials are not allowed")

    try:
        addresses = socket.getaddrinfo(
            parsed.hostname,
            parsed.port or (443 if parsed.scheme == "https" else 80),
            type=socket.SOCK_STREAM
        )

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global:
                raise ValueError("Private or local addresses are not allowed")

    except socket.gaierror:
        raise ValueError("Website domain could not be resolved")

    return parsed


class SafeRedirectHandler(HTTPRedirectHandler):

    def redirect_request(self, req, fp, code, msg, headers, newurl):

        validate_public_url(newurl)

        return super().redirect_request(
            req, fp, code, msg, headers, newurl
        )


# -------------------------------
# URL INTELLIGENCE ENGINE
# -------------------------------

class URLIntelligenceEngine:

    def analyze(self, url):

        start_time = time.perf_counter()

        parsed = validate_public_url(url)

        request = Request(
            url,
            headers={
                "User-Agent": "NEXUS-AI-URL-Intelligence/1.0"
            }
        )

        opener = build_opener(SafeRedirectHandler())

        status_code = None
        final_url = url
        content_type = ""
        server = ""
        html = ""
        error = None

        try:
            try:
                with opener.open(request, timeout=TIMEOUT) as response:

                    status_code = response.status
                    final_url = response.geturl()
                    content_type = response.headers.get(
                        "Content-Type", ""
                    )
                    server = response.headers.get("Server", "")

                    body = response.read(MAX_HTML_SIZE)
                    html = body.decode("utf-8", errors="replace")

            except HTTPError as response:

                status_code = response.code
                final_url = response.geturl()
                content_type = response.headers.get(
                    "Content-Type", ""
                )
                server = response.headers.get("Server", "")

                body = response.read(MAX_HTML_SIZE)
                html = body.decode("utf-8", errors="replace")

        except (URLError, TimeoutError, OSError, ValueError) as exc:
            error = str(exc)

        processing_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        if error:
            return {
                "status": "error",
                "url": url,
                "error": error,
                "processing_time_ms": processing_time
            }

        parser = WebsiteParser()

        if "html" in content_type.lower():
            parser.feed(html)

        final_parsed = urlparse(final_url)

        return {
            "status": "success",

            "metadata": {
                "engine": "NEXUS AI URL Intelligence",
                "version": "1.0",
                "generated_at": datetime.now().isoformat()
            },

            "website_information": {
                "original_url": url,
                "final_url": final_url,
                "domain": parsed.hostname,
                "page_title": parser.title.strip(),
                "description": parser.description.strip(),
                "content_type": content_type,
                "server": server
            },

            "connection_analysis": {
                "reachable": True,
                "http_status_code": status_code,
                "https_enabled": final_parsed.scheme == "https",
                "response_time_ms": processing_time
            },

            "content_analysis": {
                "html_page": "html" in content_type.lower(),
                "total_links": parser.links,
                "html_size_bytes": len(html.encode("utf-8"))
            },

            "processing_time_ms": processing_time
        }


engine = URLIntelligenceEngine()


# -------------------------------
# HTTP API SERVER
# -------------------------------

class APIHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):

        response = json.dumps(data, indent=4).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):

        if self.path == "/health":

            self.send_json({
                "status": "online",
                "project": "NEXUS AI URL Intelligence",
                "port": PORT
            })

        else:
            self.send_json({
                "status": "error",
                "message": "Endpoint not found"
            }, 404)

    def do_POST(self):

        if self.path != "/analyze":
            self.send_json({
                "status": "error",
                "message": "Endpoint not found"
            }, 404)
            return

        try:
            length = int(self.headers.get("Content-Length", 0))

            if length <= 0 or length > MAX_BODY_SIZE:
                raise ValueError("Invalid request body size")

            body = self.rfile.read(length)
            data = json.loads(body.decode("utf-8"))

            url = data.get("url", "").strip()

            if not url:
                raise ValueError("Please provide a website URL")

            result = engine.analyze(url)

            self.send_json(result)

        except (ValueError, json.JSONDecodeError) as exc:

            self.send_json({
                "status": "error",
                "message": str(exc)
            }, 400)

        except Exception as exc:

            self.send_json({
                "status": "error",
                "message": str(exc)
            }, 500)

    def log_message(self, format, *args):
        print("[NEXUS AI]", format % args)


# -------------------------------
# START SERVER
# -------------------------------

if __name__ == "__main__":

    server = ThreadingHTTPServer(
        (HOST, PORT),
        APIHandler
    )

    print("=" * 45)
    print("     NEXUS AI URL INTELLIGENCE")
    print("=" * 45)
    print(f"Server running at http://{HOST}:{PORT}")
    print("Health endpoint: /health")
    print("Analysis endpoint: /analyze")
    print("Press CTRL + C to stop the server")
    print("=" * 45)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()
