#!/usr/bin/env python3
"""Prints the story ids the publish step should admit, comma-separated: this run's picks,
plus any earlier pick from the last two days that never reached the publish ledger
(a run that picked but failed to publish), so no picked story is silently dropped.

The pick marks stand on the story record itself: every file in build/input (the pull
files, repo-picks.json among them) carries the desk's marks, a record standing picked
with site_pick and the day the desk picked it in picked_date. The repo road enters its
picks into repo-picks.json; the by-hand road marks the pull records where they stand.
Both roads write the same two fields, so the marks are read across the whole input
set, never from one file alone."""

import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402


def pick_marks():
    """Every pick mark standing on the story record, in the record's own
    order (the input files in name order, the records in file order): one
    (story id, pick day) pair per picked story, the first standing mark
    governing where a story stands in more than one file."""
    marks = []
    seen = set()
    for path in sorted(C.INPUT_DIR.glob("*.json")):
        doc = C.load_json(path, {})
        data = doc.get("data", doc) if isinstance(doc, dict) else {}
        articles = data.get("articles", []) if isinstance(data, dict) else []
        for art in articles:
            if not isinstance(art, dict) or not art.get("site_pick"):
                continue
            day = art.get("picked_date")
            if not day:
                continue
            try:
                sid = int(art["id"])
            except (KeyError, TypeError, ValueError):
                continue
            if sid in seen:
                continue
            seen.add(sid)
            marks.append((sid, str(day)[:10]))
    return marks


def entered_picks(now=None):
    """The day's entered picks: the story ids the story record marks
    picked for today (Central) that stand entered in the publish ledger
    with today as their pick day. A story the desk has marked but no
    road has entered yet stands outside this set; the ledger entry is
    what makes a mark one of the day's picks of record."""
    now = now or C.now()
    today = now.astimezone(C.CT).strftime("%Y-%m-%d")
    stories = C.load_json(C.LEDGER, {}).get("stories") or {}
    return [sid for sid, day in pick_marks()
            if day == today
            and (stories.get(str(sid)) or {}).get("pick_day") == today]


def pending(now=None):
    now = now or C.now()
    ids = [int(i) for i in C.load_json(C.LAST_RUN, {}).get("picked_ids") or []]
    admitted = set((C.load_json(C.LEDGER, {}).get("stories") or {}).keys())
    since = (now - timedelta(days=2)).astimezone(C.CT).strftime("%Y-%m-%d")
    for sid, day in pick_marks():
        if day >= since and str(sid) not in admitted and sid not in ids:
            ids.append(sid)
    return ids


if __name__ == "__main__":
    print(",".join(str(i) for i in pending()))
