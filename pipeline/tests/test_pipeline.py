"""Offline tests for the repo news pipeline. Run: python3 -m unittest discover -s pipeline/tests"""

import json
import os
import sys
import tempfile
import types
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import common as C  # noqa: E402
import pick  # noqa: E402
import scout  # noqa: E402
import check_live  # noqa: E402
import pending  # noqa: E402

RSS = b"""<?xml version="1.0"?><rss><channel>
<item><title>Agency fines lender over hidden fees</title><link>https://example.org/a?utm_source=x</link>
<description>&lt;p&gt;The regulator found the lender hid fees.&lt;/p&gt;</description>
<pubDate>Sat, 05 Dec 2026 20:00:00 +0000</pubDate>
<enclosure url="https://example.org/a.jpg" type="image/jpeg"/></item>
<item><title>Old item</title><link>https://example.org/old</link><pubDate>Mon, 01 Jan 2024 00:00:00 +0000</pubDate></item>
</channel></rss>"""
FEED = {"name": "Example Regulator", "url": "https://example.org/feed", "beat": "Money & Power",
        "tier": "primary", "source_type": "outlet"}
NOW = datetime(2026, 12, 6, 1, 20, tzinfo=timezone.utc)  # 7:20 PM Central, Dec 5


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        (t / "build" / "input").mkdir(parents=True)
        self.saved = {k: getattr(C, k) for k in ("ROOT", "STATE", "FINDS", "STATE_FILE", "LAST_RUN", "PICKS",
                                                 "INPUT_DIR", "LEDGER")}
        C.ROOT, C.STATE = t, t / "pipeline" / "state"
        C.FINDS, C.STATE_FILE, C.LAST_RUN = C.STATE / "finds.jsonl", C.STATE / "state.json", C.STATE / "last-run.json"
        C.PICKS, C.INPUT_DIR, C.LEDGER = t / "build/input/repo-picks.json", t / "build/input", t / "publish-ledger.json"
        self.key = os.environ.pop("ANTHROPIC_API_KEY", None)

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(C, k, v)
        if self.key is not None:
            os.environ["ANTHROPIC_API_KEY"] = self.key
        self.tmp.cleanup()


def fake_client(answer):
    class Client:
        class beta:
            class messages:
                @staticmethod
                def create(**kw):
                    Client.kwargs = kw
                    return types.SimpleNamespace(stop_reason="end_turn",
                                                 content=[types.SimpleNamespace(type="text", text=json.dumps(answer))])
    return Client()


class TestScout(Sandbox):
    def test_parse_feed_reads_items_and_photo(self):
        finds = scout.parse_feed(RSS, FEED)
        self.assertEqual(finds[0]["title"], "Agency fines lender over hidden fees")
        self.assertEqual(finds[0]["image_url"], "https://example.org/a.jpg")
        self.assertEqual(finds[0]["tier"], "primary")
        self.assertNotIn("<p>", finds[0]["text"])
        self.assertEqual(finds[0]["key"], C.key_for("https://example.org/a"))


class TestPick(Sandbox):
    def test_allowance_follows_run_shares_and_cap(self):
        rules = {"daily_cap": 12, "run_share": {"overnight": 2, "day": [4, 3, 3]}}
        self.assertEqual(pick.allowance(NOW, rules, {})[0], 3)  # 7:20 PM run
        ledger = {"stories": {str(i): {"story_published": "2026-12-05"} for i in range(11)}}
        self.assertEqual(pick.allowance(NOW, rules, ledger)[0], 1)

    def test_no_key_fails_loudly(self):
        with self.assertRaises(RuntimeError) as err:
            pick.ai_pick([{"key": "k", "image_url": None, "title": "t", "text": "", "source_name": "s",
                           "tier": "primary", "beat": "Money & Power"}], 1, {})
        self.assertIn("ANTHROPIC_API_KEY", str(err.exception))

    def test_run_enters_complete_record_marked_picked(self):
        f = dict(scout.parse_feed(RSS, FEED)[0], found_at=C.iso(NOW), status="new")
        C.save_finds([f])
        answer = {"picks": [{"key": f["key"], "headline": "Lender fined — hidden fees", "summary": "A regulator fined a lender.",
                             "beat": "Money & Power", "importance": 8, "why": "primary", "image_fits": True,
                             "image_note": "photo of the lender"}], "passed_over": ""}
        client = fake_client(answer)
        code, report = pick.run(now=NOW, client=client, fetcher=lambda *a, **k: (b"", "text/html"))
        self.assertEqual(code, 0)
        self.assertEqual(report["picked_ids"], [C.FIRST_REPO_ID])
        self.assertEqual(client.kwargs["model"], "claude-opus-5-5")
        art = json.loads(C.PICKS.read_text())["articles"][0]
        self.assertTrue(art["site_pick"])
        self.assertEqual(art["mark"], "Proven")
        self.assertNotIn("—", art["headline"])
        for field in ("summary", "covered_by", "missed_groups", "source_url", "verification_note"):
            self.assertTrue(art[field], field)
        self.assertEqual(art["image_url"], "https://example.org/a.jpg")
        self.assertEqual(C.load_finds()[0]["status"], "picked")
        self.assertEqual(pending.pending(NOW), [C.FIRST_REPO_ID])

    def test_no_finds_fails_loudly(self):
        code, report = pick.run(now=NOW, client=fake_client({"picks": [], "passed_over": ""}))
        self.assertEqual(code, 1)
        self.assertIn("no new scout finds", report["error"])


class TestCheckLive(Sandbox):
    def test_missing_story_and_image_fail(self):
        C.save_json(C.PICKS, {"articles": [{"id": 100001, "headline": "Lender fined over hidden fees"}]})
        C.save_json(C.ROOT / "slug-registry.json", {"100001": "100001-lender-fined"})

        def fetcher(url, timeout=20, limit=0):
            if "/articles/" in url:
                return b'<meta property="og:image" content="/assets/cards/card-100001.png">', "text/html"
            if url.endswith(".png"):
                return b"not a picture", "text/html"
            return b"<html>front page without it</html>", "text/html"

        problems = check_live.check({"picked_ids": [100001]}, fetcher=fetcher, wait_s=0, sleep=lambda s: None)
        self.assertTrue(any("not on the live front page" in p for p in problems))
        self.assertTrue(any("image fails" in p for p in problems))

    def test_pick_failure_is_a_check_failure(self):
        self.assertTrue(check_live.check({"error": "the AI pick step was skipped"}))


if __name__ == "__main__":
    unittest.main()
