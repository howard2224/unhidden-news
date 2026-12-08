"""Offline tests for the repo news pipeline. Run: python3 -m unittest discover -s pipeline/tests"""

import json
import os
import sys
import tempfile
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
<description>&lt;p&gt;The regulator found the lender quietly hid fees, documents show.&lt;/p&gt;</description>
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
                                                 "INPUT_DIR", "LEDGER", "SHORTLIST", "SHORTLIST_MD",
                                                 "PICKS_DIR", "PICKS_FILE")}
        C.ROOT, C.STATE = t, t / "pipeline" / "state"
        C.FINDS, C.STATE_FILE, C.LAST_RUN = C.STATE / "finds.jsonl", C.STATE / "state.json", C.STATE / "last-run.json"
        C.PICKS, C.INPUT_DIR, C.LEDGER = t / "build/input/repo-picks.json", t / "build/input", t / "publish-ledger.json"
        C.SHORTLIST, C.SHORTLIST_MD = C.STATE / "shortlist.json", C.STATE / "shortlist.md"
        C.PICKS_DIR = t / "news-picks"
        C.PICKS_FILE = C.PICKS_DIR / "picks.json"

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(C, k, v)
        self.tmp.cleanup()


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

    def _find(self):
        f = dict(scout.parse_feed(RSS, FEED)[0], found_at=C.iso(NOW), status="new")
        C.save_finds([f])
        return f

    TAKE = ("The receipts line up plain: the regulator's own release names the hidden fees. "
            "The lender benefited while borrowers paid. Who pays when the fees stay hidden?")
    LONG_SUMMARY = (
        "A regulator fined a lender after finding the lender hid fees from borrowers in its loan papers. "
        "The agency said the fees were charged on many loans over several years and were never plainly told to the people who paid them. "
        "The lender agreed to pay the fine and to change how it shows its charges, the release said.")

    def _batch(self, key, batch_id="2026-12-06T00:50Z", **extra):
        pick_ = {"key": key, "headline": "Lender fined — hidden fees", "summary": "A regulator fined a lender.",
                 "take": self.TAKE,
                 "beat": "Money & Power", "importance": 8, "why": "primary", "image_fits": True,
                 "image_note": "photo of the lender"}
        pick_.update(extra)
        pick_.setdefault("so_what", "Borrowers paid hidden fees for years, and the fine shows lenders who hide charges get caught.")
        C.save_json(C.PICKS_FILE, {"batch_id": batch_id, "picked_at": "2026-12-06T00:50:00Z",
                                   "picked_by": "test AI", "shortlist_id": "x", "picks": [pick_], "passed_over": "",
                                   "selection": []})

    def _entered(self):
        doc = C.load_json(C.PICKS, {"articles": []})
        return doc.get("articles", [])

    def test_shortlist_uses_rules_only_and_writes_both_files(self):
        f = self._find()
        code, doc = pick.make_shortlist(now=NOW, fetcher=lambda *a, **k: (b"", "text/html"))
        self.assertEqual(code, 0)
        self.assertEqual([c["key"] for c in doc["candidates"]], [f["key"]])
        self.assertEqual(doc["pick_count"], 12)
        self.assertEqual(json.loads(C.SHORTLIST.read_text())["shortlist_id"], doc["shortlist_id"])
        md = C.SHORTLIST_MD.read_text()
        self.assertIn(f["key"], md)
        self.assertIn("PICKS.md", md)
        self.assertEqual(C.load_finds()[0]["status"], "new")  # the shortlist marks nothing

    def test_apply_enters_complete_record_marked_picked(self):
        f = self._find()
        self._batch(f["key"], summary=self.LONG_SUMMARY)
        code, report = pick.apply_picks(now=NOW, require=True)
        self.assertEqual(code, 0)
        self.assertEqual(report["picked_ids"], [C.FIRST_REPO_ID])
        art = json.loads(C.PICKS.read_text())["articles"][0]
        self.assertTrue(art["site_pick"])
        self.assertEqual(art["mark"], "Proven")
        self.assertNotIn("—", art["headline"])
        self.assertIn("test AI", art["pick_road"])
        for field in ("summary", "covered_by", "missed_groups", "source_url", "verification_note"):
            self.assertTrue(art[field], field)
        # The commentary cure: the pick's take lands as the record's commentary,
        # written by the Analyst with the pool's SEO skill applied.
        self.assertEqual(art["commentary"], self.TAKE)
        self.assertNotIn("—", art["commentary"])
        self.assertEqual(art["written_by"], "the Analyst")
        self.assertEqual(art["skills_applied"], ["skills/seo.md"])
        served = len(pick._esc(art["meta_description"]))
        self.assertTrue(150 <= served <= 160, f"meta_description served length {served}")
        self.assertTrue(self.LONG_SUMMARY.startswith(art["meta_description"].rstrip(".")))
        # The image gate's positive case: the three image fields stand.
        self.assertEqual(art["image_url"], "https://example.org/a.jpg")
        self.assertTrue(art["image_credit"])
        self.assertTrue(art["image_alt"])
        self.assertEqual(C.load_finds()[0]["status"], "picked")
        self.assertEqual(pending.pending(NOW), [C.FIRST_REPO_ID])
        # the same batch is never entered twice; a run inside 7 hours passes quietly
        code, report = pick.apply_picks(now=NOW, require=True)
        self.assertEqual(code, 0)
        self.assertEqual(report["picked_ids"], [])

    def test_publish_run_without_picks_fails_loudly(self):
        code, report = pick.apply_picks(now=NOW, require=True)
        self.assertEqual(code, 1)
        self.assertIn("PICKS.md", report["error"])
        code, report = pick.apply_picks(now=NOW, require=False)  # the hourly run only notes it
        self.assertEqual(code, 0)

    def test_bad_picks_are_refused(self):
        f = self._find()
        self._batch("not-a-key")
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 1)
        self.assertIn("no usable picks", report["error"])
        self._batch(f["key"], batch_id="b2", beat="Sports")
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 1)
        self.assertTrue(any("five beats" in p for p in report["schema_errors"]))

    def test_batch_without_a_take_is_refused_by_the_commentary_gate(self):
        f = self._find()
        for batch_id, mutate in (
                ("no-take", lambda p: p.pop("take")),
                ("empty-take", lambda p: p.update(take="  "))):
            self._batch(f["key"], batch_id=batch_id)
            doc = C.load_json(C.PICKS_FILE, {})
            mutate(doc["picks"][0])
            C.save_json(C.PICKS_FILE, doc)
            code, report = pick.apply_picks(now=NOW)
            self.assertEqual(code, 1, batch_id)
            self.assertTrue(any("commentary gate" in p and "Bolt's Take does not land" in p
                                for p in report["problems"]), (batch_id, report["problems"]))
            self.assertEqual(self._entered(), [], batch_id)
            self.assertEqual(C.load_finds()[0]["status"], "new", batch_id)

    def test_batch_without_a_standing_photograph_is_refused_by_the_image_gate(self):
        f = self._find()
        self._batch(f["key"], batch_id="no-photo-fit", image_fits=False)
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 1)
        self.assertTrue(any("image gate" in p and "cannot picture" in p
                            for p in report["problems"]), report["problems"])
        self.assertEqual(self._entered(), [])
        # A find carrying no image_url fails the same gate even with image_fits true.
        f2 = dict(f, key="k2", url="https://example.org/b", image_url=None)
        C.save_finds([f, f2])
        self._batch("k2", batch_id="no-photo-url")
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 1)
        self.assertTrue(any("image gate" in p for p in report["problems"]), report["problems"])
        self.assertEqual(self._entered(), [])

    def test_record_raises_on_empty_take_and_unpictured_pick(self):
        f = self._find()
        base = {"key": f["key"], "headline": "Lender fined", "summary": "A regulator fined a lender.",
                "take": self.TAKE, "beat": "Money & Power", "importance": 8,
                "image_fits": True, "image_note": "photo"}
        with self.assertRaises(ValueError) as ctx:
            pick.record(f, dict(base, take=""), C.FIRST_REPO_ID, NOW, {})
        self.assertIn("commentary gate", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            pick.record(f, dict(base, image_fits=False), C.FIRST_REPO_ID, NOW, {})
        self.assertIn("image gate", str(ctx.exception))

    def test_apply_takes_only_this_runs_share(self):
        f = self._find()
        self._batch(f["key"])
        ledger = {"stories": {str(i): {"story_published": "2026-12-05"} for i in range(12)}}
        C.save_json(C.LEDGER, ledger)
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 0)
        self.assertEqual(report["picked_ids"], [])
        self.assertIn("cap", report["note"])


class TestHiddenFloor(TestPick):
    """Will, 2026-12-07: a pick with no real hidden or controversial sign is not published, and
    does not use up the day's cap. Fewer than 12 a day stays fine."""

    def _routine(self, key="routine1", **kw):
        f = dict(self._find(), key=key, url="https://example.org/" + key, title="County welcomes new library hours",
                 text="The county announces new weekend library hours.", status="new")
        f.update(kw)
        return f

    def _save(self, *extra):
        C.save_finds([self._find(), *extra])

    def test_floor_is_a_number_in_rules_json_with_a_note(self):
        rules = json.loads((Path(__file__).resolve().parent.parent / "rules.json").read_text())
        floor = rules["hidden_floor"]
        self.assertGreaterEqual(floor["min_sign_points"], 1)
        self.assertIn("Will, 2026-12-07", floor["_about"])

    def test_sign_points_ignore_tier_fresh_photo_and_few_outlets(self):
        rules = json.loads((Path(__file__).resolve().parent.parent / "rules.json").read_text())
        r = self._routine(tier="ground", image_url="https://x.org/p.jpg", published=C.iso(NOW))
        parts = pick.score_parts(r, [r], rules, NOW)
        self.assertGreaterEqual(sum(parts.values()), 5)       # looks good on the ranking alone...
        self.assertEqual(pick.sign_points(parts), -2)          # ...but carries no sign, and is routine
        self.assertFalse(pick.floor_check(r, [r], rules, NOW)[0])

    def test_scout_find_with_evidence_passes_alone_but_empty_sidelined_does_not(self):
        rules = json.loads((Path(__file__).resolve().parent.parent / "rules.json").read_text())
        scout_find = self._routine(sidelined={"sign": "dropped", "evidence": "docket shows the case vanished"})
        self.assertTrue(pick.floor_check(scout_find, [scout_find], rules, NOW)[0])
        no_proof = self._routine(text="plain text", title="Plain title", sidelined={"sign": "dropped", "evidence": ""})
        ok, points, minimum, _ = pick.floor_check(no_proof, [no_proof], rules, NOW)
        self.assertFalse(ok)
        self.assertEqual(points, 0)

    def test_routine_pick_is_skipped_with_a_reason_and_nothing_is_entered(self):
        routine = self._routine()
        self._save(routine)
        self._batch(routine["key"])
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 0)                             # a quiet day is not a failure
        self.assertEqual(report["picked_ids"], [])
        self.assertEqual(self._entered(), [])
        self.assertEqual(report["below_floor"][0]["key"], routine["key"])
        self.assertIn("floor", report["below_floor"][0]["reason"])
        self.assertEqual(C.load_json(C.STATE_FILE, {})["last_applied_batch"], "2026-12-06T00:50Z")
        by_key = {f["key"]: f for f in C.load_finds()}
        self.assertEqual(by_key[routine["key"]]["status"], "new")

    def test_skipped_pick_does_not_take_a_slot_in_the_cap(self):
        routine = self._routine()
        good = self._find()
        C.save_finds([good, routine])
        mk = lambda key, head: {"key": key, "headline": head, "summary": "A regulator fined a lender.",
                                "take": self.TAKE, "beat": "Money & Power", "importance": 8, "why": "x",
                                "image_fits": True, "image_note": "photo",
                                "so_what": "Borrowers paid hidden fees, and the fine tells other lenders it gets caught."}
        C.save_json(C.PICKS_FILE, {"batch_id": "b-floor", "selection": [], "picked_at": "2026-12-06T00:50:00Z", "picked_by": "test AI",
                                   "shortlist_id": "x", "passed_over": "",
                                   "picks": [mk(routine["key"], "Routine news first"), mk(good["key"], "Real one second")]})
        # exactly one slot this run: the routine pick is first in the list but must not eat it
        C.save_json(C.LEDGER, {"stories": {str(i): {"story_published": "2026-12-05"} for i in range(11)}})
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 0)
        self.assertEqual(report["allowed"], 1)
        self.assertEqual([a["headline"] for a in self._entered()], ["Real one second"])
        self.assertEqual(len(report["below_floor"]), 1)

    def test_good_news_beat_is_exempt_and_the_picker_cannot_dodge_with_beat(self):
        gn = self._routine(key="gn", beat="Good News")
        C.save_finds([gn])
        self._batch("gn", beat="Money & Power")
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(report["below_floor"], [])
        self.assertEqual(len(self._entered()), 1)
        # a routine World find re-labelled Good News by the picker is still judged by its own beat
        C.save_finds([self._routine(key="w", beat="World & Underreported")])
        self._batch("w", batch_id="b2", beat="Good News")
        self.assertEqual(pick.apply_picks(now=NOW)[1]["below_floor"][0]["key"], "w")

    def test_floor_zero_turns_it_off(self):
        rules = json.loads((Path(__file__).resolve().parent.parent / "rules.json").read_text())
        rules["hidden_floor"]["min_sign_points"] = 0
        r = self._routine()
        self.assertTrue(pick.floor_check(r, [r], rules, NOW)[0])

    def test_shortlist_flags_candidates_below_the_floor(self):
        routine = self._routine()
        self._save(routine)
        _, doc = pick.make_shortlist(now=NOW, fetcher=lambda *a, **k: (b"", "text/html"))
        by = {c["key"]: c for c in doc["candidates"]}
        self.assertFalse(by[routine["key"]]["floor"]["passes"])
        self.assertTrue(any(c["floor"]["passes"] for c in doc["candidates"]))
        md = C.SHORTLIST_MD.read_text()
        self.assertIn("BELOW THE FLOOR, do not pick", md)
        self.assertIn("hidden-sign floor (hard rule)", md)


class TestHiddenFirst(Sandbox):
    """Will, 2026-12-06: choose the most controversial and hidden stories."""
    RULES = json.loads((Path(__file__).resolve().parent.parent / "rules.json").read_text())

    def _f(self, title, source, **kw):
        f = {"key": C.key_for("https://x.org/" + title), "url": "https://x.org/" + title, "title": title,
             "text": kw.pop("text", ""), "source_name": source, "beat": kw.pop("beat", "Money & Power"),
             "tier": kw.pop("tier", "independent"), "found_at": C.iso(NOW), "status": "new"}
        f.update(kw)
        return f

    def test_sidelined_scout_find_outranks_routine_announcement(self):
        routine = self._f("Agency announces new partnership", "Example Agency", tier="primary",
                          text="The agency announced today a new program. Press release.")
        hidden = self._f("County quietly settles jail death suit", "Local Paper", tier="ground",
                         found_by="investigator", scout="blindspot", fact_label="REPORTED",
                         sidelined={"sign": "no coverage of the record", "evidence": "docket, no stories found"},
                         sources=[{"url": "https://x.org/docket", "shows": "the filing"}])
        finds = [routine, hidden]
        short = pick.shortlist(finds, finds, self.RULES, NOW)
        self.assertEqual(short[0]["key"], hidden["key"])
        parts = pick.score_parts(hidden, finds, self.RULES, NOW)
        self.assertIn("sidelined", parts)
        self.assertLess(pick.score_parts(routine, finds, self.RULES, NOW)["routine"], 0)

    def test_story_carried_everywhere_ranks_below_one_few_carried(self):
        same = [self._f(f"Senate passes budget bill tonight", f"Outlet {i}") for i in range(5)]
        lone = self._f("Records show contractor overbilled army base", "Small Outlet")
        finds = same + [lone]
        self.assertGreater(pick.score(lone, finds, self.RULES, NOW), pick.score(same[0], finds, self.RULES, NOW))
        self.assertEqual(pick.score_parts(same[0], finds, self.RULES, NOW)["few outlets"], -2)

    def test_list_reads_best_first_across_beats(self):
        a = self._f("Routine update one", "A", beat="Good News")
        b = self._f("Leaked documents show secret fraud probe", "B", beat="Courts & Filings")
        finds = [a, b]
        short = pick.shortlist(finds, finds, self.RULES, NOW)
        scores = [pick.score(f, finds, self.RULES, NOW) for f in short]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_bolts_take_becomes_the_signed_commentary(self):
        f = dict(self._f("Ministry withholds relief list", "Local Paper"), coverage=["Local Paper"], source_type="outlet")
        pick_ = {"headline": "h", "summary": "s", "beat": "Money & Power",
                 "take": "Nothing says transparency \u2014 like a lawsuit.", "image_fits": True}
        f["image_url"] = "https://x.org/photo.jpg"
        rec = pick.record(f, pick_, 1, NOW, {})
        self.assertEqual(rec["commentary"], "Nothing says transparency, like a lawsuit.")
        # The commentary gate (GZ-2026-12-06-0038): a pick with no Take at all raises.
        with self.assertRaises(ValueError):
            pick.record(f, {"headline": "h", "summary": "s", "beat": "Money & Power",
                            "image_fits": True}, 2, NOW, {})

    def test_shortlist_shows_why_and_keeps_unconfirmed(self):
        f = self._f("Firm quietly drops safety recall", "Local Paper", found_by="investigator", scout="partial-truth",
                    fact_label="REPORTED", sidelined={"sign": "partial truth", "evidence": "wire left out recall"},
                    sources=[{"url": "https://x.org/recall", "shows": "the recall notice"}])
        C.save_finds([f])
        _, doc = pick.make_shortlist(now=NOW, fetcher=lambda *a, **k: (b"", "text/html"))
        c = doc["candidates"][0]
        self.assertEqual(c["confirmation"], "Unconfirmed")
        self.assertEqual(c["sidelined"]["sign"], "partial truth")
        self.assertIn("sidelined", c["why_ranked"])
        md = C.SHORTLIST_MD.read_text()
        self.assertIn("sidelined: partial truth", md)
        self.assertIn("Unconfirmed until checked", md)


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
        self.assertTrue(check_live.check({"error": "no new picks batch"}))


if __name__ == "__main__":
    unittest.main()


import social  # noqa: E402


class TestSocial(Sandbox):
    def setUp(self):
        super().setUp()
        C.save_json(C.ROOT / "slug-registry.json", {"100001": "100001-lender-fined"})
        C.save_json(C.PICKS, {"articles": [{"id": 100001, "headline": "Lender fined — hidden fees",
                                            "summary": "A regulator fined a lender for hiding fees from borrowers.",
                                            "commentary": "The receipts say the fees were buried in the fine print. "
                                                          "Who benefited? The lender, until the fine landed.",
                                            "mark": "Unconfirmed", "importance": 7,
                                            "image_url": "https://example.org/lender.jpg",
                                            "image_credit": "Photo: City Wire"}]})
        self.plan = {"platforms": {"bluesky": {"enabled": True, "max_chars": 300, "link_counts_as": 60,
                                               "spacing_minutes": 30, "max_per_run": 4}}}

    def test_first_run_seeds_without_flooding_then_queues_new(self):
        C.save_json(C.LEDGER, {"stories": {"5": {}}})
        self.assertEqual(social.queue_new(NOW, self.plan), [])
        C.save_json(C.LEDGER, {"stories": {"5": {}, "100001": {}}})
        added = social.queue_new(NOW, self.plan)
        self.assertEqual(len(added), 1)
        post = added[0]
        # The post shape of record (Will, 2026-12-06): Bolt's Take leads and
        # stands whole; the description rides after it; the link stands alongside.
        self.assertTrue(post["text"].startswith("Unconfirmed: The receipts say the fees were buried"))
        self.assertIn("Who benefited? The lender, until the fine landed.", post["text"])
        self.assertIn("A regulator fined a lender for hiding fees from borrowers.", post["text"])
        self.assertNotIn("—", post["text"])
        self.assertIn("https://news.followyourwill.com/articles/100001-lender-fined/", post["text"])
        self.assertLessEqual(len(post["text"]) - len(post["url"]) + 60, 300)
        # The story's own photograph, never the branded card.
        self.assertEqual(post["image"], "https://example.org/lender.jpg")

    def test_post_without_a_take_is_gated_and_named(self):
        C.save_json(C.PICKS, {"articles": [{"id": 100001, "headline": "Lender fined",
                                            "summary": "A regulator fined a lender.",
                                            "mark": "Unconfirmed", "importance": 7,
                                            "image_url": "https://example.org/lender.jpg"}]})
        C.save_json(C.LEDGER, {"stories": {"5": {}}})
        self.assertEqual(social.queue_new(NOW, self.plan), [])
        C.save_json(C.LEDGER, {"stories": {"5": {}, "100001": {}}})
        self.assertEqual(social.queue_new(NOW, self.plan), [])
        gated = [q for q in social.load_queue() if q.get("status") == "gated"]
        self.assertEqual(len(gated), 1)
        self.assertIn("commentary gate", gated[0]["note"])

    def test_post_without_the_storys_photograph_is_gated_and_named(self):
        C.save_json(C.PICKS, {"articles": [{"id": 100001, "headline": "Lender fined",
                                            "summary": "A regulator fined a lender.",
                                            "commentary": "The receipts say the fees were buried.",
                                            "mark": "Unconfirmed", "importance": 7,
                                            "image_url": None}]})
        C.save_json(C.LEDGER, {"stories": {"5": {}}})
        self.assertEqual(social.queue_new(NOW, self.plan), [])
        C.save_json(C.LEDGER, {"stories": {"5": {}, "100001": {}}})
        self.assertEqual(social.queue_new(NOW, self.plan), [])
        gated = [q for q in social.load_queue() if q.get("status") == "gated"]
        self.assertEqual(len(gated), 1)
        self.assertIn("image gate", gated[0]["note"])

    def test_post_text_carries_the_photographs_credit_line(self):
        # Bolt's ruling on the independence build's named differences
        # (2026-12-06): the photograph's credit line stands in the post's
        # typed text on every platform, so the credit stands with the
        # photograph.
        C.save_json(C.LEDGER, {"stories": {"5": {}}})
        social.queue_new(NOW, self.plan)
        C.save_json(C.LEDGER, {"stories": {"5": {}, "100001": {}}})
        added = social.queue_new(NOW, self.plan)
        self.assertEqual(len(added), 1)
        self.assertIn("Photo: City Wire", added[0]["text"])

    def test_post_without_a_credit_line_is_gated_and_named(self):
        C.save_json(C.PICKS, {"articles": [{"id": 100001, "headline": "Lender fined",
                                            "summary": "A regulator fined a lender.",
                                            "commentary": "The receipts say the fees were buried.",
                                            "mark": "Unconfirmed", "importance": 7,
                                            "image_url": "https://example.org/lender.jpg"}]})
        C.save_json(C.LEDGER, {"stories": {"5": {}}})
        self.assertEqual(social.queue_new(NOW, self.plan), [])
        C.save_json(C.LEDGER, {"stories": {"5": {}, "100001": {}}})
        self.assertEqual(social.queue_new(NOW, self.plan), [])
        gated = [q for q in social.load_queue() if q.get("status") == "gated"]
        self.assertEqual(len(gated), 1)
        self.assertIn("credit gate", gated[0]["note"])

    def test_no_secrets_is_off_not_a_failure(self):
        C.save_json(C.LEDGER, {"stories": {}})
        social.queue_new(NOW, self.plan)
        C.save_json(C.LEDGER, {"stories": {"100001": {}}})
        social.queue_new(NOW, self.plan)
        posted, waiting, problems = social.post_due(NOW, self.plan, env={})
        self.assertEqual((posted, problems), ([], []))
        self.assertIn("BLUESKY_APP_PASSWORD", waiting["bluesky"])

    def test_live_platform_posts_and_a_failure_is_loud(self):
        C.save_json(C.LEDGER, {"stories": {}})
        social.queue_new(NOW, self.plan)
        C.save_json(C.LEDGER, {"stories": {"100001": {}}})
        social.queue_new(NOW, self.plan)
        env = {"BLUESKY_HANDLE": "h", "BLUESKY_APP_PASSWORD": "p"}

        def boom(item, env):
            raise OSError("refused")
        posted, waiting, problems = social.post_due(NOW, self.plan, env=env, adapters={"bluesky": boom})
        self.assertTrue(problems)
        posted, waiting, problems = social.post_due(NOW, self.plan, env=env,
                                                    adapters={"bluesky": lambda item, env: "at://ok"})
        self.assertEqual(posted, ["bluesky-100001"])
        self.assertEqual(problems, [])

    def test_oauth1_header_is_signed(self):
        env = {"X_API_KEY": "k", "X_API_SECRET": "s", "X_ACCESS_TOKEN": "t", "X_ACCESS_SECRET": "a"}
        h = social._oauth1_header("POST", "https://api.x.com/2/tweets", env)
        self.assertTrue(h.startswith("OAuth ") and "oauth_signature=" in h)
