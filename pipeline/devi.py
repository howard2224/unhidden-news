#!/usr/bin/env python3
"""One command per job for Devi (Will, 2026-12-07: "pure crutches and guard rails like a baby").

  python3 pipeline/devi.py preflight   step 1: refresh the state branches, check the social legs
                                       (pipeline/preflight.py check), print BLOCKER lines
  python3 pipeline/devi.py pick        step 2: refresh the shortlist (its head is bolt_selection_criteria
                                       and Devi's operating rules, whole), check picks.json on
                                       news-picks against the strict schema, print what to do next
  python3 pipeline/devi.py publish     step 3: run pipeline/run.sh publish (pre-flight, scouts, picks,
                                       build, live check, social), then the missed-post alarm
  python3 pipeline/devi.py status      one plain screen: last run, posted per platform, MISSED POSTs,
                                       blockers with the one action for Will, and the next command

  Refused on purpose (never post or delete by hand):
  python3 pipeline/devi.py post | delete

The order is preflight, pick, publish, then back to preflight. A step run out of order refuses and
prints the command to run instead. The order is kept in devi-order.json on the pipeline-state branch.
Any error means: stop, paste the error line to Will, and do nothing else.
"""

import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import pick  # noqa: E402
import preflight  # noqa: E402
import social as S  # noqa: E402

ORDER = ("preflight", "pick", "publish")
NEXT = {"preflight": "pick", "pick": "publish", "publish": "preflight"}
STOP = "Any error means: stop, paste the error line to Will, and do nothing else."


def order_path():
    return C.STATE / "devi-order.json"


def expected():
    done = C.load_json(order_path(), {}).get("done") or []
    for step in ORDER:
        if step not in done:
            return step
    return "preflight"


def record(step, now=None):
    now = now or C.now()
    doc = C.load_json(order_path(), {})
    done = doc.get("done") or []
    if step == "preflight":
        done = []
    if step not in done:
        done.append(step)
    if step == "publish":
        done = list(ORDER)   # the cycle is complete; the next step is preflight again
    C.save_json(order_path(), {"done": done, "last_step": step, "last_at": C.iso(now)})


def _git(*args):
    return subprocess.run(["git", *args], cwd=C.ROOT, capture_output=True, text=True, timeout=120)


def refresh_branches():
    """Read the state branches into NEWS_STATE_DIR / NEWS_PICKS_DIR when the caller has not set them."""
    notes = []
    if not os.environ.get("NEWS_STATE_DIR"):
        d = C.PIPE / "state"
        if not (d / ".git").exists():
            _git("fetch", "-q", "origin", "+refs/heads/pipeline-state:refs/remotes/origin/pipeline-state")
            _git("worktree", "add", "-q", "-B", "pipeline-state", str(d), "origin/pipeline-state")
        else:
            _git("-C", str(d), "pull", "-q", "--ff-only", "origin", "pipeline-state")
        os.environ["NEWS_STATE_DIR"] = str(d)
        C.STATE = d
        C.FINDS, C.STATE_FILE, C.LAST_RUN = d / "finds.jsonl", d / "state.json", d / "last-run.json"
        C.SHORTLIST, C.SHORTLIST_MD = d / "shortlist.json", d / "shortlist.md"
    if not os.environ.get("NEWS_PICKS_DIR"):
        d = C.PIPE / "news-picks"
        if not (d / ".git").exists():
            _git("fetch", "-q", "origin", "+refs/heads/news-picks:refs/remotes/origin/news-picks")
            _git("worktree", "add", "-q", "--detach", str(d), "origin/news-picks")
        else:
            _git("-C", str(d), "fetch", "-q", "origin", "news-picks")
            _git("-C", str(d), "checkout", "-q", "--detach", "origin/news-picks")
        os.environ["NEWS_PICKS_DIR"] = str(d)
        C.PICKS_DIR, C.PICKS_FILE = d, d / "picks.json"
    if os.environ.get("NEWS_STATE_DIR") and not C.STATE.exists():
        C.STATE.mkdir(parents=True, exist_ok=True)   # a fresh state folder; the branch fills it later
    if not C.STATE.exists():
        notes.append(f"could not open the pipeline-state branch at {C.STATE}")
    return notes


def _refuse_order(step):
    want = expected()
    if step != want:
        print(f"OUT OF ORDER: you ran '{step}', but the next step is '{want}'.")
        print(f"NEXT: python3 pipeline/devi.py {want}")
        return True
    return False


def cmd_preflight():
    if _refuse_order("preflight"):
        return 3
    notes = refresh_branches()
    for n in notes:
        print(f"ERROR: {n}")
    _, doc = preflight.check()
    record("preflight")
    print("NEXT: python3 pipeline/devi.py pick")
    print(STOP)
    return 1 if notes else 0


def cmd_pick():
    if _refuse_order("pick"):
        return 3
    notes = refresh_branches()
    for n in notes:
        print(f"ERROR: {n}")
    try:
        code, doc = pick.make_shortlist()
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}")
        print(STOP)
        return 1
    print(f"SHORTLIST: {C.SHORTLIST_MD} (shortlist {doc['shortlist_id']}). Its head is bolt_selection_criteria "
          "and Devi's operating rules, whole. Read it before choosing.")
    batch = C.load_json(C.PICKS_FILE, None)
    state = C.load_json(C.STATE_FILE, {})
    rc = 0
    if batch is None:
        print("PICKS: no picks.json on news-picks yet.")
    else:
        errs = pick.schema_errors(batch)
        applied = str(batch.get("batch_id") or "") == str(state.get("last_applied_batch") or "")
        if errs:
            rc = 1
            print(f"PICKS SCHEMA: FAIL, batch {batch.get('batch_id')}:")
            for e in errs:
                print(f"  ERROR: {e}")
        else:
            print(f"PICKS SCHEMA: PASS, batch {batch.get('batch_id')}"
                  + (" (already entered)" if applied else " (waiting to be entered by publish)"))
    record("pick")
    print("NEXT: write picks.json and add one line to PICKS-LOG.md on the news-picks branch, as PICKS.md says, "
          "then run: python3 pipeline/devi.py publish")
    print(STOP)
    return rc


def cmd_publish(runner=None):
    if _refuse_order("publish"):
        return 3
    refresh_branches()
    batch = C.load_json(C.PICKS_FILE, None)
    if batch is not None:
        errs = pick.schema_errors(batch)
        if errs:
            print(f"REFUSED: picks.json batch {batch.get('batch_id')} fails the strict schema; nothing is published.")
            for e in errs:
                print(f"  ERROR: {e}")
            print(STOP)
            return 1
    runner = runner or (lambda: subprocess.run(["bash", str(C.PIPE / "run.sh"), "publish"], cwd=C.ROOT).returncode)
    rc = runner()
    record("publish")
    print(f"PUBLISH: run.sh exited {rc}")
    print("NEXT: python3 pipeline/devi.py status")
    print(STOP)
    return rc


def status_lines(env=None):
    env = os.environ if env is None else env
    lines = ["UNHIDDEN NEWS STATUS (devi.py)"]
    report = C.STATE / "report.txt"
    head = ""
    if report.exists():
        text = report.read_text(encoding="utf-8")
        m = [l for l in text.splitlines() if l.startswith("News pipeline:")]
        res = [l for l in text.splitlines() if l.startswith("RESULT:")]
        head = (m[0] if m else "unknown run") + " | " + (res[-1] if res else "RESULT: unknown")
    lines.append("LAST RUN: " + (head or "no run report yet"))
    queue = S.load_queue()
    plan = C.load_json(S.PLAN, {})
    lines.append("POSTED PER PLATFORM (posts marked posted in the social queue):")
    counts = {}
    for q in queue:
        if q.get("status") == "posted":
            counts[q.get("platform")] = counts.get(q.get("platform"), 0) + 1
    for leg in preflight.LEGS:
        on = bool(((plan.get("platforms") or {}).get(leg) or {}).get("enabled"))
        lines.append(f"  {leg}: {counts.get(leg, 0)} posted ({'on' if on else 'off'})")
    missed = C.load_json(preflight.missed_path(), {}).get("missed_posts") or []
    lines.append("MISSED POSTS:" if missed else "MISSED POSTS: none recorded")
    lines += ["  " + m for m in missed]
    blockers = C.load_json(preflight.preflight_path(), {}).get("blockers") or []
    lines.append("BLOCKERS:" if blockers else "BLOCKERS: none recorded")
    lines += ["  " + b for b in blockers]
    lines.append(f"NEXT: python3 pipeline/devi.py {expected()}")
    lines.append(STOP)
    return lines


def cmd_status():
    refresh_branches()
    for line in status_lines():
        print(line)
    return 0


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd in ("post", "delete"):
        print(f"REFUSED: never {cmd} by hand. Posting happens only through pipeline/social.py inside "
              "python3 pipeline/devi.py publish, within the pace caps in pipeline/social.json. "
              "A delete needs Will's own order.")
        return 4
    if cmd == "preflight":
        return cmd_preflight()
    if cmd == "pick":
        return cmd_pick()
    if cmd == "publish":
        return cmd_publish()
    if cmd == "status":
        return cmd_status()
    print(__doc__)
    print(f"NEXT: python3 pipeline/devi.py {expected()}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
