"""
Task 4: Simple concurrent HTTP server that serves multiple clients.

This server uses the standard library `http.server`. By default it uses a
threading server (ThreadingHTTPServer). It supports `--mode process` to try
ForkingMixIn on platforms that support it (not recommended on Windows).

You can pass `--max-requests N` to make the server auto-shutdown after N
handled requests (useful for tests).

Example:
  python task_4_creating_web_server_for_multiple_clients.py --port 8002 --message "Hello" --max-requests 1

Then open http://127.0.0.1:8002/ in a browser or use requests/curl.
"""

from __future__ import annotations

import argparse
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from socketserver import ThreadingMixIn
import sys


class SimpleHandler(BaseHTTPRequestHandler):
    server_version = "SimpleConcurrentHTTP/0.1"

    def do_GET(self):
        """Handle a GET request and send a plain-text response.

        The response includes the configured message, the request path and current time.
        After sending the response, increments the server's handled counter and triggers
        shutdown when max_requests is reached.
        """

        msg = getattr(self.server, "message", "Hello from server")
        body = f"{msg}\nPath: {self.path}\nTime: {time.ctime()}\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))

        # count request and optionally shutdown after reaching max
        if hasattr(self.server, "max_requests") and self.server.max_requests is not None:
            with self.server._lock:
                self.server._handled += 1
                if self.server._handled >= self.server.max_requests:
                    # shutdown in a new thread to avoid blocking the current handler
                    threading.Thread(
                        target=self.server.shutdown, daemon=True).start()

    def log_message(self, format, *args):
        # keep default logging to stdout
        sys.stdout.write("%s - - [%s] %s\n" % (self.client_address[0],
                         self.log_date_time_string(), format % args))


class ThreadingHTTPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True


def run_server(port: int = 8000, message: str = "Hello", mode: str = "thread", max_requests: int | None = None):
    """Start the HTTP server with the requested concurrency mode.

    Parameters:
        port: TCP port to bind the server on.
        message: Text message returned in each response body.
        mode: 'thread' to use ThreadingHTTPServer or 'process' to try ForkingMixIn.
        max_requests: Optional auto-shutdown after N requests.
    """

    if mode == "process":
        # Try to use ForkingMixIn if available (may not work on Windows)
        try:
            from socketserver import ForkingMixIn

            class ForkingHTTPServer(ForkingMixIn, HTTPServer):
                pass

            ServerClass = ForkingHTTPServer
        except Exception:
            print(
                "Forking HTTP server not available on this platform; falling back to threading.")
            ServerClass = ThreadingHTTPServer
    else:
        ServerClass = ThreadingHTTPServer

    server = ServerClass(("", port), SimpleHandler)
    server.message = message
    server.max_requests = max_requests
    server._handled = 0
    server._lock = threading.Lock()

    print(
        f"Serving on port {port} (mode={mode}) — message='{message}' max_requests={max_requests}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Keyboard interrupt received, shutting down")
    finally:
        server.server_close()


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Simple concurrent HTTP server (task 4)")
    p.add_argument("--port", type=int, default=8000, help="Port to listen on")
    p.add_argument("--message", type=str,
                   default="Hello from Task 4 server", help="Message to return")
    p.add_argument("--mode", choices=["thread", "process"],
                   default="thread", help="Concurrency mode")
    p.add_argument("--max-requests", type=int, default=None,
                   help="Auto shutdown after N requests (useful for tests)")
    args = p.parse_args(argv)

    run_server(port=args.port, message=args.message,
               mode=args.mode, max_requests=args.max_requests)


if __name__ == "__main__":
    main()
