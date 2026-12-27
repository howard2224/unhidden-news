#!/usr/bin/env python3
"""Ping IndexNow for newly published or changed Unhidden News URLs.

IndexNow is the shared submission road for Bing and other participating
engines. ChatGPT search leans on the Bing index, so every publish should
tell IndexNow the moment new pages land.

Usage:
    python3 build/indexnow_ping.py URL [URL ...]
    python3 build/indexnow_ping.py --file urls.txt

The key is read from the key file at the site root (the .txt file named
by the key). The key file must answer live at
https://news.followyourwill.com/<key>.txt for engines to accept pings.

IndexNow answers 200 or 202 when a submission is accepted.
"""

import json
import sys
import urllib.request
from pathlib import Path

HOST = "news.followyourwill.com"
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = Path(__file__).resolve().parent.parent


def load_key() -> str:
    for path in ROOT.glob("*.txt"):
        name = path.stem
        if len(name) >= 8 and all(c in "0123456789abcdef" for c in name.lower()):
            text = path.read_text(encoding="utf-8").strip()
            if text == name:
                return name
    raise SystemExit("No IndexNow key file found at the site root.")


def ping(urls: list[str], key: str) -> int:
    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": f"https://{HOST}/{key}.txt",
        "urlList": urls,
    }
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code


def main() -> None:
    args = sys.argv[1:]
    if not args:
        raise SystemExit(__doc__)
    if args[0] == "--file":
        urls = [
            line.strip()
            for line in Path(args[1]).read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    else:
        urls = args
    key = load_key()
    status = ping(urls, key)
    print(f"IndexNow answered {status} for {len(urls)} URL(s).")
    if status not in (200, 202):
        raise SystemExit("IndexNow did not accept the submission.")


if __name__ == "__main__":
    main()
