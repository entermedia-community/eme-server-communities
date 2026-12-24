#!/usr/bin/env python3
"""Local stand-in for the WhatsApp Cloud API. Standard library only.

Messages you type are posted to your webhook the way Meta posts them. Replies your server
sends to POST /<version>/<phone-number-id>/messages are printed here.

    ./whatsapp_mock.py                  # interactive chat
    ./whatsapp_mock.py -m "hello"       # send one message, wait for the replies, exit

In the interactive chat, /image [caption] sends shelf.png. Your server can download it the
way it does from Meta: GET /<version>/<media-id>, then GET the returned url, both with a
Bearer token.
"""
import argparse
import base64
import hashlib
import json
import os
import queue
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

IMAGE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shelf.png")

replies = queue.Queue()
media = {}  # media id -> {"data", "mime_type", "sha256"}


def new_id():
    return "wamid." + uuid.uuid4().hex


class ApiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Media lookup (/<version>/<media-id>) and download (/media/<media-id>)."""
        parts = self.path.split("?")[0].strip("/").split("/")
        item = media.get(parts[-1])
        if len(parts) != 2 or item is None:
            return self.answer(404, {"error": {"message": "Unknown path " + self.path, "code": 100}})
        if not self.headers.get("Authorization", "").startswith("Bearer "):
            return self.answer(401, {"error": {"message": "Missing access token", "code": 190}})
        if parts[0] == "media":
            return self.reply(200, item["mime_type"], item["data"])
        self.answer(200, {
            "messaging_product": "whatsapp",
            "url": media_url(self.server.server_port, parts[-1]),
            "mime_type": item["mime_type"],
            "sha256": item["sha256"],
            "file_size": len(item["data"]),
            "id": parts[-1],
        })

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        parts = self.path.split("?")[0].strip("/").split("/")
        if len(parts) != 3 or parts[2] != "messages":
            return self.answer(404, {"error": {"message": "Unknown path " + self.path, "code": 100}})
        try:
            body = json.loads(raw.decode("utf-8"))
            to = body["to"]
            kind = body.get("type", "text")
            if kind == "text":
                text = body["text"]["body"]
            else:
                text = f"[{kind}] {json.dumps(body.get(kind), ensure_ascii=False)}"
        except (ValueError, KeyError, TypeError) as e:
            return self.answer(400, {"error": {"message": f"Bad request: {e!r}", "code": 100}})
        print(f"\r\033[K< to {to}:\n{text}\n", flush=True)
        replies.put(text)
        self.answer(200, {
            "messaging_product": "whatsapp",
            "contacts": [{"input": to, "wa_id": to}],
            "messages": [{"id": new_id()}],
        })

    def answer(self, status, payload):
        self.reply(status, "application/json", json.dumps(payload).encode("utf-8"))

    def reply(self, status, content_type, data):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def call_webhook(request):
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except (urllib.error.URLError, OSError) as e:
        return None, str(e)


def media_url(port, media_id):
    return f"http://localhost:{port}/media/{media_id}"


def send_text(args, text):
    return send(args, "text", {"body": text})


def send_image(args, caption):
    try:
        with open(IMAGE_PATH, "rb") as f:
            data = f.read()
    except OSError as e:
        print(f"! cannot read image: {e}")
        return False
    media_id = str(uuid.uuid4().int)[:16]
    item = {"data": data, "mime_type": "image/png",
            "sha256": base64.b64encode(hashlib.sha256(data).digest()).decode("ascii")}
    media[media_id] = item
    image = {"mime_type": item["mime_type"], "sha256": item["sha256"], "id": media_id,
             "url": media_url(args.port, media_id)}
    if caption:
        image["caption"] = caption
    return send(args, "image", image)


def send(args, kind, content):
    """Post one inbound message of the given type to the webhook."""
    payload = {
        "object": "whatsapp_business_account",
        "entry": [{
            "id": "mock-business-account",
            "changes": [{
                "field": "messages",
                "value": {
                    "messaging_product": "whatsapp",
                    "metadata": {"display_phone_number": args.to, "phone_number_id": "mock-phone-id"},
                    "contacts": [{"profile": {"name": args.name}, "wa_id": args.sender}],
                    "messages": [{
                        "from": args.sender,
                        "id": new_id(),
                        "timestamp": str(int(time.time())),
                        "type": kind,
                        kind: content,
                    }],
                },
            }],
        }],
    }
    request = urllib.request.Request(args.webhook, data=json.dumps(payload).encode("utf-8"),
                                     headers={"Content-Type": "application/json; charset=utf-8"})
    status, body = call_webhook(request)
    if status == 200:
        return True
    print(f"! webhook returned {status}: {body[:500]}")
    if status == 404:
        print(f"! is the webhook URL right, and does an emeprofile have whatsappphonenumber {args.to}?")
    return False


def verify(args):
    challenge = uuid.uuid4().hex
    query = urllib.parse.urlencode({"hub.mode": "subscribe", "hub.verify_token": args.verify_token,
                                    "hub.challenge": challenge})
    status, body = call_webhook(urllib.request.Request(f"{args.webhook}?{query}"))
    ok = status == 200 and body.strip() == challenge
    print("webhook verified" if ok else f"! verification failed, status {status}: {body[:300]}")
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--webhook", default="http://localhost:8080/site/mediadb/services/whatsapp/webhook.html")
    parser.add_argument("--port", type=int, default=9090, help="port the mock API listens on")
    parser.add_argument("--from", dest="sender", default="15550001111", help="customer phone number")
    parser.add_argument("--to", default="15134400315", help="business phone number (emeprofile whatsappphonenumber)")
    parser.add_argument("--name", default="Test Customer")
    parser.add_argument("--verify-token", default="TEST_LOCAL_TOKEN")
    parser.add_argument("--verify", action="store_true", help="run the webhook verification handshake and exit")
    parser.add_argument("-m", "--message", help="send one message and exit")
    parser.add_argument("--wait", type=float, default=60, help="with -m, seconds to wait for the first reply")
    args = parser.parse_args()

    if args.verify:
        return 0 if verify(args) else 1

    server = ThreadingHTTPServer(("127.0.0.1", args.port), ApiHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    if args.message is not None:
        if not send_text(args, args.message):
            return 1
        try:
            replies.get(timeout=args.wait)
        except queue.Empty:
            print(f"! no reply within {args.wait:g}s")
            return 1
        try:
            while True:  # collect follow-ups until 5 quiet seconds
                replies.get(timeout=5)
        except queue.Empty:
            return 0

    print(f"Mock API on http://localhost:{args.port}  |  {args.sender} -> {args.to}")
    print("Type a message. /image [caption], /from N, /to N, /verify, /quit")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        command, _, value = line.partition(" ")
        if not line:
            continue
        elif command == "/quit":
            return 0
        elif command == "/image":
            send_image(args, value.strip())
        elif command == "/verify":
            verify(args)
        elif command == "/from" and value:
            args.sender = value
        elif command == "/to" and value:
            args.to = value
        else:
            send_text(args, line)


if __name__ == "__main__":
    raise SystemExit(main())
