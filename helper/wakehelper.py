#!/usr/bin/env python3
"""2WakeOnLan helper: wakes computers on your network when the app asks.

For a Raspberry Pi or another Linux computer that is always on. Needs only
Python 3. See README.md for how to install it.

    wakehelper.py --token-file FILE [--port 8709] [--address 0.0.0.0]

GET  /v1/status   {"app": "2wakeonlan-helper", "version": 1}
POST /v1/wake     {"mac": "01:23:45:67:89:AB",
                   "broadcast_address": "192.168.1.255" (optional),
                   "broadcast_port": 9 (optional)}

Both want the header "Authorization: Bearer <token>".
"""
import argparse
import hmac
import ipaddress
import json
import re
import socket
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

VERSION = 1


def magic_packet(mac):
    digits = re.sub(r"[:.\-]", "", mac)
    if not re.fullmatch(r"[0-9A-Fa-f]{12}", digits):
        raise ValueError("not a MAC address")
    return b"\xff" * 6 + bytes.fromhex(digits) * 16


def wake(mac, address, port):
    packet = magic_packet(mac)
    address = str(ipaddress.IPv4Address(address))
    if not 1 <= port <= 65535:
        raise ValueError("not a port")
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        for _ in range(3):
            s.sendto(packet, (address, port))
            time.sleep(0.06)


class Handler(BaseHTTPRequestHandler):
    server_version = "2wakeonlan-helper"
    sys_version = ""
    timeout = 10
    token = b""

    def allowed(self):
        given = self.headers.get("Authorization", "").encode("utf-8", "replace")
        if hmac.compare_digest(given, b"Bearer " + self.token):
            return True
        time.sleep(0.5)  # makes guessing slow
        self.answer(401, {"error": "wrong token"})
        return False

    def answer(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if not self.allowed():
            return
        if self.path == "/v1/status":
            self.answer(200, {"app": "2wakeonlan-helper", "version": VERSION})
        else:
            self.answer(404, {"error": "not found"})

    def do_POST(self):
        if not self.allowed():
            return
        if self.path != "/v1/wake":
            self.answer(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 4096:
                raise ValueError("no or too much data")
            data = json.loads(self.rfile.read(length))
            wake(
                str(data["mac"]),
                data.get("broadcast_address") or "255.255.255.255",
                int(data.get("broadcast_port") or 9),
            )
        except (ValueError, KeyError, TypeError, AttributeError) as e:
            self.answer(400, {"error": str(e)})
        except OSError as e:
            self.answer(500, {"error": str(e)})
        else:
            self.answer(200, {"sent": True})


def main():
    parser = argparse.ArgumentParser(description="Wakes computers for the 2WakeOnLan app.")
    parser.add_argument("--token-file", required=True, type=Path)
    parser.add_argument("--port", type=int, default=8709)
    parser.add_argument("--address", default="0.0.0.0")
    options = parser.parse_args()
    Handler.token = options.token_file.read_bytes().strip()
    if len(Handler.token) < 16:
        sys.exit("The token must have at least 16 characters.")
    print(f"Listening on {options.address}:{options.port}", flush=True)
    ThreadingHTTPServer((options.address, options.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
