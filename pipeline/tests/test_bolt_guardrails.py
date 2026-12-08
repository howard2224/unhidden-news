"""Bolt's skills wired into the pick and the scouts, Devi's operating rules, the strict picks schema,
the social pre-flight and missed-post alarm, and the devi.py wrapper (Will, 2026-12-07; gate order
GZ-2026-12-08-0029). Offline. Run: python3 -m pytest -q pipeline/tests"""

import io
import json
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import common as C  # noqa: E402
import devi  # noqa: E402
import investigators as I  # noqa: E402
import pick  # noqa: E402
import preflight  # noqa: E402
import scout_prompt  # noqa: E402
from test_pipeline import Sandbox  # noqa: E402

REPO = Path(__file__).resolve().parent.parent.parent
NOW = datetime(2026, 12, 8, 1, 20, tzinfo=timezone.utc)
SO_WHAT = "Borrowers paid hidden fees for years, and the fine shows lenders who hide charges get caught."


def git_blob(ref, path):
    got = subprocess.run(["git", "rev-parse", f"{ref}:{path}"], cwd=REPO, capture_output=True, text=True)
    return got.stdout.strip() if got.returncode == 0 else None


class TestBoltSkills(unittest.TestCase):
    def test_both_bolt_skills_are_in_the_repo_whole(self):
        for path, size in (("skills/bolt_selection_criteria/SKILL.md", 5982),
                           ("skills/bolt_story_hunt/SKILL.md", 7457)):
            data = (REPO / path).read_bytes()
            self.assertEqual(len(data), size, path)
            pushed = git_blob("origin/bolt-skills", path)
            if pushed:   # the branch Devi pushed; when it is gone, the byte count still stands
                self.assertEqual(git_blob("HEAD", path) or subprocess.run(
                    ["git", "hash-object", path], cwd=REPO, capture_output=True, text=True).stdout.strip(), pushed)

    def test_wills_quotes_stand_at_the_head_of_the_selection_skill(self):
        text = (REPO / "skills/bolt_selection_criteria/SKILL.md").read_text(encoding="utf-8")
        for quote in ('"turn my fucking criteria into a skill."',
                      '"so fucking what? paper is white. does that being true make it a breaking story??"',
                      '"there was no fucking story at all"',
                      '"i gave criteria, that shouldn\'t matter."'):
            self.assertIn(quote, text)


class TestShortlistHead(Sandbox):
    def _md(self):
        doc = {"shortlist_id": "t", "made_at": "t", "pick_count": 12, "candidate_count": 0, "candidates": []}
        return pick.shortlist_md(doc, {})

    def test_full_selection_skill_is_at_the_head_above_the_rules(self):
        md = self._md()
        sel = (REPO / "skills/bolt_selection_criteria/SKILL.md").read_text(encoding="utf-8")
        self.assertIn(sel.rstrip("\n"), md)
        self.assertLess(md.index(sel.rstrip("\n")), md.index("# Unhidden News shortlist"))
        self.assertLess(md.index("<!-- END bolt_selection_criteria"), md.index("What best means"))

    def test_devi_operating_rules_stand_next_to_the_selection_criteria(self):
        md = self._md()
        devi_rules = (REPO / "skills/devi_operating_rules/SKILL.md").read_text(encoding="utf-8")
        self.assertIn(devi_rules.rstrip("\n"), md)
        self.assertLess(md.index("<!-- END bolt_selection_criteria"), md.index("<!-- BEGIN devi_operating_rules"))
        self.assertLess(md.index("<!-- END devi_operating_rules"), md.index("# Unhidden News shortlist"))

    def test_make_shortlist_writes_the_skills_into_shortlist_md(self):
        pick.make_shortlist(now=NOW, fetcher=lambda *a, **k: (b"", "text/html"))
        md = C.SHORTLIST_MD.read_text(encoding="utf-8")
        self.assertIn((REPO / "skills/bolt_selection_criteria/SKILL.md").read_text(encoding="utf-8").rstrip("\n"), md)

    def test_a_missing_skill_fails_loudly(self):
        with self.assertRaises(FileNotFoundError):
            pick.skill_text(REPO / "skills" / "no_such_skill" / "SKILL.md")


def _pick(key="k1", **kw):
    p = {"key": key, "headline": "Lender fined over hidden fees", "summary": "A regulator fined a lender.",
         "take": "The receipts line up plain. Who benefited?", "beat": "Money & Power", "importance": 8,
         "why": "hidden fees", "image_fits": True, "image_note": "photo", "so_what": SO_WHAT}
    p.update(kw)
    return p


def _batch(**kw):
    b = {"batch_id": "b-guard", "picked_at": "2026-12-08T00:50:00Z", "picked_by": "test AI", "shortlist_id": "x",
         "picks": [_pick()], "passed_over": "", "selection": []}
    b.update(kw)
    return b


class TestStrictSchema(unittest.TestCase):
    def test_a_complete_batch_passes(self):
        self.assertEqual(pick.schema_errors(_batch()), [])

    def test_missing_so_what_is_rejected(self):
        b = _batch(picks=[_pick()])
        del b["picks"][0]["so_what"]
        errs = pick.schema_errors(b)
        self.assertTrue(any("lacks so_what" in e for e in errs), errs)

    def test_so_what_of_two_sentences_is_rejected(self):
        errs = pick.schema_errors(_batch(picks=[_pick(so_what="It is true. So what?")]))
        self.assertTrue(any("one sentence" in e for e in errs), errs)

    def test_one_sentence_helper(self):
        self.assertTrue(pick.one_sentence("Who cares, the borrowers"))
        self.assertTrue(pick.one_sentence("Who cares? "))
        self.assertFalse(pick.one_sentence(""))
        self.assertFalse(pick.one_sentence("One. Two."))

    def test_missing_selection_list_is_rejected(self):
        b = _batch()
        del b["selection"]
        self.assertTrue(any("lacks selection" in e for e in pick.schema_errors(b)))

    def test_selection_note_without_a_reason_is_rejected(self):
        b = _batch(selection=[{"key": "k9", "verdict": "failed selection", "reason": ""}])
        self.assertTrue(any("lacks a selection reason" in e for e in pick.schema_errors(b)))

    def test_unknown_fields_are_rejected(self):
        self.assertTrue(any("unknown field" in e for e in pick.schema_errors(_batch(mood="good"))))
        self.assertTrue(any("unknown field" in e for e in pick.schema_errors(_batch(picks=[_pick(score=9)]))))
        self.assertTrue(any("unknown field" in e for e in pick.schema_errors(
            _batch(selection=[{"key": "k9", "reason": "r", "colour": "red"}]))))

    def test_wrong_beat_is_rejected(self):
        self.assertTrue(any("five beats" in e for e in pick.schema_errors(_batch(picks=[_pick(beat="Sports")]))))

    def test_over_pace_count_is_rejected(self):
        b = _batch(picks=[_pick(key=f"k{i}") for i in range(13)])
        self.assertTrue(any("over the pace of 12" in e for e in pick.schema_errors(b)))

    def test_a_pick_also_marked_failed_selection_is_rejected(self):
        b = _batch(selection=[{"key": "k1", "verdict": "failed selection", "reason": "no point"}])
        self.assertTrue(any("picked and also marked failed selection" in e for e in pick.schema_errors(b)))


class TestApplyRejectsBadSchema(Sandbox):
    def _find(self):
        f = {"key": "k1", "url": "https://example.org/a", "title": "Agency fines lender over hidden fees",
             "text": "The regulator found the lender quietly hid fees, documents show.", "source_name": "Reg",
             "beat": "Money & Power", "tier": "primary", "source_type": "outlet", "found_at": C.iso(NOW),
             "status": "new", "image_url": "https://example.org/a.jpg"}
        C.save_finds([f])
        return f

    def test_apply_fails_the_run_and_leaves_the_batch_open(self):
        self._find()
        b = _batch()
        del b["picks"][0]["so_what"]
        C.save_json(C.PICKS_FILE, b)
        code, report = pick.apply_picks(now=NOW)
        self.assertEqual(code, 1)
        self.assertIn("rejected by the picks.json schema", report["error"])
        self.assertIn("so_what", report["error"])
        self.assertNotEqual(C.load_json(C.STATE_FILE, {}).get("last_applied_batch"), "b-guard")
        self.assertEqual(C.load_json(C.PICKS, {"articles": []}).get("articles", []), [])

    def test_selection_notes_are_logged_in_last_run(self):
        self._find()
        C.save_json(C.PICKS_FILE, _batch(selection=[
            {"key": "k263", "title": "Ohio habeas orders", "verdict": "failed selection",
             "reason": "point test: the consequence ends with its own parties"}]))
        code, report = pick.apply_picks(now=NOW)
        last = C.load_json(C.LAST_RUN, {})
        self.assertEqual(last["selection"][0]["key"], "k263")
        self.assertIn("consequence ends", last["selection"][0]["reason"])


PLAN = {"platforms": {"facebook": {"enabled": True}, "threads": {"enabled": True},
                      "instagram": {"enabled": True}, "x": {"enabled": True}, "linkedin": {"enabled": False}}}
ALL_SECRETS = {"FACEBOOK_PAGE_ID": "id-value", "FACEBOOK_PAGE_TOKEN": "tok-value", "X_API_KEY": "a",
               "X_API_SECRET": "b", "X_ACCESS_TOKEN": "c", "X_ACCESS_SECRET": "d"}


class TestPreflight(Sandbox):
    def test_missing_secrets_make_one_blocker_line_per_leg_without_values(self):
        res = preflight.check_legs(PLAN, {}, [])
        lines = [r["blocker"] for r in res if r["blocker"]]
        self.assertEqual(len(lines), 4)
        for line in lines:
            self.assertTrue(line.startswith("BLOCKER: "))
            self.assertIn("Action for Will:", line)
        self.assertIn("FACEBOOK_PAGE_TOKEN", " ".join(lines))
        self.assertTrue(any(l.startswith("BLOCKER: threads") and "no poster" in l for l in lines))

    def test_all_secrets_present_leaves_only_threads_blocked(self):
        res = preflight.check_legs(PLAN, ALL_SECRETS, [{"platform": "instagram", "status": "queued",
                                                          "image": "https://x/p.jpg"}])
        blocked = [r["leg"] for r in res if r["enabled"] and not r["ok"]]
        self.assertEqual(blocked, ["threads"])

    def test_instagram_queued_without_a_photo_is_a_blocker(self):
        res = preflight.check_legs(PLAN, ALL_SECRETS, [{"platform": "instagram", "status": "queued", "image": None}])
        ig = [r for r in res if r["leg"] == "instagram"][0]
        self.assertIn("none carries a photo", ig["blocker"])

    def test_disabled_leg_is_not_checked(self):
        plan = {"platforms": {"x": {"enabled": False}}}
        res = preflight.check_legs(plan, {}, [])
        self.assertTrue(all(r["ok"] for r in res))

    def test_check_writes_blockers_to_last_run_and_prints_them_and_exits_zero(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc, doc = preflight.check(env={}, now=NOW)
        self.assertEqual(rc, 0)
        self.assertTrue(C.load_json(C.LAST_RUN, {})["blockers"])
        self.assertIn("BLOCKER: facebook", buf.getvalue())
        for value in ("id-value", "tok-value"):
            self.assertNotIn(value, buf.getvalue())
            self.assertNotIn(value, C.LAST_RUN.read_text())

    def test_missed_post_for_enabled_leg_that_posted_nothing(self):
        preflight.check(env=ALL_SECRETS, now=NOW)
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc, doc = preflight.missed(now=NOW)
        self.assertEqual(len(doc["missed_posts"]), 4)
        self.assertIn("MISSED POST: facebook", buf.getvalue())
        top = preflight.banner()
        self.assertEqual(top[0], "!!! MISSED POST ALARM !!!")

    def test_a_leg_that_posted_is_not_missed(self):
        preflight.check(env=ALL_SECRETS, now=NOW)
        q = S_queue = [{"platform": "x", "status": "posted", "posted_at": C.iso(NOW)}]
        (C.STATE).mkdir(parents=True, exist_ok=True)
        import social as S
        S.save_queue(q)
        _, doc = preflight.missed(now=NOW)
        self.assertFalse(any(m.startswith("MISSED POST: x ") for m in doc["missed_posts"]))
        self.assertTrue(any(m.startswith("MISSED POST: facebook ") for m in doc["missed_posts"]))

    def test_pick_does_not_drop_blockers_from_last_run(self):
        preflight.check(env={}, now=NOW)
        C.save_json(C.PICKS_FILE, _batch())
        pick.apply_picks(now=NOW)
        self.assertTrue(C.load_json(C.LAST_RUN, {}).get("blockers"))


class TestRunShWiring(unittest.TestCase):
    def test_preflight_is_the_first_step_and_alarm_goes_to_the_top(self):
        s = (REPO / "pipeline" / "run.sh").read_text()
        self.assertLess(s.index("pipeline/preflight.py check"), s.index('log "News pipeline: $MODE run at'))
        self.assertLess(s.index("pipeline/preflight.py check"), s.index('step "scouts"'))
        self.assertIn("pipeline/preflight.py missed", s)
        self.assertIn('echo "$BANNER"; echo; cat "$REPORT_TMP"', s)


class TestDeviWrapper(Sandbox):
    def setUp(self):
        super().setUp()
        os.environ["NEWS_STATE_DIR"] = str(C.STATE)
        os.environ["NEWS_PICKS_DIR"] = str(C.PICKS_DIR)

    def tearDown(self):
        os.environ.pop("NEWS_STATE_DIR", None)
        os.environ.pop("NEWS_PICKS_DIR", None)
        super().tearDown()

    def _run(self, fn, *a):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = fn(*a)
        return rc, buf.getvalue()

    def test_out_of_order_steps_refuse_and_name_the_next_command(self):
        rc, out = self._run(devi.cmd_publish, lambda: 0)
        self.assertEqual(rc, 3)
        self.assertIn("OUT OF ORDER", out)
        self.assertIn("NEXT: python3 pipeline/devi.py preflight", out)
        rc, out = self._run(devi.cmd_pick)
        self.assertEqual(rc, 3)
        self.assertIn("NEXT: python3 pipeline/devi.py preflight", out)

    def test_the_order_is_preflight_pick_publish_then_preflight(self):
        self.assertEqual(devi.expected(), "preflight")
        rc, out = self._run(devi.cmd_preflight)
        self.assertEqual(rc, 0)
        self.assertIn("NEXT: python3 pipeline/devi.py pick", out)
        self.assertEqual(devi.expected(), "pick")
        rc, out = self._run(devi.cmd_pick)
        self.assertIn("bolt_selection_criteria", out)
        self.assertEqual(devi.expected(), "publish")
        called = []
        rc, out = self._run(devi.cmd_publish, lambda: called.append(1) or 0)
        self.assertEqual(called, [1])
        self.assertEqual(devi.expected(), "preflight")

    def test_publish_refuses_a_batch_that_fails_the_schema(self):
        devi.record("preflight")
        devi.record("pick")
        b = _batch()
        del b["picks"][0]["so_what"]
        C.save_json(C.PICKS_FILE, b)
        called = []
        rc, out = self._run(devi.cmd_publish, lambda: called.append(1) or 0)
        self.assertEqual(rc, 1)
        self.assertEqual(called, [])
        self.assertIn("REFUSED: picks.json", out)

    def test_manual_post_and_delete_are_refused(self):
        for cmd in ("post", "delete"):
            rc, out = self._run(devi.main, ["devi.py", cmd])
            self.assertEqual(rc, 4)
            self.assertIn(f"REFUSED: never {cmd} by hand", out)

    def test_status_is_one_plain_screen(self):
        preflight.check(env={}, now=NOW)
        preflight.missed(now=NOW)
        lines = devi.status_lines(env={})
        text = "\n".join(lines)
        for head in ("LAST RUN:", "POSTED PER PLATFORM", "MISSED POSTS:", "BLOCKERS:", "NEXT: python3 pipeline/devi.py"):
            self.assertIn(head, text)
        self.assertIn("Action for Will", text)


class TestScoutHunt(unittest.TestCase):
    def test_scout_prompt_pulls_the_hunt_skill_in_whole_at_its_head(self):
        prompt = scout_prompt.build("blindspot")
        hunt = (REPO / "skills/bolt_story_hunt/SKILL.md").read_text(encoding="utf-8").rstrip("\n")
        self.assertIn(hunt, prompt)
        self.assertLess(prompt.index("<!-- END bolt_story_hunt"), prompt.index("# Unhidden News investigator scouts"))

    def test_scout_instructions_point_to_the_prompt_builder(self):
        self.assertIn("python3 pipeline/scout_prompt.py", (REPO / "scouts" / "README.md").read_text())
        self.assertIn("skills/bolt_story_hunt/SKILL.md", (REPO / "scouts" / "SKILLS.md").read_text())

    def test_unknown_fields_on_a_scout_find_are_rejected(self):
        find = {"url": "https://x.org/a", "title": "t", "text": "x", "source_name": "s", "beat": "Money & Power",
                "scout": "blindspot", "found_at": "2026-12-08T01:00:00Z",
                "sources": [{"url": "https://x.org/a", "shows": "it"}],
                "sidelined": {"sign": "dropped", "evidence": "e"}, "fact_label": "REPORTED"}
        self.assertEqual(I.check(find, {"blindspot"}), [])
        self.assertTrue(any("unknown field" in b for b in I.check(dict(find, mood="x"), {"blindspot"})))


class TestDocs(unittest.TestCase):
    def test_picks_md_step_2_puts_selection_first(self):
        s = (REPO / "PICKS.md").read_text()
        self.assertIn("First, judge every candidate against Bolt's selection criteria", s)
        self.assertIn('"so_what"', s)
        self.assertIn('"selection"', s)

    def test_rules_json_says_the_floor_is_a_backstop(self):
        rules = json.loads((REPO / "pipeline" / "rules.json").read_text())
        self.assertIn("backstop behind Bolt's selection criteria", rules["hidden_floor"]["_about"])

    def test_runbook_guide_is_a_command_checklist(self):
        s = (REPO / "RUNBOOK.md").read_text()
        guide = s[s.index("## Operator guide for Devi"):s.index("## What the company is")]
        for cmd in ("python3 pipeline/devi.py preflight", "python3 pipeline/devi.py pick",
                    "python3 pipeline/devi.py publish", "python3 pipeline/devi.py status"):
            self.assertIn(cmd, guide)
        self.assertIn("Never post or delete by hand; run devi.py.", guide)
        self.assertIn("stop, paste the error line to Will, and do nothing else", guide)


if __name__ == "__main__":
    unittest.main()
