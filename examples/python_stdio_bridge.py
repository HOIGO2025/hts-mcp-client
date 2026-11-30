#!/usr/bin/env python3
"""Minimal stdio -> Streamable HTTP bridge for clients that only speak stdio.

Reads newline-delimited JSON-RPC from stdin, forwards to the remote MCP endpoint,
and writes responses to stdout. Keeps the Mcp-Session-Id returned by initialize.
"""

import json
import sys
import urllib.request

URL = "https://hts.epi.me/mcp"
session = None


def forward(message: dict) -> dict | None:
    global session
    data = json.dumps(message).encode()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "hts-stdio-bridge/1.0",
    }
    if session:
        headers["Mcp-Session-Id"] = session
    request = urllib.request.Request(URL, data=data, headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        session = response.headers.get("Mcp-Session-Id", session)
        body = response.read().decode("utf-8", "ignore").strip()
    if not body:
        return None
    if body.startswith("event:") or body.startswith("data:"):
        for line in body.splitlines():
            if line.startswith("data:"):
                body = line[5:].strip()
                break
    return json.loads(body)


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except ValueError:
            continue
        response = forward(message)
        if response is not None:
            print(json.dumps(response), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
