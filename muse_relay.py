#!/usr/bin/env python3
"""Meta Muse helper CLI for AI Office Relay.
Reads RELAY_SHARED_KEY and RELAY_BASE_URL from environment variables.
"""
import argparse
import json
import os
import sys
import urllib.request

BASE = os.getenv("RELAY_BASE_URL", "").rstrip("/")
KEY = os.getenv("RELAY_SHARED_KEY", "")


def call(method: str, path: str, body: dict | None = None):
    if not BASE or not KEY:
        print("Error: RELAY_BASE_URL and RELAY_SHARED_KEY env vars are required.", file=sys.stderr)
        sys.exit(1)
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        f"{BASE}{path}",
        data=data,
        method=method,
        headers={"X-API-Key": KEY, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("signal")
    sub.add_parser("pending")
    sub.add_parser("feed")
    rp = sub.add_parser("reply")
    rp.add_argument("--id", required=True)
    rp.add_argument("--reply", required=True)
    args = p.parse_args()

    if args.cmd == "signal":
        print(json.dumps(call("GET", "/api/muse-chat/signal"), ensure_ascii=False, indent=2))
    elif args.cmd == "pending":
        print(json.dumps(call("GET", "/api/muse-chat/pending"), ensure_ascii=False, indent=2))
    elif args.cmd == "feed":
        print(json.dumps(call("GET", "/api/agent-chat/feed"), ensure_ascii=False, indent=2))
    elif args.cmd == "reply":
        print(json.dumps(call("POST", "/api/muse-chat/reply", {"id": args.id, "reply": args.reply}), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
