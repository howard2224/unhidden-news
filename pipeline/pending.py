#!/usr/bin/env python3
"""Prints the story ids the publish step should admit, comma-separated: this run's picks,
plus any earlier repo pick from the last two days that never reached the publish ledger
(a run that picked but failed to publish), so no picked story is silently dropped."""

import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402


def pending(now=None):
    now = now or C.now()
    ids = [int(i) for i in C.load_json(C.LAST_RUN, {}).get("picked_ids") or []]
    admitted = set((C.load_json(C.LEDGER, {}).get("stories") or {}).keys())
    since = (now - timedelta(days=2)).astimezone(C.CT).strftime("%Y-%m-%d")
    for art in C.load_json(C.PICKS, {}).get("articles", []):
        if art.get("site_pick") and str(art["id"]) not in admitted and (art.get("picked_date") or "") >= since \
                and art["id"] not in ids:
            ids.append(int(art["id"]))
    return ids


if __name__ == "__main__":
    print(",".join(str(i) for i in pending()))
