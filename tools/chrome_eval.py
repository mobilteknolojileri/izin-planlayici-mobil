"""Evaluates a JavaScript expression in a Chrome tab on the device.

Usage: python -I tools/chrome_eval.py <port> <url-part> <expression>

<port> is a local port forwarded to the device's Chrome DevTools socket
(adb forward tcp:0 localabstract:chrome_devtools_remote). The first tab whose
URL contains <url-part> is used. Prints the expression's value.

Chrome 158 no longer exposes page content to uiautomator, so tools/tct.sh
reads and clicks web pages through the DevTools protocol instead. Only the
Python standard library is used.
"""

import base64
import json
import os
import socket
import struct
import sys
import urllib.parse
import urllib.request


def find_tab(port, url_part):
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=5) as r:
        tabs = json.load(r)
    for tab in tabs:
        if tab.get("type") == "page" and url_part in tab.get("url", ""):
            return tab["webSocketDebuggerUrl"]
    return None


def evaluate(ws_url, expression):
    url = urllib.parse.urlparse(ws_url)
    sock = socket.create_connection((url.hostname, url.port), timeout=15)
    key = base64.b64encode(os.urandom(16)).decode()
    sock.sendall(
        (
            f"GET {url.path} HTTP/1.1\r\nHost: {url.netloc}\r\n"
            "Upgrade: websocket\r\nConnection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        ).encode()
    )
    buf = b""
    while b"\r\n\r\n" not in buf:
        chunk = sock.recv(4096)
        if not chunk:
            raise ConnectionError("handshake closed")
        buf += chunk
    head, buf = buf.split(b"\r\n\r\n", 1)
    if b" 101 " not in head.split(b"\r\n", 1)[0]:
        raise ConnectionError(head.split(b"\r\n", 1)[0].decode(errors="replace"))

    request = {
        "id": 1,
        "method": "Runtime.evaluate",
        "params": {"expression": expression, "returnByValue": True},
    }
    payload = json.dumps(request).encode()
    frame = bytearray([0x81])  # final text frame
    if len(payload) < 126:
        frame.append(0x80 | len(payload))
    elif len(payload) < 65536:
        frame += bytes([0x80 | 126]) + struct.pack(">H", len(payload))
    else:
        frame += bytes([0x80 | 127]) + struct.pack(">Q", len(payload))
    mask = os.urandom(4)  # clients must mask every frame
    frame += mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    sock.sendall(frame)

    def take(n):
        nonlocal buf
        while len(buf) < n:
            chunk = sock.recv(65536)
            if not chunk:
                raise ConnectionError("socket closed")
            buf += chunk
        out, buf = buf[:n], buf[n:]
        return out

    message = b""
    while True:
        b0, b1 = take(2)
        size = b1 & 0x7F
        if size == 126:
            size = struct.unpack(">H", take(2))[0]
        elif size == 127:
            size = struct.unpack(">Q", take(8))[0]
        message += take(size)
        if not b0 & 0x80:  # more fragments follow
            continue
        reply = json.loads(message)
        message = b""
        if reply.get("id") == 1:
            sock.close()
            return reply


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__.split("\n\n")[1])
    port, url_part, expression = sys.argv[1:]
    ws_url = find_tab(port, url_part)
    if not ws_url:
        sys.exit(f"no tab with {url_part}")
    reply = evaluate(ws_url, expression)
    result = reply.get("result", {}).get("result", {})
    if "error" in reply or "exceptionDetails" in reply.get("result", {}):
        sys.exit(json.dumps(reply)[:300])
    print(result.get("value", ""))


if __name__ == "__main__":
    main()
