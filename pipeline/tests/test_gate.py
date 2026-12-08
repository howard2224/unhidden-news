"""Offline tests for pipeline/gate.py: the gate check before publishing and social posting fails
closed, and only a ROUTED order from an allowed runner (clients kali and devi) opens it. No network.
Run: python3 -m unittest discover -s pipeline/tests"""

import json
import os
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import gate as G  # noqa: E402

ROUTED = {"order_id": "GZ-2026-12-07-0001", "status": "ROUTED", "route_line": 124, "row_sha256": "b" * 64,
          "client": "kali", "sender": "Kali", "held_question": None, "stopped": False,
          "programs": ["intake_any_order"], "skills": ["intake_any_order"],
          "jobs": [{"client_ok": ["send_or_post"]}]}


class GateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = os.environ.get("NEWS_STATE_DIR")
        os.environ["NEWS_STATE_DIR"] = self.tmp.name

    def tearDown(self):
        if self.old is None:
            os.environ.pop("NEWS_STATE_DIR", None)
        else:
            os.environ["NEWS_STATE_DIR"] = self.old
        self.tmp.cleanup()

    def opened(self, answer, run="scout-1"):
        return G.open_order("scout", run, env={"GZ_GATE_CREDENTIAL": "x"}, caller=lambda *a: dict(answer))

    def test_routed_order_of_the_runner_opens_both_steps(self):
        rec = self.opened(ROUTED)
        self.assertEqual(rec["client_ok"], ["send_or_post"])
        for step in ("publish", "social"):
            ok, why = G.allow(step, "scout-1")
            self.assertTrue(ok, why)
            self.assertIn("GZ-2026-12-07-0001", why)

    def test_held_refused_stopped_close(self):
        for status in ("HELD", "STOPPED", "REFUSED"):
            self.opened(dict(ROUTED, status=status))
            self.assertFalse(G.allow("publish", "scout-1")[0], status)

    def test_unreachable_gate_closes(self):
        def boom(*a):
            raise G.GateError("the gate cannot be reached (URLError)")
        rec = G.open_order("social", "s-1", env={"GZ_GATE_CREDENTIAL": "x"}, caller=boom)
        self.assertEqual(rec["status"], "UNREACHABLE")
        ok, why = G.allow("social", "s-1")
        self.assertFalse(ok)
        self.assertIn("UNREACHABLE", why)

    def test_no_order_or_another_run_closes(self):
        self.assertFalse(G.allow("publish", "scout-1")[0])
        self.opened(ROUTED, run="scout-1")
        self.assertFalse(G.allow("publish", "scout-2")[0])
        self.assertFalse(G.allow("publish", "")[0])

    def test_devi_is_an_allowed_runner(self):
        # Order GZ-2026-12-08-0027: Devi (gate client "devi") takes over Unhidden News beside Kali.
        self.opened(dict(ROUTED, client="devi", sender="@followyourwill:go.followyourwill.com"))
        ok, why = G.allow("publish", "scout-1")
        self.assertTrue(ok, why)

    def test_kali_is_still_an_allowed_runner(self):
        self.opened(ROUTED)
        self.assertTrue(G.allow("social", "scout-1")[0])

    def test_another_client_is_not_a_runner(self):
        self.opened(dict(ROUTED, client="muse", sender="@followyourwill:go.followyourwill.com"))
        ok, why = G.allow("publish", "scout-1")
        self.assertFalse(ok)
        self.assertIn("not an allowed runner", why)

    def test_right_client_wrong_sender_is_not_a_runner(self):
        self.opened(dict(ROUTED, client="devi", sender="Someone Else"))
        self.assertFalse(G.allow("publish", "scout-1")[0])

    def test_missing_ledger_line_closes(self):
        self.opened(dict(ROUTED, route_line=None))
        self.assertFalse(G.allow("publish", "scout-1")[0])

    def test_stale_order_closes(self):
        self.opened(ROUTED)
        later = G.now() + G.RUN_MAX_AGE + timedelta(minutes=1)
        self.assertFalse(G.allow("publish", "scout-1", at=later)[0])

    def test_unknown_step_closes(self):
        self.opened(ROUTED)
        self.assertFalse(G.allow("delete", "scout-1")[0])

    def test_close_appends_the_record(self):
        self.opened(ROUTED)
        G.note_step("publish", True, "ok", "scout-1")
        G.note_step("publish", False, "another run's check", "scout-2")
        row = G.close("scout", "0", "scout-1")
        self.assertEqual((row["result"], row["order_id"], row["client"]), ("PASS", "GZ-2026-12-07-0001", "kali"))
        lines = (Path(self.tmp.name) / "gate" / "runs.jsonl").read_text().splitlines()
        self.assertEqual(json.loads(lines[-1])["gated_steps"]["publish"]["allowed"], True)
        self.assertEqual(G.close("scout", "1", "other")["gate_status"], "NOT OPENED")

    def test_primer_needs_roster_and_rules(self):
        with self.assertRaises(G.GateError):
            G.fetch_primer(env={}, caller=lambda *a: {"found": True, "primer": "no roster"})
        meta = G.fetch_primer(env={}, caller=lambda *a: {"found": True, "words": 9,
                              "primer": "# P\n## Roster\nx\n## House rules\ny"})
        self.assertEqual(meta["words"], 9)
        self.assertTrue((Path(self.tmp.name) / "gate" / "primer.md").exists())

    def test_order_words_are_real_work_and_name_the_runner(self):
        w = G.order_words("publish", "publish-1")
        self.assertTrue(w.startswith("REAL WORK"))
        self.assertIn("gate client kali", w)
        self.assertNotIn("test", w.replace("not a test", ""))

    def test_clear_text_gate_url_refused(self):
        with self.assertRaises(G.GateError):
            G.gate_url({"GZ_GATE_URL": "http://example.com/mcp"})

    def test_no_credential_never_calls(self):
        with self.assertRaises(G.GateError):
            G.call("gate_zero_primer", {}, env={"GZ_GATE_CREDENTIAL_FILE": "/nonexistent"})


if __name__ == "__main__":
    unittest.main()
