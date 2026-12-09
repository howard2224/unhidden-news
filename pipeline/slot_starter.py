"""The social schedule machinery (the Automation desk's design, ordered by
Bolt at the News desk, 2026-12-08; built in the family of the coded gates of
order GZ-2026-12-08-0009, beside catchup.py).

The fix, in four parts, as one machinery set:

  Part 1, the slot starter. On the shared six-hour clock, at each slot the
  starter opens a turn record in the turn ledger, carrying the slot, the
  surface set (Part 3's data), the story set frozen at slot start, and the
  backlog count at slot start. The starter writes the turn brief for the
  running desk in the same pass. The story set is read once, at slot start,
  from the pipeline's standing data handed to the starter; nothing in the
  turn re-reads the standing data later, so a change after slot start never
  moves a running turn's set.

  Part 2, the catch-up set in code. The turn's posting set is computed here,
  from the frozen set and the backlog, under order GZ-2026-12-08-0023: the
  slot's own posts plus exactly one extra drawn from the backlog when a
  backlog stands. The allowance itself stands in one place, catchup.py's
  check_turn; this module calls that check and never restates the rule, so
  the set computation and the standing check cannot disagree.

  Part 3, the surface set as data. The turn record carries the daily surface
  set as data (pipeline/surfaces.json). Each surface owes one required end
  state at turn close: landed; gated, with the gate named; or blocked, with
  the blocker fired and named. close_turn refuses to close a turn while any
  surface stands in no state, and the refusal names every stateless surface.
  The refusal is a record, and the record names My Updates as its
  destination, where the running desk sends the refusal. Instagram's end
  state reads from the pre-flight leg registry (pipeline/leg-registry.json):
  a leg standing WAITING_ON_WILL sets its surface blocked with the blocker
  fired, at slot start, never skipped and never silent.

  Part 4, the clocks apart. The slot starter is the social turn's only
  trigger. THE FENCE: no function in this machinery reads a site-cycle state
  as a gate for a social step. The machinery's whole input set is the slot
  clock, the standing data handed to the starter, the turn ledger, the
  surface set, and the leg registry, and nothing else. The social turn never
  waits on the site cycle, and the site cycle never waits on the social
  turn. preflight_check reads the turn ledger at slot plus 45 minutes: a
  slot carrying a turn record and no landing marks stands returned as a
  miss, naming the slot and the surfaces standing in no landed state.

  The slot table (pipeline/slot-schedule.json, the News desk's table of
  2026-12-08) names the day's slots by their Central times and the story
  count each slot carries. The table takes effect from its own effective
  line: a slot standing at or after that line must stand in the table,
  and the slot's own post count in the catch-up computation is the
  table's carry count for that slot. A slot before the line runs on the
  standing shape, the frozen set's own count. A slot time the table does
  not name, at or after the line, stands refused.

Stdlib only. The starter's clock wiring (a cron or timer calling
start_turn at each slot) is not part of this machinery and stands as a
later step.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

import catchup
import common as C

PIPE = Path(__file__).resolve().parent
SURFACES_FILE = PIPE / "surfaces.json"
SCHEDULE_FILE = PIPE / "slot-schedule.json"
LEG_REGISTRY_FILE = PIPE / "leg-registry.json"
TURN_LEDGER = C.STATE / "turn-ledger.jsonl"
TURN_BRIEFS = C.STATE / "turn-briefs.jsonl"

LANDED = "landed"
GATED = "gated"
BLOCKED = "blocked"
END_STATES = (LANDED, GATED, BLOCKED)
REPORT_DESTINATION = "My Updates"
PREFLIGHT_MINUTES = 45


class TurnRefused(RuntimeError):
    """A turn record, a posting set, or a turn close that the machinery
    refuses. The refusal is never softened, and where the refusal is a
    report, the refusal carries its record on the exception as .record."""


class TurnCloseRefused(TurnRefused):
    """A turn close refused because a surface stands in no state. The
    refusal record names My Updates as its destination."""

    def __init__(self, record):
        self.record = record
        names = ", ".join(record["stateless_surfaces"])
        super().__init__(
            f"the turn for slot {record['slot']} cannot close: "
            f"{len(record['stateless_surfaces'])} surface(s) stand in no "
            f"state ({names}); every surface owes an end state at turn "
            f"close: landed, gated with the gate named, or blocked with "
            f"the blocker fired")


def _slot_text(slot):
    if hasattr(slot, "isoformat"):
        return slot.isoformat()
    return str(slot)


def load_surface_set(path=None):
    """The daily surface set as data, from pipeline/surfaces.json: one
    entry per surface, in the set's own order, each carrying what the
    surface carries in a turn."""
    doc = C.load_json(path or SURFACES_FILE, {})
    surfaces = doc.get("surfaces") or []
    if not surfaces:
        raise TurnRefused(
            "the surface set stands empty: the daily set of record names "
            "no surfaces, so no turn can open against it")
    return surfaces


def load_leg_registry(path=None):
    """The pre-flight leg registry as data, from
    pipeline/leg-registry.json: one entry per leg, each carrying its
    surface, its leg, its state, and its blocker text when a blocker
    stands."""
    doc = C.load_json(path or LEG_REGISTRY_FILE, {})
    return doc.get("legs") or []


def load_slot_table(path=None):
    """The slot table as data, from pipeline/slot-schedule.json: the
    day's slots by their Central times, the story count each slot
    carries, and the table's effective line. The starter reads a slot's
    carry count from this table and from nowhere else."""
    doc = C.load_json(path or SCHEDULE_FILE, {})
    slots = doc.get("slots") or []
    if not slots:
        raise TurnRefused(
            "the slot table stands empty: the table of record names no "
            "slots, so no slot can take its carry count from it")
    return doc


def _slot_entry(table, slot):
    """The table entry standing for one slot, matched on the slot's
    Central time, or None when the table names no such time."""
    if slot.tzinfo:
        local = slot.astimezone(C.CT)
    else:
        local = slot.replace(tzinfo=C.CT)
    text = local.strftime("%H:%M")
    for entry in table.get("slots") or []:
        if entry.get("time") == text:
            return entry
    return None


def _table_carry(table, slot):
    """The carry count the table gives one slot, or None when the table
    does not govern the slot. The table governs a slot standing at or
    after the table's effective line; a governed slot the table does
    not name stands refused. A slot before the line, and a slot handed
    in as plain text, run on the standing shape and return None."""
    if not isinstance(slot, datetime):
        return None
    aware = slot if slot.tzinfo else slot.replace(tzinfo=C.CT)
    effective_text = table.get("effective_from")
    if effective_text:
        try:
            effective = datetime.fromisoformat(effective_text)
        except ValueError:
            effective = None
        if effective is not None and aware < effective:
            return None
    entry = _slot_entry(table, slot)
    if entry is None:
        named = ", ".join(entry.get("time", "")
                          for entry in table.get("slots") or [])
        raise TurnRefused(
            f"the slot {_slot_text(slot)} stands in no slot of the "
            f"table of record: the table names {named} Central, and a "
            f"slot the table does not name cannot open a turn on the "
            f"table's clock")
    return int(entry["stories"])


def standing_data(now=None):
    """The pipeline's own standing data, read once at slot start: the
    story ids standing due (the day's entered picks) and the story ids
    standing in the backlog (earlier picks that never reached the
    publish ledger, the shape pending.py already reads). The due set
    stands on two legs, both read at slot start: the last-run report's
    picked ids, where that report stands, and the day's entered picks
    as pending.py reads them from the story record and the publish
    ledger (the pull records the desk marked picked for today, entered
    with today as their pick day). The starter takes this dict, or
    any dict of the same shape, so tests drive the starter without a live
    clock or live files."""
    now = now or C.now()
    due = [int(i) for i in
           C.load_json(C.LAST_RUN, {}).get("picked_ids") or []]
    import pending
    for sid in pending.entered_picks(now):
        if sid not in due:
            due.append(sid)
    backlog = [i for i in pending.pending(now) if i not in due]
    return {"due_story_ids": due, "backlog_story_ids": backlog}


def compute_posting_set(story_set, backlog_ids, proposed=None,
                        slot_posts=None):
    """Part 2: the turn's posting set, computed in code from the frozen
    story set and the backlog. The set is the slot's own posts plus
    exactly one extra drawn from the backlog when a backlog stands, and
    the slot's own posts alone when none stands. The slot's own post
    count in the catch-up computation is slot_posts when a count stands
    handed in (the slot table's carry count for the slot), and the
    frozen set's own length when none stands handed in, the standing
    shape. A proposed set stands
    checked through catchup.check_turn, the one place the allowance rule
    lives: a proposed set larger than the allowance raises
    catchup.CatchupRefused. Returns the posting record, carrying the
    posting story ids in order (the frozen set first, the catch-up extra
    last) and the catch-up check's own record."""
    frozen = list(story_set)
    backlog = list(backlog_ids)
    if slot_posts is None:
        slot_posts = len(frozen)
    wanted = list(proposed) if proposed is not None else None
    proposed_count = len(wanted) if wanted is not None else None
    if wanted is None:
        proposed_count = slot_posts + (1 if backlog else 0)
    check = catchup.check_turn(slot_posts=slot_posts,
                               backlog=len(backlog),
                               proposed=proposed_count)
    if wanted is None:
        posting = frozen + backlog[:check["cleared"]]
    else:
        posting = wanted
    return {"story_ids": posting,
            "catchup_extra": posting[len(frozen):],
            "check": check,
            "backlog_after": backlog[check["cleared"]:]}


def _surface_rows(surface_set, legs):
    """One row per surface for the turn record: the surface, what the
    surface carries, the end states the surface may close in, and the
    surface's state, which starts in no state. A leg standing
    WAITING_ON_WILL in the registry sets its surface blocked at once,
    with the blocker fired from the registry's own text."""
    rows = []
    for entry in surface_set:
        row = {"surface": entry["name"],
               "carries": entry.get("carries", ""),
               "required_end_states": list(END_STATES),
               "state": None,
               "gate": None,
               "blocker": None}
        for leg in legs:
            if (leg.get("surface") == entry["name"]
                    and leg.get("state") == "WAITING_ON_WILL"):
                row["state"] = BLOCKED
                row["blocker"] = leg.get("blocker") or (
                    f"the {entry['name']} {leg.get('leg', '')} leg stands "
                    f"WAITING_ON_WILL")
        rows.append(row)
    return rows


def _append_line(path, record):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_turns(ledger_path=None):
    """Every turn record standing in the turn ledger, in file order."""
    path = Path(ledger_path or TURN_LEDGER)
    turns = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    turns.append(json.loads(line))
                except ValueError:
                    continue
    return turns


def find_turn(ledger_path, slot):
    """The turn record standing for one slot, or None."""
    text = _slot_text(slot)
    for turn in read_turns(ledger_path):
        if turn.get("slot") == text:
            return turn
    return None


def start_turn(slot, standing, ledger_path=None, briefs_path=None,
               surfaces_path=None, legs_path=None, schedule_path=None):
    """Part 1: the slot starter. Opens the turn record for one slot and
    writes the turn brief in the same pass. The story set freezes here:
    the ids are copied out of the standing data handed in, and the turn
    never reads the standing data again. The slot's carry count stands
    read from the slot table: a slot the table governs but does not
    name stands refused, and a governed slot's carry count stands as
    the slot's own post count in the catch-up computation. Returns the
    turn record as filed."""
    if not isinstance(standing, dict) \
            or "due_story_ids" not in standing \
            or "backlog_story_ids" not in standing:
        raise TurnRefused(
            "the starter cannot open a turn: the standing data handed in "
            "carries no due_story_ids and backlog_story_ids; the frozen "
            "set and the backlog count are read from the standing data "
            "at slot start and from nowhere else")
    frozen = [int(i) for i in standing["due_story_ids"]]
    backlog_ids = [int(i) for i in standing["backlog_story_ids"]]
    surface_set = load_surface_set(surfaces_path)
    legs = load_leg_registry(legs_path)
    carry = _table_carry(load_slot_table(schedule_path), slot)
    posting = compute_posting_set(frozen, backlog_ids, slot_posts=carry)
    surfaces = _surface_rows(surface_set, legs)
    slot_text = _slot_text(slot)
    brief = {"kind": "turn_brief",
             "slot": slot_text,
             "story_set": list(frozen),
             "catchup_set": list(posting["catchup_extra"]),
             "posting_set": list(posting["story_ids"]),
             "backlog_at_start": len(backlog_ids),
             "surfaces": [{"surface": row["surface"],
                           "required_end_states":
                               row["required_end_states"],
                           "state_at_start": row["state"],
                           "blocker": row["blocker"]}
                          for row in surfaces]}
    record = {"kind": "social_turn",
              "slot": slot_text,
              "state": "open",
              "story_set": list(frozen),
              "backlog_at_start": len(backlog_ids),
              "backlog_ids": list(backlog_ids),
              "posting_set": list(posting["story_ids"]),
              "catchup": posting["check"],
              "surfaces": surfaces,
              "brief": brief}
    if carry is not None:
        brief["slot_carry"] = carry
        record["slot_carry"] = carry
    _append_line(ledger_path or TURN_LEDGER, record)
    _append_line(briefs_path or TURN_BRIEFS, brief)
    return record


def set_surface_state(record, surface, state, gate=None, blocker=None):
    """Stands one surface in its end state on the turn record. A gated
    state stands refused without its gate named, and a blocked state
    stands refused without its blocker named, so no surface can close
    silent. Returns the surface's row."""
    if state not in END_STATES:
        raise TurnRefused(
            f"the surface {surface} cannot stand in state {state!r}: an "
            f"end state is one of landed, gated with the gate named, or "
            f"blocked with the blocker fired")
    if state == GATED and not gate:
        raise TurnRefused(
            f"the surface {surface} cannot stand gated with no gate "
            f"named: a gated surface names its gate")
    if state == BLOCKED and not blocker:
        raise TurnRefused(
            f"the surface {surface} cannot stand blocked with no blocker "
            f"named: a blocked surface fires its blocker, named")
    for row in record.get("surfaces") or []:
        if row.get("surface") == surface:
            row["state"] = state
            row["gate"] = gate
            row["blocker"] = blocker
            return row
    raise TurnRefused(
        f"the turn carries no surface named {surface}: a state can only "
        f"stand on a surface in the turn's own set")


def close_turn(record):
    """Part 3: the turn-close check. Refuses, with a TurnCloseRefused
    carrying the refusal record, while any surface stands in no state;
    the refusal names every stateless surface and names My Updates as
    its destination. When every surface stands landed, gated with its
    gate named, or blocked with its blocker named, the turn closes and
    the closed record stands returned."""
    stateless = [row["surface"] for row in record.get("surfaces") or []
                 if not row.get("state")]
    if stateless:
        refusal = {"kind": "turn_close_refusal",
                   "destination": REPORT_DESTINATION,
                   "slot": record.get("slot"),
                   "stateless_surfaces": stateless,
                   "reason": "every surface owes an end state at turn "
                             "close: landed, gated with the gate named, "
                             "or blocked with the blocker fired"}
        raise TurnCloseRefused(refusal)
    for row in record.get("surfaces") or []:
        if row["state"] == GATED and not row.get("gate"):
            raise TurnRefused(
                f"the turn cannot close: the surface {row['surface']} "
                f"stands gated with no gate named")
        if row["state"] == BLOCKED and not row.get("blocker"):
            raise TurnRefused(
                f"the turn cannot close: the surface {row['surface']} "
                f"stands blocked with no blocker named")
    record["state"] = "closed"
    return record


def preflight_check(ledger_path, slot, check_time=None):
    """Part 4: the pre-flight check, read at slot plus 45 minutes. A
    slot carrying a turn record and no landing marks stands returned as
    a miss, naming the slot and the surfaces standing in no landed state;
    a turn whose surfaces stand landed or otherwise stated stands
    returned clean. A slot carrying no turn record at all stands
    returned as a miss of its own shape, naming the missing record."""
    if check_time is not None and hasattr(slot, "isoformat"):
        due_at = slot + timedelta(minutes=PREFLIGHT_MINUTES)
        if check_time < due_at:
            raise TurnRefused(
                f"the pre-flight check for slot {_slot_text(slot)} "
                f"stands before its time: the check reads at slot plus "
                f"{PREFLIGHT_MINUTES} minutes ({due_at.isoformat()}), "
                f"and the time handed in is "
                f"{check_time.isoformat()}")
    record = find_turn(ledger_path, slot)
    if record is None:
        return {"status": "miss",
                "slot": _slot_text(slot),
                "missing": "turn record",
                "unlanded_surfaces": [],
                "reason": "no turn record stands in the ledger for this "
                          "slot; the slot starter never opened the turn"}
    landed = [row["surface"] for row in record.get("surfaces") or []
              if row.get("state") == LANDED]
    unlanded = [row["surface"] for row in record.get("surfaces") or []
                if row.get("state") != LANDED]
    stateless = [row["surface"] for row in record.get("surfaces") or []
                 if not row.get("state")]
    if not landed:
        return {"status": "miss",
                "slot": record.get("slot"),
                "unlanded_surfaces": unlanded,
                "reason": "the turn record stands with no landing marks "
                          "at slot plus 45 minutes"}
    if stateless:
        return {"status": "miss",
                "slot": record.get("slot"),
                "unlanded_surfaces": stateless,
                "reason": "surfaces stand in no state at slot plus 45 "
                          "minutes, named here"}
    return {"status": "clean",
            "slot": record.get("slot"),
            "landed_surfaces": landed,
            "unlanded_surfaces": []}
