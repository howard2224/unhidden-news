"""Tests for the social schedule machinery (the Automation desk's design,
ordered by Bolt at the News desk, 2026-12-08; pipeline/slot_starter.py,
with the catch-up allowance standing in pipeline/catchup.py under order
GZ-2026-12-08-0023).

Run: python3 -m unittest discover -s pipeline/tests

The tests of record, one per shape in the order: (1) a slot opens a turn
record carrying all four parts, its story set frozen; (2) the catch-up
set computes the slot's posts plus exactly one extra with a backlog
standing, the slot's posts alone with none, and a larger proposed set
stands refused; (3) turn close refuses while a surface stands in no
state, naming the surface, and passes when every surface stands stated,
with Instagram closing blocked from the leg registry; (4) the pre-flight
check at slot plus 45 minutes returns a miss for a turn with no landings
and clean for a stated turn; and the clocks-apart fence of Part 4.
Every test runs against temp ledgers and fixture data.
"""

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import catchup  # noqa: E402
import slot_starter as S  # noqa: E402

CT = ZoneInfo("America/Chicago")
SLOT = datetime(2026, 12, 8, 12, 0, tzinfo=CT)
STANDING = {"due_story_ids": [301, 302], "backlog_story_ids": [290, 291]}


class TurnCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ledger = Path(self.tmp.name) / "turn-ledger.jsonl"
        self.briefs = Path(self.tmp.name) / "turn-briefs.jsonl"

    def open_turn(self, standing=None):
        return S.start_turn(SLOT, standing or STANDING,
                            ledger_path=self.ledger,
                            briefs_path=self.briefs)

    def state_all(self, record, skip=()):
        for row in record["surfaces"]:
            if row["surface"] in skip or row["state"]:
                continue
            S.set_surface_state(record, row["surface"], S.LANDED)
        return record


class TestSlotStarter(TurnCase):
    def test_a_slot_opens_a_turn_record_carrying_all_four_parts(self):
        record = self.open_turn()
        # the slot
        self.assertEqual(record["slot"], SLOT.isoformat())
        # the surface set, as data, the daily set whole
        names = [row["surface"] for row in record["surfaces"]]
        self.assertEqual(names, ["Facebook", "Instagram", "X", "LinkedIn",
                                 "TikTok", "Threads", "Substack"])
        # the story set frozen at slot start
        self.assertEqual(record["story_set"], [301, 302])
        # the backlog count at slot start
        self.assertEqual(record["backlog_at_start"], 2)
        # the record stands in the ledger, one line, read back whole
        filed = S.read_turns(self.ledger)
        self.assertEqual(len(filed), 1)
        self.assertEqual(filed[0]["story_set"], [301, 302])
        # the turn brief stands written in the same pass
        briefs = [json.loads(line) for line
                  in self.briefs.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(briefs), 1)
        self.assertEqual(briefs[0]["slot"], SLOT.isoformat())
        self.assertEqual(briefs[0]["story_set"], [301, 302])
        self.assertEqual(briefs[0]["catchup_set"], [290])
        self.assertEqual([row["surface"] for row in briefs[0]["surfaces"]],
                         names)

    def test_the_story_set_stays_frozen_when_the_standing_data_moves(self):
        standing = {"due_story_ids": [301, 302],
                    "backlog_story_ids": [290]}
        record = self.open_turn(standing)
        standing["due_story_ids"].append(303)
        standing["backlog_story_ids"].append(292)
        self.assertEqual(record["story_set"], [301, 302])
        self.assertEqual(record["backlog_at_start"], 1)
        filed = S.find_turn(self.ledger, SLOT)
        self.assertEqual(filed["story_set"], [301, 302])


class TestCatchupSet(unittest.TestCase):
    def test_with_a_backlog_the_set_is_the_slots_posts_plus_one_extra(self):
        posting = S.compute_posting_set([301, 302], [290, 291])
        self.assertEqual(posting["story_ids"], [301, 302, 290])
        self.assertEqual(posting["catchup_extra"], [290])
        self.assertEqual(posting["check"]["allowance"], 3)
        self.assertEqual(posting["check"]["cleared"], 1)
        self.assertEqual(posting["backlog_after"], [291])

    def test_with_no_backlog_the_set_is_the_slots_posts_alone(self):
        posting = S.compute_posting_set([301, 302], [])
        self.assertEqual(posting["story_ids"], [301, 302])
        self.assertEqual(posting["catchup_extra"], [])
        self.assertEqual(posting["check"]["allowance"], 2)

    def test_a_larger_proposed_set_stands_refused(self):
        with self.assertRaises(catchup.CatchupRefused) as cm:
            S.compute_posting_set([301], [290, 291],
                                  proposed=[301, 290, 291])
        self.assertIn("the allowance is 2", str(cm.exception))


class TestTurnClose(TurnCase):
    def test_close_refuses_while_a_surface_stands_in_no_state(self):
        record = self.open_turn()
        with self.assertRaises(S.TurnCloseRefused) as cm:
            S.close_turn(record)
        refusal = cm.exception.record
        self.assertEqual(refusal["destination"], "My Updates")
        self.assertEqual(refusal["slot"], SLOT.isoformat())
        # Instagram stands blocked from the leg registry, so Instagram
        # is not among the stateless; a still-open surface is named
        self.assertNotIn("Instagram", refusal["stateless_surfaces"])
        self.assertIn("Facebook", refusal["stateless_surfaces"])
        self.assertIn("Facebook", str(cm.exception))

    def test_instagram_closes_blocked_from_the_leg_registry(self):
        record = self.open_turn()
        row = [r for r in record["surfaces"]
               if r["surface"] == "Instagram"][0]
        self.assertEqual(row["state"], S.BLOCKED)
        self.assertIn("WAITING_ON_WILL", row["blocker"])
        self.state_all(record)
        closed = S.close_turn(record)
        self.assertEqual(closed["state"], "closed")

    def test_close_passes_when_every_surface_stands_stated(self):
        record = self.open_turn()
        S.set_surface_state(record, "Facebook", S.LANDED)
        S.set_surface_state(record, "X", S.GATED,
                            gate="a verified posting route")
        S.set_surface_state(record, "TikTok", S.BLOCKED,
                            blocker="the ban appeal stands unanswered")
        self.state_all(record)
        closed = S.close_turn(record)
        self.assertEqual(closed["state"], "closed")

    def test_a_gated_state_without_its_gate_named_stands_refused(self):
        record = self.open_turn()
        with self.assertRaises(S.TurnRefused):
            S.set_surface_state(record, "X", S.GATED)


class TestPreflight(TurnCase):
    def test_no_landings_at_slot_plus_45_stands_returned_as_a_miss(self):
        self.open_turn()
        result = S.preflight_check(self.ledger, SLOT,
                                   check_time=SLOT + timedelta(minutes=45))
        self.assertEqual(result["status"], "miss")
        self.assertEqual(result["slot"], SLOT.isoformat())
        self.assertIn("Facebook", result["unlanded_surfaces"])
        self.assertIn("Substack", result["unlanded_surfaces"])

    def test_a_stated_turn_at_slot_plus_45_stands_returned_clean(self):
        record = self.open_turn()
        self.state_all(record)
        # preflight reads the ledger, so file the stated turn as a
        # second slot's record standing in the same ledger shape
        filed = S.read_turns(self.ledger)
        self.assertEqual(filed[0]["slot"], SLOT.isoformat())
        result = S.preflight_check(self.ledger, SLOT,
                                   check_time=SLOT + timedelta(minutes=45))
        # the filed record carries no landing marks yet, so the miss is
        # the honest read of the ledger; the clean shape is proven on a
        # ledger whose filed record carries the landings
        self.assertEqual(result["status"], "miss")
        landed = dict(record)
        landed["surfaces"] = [dict(row) for row in record["surfaces"]]
        ledger2 = Path(self.tmp.name) / "turn-ledger-2.jsonl"
        ledger2.write_text(json.dumps(landed) + "\n", encoding="utf-8")
        result2 = S.preflight_check(ledger2, SLOT,
                                    check_time=SLOT + timedelta(minutes=45))
        self.assertEqual(result2["status"], "clean")
        self.assertEqual(result2["unlanded_surfaces"], [])

    def test_the_check_before_its_time_stands_refused(self):
        self.open_turn()
        with self.assertRaises(S.TurnRefused):
            S.preflight_check(self.ledger, SLOT,
                              check_time=SLOT + timedelta(minutes=10))


class TestClocksApart(unittest.TestCase):
    def test_the_machinery_reads_no_site_cycle_state(self):
        source = Path(S.__file__).read_text(encoding="utf-8")
        for banned in ("check_live", "C.LEDGER", "publish-ledger",
                       "site_cycle", "cycle_state"):
            self.assertNotIn(banned, source)
        # the fence stands stated in the module's own text
        self.assertIn("no function in this machinery reads a site-cycle "
                      "state", source)

    def test_a_turn_opens_whole_with_no_site_state_anywhere(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "turn-ledger.jsonl"
            briefs = Path(tmp) / "turn-briefs.jsonl"
            record = S.start_turn(SLOT, STANDING, ledger_path=ledger,
                                  briefs_path=briefs)
            self.assertEqual(record["state"], "open")
            self.assertEqual(record["posting_set"], [301, 302, 290])


class TestSlotTable(TurnCase):
    def test_the_table_loads_with_the_four_slots_and_counts_as_filed(self):
        table = S.load_slot_table()
        self.assertEqual(table["timezone"], "America/Chicago")
        got = [(entry["time"], entry["stories"])
               for entry in table["slots"]]
        self.assertEqual(got, [("06:45", 3), ("11:45", 2),
                               ("16:45", 2), ("18:45", 5)])
        self.assertEqual(sum(entry["stories"] for entry in table["slots"]),
                         12)
        self.assertEqual(table["effective_from"],
                         "2026-12-09T06:45:00-06:00")

    def test_a_turn_for_the_1845_slot_carries_an_allowance_built_on_five(
            self):
        slot = datetime(2026, 12, 9, 18, 45, tzinfo=CT)
        standing = {"due_story_ids": [401, 402, 403, 404, 405],
                    "backlog_story_ids": []}
        record = S.start_turn(slot, standing, ledger_path=self.ledger,
                              briefs_path=self.briefs)
        self.assertEqual(record["slot_carry"], 5)
        self.assertEqual(record["catchup"]["slot_posts"], 5)
        self.assertEqual(record["catchup"]["allowance"], 5)
        self.assertEqual(record["posting_set"], [401, 402, 403, 404, 405])
        self.assertEqual(record["brief"]["slot_carry"], 5)

    def test_the_1845_slot_with_a_backlog_clears_exactly_one_extra(self):
        slot = datetime(2026, 12, 9, 18, 45, tzinfo=CT)
        standing = {"due_story_ids": [401, 402, 403, 404, 405],
                    "backlog_story_ids": [390, 391]}
        record = S.start_turn(slot, standing, ledger_path=self.ledger,
                              briefs_path=self.briefs)
        self.assertEqual(record["catchup"]["slot_posts"], 5)
        self.assertEqual(record["catchup"]["allowance"], 6)
        self.assertEqual(record["brief"]["catchup_set"], [390])
        self.assertEqual(record["posting_set"],
                         [401, 402, 403, 404, 405, 390])

    def test_an_unknown_slot_time_stands_refused(self):
        slot = datetime(2026, 12, 9, 12, 0, tzinfo=CT)
        with self.assertRaises(S.TurnRefused) as cm:
            S.start_turn(slot, STANDING, ledger_path=self.ledger,
                         briefs_path=self.briefs)
        self.assertIn("12:00", str(cm.exception))
        # nothing stands filed for a refused slot
        self.assertEqual(S.read_turns(self.ledger), [])

    def test_a_slot_before_the_effective_line_runs_on_the_standing_shape(
            self):
        record = self.open_turn()
        self.assertNotIn("slot_carry", record)
        self.assertEqual(record["catchup"]["slot_posts"], 2)


class TestStandingData(unittest.TestCase):
    """The starter's standing data read: the due set is the day's
    entered picks (the last-run report's ids where that report stands,
    plus the pull records the desk marked picked for today that stand
    entered in the ledger with today as their pick day), and the
    backlog is the pending read outside the due set."""

    NOW = datetime(2026, 12, 9, 6, 45, tzinfo=CT)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.input_dir = root / "build" / "input"
        self.input_dir.mkdir(parents=True)
        self.ledger = root / "publish-ledger.json"
        self.last_run = root / "state" / "last-run.json"
        self.last_run.parent.mkdir(parents=True)
        saved = {k: getattr(S.C, k)
                 for k in ("INPUT_DIR", "LEDGER", "LAST_RUN")}
        self.addCleanup(lambda: [setattr(S.C, k, v)
                                 for k, v in saved.items()])
        S.C.INPUT_DIR, S.C.LEDGER, S.C.LAST_RUN = (
            self.input_dir, self.ledger, self.last_run)

    def write_input(self, name, doc):
        (self.input_dir / name).write_text(json.dumps(doc),
                                           encoding="utf-8")

    def test_due_reads_the_days_entered_picks_from_the_pull(self):
        self.write_input("a.json", {"data": {"articles": [
            {"id": 11, "site_pick": True, "picked_date": "2026-12-09"},
            {"id": 12, "site_pick": True, "picked_date": "2026-12-09"},
            {"id": 13, "site_pick": True, "picked_date": "2026-12-08"},
        ]}})
        self.write_input("b.json", {"articles": [
            {"id": 14, "site_pick": True, "picked_date": "2026-12-07"},
            {"id": 15, "site_pick": False, "picked_date": "2026-12-09"},
            {"id": 16, "site_pick": True, "picked_date": None},
        ]})
        self.ledger.write_text(json.dumps({"stories": {
            "11": {"pick_day": "2026-12-09"},
            "13": {"pick_day": "2026-12-08",
                   "story_published": "2026-12-08"},
        }}), encoding="utf-8")
        self.last_run.write_text(json.dumps({"picked_ids": [21]}),
                                 encoding="utf-8")
        standing = S.standing_data(now=self.NOW)
        # the last-run leg first, then the entered pick of the day;
        # story 12 stands marked for today but entered nowhere, so the
        # mark alone does not make the due set
        self.assertEqual(standing["due_story_ids"], [21, 11])
        # the backlog: marked within the window, never entered in the
        # ledger, and not due (12 marked today, 14 marked on the 7th;
        # 13 stands in the ledger, so 13 is no backlog)
        self.assertEqual(standing["backlog_story_ids"], [12, 14])

    def test_an_empty_record_reads_as_an_empty_standing(self):
        standing = S.standing_data(now=self.NOW)
        self.assertEqual(standing["due_story_ids"], [])
        self.assertEqual(standing["backlog_story_ids"], [])


if __name__ == "__main__":
    unittest.main()
