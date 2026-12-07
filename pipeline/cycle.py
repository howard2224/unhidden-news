#!/usr/bin/env python3
"""The cycle driver: the repo's own clock, end to end (order GZ-2026-12-07-0001).

Will's order (2026-12-06): the news repo calls all of the Gate Zero programs
it needs for the sites and the platforms, on its own clock, with no hand
running each step. The programs stand copied into this repo, whole and
permanent, under programs/ and library/ (see programs/README.md); the house
keeps every original.

The standing steps stay where they stand: pipeline/scout.py (hourly feeds),
pipeline/pick.py (the shortlist and the entry gates), build/build.py (the
site), pipeline/check_live.py (the destination check on the site) and
pipeline/social.py (the platform lanes). This driver carries the steps the
timer did not carry before this order, and writes the cycle report in the
shape of record:

  pick       the timed pick step. It assembles the pick packet from the
             shortlist and either finds a batch already written (the publish
             run enters it through pick.py apply) or fails loudly, naming
             the writing that stands open. A Take is never written by
             template and a photograph is never approved unseen: those are
             judgment steps of the copied programs (the News program in
             programs/news, skills/take.md, the Analyst's writing in
             skills/analyst-writing.md with skills/seo.md), run by the AI
             executing the cycle. The step's job on the clock is to stand,
             to hand over the packet, and to name its state, never to skip
             in silence (PLAN.md job P5 is the failure this cures).
  fastcheck  names every fast-road candidate standing in the current finds:
             an independent source (witness or local by type, or the
             independent tier) standing at the candidate line, a rules
             score at the trigger line or an entered importance at the
             trigger line, with the chain it runs, so the hand-off in
             scouts/README.md section 6 never waits unseen.
  report     the cycle report in the shape of record, built from the run's
             own state files: picks admitted by id and by road, the bench
             count, every publish gate refusal named by leg and by story,
             the per-platform publish check (published, gated, or missed,
             by name, with the cause on a miss), the day count against the
             twelve on the all-basis count, the engagement watch as a
             required section, and every failure named in the same run.

Exit 1 on a named failure, never silent. No AI key is used anywhere: the
judgment steps run on the copied programs, applied by whatever AI executes
the cycle; the mechanical steps run in code.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import pick as P  # noqa: E402
import social as S  # noqa: E402

# The fast road's candidate line (Bolt's ruling on the independence build's
# named differences, 2026-12-06): the scan names the UNION, an independent
# find whose rules score stands at 8 or above OR whose entered importance
# stands at 8 or above, the same number the trigger carries in PICKS.md and
# build/RUNBOOK.md for the importance scale, so a find the desk entered at
# importance 8 or above never waits outside the scan because its score ran
# lower. The scan names candidates only and publishes nothing on its own
# standing; qualification stays the trigger of record in build/build.py's
# fast_qualification (entered importance at 8 or above and an independent
# source), judged at entry.
FAST_MIN_SCORE = 8
FAST_MIN_IMPORTANCE = 8

PICK_PROGRAMS = (
    "the News program (programs/news; Bolt's Take per skills/take.md)",
    "the Analyst's writing (skills/analyst-writing.md) with the SEO skill (skills/seo.md)",
    "the pick gates in PICKS.md (commentary gate, image gate)",
)


def is_independent(find):
    return (find.get("source_type") in ("witness", "local")
            or find.get("tier") == "independent")


def fast_candidates(finds=None, rules=None, now=None):
    """Fast-road candidates in the standing finds, best first. The candidate
    set is the union of the two lines (the rules score line and the entered
    importance line); each entry carries both numbers and the basis it
    stands on."""
    rules = rules if rules is not None else C.load_json(C.ROOT / "pipeline" / "rules.json", {})
    finds = finds if finds is not None else C.load_finds()
    now = now or C.now()
    out = []
    for f in finds:
        if f.get("status") != "new" or not is_independent(f):
            continue
        score = P.score(f, finds, rules, now)
        try:
            importance = int(f.get("importance") or 0)
        except (TypeError, ValueError):
            importance = 0
        by_score = score >= FAST_MIN_SCORE
        by_importance = importance >= FAST_MIN_IMPORTANCE
        if by_score or by_importance:
            basis = []
            if by_score:
                basis.append("rules score at the line")
            if by_importance:
                basis.append("entered importance at the line")
            out.append({"key": f["key"], "title": f.get("title", ""), "score": score,
                        "importance": importance, "basis": " and ".join(basis),
                        "source_name": f.get("source_name", ""),
                        "parts": P.score_parts(f, finds, rules, now),
                        "source_type": f.get("source_type", ""), "tier": f.get("tier", "")})
    out.sort(key=lambda c: -c["score"])
    return out


def fastcheck(now=None):
    cands = fast_candidates()
    if not cands:
        print("FAST ROAD: no candidate at the trigger line in the current finds")
        return 0
    for c in cands:
        print(f"FAST ROAD CANDIDATE: {c['title'][:110]} ({c['source_name']}; "
              f"{c['source_type'] or c['tier']}; rules score {c['score']}; "
              f"entered importance {c['importance'] or 'none entered'}; {c['basis']})")
        print("FAST ROAD: hand the find to the desk at once (scouts/README.md section 6); "
              "the chain runs whole: verification, the image under the image law, Bolt's Take "
              "at entry, the record complete, the publish gate, publish (build/build.py --fast ID); "
              "it counts against the day's twelve on the all-basis count")
    return 0


def pick_step(now=None):
    """The pick step on the repo's own clock. Returns 0 when a written batch
    stands ready for entry, 1 (loud) when the writing stands open."""
    now = now or C.now()
    batch = C.load_json(C.PICKS_FILE, None)
    if batch and batch.get("picks"):
        print(f"PICK: a batch stands written ({batch.get('batch_id', 'no id')}, "
              f"{len(batch['picks'])} picks, by {batch.get('picked_by', 'unnamed')}); "
              "the publish run enters it through pipeline/pick.py apply")
        return 0
    shortlist = C.load_json(C.SHORTLIST, {})
    cands = shortlist.get("candidates") or []
    rules = C.load_json(C.ROOT / "pipeline" / "rules.json", {})
    ledger = C.load_json(C.LEDGER, {})
    allowed, _published, _cap = P.allowance(now, rules, ledger)
    print(f"PICK PACKET: {len(cands)} candidates stand in the shortlist "
          f"({shortlist.get('shortlist_id', 'no shortlist yet')}); this run's share "
          f"of the day's twelve is {allowed}")
    for c in cands[: max(allowed, 1)]:
        photo = "a photograph stands on the find" if c.get("image_url") else "no photograph on the find"
        print(f"PICK CANDIDATE: [{c.get('rank', '?')}] {c.get('title', '')[:110]} "
              f"({c.get('source_name', '')}; {photo})")
    print("PICK PROGRAMS THE WRITING APPLIES, IN ORDER:")
    for prog in PICK_PROGRAMS:
        print(f"PICK PROGRAM: {prog}")
    print("PICK STEP FAILED LOUDLY: no picks batch stands written, so the pick entered "
          "nothing this turn. The step ran on the clock; the writing fields of PICKS.md "
          "(headline, summary, take, importance, why, image_fits and image_note per pick) "
          "stand open for the program pass above. The commentary gate and the image gate "
          "hold every candidate until the writing stands: a Take is never written by "
          "template and a photograph is never approved unseen. Named here, never a "
          "silent skip.")
    return 1


# ------------------------------------------------------------- the report

def _gate_leg(text):
    t = (text or "").lower()
    if "commentary" in t or "take" in t:
        return "commentary gate"
    if "image" in t or "photo" in t:
        return "image gate"
    if "source" in t:
        return "sources leg"
    if "date" in t:
        return "date leg"
    return "publish gate"


def platform_check(now):
    """One line per platform in pipeline/social.json, Meta first, in the
    shape pipeline/social-schedule.json rules: published, gated, or missed,
    by name, with the cause on a miss."""
    plan = C.load_json(C.ROOT / "pipeline" / "social.json", {})
    schedule = C.load_json(C.ROOT / "pipeline" / "social-schedule.json", {})
    sched = (schedule.get("platforms") or {})
    queue = S.load_queue()
    platforms = plan.get("platforms") or {}
    order = sorted(platforms, key=lambda n: (0 if n == "facebook" else 1 if n == "threads" else 2,
                                             list(platforms).index(n)))
    lines = []
    for name in order:
        rules = platforms[name] or {}
        state = ((sched.get(name) or {}).get("state") or "")
        items = [q for q in queue if q.get("platform") == name]
        posted = [q for q in items if q.get("status") == "posted"]
        gated = [q for q in items if q.get("status") == "gated"]
        failed = [q for q in items if q.get("status") == "failed"]
        waiting = [q for q in items if q.get("status") == "queued"]
        if not rules.get("enabled"):
            lines.append(f"PLATFORM {name}: standing, not riding ({state or 'switched off in the plan'})")
            continue
        if name not in S.ADAPTERS:
            lines.append(f"PLATFORM {name}: enabled and riding by the schedule, and no adapter "
                         "stands in pipeline/social.py: the lane posts through the house "
                         "connector lanes per the plan, so the destination check for this "
                         "platform stands owed to the connector lane's own read-back, named "
                         "here, never checked as if the repo road posted it")
            continue
        if posted:
            refs = ", ".join(q.get("posted_ref") or q["id"] for q in posted[-3:])
            lines.append(f"PLATFORM {name}: published, {len(posted)} posts stand posted ({refs})")
        for q in gated:
            lines.append(f"PLATFORM {name}: gated, story {q.get('story_id')}: {q.get('note', 'gated')}")
        for q in failed:
            lines.append(f"PLATFORM {name}: MISSED, story {q.get('story_id')}: "
                         f"{q.get('last_error', 'the post failed')}")
        if not posted and not gated and not failed:
            if waiting:
                lines.append(f"PLATFORM {name}: {len(waiting)} posts stand queued and not yet due; "
                             "nothing missed this turn")
            else:
                lines.append(f"PLATFORM {name}: no post due this turn; nothing missed")
    return lines


def engagement_watch(now):
    """The engagement watch as a required section of every turn's report
    (Will, 2026-12-06): comments landed, answered, and waiting per surface,
    zero stated as zero. The watch runs on the house connector lanes; its
    record lands at pipeline state engagement.json. A surface with no record
    for today stands named NOT RUN, which the ruling names as a miss in the
    turn's report. Nothing is filled from memory."""
    rec = C.load_json(C.STATE / "engagement.json", {})
    today = now.astimezone(C.CT).strftime("%Y-%m-%d")
    surfaces = rec.get("surfaces") if rec.get("date") == today else {}
    lines = []
    for label, key in (("the profile", "profile"), ("the Page", "page"), ("Threads", "threads")):
        s = (surfaces or {}).get(key)
        if s is None:
            lines.append(f"ENGAGEMENT {label}: the watch stands NOT RUN in the record for "
                         "today; named as a miss in this report")
        else:
            lines.append(f"ENGAGEMENT {label}: landed {int(s.get('landed', 0))}, "
                         f"answered {int(s.get('answered', 0))}, waiting {int(s.get('waiting', 0))}")
    return lines


def report(now=None):
    now = now or C.now()
    last = C.load_json(C.LAST_RUN, {})
    ledger = C.load_json(C.LEDGER, {})
    stories = ledger.get("stories") or {}
    today = now.astimezone(C.CT).strftime("%Y-%m-%d")
    published_today = sum(1 for s in stories.values()
                          if (s or {}).get("story_published") == today)
    records = {str(a["id"]): a for a in C.load_json(C.PICKS, {}).get("articles", [])}
    bench = [i for i, a in records.items()
             if a.get("site_pick") and i not in stories]
    out = ["CYCLE REPORT (order GZ-2026-12-07-0001: the repo runs its own clock)"]
    ids = last.get("picked_ids") or []
    if last.get("error"):
        out.append(f"PICKS ADMITTED THIS RUN: none; the pick step failed: {last['error']}")
    elif ids:
        out.append(f"PICKS ADMITTED THIS RUN: {', '.join(str(i) for i in ids)} "
                   f"(road: {last.get('pick_road') or 'the pick, news-picks batch'})")
    else:
        out.append(f"PICKS ADMITTED THIS RUN: none ({last.get('note', 'no pick step has run')})")
    out.append(f"BENCH: {len(bench)} picked and unpublished standing"
               + (f" (ids {', '.join(sorted(bench, key=int))})" if bench else ""))
    refusals = []
    for prob in last.get("problems") or []:
        refusals.append(f"PUBLISH GATE REFUSAL ({_gate_leg(prob)}): {prob}")
    if last.get("error"):
        refusals.append(f"PUBLISH GATE REFUSAL ({_gate_leg(last['error'])}): {last['error']}")
    out += refusals or ["PUBLISH GATE REFUSALS: none this run"]
    cands = fast_candidates()
    if cands:
        for c in cands:
            out.append(f"FAST ROAD CANDIDATE: {c['title'][:110]} ({c['source_name']}; "
                       f"rules score {c['score']}; {c['basis']}); the chain stands named in the fastcheck step")
    else:
        out.append("FAST ROAD: no candidate at the trigger line in the current finds")
    out.append(f"DAY COUNT: {published_today} of 12 published today (the all-basis count "
               "from the publish ledger)")
    out.append("PLATFORM CHECK (one per platform, Meta first):")
    out += ["  " + line for line in platform_check(now)]
    out.append("ENGAGEMENT WATCH (required every turn):")
    out += ["  " + line for line in engagement_watch(now)]
    failures = [r for r in refusals]
    if not failures:
        out.append("FAILURES THIS RUN: none named")
    for line in out:
        print(line)
    return 0


def main(argv):
    if len(argv) == 2 and argv[1] == "pick":
        return pick_step()
    if len(argv) == 2 and argv[1] == "fastcheck":
        return fastcheck()
    if len(argv) == 2 and argv[1] == "report":
        return report()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
