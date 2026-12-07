#!/usr/bin/env python3
"""Tests for the Front-End program and routing."""
import json
from pathlib import Path
import sys
import unittest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit, six_part, skill_picker  # noqa: E402

EXPORT = REPO / "library" / "skills-export-2026-11-28" / "front-end"
SHARED = REPO / "library" / "skills" / "shared"
GATES = {
    "front_end_design_tool_rule": "design_tool_rule",
    "front_end_feynman_test": "feynman_test",
    "front_end_first_coding_rule": "first_coding_rule",
    "front_end_scored_gate": "scored_gate",
    "front_end_heavy_humanizer_gate": "heavy_humanizer_gate",
    "front_end_prompt_master_gate": "prompt_master_gate",
}


class FrontEndProgramTests(unittest.TestCase):
    def setUp(self):
        self.program = next(p for p in program_kit.load_all() if p.folder == "front-end")

    def test_all_exported_and_consolidated_skills_are_live(self):
        expected = {p.parent.name for p in EXPORT.glob("*/SKILL.md")} | set(GATES)
        self.assertEqual({s.name for s in self.program.skills}, expected)
        self.assertEqual((self.program.role, self.program.index_slug), ("Front-End", "janus"))
        for skill in self.program.skills:
            with self.subTest(skill=skill.name):
                self.assertGreaterEqual(len(set(skill.triggers)), 3)
                self.assertTrue(skill.inputs and skill.outputs)
                self.assertNotEqual(skill.instructions.strip(), program_kit.STUB)
                self.assertFalse(six_part.assess(skill.instructions)["missing"])
                source = EXPORT / skill.name / "SKILL.md"
                if source.is_file():
                    self.assertIn(source.read_text(encoding="utf-8"), skill.instructions)
                    scores = source.parent / "scores.md"
                    if scores.is_file():
                        self.assertIn(scores.read_text(encoding="utf-8"), skill.instructions)
                if skill.name in GATES:
                    root = SHARED / GATES[skill.name]
                    self.assertTrue((root / "SKILL.md").is_file())
                    self.assertIn(str((root / "SKILL.md").relative_to(REPO)), skill.instructions)
                    addendum = root / "addenda" / "front-end.md"
                    if addendum.is_file():
                        self.assertIn(addendum.read_text(encoding="utf-8"), skill.instructions)

    def test_routing_cases(self):
        index = skill_picker.load_index()
        cases = json.loads(Path(__file__).with_name("routing_cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 3)
        for case in cases:
            with self.subTest(order=case["order"]):
                result = skill_picker.preview(case["order"], index)
                self.assertEqual(result["status"], "picked")
                self.assertEqual(result["desk"], "Front-End")
                self.assertEqual(result["skill"], case["skill"])
                self.assertEqual(result["program"], case["program"])


if __name__ == "__main__":
    unittest.main()
