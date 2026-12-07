"""Offline tests for pipeline/handoff.py (preflight, the handoff state, the engagement record).
Run: python3 -m unittest discover -s pipeline/tests"""

import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import common as C  # noqa: E402
import handoff as H  # noqa: E402

NOW = datetime(2026, 12, 7, 22, 10, tzinfo=timezone.utc)  # 4:10 PM Central


class Sandbox(unittest.TestCase):
    """A fake repo root and local checkouts of pipeline-state and news-picks (no network)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.state, self.picks = t / "state", t / "picks"
        self.state.mkdir()
        self.picks.mkdir()
        (t / "pipeline").mkdir()
        self.saved = {k: getattr(C, k) for k in ("ROOT", "LEDGER")}
        self.saved_env = {k: H.os.environ.get(k) for k in ("NEWS_STATE_DIR", "NEWS_PICKS_DIR")}
        C.ROOT, C.LEDGER = t, t / "publish-ledger.json"
        H.os.environ["NEWS_STATE_DIR"] = str(self.state)
        H.os.environ["NEWS_PICKS_DIR"] = str(self.picks)
        C.save_json(t / "pipeline" / "social.json", {"platforms": {
            "facebook": {"enabled": True}, "threads": {"enabled": True}, "bluesky": {"enabled": False}}})
        C.save_json(t / "pipeline" / "social-schedule.json", {"platforms": {
            "facebook": {"state": "riding"}, "threads": {"state": "riding"}}})
        C.save_json(C.LEDGER, {"stories": {"1": {"story_published": "2026-12-07"},
                                           "2": {"story_published": "2026-12-06"}}})

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(C, k, v)
        for k, v in self.saved_env.items():
            if v is None:
                H.os.environ.pop(k, None)
            else:
                H.os.environ[k] = v
        self.tmp.cleanup()

    def write(self, folder, name, doc):
        text = doc if isinstance(doc, str) else json.dumps(doc)
        (folder / name).write_text(text, encoding="utf-8")


class ReportParsing(unittest.TestCase):
    def test_reads_mode_time_result_and_failures(self):
        r = H.read_report("News pipeline: publish run at 2026-12-07T09:52:57Z\n"
                          "FAIL: no new picks batch\nRESULT: FAIL\n")
        self.assertEqual(r["mode"], "publish")
        self.assertEqual(r["at"], "2026-12-07T09:52:57Z")
        self.assertEqual(r["result"], "FAIL")
        self.assertEqual(r["failures"], ["no new picks batch"])

    def test_empty_report(self):
        self.assertEqual(H.read_report(None)["result"], None)


class Slots(unittest.TestCase):
    def test_next_and_last_pick_slot(self):
        self.assertEqual(C.iso(H.next_slot(NOW, H.PICK_SLOTS_UTC)), "2026-12-08T00:50:00Z")
        self.assertEqual(C.iso(H.last_slot(NOW, H.PICK_SLOTS_UTC)), "2026-12-07T18:50:00Z")
        late = datetime(2026, 12, 7, 23, 0, tzinfo=timezone.utc)
        self.assertEqual(C.iso(H.next_slot(late, H.PICK_SLOTS_UTC)), "2026-12-08T00:50:00Z")
        early = datetime(2026, 12, 7, 0, 10, tzinfo=timezone.utc)
        self.assertEqual(C.iso(H.next_slot(early, H.PICK_SLOTS_UTC)), "2026-12-07T00:50:00Z")


class Handoff(Sandbox):
    def test_overdue_pick_is_next(self):
        self.write(self.state, "state.json", {"last_applied_batch": "b1",
                                               "last_applied_at": "2026-12-06T15:57:19Z"})
        self.write(self.picks, "picks.json", {"batch_id": "b1"})
        self.write(self.state, "report.txt", "News pipeline: social run at 2026-12-07T14:07:00Z\nRESULT: PASS\n")
        doc = H.build_handoff(now=NOW, env={}, fetch=False)
        self.assertTrue(doc["pick"]["overdue"])
        self.assertIn("overdue", doc["next"][0]["what"])
        self.assertEqual(doc["site"]["published_today"], 1)
        ops = [b["what"] for b in doc["blocked"] if b["kind"] == "operational"]
        self.assertTrue(any("GitHub timer" in w for w in ops))

    def test_written_batch_waiting_is_not_overdue(self):
        self.write(self.state, "state.json", {"last_applied_batch": "b1",
                                               "last_applied_at": "2026-12-06T15:57:19Z"})
        self.write(self.picks, "picks.json", {"batch_id": "b2", "picked_by": "an AI"})
        doc = H.build_handoff(now=NOW, env={}, fetch=False)
        self.assertFalse(doc["pick"]["overdue"])
        self.assertTrue(doc["pick"]["batch_waiting_to_be_entered"])
        self.assertIn("b2", doc["next"][0]["what"])

    def test_recent_pick_on_schedule(self):
        self.write(self.state, "state.json", {"last_applied_batch": "b1",
                                               "last_applied_at": "2026-12-07T19:30:00Z"})
        self.write(self.picks, "picks.json", {"batch_id": "b1"})
        doc = H.build_handoff(now=NOW, env={}, fetch=False)
        self.assertFalse(doc["pick"]["overdue"])
        self.assertIn("next pick is due", doc["next"][0]["what"])

    def test_run_mode_and_status_override(self):
        doc = H.build_handoff(now=NOW, env={}, mode="publish", status=1, fetch=False)
        self.assertEqual(doc["last_run"]["mode"], "publish")
        self.assertEqual(doc["last_run"]["result"], "FAIL")

    def test_social_lanes_and_no_secret_values(self):
        env = {"FACEBOOK_PAGE_ID": "secret-page-id-value", "FACEBOOK_PAGE_TOKEN": "secret-token-value"}
        doc = H.build_handoff(now=NOW, env=env, fetch=False)
        lanes = {l["platform"]: l for l in doc["social"]}
        self.assertEqual(lanes["facebook"]["repo_road"], "ON")
        self.assertEqual(lanes["threads"]["repo_road"], "OFF")
        text = json.dumps(doc) + H.summary(doc)
        self.assertNotIn("secret-page-id-value", text)
        self.assertNotIn("secret-token-value", text)

    def test_engagement_record_then_watch_shows_today(self):
        ok, _ = H.record_engagement("page", 3, 2, 1, "tester", push=False)
        self.assertTrue(ok)
        rec = json.loads((self.state / "engagement.json").read_text())
        self.assertEqual(rec["surfaces"]["page"]["landed"], 3)
        ok, why = H.record_engagement("tiktok", 1, 1, 1, None, push=False)
        self.assertFalse(ok)

    def test_write_to_local_state_checkout(self):
        ok, why = H.write_to_state({"handoff.json": "{}\n"}, "test", push=False)
        self.assertTrue(ok)
        self.assertTrue((self.state / "handoff.json").exists())
        self.assertIn("checkout", why)


class Preflight(Sandbox):
    def test_missing_agents_md_fails_and_social_skips(self):
        ok, lines = H.preflight(env={}, fetch=False)
        self.assertFalse(ok)
        self.assertTrue(any(l.startswith("FAIL: AGENTS.md is missing") for l in lines))
        social = [l for l in lines if l.startswith("SOCIAL ")]
        self.assertTrue(social and all("SKIP" in l for l in social))
        self.assertFalse(any(l.startswith("FAIL: SOCIAL") for l in lines))

    def test_bad_json_is_named(self):
        (C.ROOT / "pipeline" / "rules.json").write_text("{not json", encoding="utf-8")
        ok, lines = H.preflight(env={}, fetch=False)
        self.assertFalse(ok)
        self.assertTrue(any("pipeline/rules.json is not valid JSON" in l for l in lines))


if __name__ == "__main__":
    unittest.main()
