#!/usr/bin/env python3
"""Preflight and the machine-readable handoff for any AI taking over Unhidden News (AGENTS.md).

  python3 pipeline/handoff.py preflight   checks Python, Pillow, git, the config files, the
                                          branches and the social plan. Prints one line per
                                          check. Exit 1 only when a required check fails;
                                          social platforms with no secrets are SKIP, never FAIL.
  python3 pipeline/handoff.py status      prints handoff.json built from the three branches:
                                          last run, the pick, what's next (with the command),
                                          what's blocked, and the social lanes. Reads only.
  python3 pipeline/handoff.py write       the same, and saves handoff.json on the
                                          pipeline-state branch (--push to push it there).
                                          pipeline/run.sh calls this at the end of every run.
  python3 pipeline/handoff.py record-engagement --surface profile|page|threads
        --landed N --answered N --waiting N [--by NAME]
                                          writes today's engagement watch record
                                          (engagement.json on pipeline-state) that the cycle
                                          report reads, so the watch stops reading NOT RUN.

Secrets are read by name only, from the environment. No value is ever printed or written.
Standard library only.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

SCHEMA = "unhidden-news-handoff/1"
PICK_SLOTS_UTC = [(0, 50), (6, 50), (12, 50), (18, 50)]
PUBLISH_SLOTS_UTC = [(1, 20), (7, 20), (13, 20), (19, 20)]
PICK_STALE_HOURS = 7          # the same line pipeline/pick.py uses to fail a publish run
RUN_STALE_HOURS = 3           # an hourly timer silent this long is named
SURFACES = ("profile", "page", "threads")
BRANCHES = ("pipeline-state", "news-picks", "scout-finds")


# ------------------------------------------------------------------ helpers

def git(*args, cwd=None, check=False):
    r = subprocess.run(["git", *args], cwd=str(cwd or C.ROOT), capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "git failed")
    return r


def fetch_branches():
    """Fetch the three state branches (read only). Returns the names that could be read."""
    ok = []
    for b in BRANCHES:
        r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
        if r.returncode == 0:
            ok.append(b)
    return ok


LOCAL_ENV = {"pipeline-state": "NEWS_STATE_DIR", "news-picks": "NEWS_PICKS_DIR"}


def local_checkout(branch):
    """The folder run.sh checked this branch out into (NEWS_STATE_DIR, NEWS_PICKS_DIR), if any."""
    d = os.environ.get(LOCAL_ENV.get(branch, ""), "")
    return Path(d) if d and Path(d).is_dir() else None


def show(branch, path):
    """The text of a file on a state branch: from run.sh's checkout when there is one, else
    from the remote branch. None when neither has it."""
    local = local_checkout(branch)
    if local is not None:
        p = local / path
        return p.read_text(encoding="utf-8") if p.exists() else None
    r = git("show", f"origin/{branch}:{path}")
    return r.stdout if r.returncode == 0 else None


def branch_commit_time(branch):
    r = git("log", "-1", "--format=%cI", f"origin/{branch}")
    return parse_time(r.stdout.strip()) if r.returncode == 0 else None


def parse_time(text):
    try:
        dt = datetime.fromisoformat(str(text).replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def loads(text, default):
    try:
        return json.loads(text) if text else default
    except ValueError:
        return default


def central(dt):
    if dt is None:
        return None
    return dt.astimezone(C.CT).strftime("%Y-%m-%d %-I:%M %p CT")


def next_slot(now, slots):
    now = now.astimezone(timezone.utc)
    for day in (0, 1):
        base = (now + timedelta(days=day)).replace(second=0, microsecond=0)
        for h, m in slots:
            cand = base.replace(hour=h, minute=m)
            if cand > now:
                return cand
    return None


def last_slot(now, slots):
    now = now.astimezone(timezone.utc)
    best = None
    for day in (0, -1):
        base = (now + timedelta(days=day)).replace(second=0, microsecond=0)
        for h, m in slots:
            cand = base.replace(hour=h, minute=m)
            if cand <= now and (best is None or cand > best):
                best = cand
    return best


# ------------------------------------------------------------------ preflight

def preflight(env=None, fetch=True):
    """Returns (ok, lines). ok is False only when a required check fails."""
    env = os.environ if env is None else env
    lines, ok = [], True

    def req(cond, good, bad):
        nonlocal ok
        lines.append(("OK: " if cond else "FAIL: ") + (good if cond else bad))
        ok = ok and bool(cond)

    v = sys.version_info
    req(v >= (3, 9), f"Python {v.major}.{v.minor}", f"Python {v.major}.{v.minor} is too old; 3.9 or newer is needed")
    try:
        import PIL  # noqa: F401
        lines.append("OK: Pillow is installed (the build's image checks)")
    except ImportError:
        lines.append("WARN: Pillow is not installed; the build's image checks need it: pip install pillow")
    req(git("rev-parse", "--git-dir").returncode == 0, "inside the git repo", "not inside the git repo")

    for rel in ("pipeline/sources.json", "pipeline/rules.json", "pipeline/social.json",
                "pipeline/social-schedule.json", "publish-ledger.json", "build/input/repo-picks.json"):
        p = C.ROOT / rel
        try:
            json.loads(p.read_text(encoding="utf-8"))
            lines.append(f"OK: {rel} reads as JSON")
        except FileNotFoundError:
            req(False, "", f"{rel} is missing")
        except ValueError as exc:
            req(False, "", f"{rel} is not valid JSON ({exc})")
    for rel in ("AGENTS.md", "BOLT.md", "RUNBOOK.md", "PICKS.md", "pipeline/run.sh", "build/build.py"):
        if not (C.ROOT / rel).exists():
            req(False, "", f"{rel} is missing")

    if fetch:
        got = fetch_branches()
        for b in ("pipeline-state", "news-picks"):
            req(b in got, f"branch {b} can be read", f"branch {b} cannot be read from origin (no access or no branch)")
        if "scout-finds" not in got:
            lines.append("WARN: branch scout-finds cannot be read; investigator finds cannot be checked")

    import social as S  # local import: social pulls in common paths
    plan = C.load_json(C.ROOT / "pipeline" / "social.json", {})
    for name, rules in (plan.get("platforms") or {}).items():
        state, why = S.platform_state(name, rules or {}, env)
        if state == "ON":
            lines.append(f"SOCIAL {name}: ON (enabled and its secrets are set)")
        else:
            lines.append(f"SOCIAL {name}: SKIP ({why}); not a failure")
    lines.append("PREFLIGHT: PASS" if ok else "PREFLIGHT: FAIL")
    import gate as G  # the Gate Zero run path (AGENTS.md, section 4a)
    lines.append("OK: Gate Zero allowed runners: " + ", ".join(c for c, _ in G.ALLOWED_RUNNERS) + " (pipeline/gate.json)"
                 if G.credential(env) else
                 "WARN: no Gate Zero credential (GZ_GATE_CREDENTIAL or GZ_GATE_CREDENTIAL_FILE); "
                 "runs here will close publishing and social posting (fail closed)")
    return ok, lines


# ------------------------------------------------------------------ handoff

def read_report(text):
    """mode, time, result and the first FAIL line from a run report."""
    out = {"mode": None, "at": None, "result": None, "failures": []}
    if not text:
        return out
    m = re.search(r"News pipeline: (\w+) run at (\S+)", text)
    if m:
        out["mode"], out["at"] = m.group(1), m.group(2)
    for line in text.splitlines():
        if line.startswith("FAIL:"):
            out["failures"].append(line[5:].strip())
        if line.startswith("RESULT:"):
            out["result"] = line.split(":", 1)[1].strip()
    return out


def social_lanes(env):
    import social as S
    plan = C.load_json(C.ROOT / "pipeline" / "social.json", {})
    sched = (C.load_json(C.ROOT / "pipeline" / "social-schedule.json", {}).get("platforms") or {})
    lanes = []
    for name, rules in (plan.get("platforms") or {}).items():
        rules = rules or {}
        state, why = S.platform_state(name, rules, env)
        lanes.append({
            "platform": name,
            "enabled_in_social_json": bool(rules.get("enabled")),
            "repo_road": state,
            "repo_road_reason": why,
            "schedule_state": (sched.get(name) or {}).get("state"),
            "adapter_in_repo": name in S.ADAPTERS,
        })
    return lanes


def build_handoff(now=None, env=None, mode=None, status=None, fetch=True):
    now = now or C.now()
    env = os.environ if env is None else env
    if fetch and not local_checkout("pipeline-state"):
        fetch_branches()

    report = read_report(show("pipeline-state", "report.txt"))
    if mode:
        report["mode"] = mode
    if status is not None:
        report["result"] = "PASS" if str(status) == "0" else "FAIL"
    last_run_at = parse_time(report["at"])
    state = loads(show("pipeline-state", "state.json"), {})
    batch = loads(show("news-picks", "picks.json"), None)
    batch_id = str((batch or {}).get("batch_id") or "")
    applied = str(state.get("last_applied_batch") or "")
    applied_at = parse_time(state.get("last_applied_at"))
    batch_waiting = bool(batch_id) and batch_id != applied

    ledger = C.load_json(C.LEDGER, {})
    today = now.astimezone(C.CT).strftime("%Y-%m-%d")
    published_today = sum(1 for s in (ledger.get("stories") or {}).values()
                          if (s or {}).get("story_published") == today)

    hours_since_applied = (now - applied_at).total_seconds() / 3600 if applied_at else None
    pick_overdue = (not batch_waiting) and (hours_since_applied is None or hours_since_applied > PICK_STALE_HOURS)
    runs_log = show("scout-finds", "RUNS-LOG.md") or ""
    investigator_runs = len([l for l in runs_log.splitlines() if l.startswith("- ")])
    engagement = loads(show("pipeline-state", "engagement.json"), {})
    engagement_today = engagement.get("surfaces") if engagement.get("date") == today else None

    nxt, blocked = [], []
    if batch_waiting:
        nxt.append({"what": f"A picks batch ({batch_id}) stands written and not yet entered. "
                            "The next hourly run enters and publishes it; nothing to write now.",
                    "command": "wait for the next hourly run, then read handoff.json again"})
    elif pick_overdue:
        nxt.append({"what": "The pick is overdue: no new picks batch since the last one was entered"
                            + (f" {hours_since_applied:.1f} hours ago" if hours_since_applied is not None else "")
                            + ". Do the pick now, as PICKS.md says: read the shortlist, choose up to 12, "
                              "write each headline, summary and Take, push picks.json to news-picks.",
                    "command": "git fetch origin news-picks pipeline-state && git show origin/pipeline-state:shortlist.md"})
    else:
        slot = next_slot(now, PICK_SLOTS_UTC)
        nxt.append({"what": f"The next pick is due at {central(slot)} ({C.iso(slot)}). Do it then, as PICKS.md says.",
                    "command": "git fetch origin pipeline-state && git show origin/pipeline-state:shortlist.md"})

    timer_silent = last_run_at is not None and (now - last_run_at) > timedelta(hours=RUN_STALE_HOURS)
    if timer_silent:
        blocked.append({"what": f"The GitHub timer has written no run report since {central(last_run_at)} "
                                f"({report['at']}), more than {RUN_STALE_HOURS} hours. Scheduled runs may be "
                                "delayed, skipped or failing before the report is written.",
                        "owner": "any AI with write access: check the Actions page for the News pipeline; "
                                 "start a publish run by changing pipeline/run-now and pushing it to main",
                        "kind": "operational"})
    if report["result"] == "FAIL":
        blocked.append({"what": f"The last {report['mode'] or ''} run ended RESULT: FAIL"
                                + (": " + "; ".join(report["failures"][:3]) if report["failures"] else ""),
                        "owner": "any AI: follow RUNBOOK.md, 'When a step fails'", "kind": "operational"})
    if investigator_runs == 0:
        blocked.append({"what": "No investigator scout run is logged on scout-finds (RUNS-LOG.md is empty). "
                                "PLAN.md job SC2, the routine that starts them, is open.",
                        "owner": "any AI can run them by hand now, by scouts/README.md", "kind": "operational"})
    if not engagement_today:
        blocked.append({"what": "The engagement watch has no record for today, so every cycle report names it "
                                "NOT RUN.",
                        "owner": "any AI with a signed-in read of the profile, the Page and Threads: "
                                 "python3 pipeline/handoff.py record-engagement ...", "kind": "operational"})

    gate_run = loads(show("pipeline-state", "gate/run.json"), {})
    gate_primer = loads(show("pipeline-state", "gate/primer.json"), {})
    if gate_run.get("status") != "ROUTED":
        blocked.append({"what": "The last run's Gate Zero order did not stand ROUTED ("
                                + str(gate_run.get("status") or "no gate order on file")
                                + (": " + str(gate_run.get("reason")) if gate_run.get("reason") else "")
                                + "), so publishing and social posting were closed for that run.",
                        "owner": "Kali, the sole runner (gate client kali): run pipeline/run.sh with her gate "
                                 "credential; see AGENTS.md, 'Gate Zero'", "kind": "operational"})

    lanes = social_lanes(env)
    off_lanes = [l["platform"] for l in lanes if l["repo_road"] != "ON"]
    if off_lanes:
        blocked.append({"what": "Social lanes that do not post from the repo road: " + ", ".join(off_lanes)
                                + ". Switched on in social.json: "
                                + (", ".join(l["platform"] for l in lanes if l["enabled_in_social_json"]) or "none")
                                + ". Facebook and Threads ride through the house connector lanes, outside this repo.",
                        "owner": "Will: which platforms, and their secrets (names in RUNBOOK.md, 'Secrets')",
                        "kind": "will_decision"})
    blocked.append({"what": "Muse's schedules overlap the repo's (PLAN.md decision D2): keep, change, or switch off.",
                    "owner": "Will", "kind": "will_decision"})
    blocked.append({"what": "Videos (PLAN.md job V1, decision D3): platform and style.",
                    "owner": "Will", "kind": "will_decision"})
    blocked.append({"what": "The CTA slide: skills/carousels.md says the closing call to action carries the "
                            "article page address. Any other destination (follow, subscribe, app) is Will's call.",
                    "owner": "Will, only if a different destination is wanted", "kind": "will_decision"})

    return {
        "schema": SCHEMA,
        "read_first": "AGENTS.md",
        "updated_at": C.iso(now),
        "updated_at_central": central(now),
        "last_run": {
            "mode": report["mode"],
            "at": report["at"],
            "at_central": central(last_run_at),
            "result": report["result"],
            "failures": report["failures"][:5],
        },
        "pick": {
            "newest_batch_on_news_picks": batch_id or None,
            "newest_batch_picked_by": (batch or {}).get("picked_by"),
            "last_applied_batch": applied or None,
            "last_applied_at": state.get("last_applied_at"),
            "last_applied_at_central": central(applied_at),
            "batch_waiting_to_be_entered": batch_waiting,
            "overdue": pick_overdue,
            "next_pick_slot": C.iso(next_slot(now, PICK_SLOTS_UTC)),
            "next_publish_slot": C.iso(next_slot(now, PUBLISH_SLOTS_UTC)),
        },
        "site": {"published_today": published_today, "daily_cap": 12},
        "investigator_runs_logged": investigator_runs,
        "engagement_watch_today": engagement_today or "NOT RUN",
        "next": nxt,
        "blocked": blocked,
        "social": lanes,
        "gate": {
            "runner_client": "kali",
            "last_order_id": gate_run.get("order_id"),
            "last_order_status": gate_run.get("status"),
            "last_order_client": gate_run.get("client"),
            "last_order_route_line": gate_run.get("route_line"),
            "last_order_opened_at": gate_run.get("opened_at"),
            "gated_steps": gate_run.get("gated_steps", {}),
            "primer": "gate/primer.md on pipeline-state",
            "primer_fetched_at": gate_primer.get("fetched_at"),
        },
        "handoff": "Before you stop, run: python3 pipeline/handoff.py write --push . "
                   "The next AI reads handoff.json on pipeline-state, or runs python3 pipeline/handoff.py status.",
    }


def summary(doc):
    out = [f"HANDOFF ({doc['updated_at_central']}), read first: {doc['read_first']}"]
    lr = doc["last_run"]
    out.append(f"LAST RUN: {lr['mode'] or 'unknown'} at {lr['at_central'] or 'unknown'}: {lr['result'] or 'unknown'}")
    p = doc["pick"]
    out.append(f"PICK: newest batch {p['newest_batch_on_news_picks']}, last entered {p['last_applied_batch']} "
               f"at {p['last_applied_at_central']}; " + ("OVERDUE" if p["overdue"] else
               "a batch waits to be entered" if p["batch_waiting_to_be_entered"] else "on schedule"))
    out.append(f"SITE: {doc['site']['published_today']} of {doc['site']['daily_cap']} published today")
    g = doc.get("gate") or {}
    out.append(f"GATE: last order {g.get('last_order_id') or 'none'} {g.get('last_order_status') or ''}; "
               f"runner {g.get('runner_client')}; primer fetched {g.get('primer_fetched_at') or 'never'}")
    for n in doc["next"]:
        out.append(f"NEXT: {n['what']}")
        out.append(f"  command: {n['command']}")
    for b in doc["blocked"]:
        out.append(f"BLOCKED ({b['kind']}): {b['what']} -> {b['owner']}")
    return "\n".join(out)


# ------------------------------------------------------------------ writing to pipeline-state

def write_to_state(files, message, push):
    """Save files (name -> text) on the pipeline-state branch. Inside run.sh (NEWS_STATE_DIR set)
    they go into that checkout and run.sh's own push_state carries them. Otherwise they are
    committed from a temporary worktree, and pushed only with push=True."""
    local = local_checkout("pipeline-state")
    if local is not None:
        for name, text in files.items():
            (local / name).write_text(text, encoding="utf-8")
        return True, "written to the pipeline-state checkout; the caller's push saves it"
    git("worktree", "prune")
    tmp = Path(tempfile.mkdtemp()) / "state"
    fetched = git("fetch", "-q", "origin", "+refs/heads/pipeline-state:refs/remotes/origin/pipeline-state")
    if fetched.returncode != 0:
        return False, "branch pipeline-state cannot be read from origin"
    r = git("worktree", "add", "-q", "-B", "pipeline-state", str(tmp), "origin/pipeline-state")
    if r.returncode != 0:
        return False, "could not open a worktree for pipeline-state"
    try:
        for name, text in files.items():
            (tmp / name).write_text(text, encoding="utf-8")
        git("add", "-A", cwd=tmp)
        if git("diff", "--cached", "--quiet", cwd=tmp).returncode == 0:
            return True, "no change"
        git("-c", "user.name=Unhidden News pipeline",
            "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
            "commit", "-q", "-m", message, cwd=tmp)
        if not push:
            return True, "committed in a temporary worktree only (not pushed)"
        for _ in range(3):
            if git("push", "-q", "origin", "HEAD:refs/heads/pipeline-state", cwd=tmp).returncode == 0:
                return True, "pushed to pipeline-state"
            git("pull", "-q", "--rebase", "origin", "pipeline-state", cwd=tmp)
        return False, "could not push pipeline-state"
    finally:
        git("worktree", "remove", "--force", str(tmp))


def record_engagement(surface, landed, answered, waiting, by, push):
    if surface not in SURFACES:
        return False, f"surface must be one of: {', '.join(SURFACES)}"
    now = C.now()
    today = now.astimezone(C.CT).strftime("%Y-%m-%d")
    fetch_branches()
    rec = loads(show("pipeline-state", "engagement.json"), {})
    if rec.get("date") != today:
        rec = {"date": today, "surfaces": {}}
    rec.setdefault("surfaces", {})[surface] = {
        "landed": int(landed), "answered": int(answered), "waiting": int(waiting),
        "recorded_at": C.iso(now), "recorded_by": by or "an AI"}
    text = json.dumps(rec, indent=2, ensure_ascii=False) + "\n"
    return write_to_state({"engagement.json": text}, f"Engagement watch: {surface} recorded", push)


# ------------------------------------------------------------------ main

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("preflight")
    st = sub.add_parser("status")
    st.add_argument("--json", action="store_true", help="print handoff.json instead of the summary")
    wr = sub.add_parser("write")
    wr.add_argument("--push", action="store_true", help="push handoff.json to the pipeline-state branch")
    wr.add_argument("--mode", default=None)
    wr.add_argument("--status", default=None)
    re_ = sub.add_parser("record-engagement")
    re_.add_argument("--surface", required=True)
    re_.add_argument("--landed", type=int, required=True)
    re_.add_argument("--answered", type=int, required=True)
    re_.add_argument("--waiting", type=int, required=True)
    re_.add_argument("--by", default=None)
    re_.add_argument("--push", action="store_true")
    args = ap.parse_args(argv)

    if args.cmd == "preflight":
        ok, lines = preflight()
        print("\n".join(lines))
        return 0 if ok else 1
    if args.cmd == "status":
        doc = build_handoff()
        print(json.dumps(doc, indent=2, ensure_ascii=False) if args.json else summary(doc))
        return 0
    if args.cmd == "write":
        doc = build_handoff(mode=args.mode, status=args.status)
        text = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
        ok, why = write_to_state({"handoff.json": text}, "Handoff state updated", args.push)
        print(summary(doc))
        print(f"HANDOFF WRITE: {'OK' if ok else 'FAIL'} ({why})")
        return 0 if ok else 1
    if args.cmd == "record-engagement":
        ok, why = record_engagement(args.surface, args.landed, args.answered, args.waiting, args.by, args.push)
        print(f"ENGAGEMENT RECORD: {'OK' if ok else 'FAIL'} ({why})")
        return 0 if ok else 1
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
