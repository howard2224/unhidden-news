"""Offline tests for the investigator scouts. Run: python3 -m unittest discover -s pipeline/tests"""

import json
import re
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import common as C  # noqa: E402
import investigators as I  # noqa: E402
import scout  # noqa: E402
from test_pipeline import Sandbox  # noqa: E402

REPO = Path(__file__).resolve().parent.parent.parent
NOW = datetime(2026, 12, 6, 23, 5, tzinfo=timezone.utc)


def find(**over):
    f = {"url": "https://example.org/settlement", "title": "County quietly settles jail death suit",
         "text": "The county settled for $2.1M; no outlet beyond the local paper reported it.",
         "source_name": "Example Local News", "beat": "Courts & Filings", "tier": "primary",
         "source_type": "witness", "scout": "courts-filings", "found_at": "2026-12-06T22:41:00Z",
         "published": "2026-12-06T18:00:00Z", "fact_label": "REPORTED",
         "sources": [{"url": "https://example.org/settlement", "shows": "the local report"}],
         "sidelined": {"sign": "few outlets", "evidence": "headline search found 2 outlets, no wires"}}
    f.update(over)
    return f


class CheckAndNormalize(unittest.TestCase):
    def test_good_find_passes(self):
        self.assertEqual(I.check(find(), I.scout_ids()), [])

    def test_missing_and_wrong_fields_are_named(self):
        bad = find(url="ftp://x", beat="Sports", fact_label="RUMOR", scout="nobody", found_at="yesterday")
        del bad["sources"]
        reasons = " | ".join(I.check(bad, I.scout_ids()))
        for word in ("url", "beat", "fact_label", "roster", "found_at", "sources"):
            self.assertIn(word, reasons)

    def test_pattern_needs_dots_connection_missing(self):
        self.assertTrue(I.check(find(fact_label="PATTERN"), I.scout_ids()))
        ok = find(fact_label="PATTERN", scout="pattern",
                  pattern={"dots": [{"url": "https://a.org", "shows": "a"}, {"url": "https://b.org", "shows": "b"}],
                           "connection": "Same contractor in both", "missing": "The contract itself"})
        self.assertEqual(I.check(ok, I.scout_ids()), [])

    def test_code_keeps_every_find_unconfirmed(self):
        n = I.normalize(find(), NOW)
        self.assertEqual(n["tier"], "investigative")  # primary never passes, so pick.py cannot mark it Proven
        self.assertEqual(n["source_type"], "local")
        self.assertEqual(n["confirmation"], "Unconfirmed")
        self.assertEqual(n["found_by"], "investigator")
        self.assertEqual(n["key"], C.key_for(find()["url"]))

    def test_read_lines_reports_bad_lines_by_number(self):
        text = json.dumps(find()) + "\nnot json\n" + json.dumps(find(beat="Sports")) + "\n"
        good, bad = I.read_lines(text, I.scout_ids())
        self.assertEqual(len(good), 1)
        self.assertEqual([b.split(":")[0] for b in bad], ["line 2", "line 3"])

    def test_readme_example_passes_the_check(self):
        block = re.search(r"```json\n(.+?)\n```", (REPO / "scouts" / "README.md").read_text(), re.S).group(1)
        good, bad = I.read_lines(block, I.scout_ids())
        self.assertEqual((len(good), bad), (1, []))


class MergeIntoHourlyFinds(Sandbox):
    def test_investigator_finds_join_the_feed_finds(self):
        files = {"finds/courts-filings.jsonl": json.dumps(find()) + "\n" + json.dumps(find(beat="Sports")) + "\n",
                 "finds/blindspot.jsonl": json.dumps(find(url="https://example.org/old", scout="blindspot",
                                                          title="An entirely different buried story",
                                                          found_at="2026-11-20T00:00:00Z")) + "\n"}
        scout.run(fetcher=lambda url: (_ for _ in ()).throw(OSError("offline")), now=NOW,
                  investigator_reader=lambda: files)
        saved = C.load_finds()
        self.assertEqual(len(saved), 1)  # the bad line and the 16-day-old find stay out
        self.assertEqual(saved[0]["confirmation"], "Unconfirmed")
        self.assertEqual(saved[0]["scout"], "courts-filings")
        # a second hourly run adds nothing new
        scout.run(fetcher=lambda url: (_ for _ in ()).throw(OSError("offline")), now=NOW,
                  investigator_reader=lambda: files)
        self.assertEqual(len(C.load_finds()), 1)

    def test_missing_branch_is_not_an_error(self):
        out, report = I.load_from_branch(NOW)  # the sandbox root is not a git repo
        self.assertEqual(out, [])
        self.assertIn("no scout-finds branch yet", report["note"])


class RosterAndProfiles(unittest.TestCase):
    def setUp(self):
        self.roster = json.loads((REPO / "scouts" / "roster.json").read_text())
        self.feeds = json.loads((REPO / "pipeline" / "sources.json").read_text())["feeds"]

    def test_every_feed_has_exactly_one_owner_scout(self):
        owners = {}
        for s in self.roster["scouts"]:
            for f in s["starting_feeds"]:
                owners.setdefault(f["name"], []).append(s["id"])
        self.assertEqual(sorted(owners), sorted(f["name"] for f in self.feeds))
        self.assertTrue(all(len(v) == 1 for v in owners.values()), owners)

    def test_ten_clones_and_ten_lanes_per_scout(self):
        self.assertEqual(self.roster["clones_per_run"], 10)
        ids = [s["id"] for s in self.roster["scouts"]]
        self.assertEqual(len(ids), len(set(ids)))
        for s in self.roster["scouts"]:
            self.assertEqual(s["clones_per_run"], 10, s["id"])
            self.assertEqual(len(s["lanes"]), 10, s["id"])

    def test_every_profile_exists_and_names_its_scout(self):
        for s in self.roster["scouts"]:
            text = (REPO / s["profile"]).read_text()
            self.assertIn(f"`{s['id']}`", text)
            self.assertIn("## Field notes", text)
            self.assertIn(f"finds/{s['id']}.jsonl", text)

    def test_beats_match_the_checker(self):
        for s in self.roster["scouts"]:
            self.assertIn(s["beat"], I.BEATS + ("any",), s["id"])


if __name__ == "__main__":
    unittest.main()
