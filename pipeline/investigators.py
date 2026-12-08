#!/usr/bin/env python3
"""Investigator scout finds: check them, and bring them into the hourly finds.

The investigator scouts are AIs (any AI) that hunt for sidelined and covered-up news by the
profiles in scouts/ (guide: scouts/README.md). They push their finds to the `scout-finds`
branch, one file per scout: finds/<scout-id>.jsonl, one JSON object per line. Every hour
scout.py calls load_from_branch(), which reads those files, checks every line, and hands the
good ones to the same finds list the feed scouts fill, so they reach the same shortlist.

No AI and no key here. Two rules are enforced in code, so no find can skip them:
- An investigator find is never Proven. The site marks a story Proven only when its tier is
  "primary", so a find sent with tier "primary" is entered as "investigative" and stays
  Unconfirmed until a person or the pick checks it.
- An investigator find is never labelled "witness": a witness label needs a person's eye
  (pipeline/sources.json). Eyewitness posts ride inside the find's sources instead.

Check a file by hand before pushing it:
    python3 pipeline/investigators.py check finds/money-power.jsonl
It prints one line per bad line and ends with "CHECK: N good, M bad". Exit code 1 if any is bad.
"""

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

BRANCH = "scout-finds"
ROSTER = C.ROOT / "scouts" / "roster.json"
BEATS = ("Courts & Filings", "Money & Power", "Science & Tech", "World & Underreported", "Good News")
TIERS = ("ground", "investigative", "independent", "primary")
FACT_LABELS = ("EVENT FACT", "REPORTED", "POST CLAIM", "PATTERN")
REQUIRED = ("url", "title", "text", "source_name", "beat", "scout", "found_at", "sources", "sidelined", "fact_label")
# Strict schema (Will, 2026-12-07: guard rails): a find may carry only these fields. Hunt finds from
# bolt_story_hunt (skills/bolt_story_hunt/SKILL.md) use this same format and the same scout-finds branch.
ALLOWED = set(REQUIRED) | {"tier", "source_type", "published", "image_url", "pattern"}


def iso_ok(text):
    """True for a UTC time written like 2026-12-06T05:30:00Z, the form every find uses."""
    import re
    return bool(re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", str(text)))


def scout_ids():
    return {s["id"] for s in C.load_json(ROSTER, {}).get("scouts", [])}


def check(find, known_scouts=None):
    """The reasons a find is not usable, as a list of short strings (empty means good)."""
    if not isinstance(find, dict):
        return ["not a JSON object"]
    bad = [f"missing {k}" for k in REQUIRED if not find.get(k)]
    unknown = sorted(set(find) - ALLOWED)
    if unknown:
        bad.append(f"unknown field(s): {', '.join(unknown)}")
    url = str(find.get("url") or "")
    if url and not url.startswith(("http://", "https://")):
        bad.append("url is not a web address")
    if find.get("found_at") and not iso_ok(find["found_at"]):
        bad.append("found_at must be a UTC time like 2026-12-06T05:30:00Z")
    if find.get("beat") and find["beat"] not in BEATS:
        bad.append(f"beat must be one of {', '.join(BEATS)}")
    if find.get("tier") and find["tier"] not in TIERS:
        bad.append(f"tier must be one of {', '.join(TIERS)}")
    if find.get("fact_label") and find["fact_label"] not in FACT_LABELS:
        bad.append(f"fact_label must be one of {', '.join(FACT_LABELS)}")
    if known_scouts is not None and find.get("scout") and find["scout"] not in known_scouts:
        bad.append("scout is not an id in scouts/roster.json")
    sources = find.get("sources")
    if sources:
        if not isinstance(sources, list) or not all(
                isinstance(s, dict) and str(s.get("url", "")).startswith(("http://", "https://"))
                and s.get("shows") for s in sources):
            bad.append("each source needs a url and a 'shows' line")
    side = find.get("sidelined")
    if side and not (isinstance(side, dict) and side.get("sign") and side.get("evidence")):
        bad.append("sidelined needs a 'sign' and its 'evidence'")
    if find.get("fact_label") == "PATTERN":
        p = find.get("pattern")
        if not (isinstance(p, dict) and p.get("dots") and p.get("connection") and p.get("missing")):
            bad.append("a PATTERN find needs pattern.dots, pattern.connection and pattern.missing")
    return bad


def normalize(find, now=None):
    """The find in the shape the shortlist reads, with the two code rules applied."""
    f = dict(find)
    f["url"] = f["url"].strip()
    f["key"] = C.key_for(f["url"])
    f["title"] = C.plain(f["title"])[:300]
    f["text"] = C.plain(f["text"], 900)
    tier = f.get("tier") or "investigative"
    f["tier"] = "investigative" if tier == "primary" else tier
    f["source_type"] = "local" if f.get("source_type") in ("local", "witness") else "outlet"
    f["confirmation"] = "Unconfirmed"
    f["status"] = "new"
    f["found_by"] = "investigator"
    f.setdefault("published", None)
    f.setdefault("image_url", None)
    return f


def read_lines(text, known_scouts=None):
    """(good finds, list of 'line N: reasons') for one finds file's text."""
    good, bad = [], []
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            find = json.loads(line)
        except ValueError:
            bad.append(f"line {n}: not valid JSON")
            continue
        reasons = check(find, known_scouts)
        if reasons:
            bad.append(f"line {n}: " + "; ".join(reasons))
        else:
            good.append(find)
    return good, bad


def _git(*args):
    return subprocess.run(["git", *args], cwd=C.ROOT, capture_output=True, text=True, timeout=120)


def load_from_branch(now=None, reader=None):
    """Every good investigator find on the scout-finds branch, normalized, plus a report dict.

    reader(path_list) -> {path: text} can be passed in by tests; by default the branch is
    fetched with git. A missing branch is not an error: the investigators have not run yet."""
    now = now or C.now()
    known = scout_ids()
    report = {"files": 0, "good": 0, "bad": []}
    if reader is None:
        got = _git("fetch", "-q", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")
        if got.returncode != 0:
            report["note"] = f"no {BRANCH} branch yet (the investigator scouts have not pushed)"
            return [], report
        names = _git("ls-tree", "-r", "--name-only", f"origin/{BRANCH}", "finds/").stdout.split()
        names = [p for p in names if p.endswith(".jsonl")]
        texts = {p: _git("show", f"origin/{BRANCH}:{p}").stdout for p in names}
    else:
        texts = reader()
    out = []
    for path, text in sorted(texts.items()):
        report["files"] += 1
        good, bad = read_lines(text, known)
        report["bad"] += [f"{path} {b}" for b in bad]
        out += [normalize(f, now) for f in good]
    report["good"] = len(out)
    return out, report


def main(argv):
    if len(argv) == 3 and argv[1] == "check":
        good, bad = read_lines(Path(argv[2]).read_text(encoding="utf-8"), scout_ids())
        for b in bad:
            print(f"BAD {b}")
        print(f"CHECK: {len(good)} good, {len(bad)} bad")
        return 1 if bad else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
