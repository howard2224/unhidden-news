#!/usr/bin/env python3
"""Tests for News sources, shared gates and routing."""
import json
from pathlib import Path
import sys
import unittest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit, six_part, skill_picker  # noqa: E402
from programs.news import PROGRAM  # noqa: E402


class NewsProgramTests(unittest.TestCase):
    def test_all_sources_and_shared_gates_are_preserved(self):
        self.assertEqual(next(p for p in program_kit.load_all() if p.folder == "news"), PROGRAM)
        self.assertEqual((PROGRAM.role, PROGRAM.index_slug), ("News", "bolt"))
        export = REPO / "library/skills-export-2026-11-28/news"
        skills = {skill.name: skill for skill in PROGRAM.skills}
        exported = {path.parent.name for path in export.glob("*/SKILL.md")}
        self.assertEqual(set(skills), exported | {"bolt_heavy_humanizer_gate"})
        for name in exported:
            with self.subTest(skill=name):
                source = (export / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn(source, skills[name].instructions)
        scores = (export / "bolt_scored_gate/scores.md").read_text(encoding="utf-8")
        self.assertIn(scores, skills["bolt_scored_gate"].instructions)
        gates = {
            "bolt_feynman_test": "feynman_test",
            "bolt_first_coding_rule": "first_coding_rule",
            "bolt_house_patches": "house_patches",
            "bolt_profile_sync": "profile_sync",
            "bolt_prompt_master_gate": "prompt_master_gate",
            "bolt_scored_gate": "scored_gate",
            "bolt_heavy_humanizer_gate": "heavy_humanizer_gate",
        }
        for name, gate in gates.items():
            with self.subTest(gate=gate):
                root = REPO / "library/skills/shared" / gate
                self.assertIn((root / "SKILL.md").read_text(encoding="utf-8"), skills[name].instructions)
                addendum = root / "addenda/news.md"
                if addendum.is_file():
                    self.assertIn(addendum.read_text(encoding="utf-8"), skills[name].instructions)
        for skill in PROGRAM.skills:
            with self.subTest(skill=skill.name):
                self.assertNotEqual(skill.instructions.strip(), program_kit.STUB)
                self.assertFalse(six_part.assess(skill.instructions)["missing"])
                self.assertGreaterEqual(len(set(skill.triggers)), 3)
                self.assertTrue(skill.inputs)
                self.assertTrue(skill.outputs)
                self.assertIn("without adopting a persona", skill.instructions)

    def test_routing_and_legacy_fallback(self):
        index = skill_picker.load_index()
        entry = next(e for e in index["entries"] if e["skill"] == "bolt_news_anchoring")
        self.assertFalse(entry["pending"])
        self.assertEqual(entry["_fallback"]["skill"], "bolt_news_anchoring")
        for trigger in ("news", "headlines", "news segment", "news update"):
            self.assertIn(trigger, entry["triggers"])
        cases = json.loads(Path(__file__).with_name("routing_cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 3)
        for case in cases:
            with self.subTest(order=case["order"]):
                result = skill_picker.preview(case["order"], index)
                self.assertEqual(result["status"], "picked")
                self.assertEqual(result["desk"], "News")
                self.assertEqual(result["slug"], "bolt")
                self.assertEqual(result["skill"], case["skill"])
                self.assertEqual(result["program"], case["program"])


if __name__ == "__main__":
    unittest.main()
