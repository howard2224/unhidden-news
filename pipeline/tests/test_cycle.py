"""Offline tests for the cycle driver (pipeline/cycle.py, order GZ-2026-12-07-0001).
Run: python3 -m unittest discover -s pipeline/tests"""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import common as C  # noqa: E402
import cycle  # noqa: E402
import social  # noqa: E402

NOW = datetime(2026, 12, 6, 1, 20, tzinfo=timezone.utc)  # 7:20 PM Central, Dec 5
RULES = {"tier_weight": {"ground": 4, "investigative": 3, "primary": 3, "independent": 2},
         "hidden_weights": {"sidelined": 4, "strong_signs": ["dropped"],
                            "strong_sign_bonus": 1, "carried_by": {"1": 2, "2": 1, "3": 0},
                            "carried_everywhere": -2},
         "hidden_words": [], "signal_words": [], "routine_words": [],
         "max_age_hours": 48, "shortlist_size": 30}


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        (t / "build" / "input").mkdir(parents=True)
        (t / "pipeline").mkdir(parents=True)
        self.saved = {k: getattr(C, k) for k in ("ROOT", "STATE", "FINDS", "STATE_FILE", "LAST_RUN",
                                                 "PICKS", "INPUT_DIR", "LEDGER", "SHORTLIST",
                                                 "SHORTLIST_MD", "PICKS_DIR", "PICKS_FILE")}
        C.ROOT, C.STATE = t, t / "pipeline" / "state"
        C.FINDS, C.STATE_FILE, C.LAST_RUN = C.STATE / "finds.jsonl", C.STATE / "state.json", C.STATE / "last-run.json"
        C.PICKS, C.INPUT_DIR, C.LEDGER = t / "build/input/repo-picks.json", t / "build/input", t / "publish-ledger.json"
        C.SHORTLIST, C.SHORTLIST_MD = C.STATE / "shortlist.json", C.STATE / "shortlist.md"
        C.PICKS_DIR = t / "news-picks"
        C.PICKS_FILE = C.PICKS_DIR / "picks.json"
        C.save_json(C.ROOT / "pipeline" / "rules.json", RULES)
        C.save_json(C.ROOT / "pipeline" / "social.json",
                    {"platforms": {"facebook": {"enabled": True},
                                   "threads": {"enabled": True},
                                   "bluesky": {"enabled": True}}})
        C.save_json(C.ROOT / "pipeline" / "social-schedule.json",
                    {"platforms": {"facebook": {"state": "riding the cycle"},
                                   "threads": {"state": "riding the cycle"},
                                   "bluesky": {"state": "presence only"}}})

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(C, k, v)
        self.tmp.cleanup()


def find(**kw):
    base = {"key": "k1", "title": "A story", "source_name": "Local Paper", "status": "new",
            "tier": "ground", "source_type": "local", "text": "words", "beat": "Money & Power",
            "found_at": "2026-12-06T00:30:00Z", "published": "2026-12-06T00:00:00Z",
            "image_url": "https://example.org/a.jpg", "carried_by": 1,
            "sidelined": {"sign": "dropped", "evidence": "one outlet ran it, nobody followed"}}
    base.update(kw)
    return base


class TestFastRoad(Sandbox):
    def test_independent_sidelined_find_is_a_candidate(self):
        cands = cycle.fast_candidates([find()], RULES)
        self.assertEqual(len(cands), 1)
        self.assertGreaterEqual(cands[0]["score"], cycle.FAST_MIN_SCORE)

    def test_outlet_routine_find_is_not_a_candidate(self):
        plain = find(source_type="outlet", tier="primary", sidelined=None, carried_by=9)
        self.assertEqual(cycle.fast_candidates([plain], RULES), [])

    def test_picked_find_is_not_a_candidate(self):
        self.assertEqual(cycle.fast_candidates([find(status="picked")], RULES), [])

    def test_entered_importance_alone_names_a_candidate(self):
        # The union (Bolt's ruling on the independence build's named
        # differences, 2026-12-06): a find the desk entered at importance 8
        # or above stands in the scan even where its rules score runs
        # below the score line.
        low = find(tier="primary", sidelined=None, image_url=None,
                   published="2026-12-04T00:00:00Z", importance=9)
        cands = cycle.fast_candidates([low], RULES)
        self.assertEqual(len(cands), 1)
        self.assertLess(cands[0]["score"], cycle.FAST_MIN_SCORE)
        self.assertEqual(cands[0]["importance"], 9)
        self.assertIn("entered importance", cands[0]["basis"])

    def test_low_score_and_low_importance_is_not_a_candidate(self):
        low = find(tier="primary", sidelined=None, image_url=None,
                   published="2026-12-04T00:00:00Z", importance=5)
        self.assertEqual(cycle.fast_candidates([low], RULES), [])


class TestPickStep(Sandbox):
    def test_no_batch_fails_loudly_and_names_the_programs(self):
        C.save_json(C.SHORTLIST, {"shortlist_id": "s1", "candidates": [
            {"rank": 1, "title": "A story", "source_name": "Local Paper",
             "image_url": "https://example.org/a.jpg"}]})
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cycle.pick_step(NOW)
        out = buf.getvalue()
        self.assertEqual(rc, 1)
        self.assertIn("PICK STEP FAILED LOUDLY", out)
        self.assertIn("programs/news", out)
        self.assertIn("commentary gate", out)

    def test_a_written_batch_stands_ready(self):
        C.save_json(C.PICKS_FILE, {"batch_id": "b1", "picked_by": "test",
                                   "picks": [{"key": "k1"}]})
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cycle.pick_step(NOW)
        self.assertEqual(rc, 0)
        self.assertIn("a batch stands written", buf.getvalue())


class TestReport(Sandbox):
    def test_platform_check_names_each_state(self):
        social.save_queue([
            {"id": "bluesky-100001", "platform": "bluesky", "story_id": 100001,
             "status": "gated", "note": "the commentary gate: the record carries no Bolt's Take",
             "due": C.iso(NOW), "queued_at": C.iso(NOW)}])
        lines = cycle.platform_check(NOW)
        text = "\n".join(lines)
        self.assertIn("no adapter stands in pipeline/social.py", text)  # threads
        self.assertIn("gated, story 100001", text)  # bluesky
        self.assertIn("connector lanes", text)  # threads rides the house lanes

    def test_engagement_watch_names_not_run_and_zero_as_zero(self):
        lines = cycle.engagement_watch(NOW)
        self.assertTrue(all("NOT RUN" in line for line in lines))
        C.save_json(C.STATE / "engagement.json",
                    {"date": "2026-12-05",
                     "surfaces": {"profile": {"landed": 0, "answered": 0, "waiting": 0},
                                  "page": {"landed": 2, "answered": 2, "waiting": 0},
                                  "threads": {"landed": 1, "answered": 0, "waiting": 1}}})
        lines = cycle.engagement_watch(NOW)
        text = "\n".join(lines)
        self.assertIn("landed 0, answered 0, waiting 0", text)
        self.assertIn("landed 2, answered 2, waiting 0", text)

    def test_report_carries_the_shape_of_record(self):
        C.save_json(C.LAST_RUN, {"picked_ids": [100001], "pick_road": "the pick"})
        C.save_json(C.LEDGER, {"stories": {}})
        C.save_json(C.PICKS, {"articles": []})
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cycle.report(NOW)
        out = buf.getvalue()
        self.assertEqual(rc, 0)
        for head in ("PICKS ADMITTED THIS RUN: 100001", "BENCH:", "PUBLISH GATE REFUSALS:",
                     "DAY COUNT:", "PLATFORM CHECK", "ENGAGEMENT WATCH", "FAILURES THIS RUN:"):
            self.assertIn(head, out)


if __name__ == "__main__":
    unittest.main()
