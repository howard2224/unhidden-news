#!/usr/bin/env python3
"""Tests for the Carousels program definition and order routing."""
import json
from pathlib import Path
import sys
import unittest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit, skill_picker, six_part  # noqa: E402
from programs.carousels import PROGRAM  # noqa: E402


EXPORT = REPO / "library" / "skills-export-2026-11-28" / "carousels"
PARTS = ("Role", "Context", "Task", "Constraints", "Format", "Examples")


class CarouselsProgramTests(unittest.TestCase):
    def test_program_uses_the_live_export_as_its_only_skill_source(self):
        loaded = next(p for p in program_kit.load_all() if p.folder == "carousels")
        self.assertEqual(loaded, PROGRAM)
        self.assertEqual(PROGRAM.role, "Carousels & Visual Social")
        self.assertEqual(PROGRAM.index_slug, "iris")
        self.assertEqual([skill.name for skill in PROGRAM.skills], ["iris_carousels_visual_social"])

        skill = PROGRAM.skills[0]
        source = (EXPORT / skill.name / "SKILL.md").read_text(encoding="utf-8").strip()
        self.assertIn(source, skill.instructions)
        self.assertNotIn("INHERITANCE.md", skill.instructions)
        self.assertNotEqual(skill.instructions.strip(), program_kit.STUB)

    def test_skill_has_named_io_triggers_and_all_six_parts(self):
        skill = PROGRAM.skills[0]
        self.assertGreaterEqual(len(set(skill.triggers)), 3)
        self.assertTrue(all(trigger and trigger[0].islower() for trigger in skill.triggers))
        self.assertTrue(skill.inputs)
        self.assertTrue(skill.outputs)
        self.assertEqual(six_part.assess(skill.instructions)["missing"], [])
        self.assertEqual(
            [skill.instructions.index(f"## {part}") for part in PARTS],
            sorted(skill.instructions.index(f"## {part}") for part in PARTS),
        )
        for field in skill.outputs:
            self.assertIn(field, skill.instructions)
        self.assertIn("Do not adopt a character or persona", skill.instructions)

    def test_only_existing_shared_carousel_addenda_are_loaded(self):
        addenda = [
            path for path in sorted((REPO / "library" / "skills" / "shared").glob(
                "*/addenda/carousels.md"
            ))
            if path.is_file()
        ]
        for path in addenda:
            self.assertIn(path.relative_to(REPO).as_posix(), PROGRAM.skills[0].instructions)
            self.assertIn(path.read_text(encoding="utf-8").strip(), PROGRAM.skills[0].instructions)
        self.assertIn("library/skills/shared/<job>/SKILL.md", PROGRAM.skills[0].instructions)

    def test_sample_orders_route_to_carousels_and_keep_legacy_fallback(self):
        index = program_kit.index_with_programs(
            json.loads((REPO / "skills" / "skill-index.json").read_text(encoding="utf-8")),
            [PROGRAM],
        )
        entry = next(e for e in index["entries"] if e.get("skill") == PROGRAM.skills[0].name)
        self.assertEqual((entry["desk"], entry["slug"]), (PROGRAM.role, "iris"))
        self.assertFalse(entry["pending"])
        self.assertEqual(entry["_fallback"]["skill"], PROGRAM.skills[0].name)

        cases = json.loads(
            (Path(__file__).with_name("routing_cases.json")).read_text(encoding="utf-8")
        )
        self.assertGreaterEqual(len(cases), 3)
        for case in cases:
            with self.subTest(order=case["order"]):
                result = skill_picker.preview(case["order"], index)
                self.assertEqual(result["status"], "picked", result)
                self.assertEqual(result["desk"], PROGRAM.role, result)
                self.assertEqual(result["slug"], "iris", result)
                self.assertEqual(result["skill"], case["skill"], result)
                self.assertEqual(result["skill"], PROGRAM.skills[0].name)


if __name__ == "__main__":
    unittest.main()
