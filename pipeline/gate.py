#!/usr/bin/env python3
"""Gate Zero for the Unhidden News pipeline (Will's order, 2026-12-07: "every run goes through the
gate for approval before publishing or posting"). Every run of pipeline/run.sh calls this first.

  python3 pipeline/gate.py primer               fetch the Gate Zero primer (the roster, the desks'
                                                skills ids, the handoffs, the house rules) from the
                                                hosted gate and save it as gate/primer.md on the
                                                pipeline-state branch, so every AI that runs or
                                                reads the pipeline has the current roster and rules.
  python3 pipeline/gate.py open --mode MODE     file this run as a REAL WORK order on the gate
                                                (gate_zero_order, run "hand": routed, ledger row
                                                first, nothing queued, no model called) and save
                                                the answer as gate/run.json. Exit 0 only when the
                                                gate answers ROUTED.
  python3 pipeline/gate.py allow --step STEP    the check before a publish or a social post. Exit 0
                                                only when this run's order (GATE_RUN_ID) stands
                                                ROUTED on the gate, with its ledger line and row
                                                hash. Fails closed on everything else.
  python3 pipeline/gate.py close --mode M --status S
                                                append the run's result, under its gate order id,
                                                ledger line and row hash, to gate/runs.jsonl.
  python3 pipeline/gate.py status               print the last gate record (reads only).

Fail closed: no credential, an unreachable gate, REFUSED, HELD, STOPPED or a missing route row all
block the publish and the social steps. There is no switch that turns the check off; the one road
past it is Will's own word, and that is a change to this file through a pull request.

The credential is read by name only: GZ_GATE_CREDENTIAL, or the file named by
GZ_GATE_CREDENTIAL_FILE (default: Kali's secret file on her box). It is never printed or written.
Standard library only.
"""

import argparse
import itertools
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

CONFIG = C.load_json(C.PIPE / "gate.json", {}) or {}
DEFAULT_URL = CONFIG.get("gate_url") or "https://gate-production-4fa89cef.up.railway.app/mcp"
DEFAULT_CRED_FILE = "/home/box/.secrets/gz_gate_client_kali"
# Will, 2026-12-07: Kali is the operator and sole runner of Unhidden News (taking it over from Devi).
RUNNER_CLIENT = CONFIG.get("runner_client") or "kali"
RUNNER_SENDER = CONFIG.get("runner_sender") or "Kali"


def allowed_runners(config=None):
    """The (client, sender) pairs whose ROUTED order may open publishing or social posting.
    From "allowed_runners" in pipeline/gate.json (order GZ-2026-12-08-0027: Devi, gate client
    "devi", added beside Kali). Without that list, only the runner_client/runner_sender pair."""
    config = CONFIG if config is None else config
    pairs = [(r.get("client"), r.get("sender")) for r in (config.get("allowed_runners") or [])
             if isinstance(r, dict) and r.get("client") and r.get("sender")]
    return pairs or [(RUNNER_CLIENT, RUNNER_SENDER)]


ALLOWED_RUNNERS = allowed_runners()
GATED_STEPS = tuple(CONFIG.get("gated_steps") or ("publish", "social"))
RUN_MAX_AGE = timedelta(hours=float(CONFIG.get("run_max_age_hours") or 3))  # an older answer covers no step
MODE_WORDS = {
    "scout": "scout the fixed feed list, write the rules shortlist, then enter any picks batch an AI "
             "wrote and publish it to news.followyourwill.com, then social posts for the new stories",
    "publish": "the six-hourly publish: refresh the shortlist, enter the waiting picks batch, build and "
               "publish the site to news.followyourwill.com, check the live page, then social posts",
    "social": "queue social posts for newly published stories and post the due ones on the platforms "
              "switched on in pipeline/social.json",
    "pick": "refresh the shortlist and run the timed pick step (the pick itself is an AI's, by PICKS.md)",
}


class GateError(RuntimeError):
    pass


# ------------------------------------------------------------------ the client

def gate_url(env=None):
    env = os.environ if env is None else env
    url = env.get("GZ_GATE_URL") or DEFAULT_URL
    u = urllib.parse.urlparse(url)
    if not (u.scheme == "https" or (u.scheme == "http" and u.hostname in ("127.0.0.1", "localhost", "::1"))):
        raise GateError(f"refusing gate URL {url!r}: the credential would cross the network in clear text")
    return url


def credential(env=None):
    env = os.environ if env is None else env
    if env.get("GZ_GATE_CREDENTIAL"):
        return env["GZ_GATE_CREDENTIAL"].strip()
    path = env.get("GZ_GATE_CREDENTIAL_FILE") or DEFAULT_CRED_FILE
    try:
        return Path(path).read_text(encoding="utf-8").strip()
    except OSError:
        return ""


_ids = itertools.count(1)


def call(tool, arguments, env=None, timeout=120, opener=None):
    """One tools/call on the hosted gate. Returns the tool's structured answer. Raises GateError
    for no credential, an unreachable gate, an HTTP error or a JSON-RPC error (a refusal)."""
    url, cred = gate_url(env), credential(env)
    if not cred:
        raise GateError("no gate credential (GZ_GATE_CREDENTIAL or GZ_GATE_CREDENTIAL_FILE)")
    body = json.dumps({"jsonrpc": "2.0", "id": next(_ids), "method": "tools/call",
                       "params": {"name": tool, "arguments": arguments}}).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Content-Type": "application/json", "Accept": "application/json", "Authorization": "Bearer " + cred})
    try:
        with (opener or urllib.request.urlopen)(req, timeout=timeout) as resp:
            doc = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            doc = json.loads(e.read() or b"{}")
        except ValueError:
            doc = {}
        if "error" not in doc:
            raise GateError(f"the gate answered HTTP {e.code}")
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise GateError(f"the gate cannot be reached ({type(e).__name__})")
    if "error" in doc:
        raise GateError("REFUSED: " + str(doc["error"].get("message", "")))
    res = doc.get("result") or {}
    if "structuredContent" in res:
        return res["structuredContent"]
    try:
        return json.loads(res["content"][0]["text"])
    except (KeyError, IndexError, ValueError):
        raise GateError("the gate's answer could not be read")


# ------------------------------------------------------------------ state files

def gate_dir():
    d = Path(os.environ.get("NEWS_STATE_DIR") or (C.PIPE / "state")) / "gate"
    d.mkdir(parents=True, exist_ok=True)
    return d


def now():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def order_words(mode, run_id):
    return (f"REAL WORK (production, not a test): the Unhidden News pipeline {mode} run {run_id}, "
            f"under the allowed runners {', '.join('gate client ' + c for c, _ in ALLOWED_RUNNERS)} "
            f"(pipeline/gate.json), "
            f"for Will. This run will {MODE_WORDS.get(mode, mode)}. Publishing and social "
            "posting wait for this order to stand ROUTED in the gate ledger.")


def fetch_primer(env=None, caller=call):
    ans = caller("gate_zero_primer", {}, env)
    text = ans.get("primer") or ""
    if not ans.get("found") or "## Roster" not in text or "## House rules" not in text:
        raise GateError("the primer came back without its roster or house rules")
    d = gate_dir()
    (d / "primer.md").write_text(text, encoding="utf-8")
    meta = {"fetched_at": iso(now()), "source": ans.get("resource") or "gatezero://primer",
            "words": ans.get("words"), "from": gate_url(env)}
    C.save_json(d / "primer.json", meta)
    return meta


def open_order(mode, run_id, env=None, caller=call):
    record = {"run_id": run_id, "mode": mode, "opened_at": iso(now()), "gate": gate_url(env)}
    try:
        ans = caller("gate_zero_order", {"message": order_words(mode, run_id), "run": "hand"}, env)
        record.update(status=ans.get("status") or "UNKNOWN", order_id=ans.get("order_id"),
                      route_line=ans.get("route_line"), row_sha256=ans.get("row_sha256"),
                      sender=ans.get("sender"), client=ans.get("client"),
                      held_question=ans.get("held_question"), stopped=bool(ans.get("stopped")),
                      programs=ans.get("programs") or [], skills=ans.get("skills") or [],
                      client_ok=sorted({k for j in (ans.get("jobs") or []) for k in (j.get("client_ok") or [])}
                                       | set(ans.get("client_ok") or [])))
    except GateError as e:
        record.update(status="UNREACHABLE" if "reach" in str(e) or "credential" in str(e) else "REFUSED",
                      reason=str(e))
    C.save_json(gate_dir() / "run.json", record)
    return record


def allow(step, run_id, at=None):
    """(ok, reason) for a gated step of this run."""
    if step not in GATED_STEPS:
        return False, f"unknown gated step {step!r}"
    rec = C.load_json(gate_dir() / "run.json", None)
    if not rec:
        return False, "no gate order was opened for this run"
    if not run_id or rec.get("run_id") != run_id:
        return False, "the gate order on file belongs to another run"
    if rec.get("status") != "ROUTED":
        why = rec.get("reason") or rec.get("held_question") or ""
        return False, f"the gate order stands {rec.get('status')}" + (f": {why}" if why else "")
    if (rec.get("client"), rec.get("sender")) not in ALLOWED_RUNNERS:
        allowed = ", ".join(f"{c!r} (sender {s!r})" for c, s in ALLOWED_RUNNERS)
        return False, (f"the order was filed by client {rec.get('client')!r} (sender "
                       f"{rec.get('sender')!r}), not an allowed runner: {allowed} (pipeline/gate.json)")
    if not (rec.get("order_id") and rec.get("route_line") and rec.get("row_sha256")):
        return False, "the gate answer carries no ledger line or row hash"
    opened = datetime.fromisoformat(rec["opened_at"].replace("Z", "+00:00"))
    if (at or now()) - opened > RUN_MAX_AGE:
        return False, "the gate order is older than the run window"
    return True, (f"order {rec['order_id']} ROUTED, gate ledger line {rec['route_line']}, "
                  f"row sha256 {rec['row_sha256'][:16]}")


def close(mode, status, run_id):
    rec = C.load_json(gate_dir() / "run.json", {}) or {}
    if not run_id or rec.get("run_id") != run_id:
        rec = {"status": "NOT OPENED"}
    row = {"run_id": run_id, "mode": mode, "closed_at": iso(now()),
           "result": "PASS" if str(status) == "0" else "FAIL",
           "order_id": rec.get("order_id"), "gate_status": rec.get("status"),
           "client": rec.get("client"), "route_line": rec.get("route_line"),
           "row_sha256": rec.get("row_sha256"), "gated_steps": rec.get("gated_steps", {})}
    with open(gate_dir() / "runs.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return row


def note_step(step, ok, reason, run_id):
    """Notes the check on this run's own record only."""
    p = gate_dir() / "run.json"
    rec = C.load_json(p, None)
    if rec and run_id and rec.get("run_id") == run_id:
        rec.setdefault("gated_steps", {})[step] = {"allowed": ok, "reason": reason, "at": iso(now())}
        C.save_json(p, rec)


# ------------------------------------------------------------------ the command line

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("primer")
    o = sub.add_parser("open")
    o.add_argument("--mode", required=True)
    a = sub.add_parser("allow")
    a.add_argument("--step", required=True)
    c = sub.add_parser("close")
    c.add_argument("--mode", required=True)
    c.add_argument("--status", required=True)
    sub.add_parser("status")
    args = ap.parse_args(argv)
    run_id = os.environ.get("GATE_RUN_ID", "")

    try:
        if args.cmd == "primer":
            meta = fetch_primer()
            print(f"GATE PRIMER: OK ({meta['words']} words, fetched {meta['fetched_at']}); saved as gate/primer.md")
            return 0
    except GateError as e:
        print(f"GATE PRIMER: FAIL ({e}); the last saved gate/primer.md stands")
        return 1
    if args.cmd == "open":
        rec = open_order(args.mode, run_id)
        if rec["status"] == "ROUTED":
            print(f"GATE ORDER: ROUTED {rec['order_id']} (ledger line {rec['route_line']}, row sha256 "
                  f"{(rec['row_sha256'] or '')[:16]}); programs: {', '.join(rec['programs'])}"
                  + (f"; the gate asks for the OK before: {', '.join(rec['client_ok'])}" if rec["client_ok"] else ""))
            return 0
        print(f"GATE ORDER: {rec['status']} ({rec.get('reason') or rec.get('held_question') or 'no reason given'}); "
              "publishing and social posting are closed for this run")
        return 1
    if args.cmd == "allow":
        ok, why = allow(args.step, run_id)
        note_step(args.step, ok, why, run_id)
        print(f"GATE {args.step.upper()}: {'ALLOWED' if ok else 'CLOSED'} ({why})")
        return 0 if ok else 1
    if args.cmd == "close":
        row = close(args.mode, args.status, run_id)
        print(f"GATE RECORD: {row['result']} under order {row['order_id'] or 'none'} "
              f"({row['gate_status']}); appended to gate/runs.jsonl")
        return 0
    if args.cmd == "status":
        print(json.dumps(C.load_json(gate_dir() / "run.json", {}) or {}, indent=2))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
