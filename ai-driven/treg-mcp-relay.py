#!/usr/bin/env python3
"""
treg MCP relay for this machine.

treg.to's edge resets (or 401s) the TLS fingerprints of this machine's Bun (OpenCode MCP
client), curl and the treg CLI, while Python's urllib consistently gets HTTP 200. OpenCode
therefore talks to this local relay (plain HTTP/1.1 on 127.0.0.1) and the relay forwards
every request to https://treg.to using urllib — including SSE streaming for MCP event
streams. Started by launchd (dev.treg.mcp-relay), see the .plist next to it.
"""
import http.server
import urllib.error
import urllib.request

UPSTREAM = "https://treg.to"
PORT = 8777
HOP = {"host", "content-length", "connection", "accept-encoding"}


class Relay(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def _proxy(self):
        length = int(self.headers.get("Content-Length", 0) or 0)
        body = self.rfile.read(length) if length else None
        req = urllib.request.Request(UPSTREAM + self.path, data=body, method=self.command)
        for key, value in self.headers.items():
            if key.lower() in HOP:
                continue
            req.add_header(key, value)
        try:
            resp = urllib.request.urlopen(req, timeout=300)
        except urllib.error.HTTPError as err:
            resp = err
        except Exception as err:  # connection-level failure upstream
            body = ('{"error":"relay_upstream_failed","detail":%s}' % json_str(str(err))).encode()
            self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(resp.status if hasattr(resp, "status") else resp.code)
        te_chunked = resp.headers.get("Transfer-Encoding", "").lower() == "chunked"
        for key, value in resp.headers.items():
            if key.lower() in ("transfer-encoding", "content-length", "connection"):
                continue
            self.send_header(key, value)
        if te_chunked:
            self.send_header("Transfer-Encoding", "chunked")
            self.end_headers()
            while True:
                chunk = resp.read(4096)
                if not chunk:
                    self.wfile.write(b"0\r\n\r\n")
                    self.wfile.flush()
                    break
                self.wfile.write(("%X\r\n" % len(chunk)).encode() + chunk + b"\r\n")
                self.wfile.flush()
        else:
            data = resp.read()
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            self.wfile.flush()

    do_GET = _proxy
    do_POST = _proxy
    do_DELETE = _proxy
    do_PUT = _proxy
    do_PATCH = _proxy
    do_OPTIONS = _proxy

    def log_message(self, *args):
        pass


def json_str(s):
    import json
    return json.dumps(s)


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Relay).serve_forever()
