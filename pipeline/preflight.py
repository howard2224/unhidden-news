#!/usr/bin/env python3
"""Social pre-flight and missed-post alarm (Will, 2026-12-07: a blocker that needs Will goes to him at
once in one line; a missed post is an alarm, never a footnote).

  python3 pipeline/preflight.py check    before the run posts: for each enabled leg (Facebook, X,
                                         Instagram, Threads) check that its repo secrets are present
                                         (presence only, values are never read out or printed), that
                                         the repo has a poster for it, and, for Instagram, that a
                                         photo stands on the posts it would send. One BLOCKER line per
                                         failing leg. Saves the result as preflight.json and under
                                         "blockers" in last-run.json (pipeline-state). Always exits 0:
                                         the run continues for healthy legs.
  python3 pipeline/preflight.py missed   after the run posted: every enabled leg that posted 0 posts
                                         since the check is a MISSED POST, written to missed.json and
                                         last-run.json and printed.
  python3 pipeline/preflight.py banner   prints the MISSED POST and BLOCKER lines, for the top of the
                                         run report.

Secret values are never printed, logged or written.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import social as S  # noqa: E402

LEGS = ("facebook", "threads", "instagram", "x")   # Meta first, as the social schedule orders
DASH = "\u2014"


def preflight_path():
    return C.STATE / "preflight.json"


def missed_path():
    return C.STATE / "missed.json"


def _present(env, name):
    return bool(str(env.get(name) or "").strip())


def posted_counts(queue):
    counts = {leg: 0 for leg in LEGS}
    for q in queue:
        if q.get("status") == "posted" and q.get("platform") in counts:
            counts[q["platform"]] += 1
    return counts


def check_legs(plan, env, queue, now=None):
    """One result per enabled leg: {"leg", "ok", "blocker" (line or None), "problems": [...]}"""
    now = now or C.now()
    platforms = plan.get("platforms") or {}
    results = []
    for leg in LEGS:
        rules = platforms.get(leg) or {}
        if not rules.get("enabled"):
            results.append({"leg": leg, "enabled": False, "ok": True, "blocker": None, "problems": []})
            continue
        problems, actions = [], []
        if leg not in S.ADAPTERS:
            problems.append(f"no poster for {leg} is built in the repo")
            actions.append(f"approve building a {leg.capitalize()} poster in the repo, or rule that {leg.capitalize()} "
                           "posts only through the house connector lane")
        else:
            missing = [k for k in S.ADAPTERS[leg][1] if not _present(env, k)]
            if missing:
                problems.append("missing repo secret(s): " + ", ".join(missing))
                actions.append("add the repo secret(s) " + ", ".join(missing)
                               + " in GitHub, Settings, Secrets, Actions")
        if leg == "instagram":
            waiting = [q for q in queue if q.get("platform") == "instagram" and q.get("status") == "queued"]
            with_photo = [q for q in waiting if q.get("image")]
            if waiting and not with_photo:
                problems.append(f"{len(waiting)} queued Instagram post(s) and none carries a photo")
                actions.append("put a real, credited photograph on those stories' records")
        line = None
        if problems:
            line = f"BLOCKER: {leg} {DASH} " + "; ".join(problems) + ". Action for Will: " + "; ".join(actions) + "."
        results.append({"leg": leg, "enabled": True, "ok": not problems, "blocker": line, "problems": problems})
    return results


def _merge_last_run(update):
    last = C.load_json(C.LAST_RUN, {})
    if not isinstance(last, dict):
        last = {}
    last.update(update)
    C.save_json(C.LAST_RUN, last)


def check(env=None, now=None):
    import os
    env = os.environ if env is None else env
    now = now or C.now()
    plan = C.load_json(S.PLAN, {})
    queue = S.load_queue()
    results = check_legs(plan, env, queue, now)
    blockers = [r["blocker"] for r in results if r["blocker"]]
    doc = {"checked_at": C.iso(now), "legs": results, "blockers": blockers,
           "posted_before": posted_counts(queue)}
    C.save_json(preflight_path(), doc)
    _merge_last_run({"blockers": blockers})
    print("PREFLIGHT (social legs): " + ", ".join(
        f"{r['leg']} " + ("off" if not r["enabled"] else "ok" if r["ok"] else "BLOCKED") for r in results))
    for b in blockers:
        print(b)
    return 0, doc


def missed(now=None):
    now = now or C.now()
    plan = C.load_json(S.PLAN, {})
    queue = S.load_queue()
    pre = C.load_json(preflight_path(), {})
    before = pre.get("posted_before") or {}
    after = posted_counts(queue)
    blockers = {b.split()[1]: b for b in (pre.get("blockers") or []) if b.startswith("BLOCKER: ") and len(b.split()) > 1}
    out = []
    for leg in LEGS:
        rules = (plan.get("platforms") or {}).get(leg) or {}
        if not rules.get("enabled"):
            continue
        sent = after.get(leg, 0) - int(before.get(leg, 0))
        if sent > 0:
            continue
        cause = blockers.get(leg)
        if not cause:
            failed = [q for q in queue if q.get("platform") == leg and q.get("status") in ("failed", "gated")]
            cause = (f"cause: {failed[-1].get('last_error') or failed[-1].get('note')}" if failed
                     else "cause: no post went out on this leg in this run")
        else:
            cause = "cause: " + cause
        out.append(f"MISSED POST: {leg} posted 0 in this run; {cause}")
    doc = {"checked_at": C.iso(now), "missed_posts": out, "posted_total": after}
    C.save_json(missed_path(), doc)
    _merge_last_run({"missed_posts": out})
    for line in out:
        print(line)
    if not out:
        print("MISSED POST: none; every enabled leg posted in this run")
    return 0, doc


def banner():
    missed_lines = C.load_json(missed_path(), {}).get("missed_posts") or []
    blockers = C.load_json(preflight_path(), {}).get("blockers") or []
    lines = ["!!! MISSED POST ALARM !!!", *missed_lines] if missed_lines else []
    lines += blockers
    return lines


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "check":
        return check()[0]
    if cmd == "missed":
        return missed()[0]
    if cmd == "banner":
        for line in banner():
            print(line)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
