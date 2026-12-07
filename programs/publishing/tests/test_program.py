#!/usr/bin/env python3
"""Tests for the Publishing program."""
import json
from pathlib import Path
import sys
import unittest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit, skill_picker, six_part  # noqa: E402
from programs.publishing import PROGRAM, _read  # noqa: E402

EXPORT = REPO / "library" / "skills-export-2026-11-28" / "publishing"
SHARED = REPO / "library" / "skills" / "shared"
REMOVED = {"narada_heavy_humanizer_gate", "narada_prompt_master_gate"}


class PublishingTests(unittest.TestCase):
    def test_inventory_and_six_part_instructions(self):
        exported = {path.parent.name for path in EXPORT.glob("*/SKILL.md")}
        self.assertEqual({skill.name for skill in PROGRAM.skills}, exported | REMOVED)
        self.assertEqual(next(p for p in program_kit.load_all() if p.folder == "publishing"), PROGRAM)
        for skill in PROGRAM.skills:
            with self.subTest(skill=skill.name):
                self.assertGreaterEqual(len(set(skill.triggers)), 3)
                self.assertTrue(skill.inputs and skill.outputs)
                self.assertNotEqual(skill.instructions.strip(), program_kit.STUB)
                self.assertEqual(six_part.assess(skill.instructions)["missing"], [])
                if skill.name not in REMOVED:
                    self.assertIn(_read(EXPORT / skill.name / "SKILL.md"), skill.instructions)
                self.assertNotIn("Work as Narada", skill.instructions)

    def test_shared_gates_and_publishing_addenda(self):
        skills = {skill.name: skill for skill in PROGRAM.skills}
        for gate in ("first_coding_rule", "heavy_humanizer_gate", "prompt_master_gate", "scored_gate"):
            with self.subTest(gate=gate):
                skill = skills["narada_" + gate]
                canonical = SHARED / gate / "SKILL.md"
                addendum = SHARED / gate / "addenda" / "publishing.md"
                self.assertTrue(canonical.is_file())
                self.assertIn(canonical.relative_to(REPO).as_posix(), skill.instructions)
                self.assertIn(_read(addendum), skill.instructions)
        self.assertIn(_read(EXPORT / "narada_scored_gate" / "scores.md"),
                      skills["narada_scored_gate"].instructions)
        for name in REMOVED:
            self.assertFalse((EXPORT / name / "SKILL.md").exists())

    def test_sample_orders_and_legacy_youtube_orders(self):
        index = skill_picker.load_index()
        cases = json.loads(Path(__file__).with_name("routing_cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len({case["skill"] for case in cases}), 3)
        for case in cases:
            with self.subTest(order=case["order"]):
                result = skill_picker.preview(case["order"], index)
                self.assertEqual((result["status"], result["desk"], result["slug"],
                                  result["skill"], result["program"]),
                                 ("picked", "Publishing", "narada", case["skill"], case["program"]), result)
        for order in ("upload to youtube", "publish on youtube", "youtube upload"):
            with self.subTest(order=order):
                self.assertEqual(skill_picker.preview(order, index)["skill"], "narada_youtube_publishing")
        for order in ("repurpose", "repurposing", "publish", "schedule the post"):
            with self.subTest(order=order):
                self.assertEqual(skill_picker.preview(order, index)["skill"], "narada_repurposing_pipeline")


if __name__ == "__main__":
    unittest.main()
