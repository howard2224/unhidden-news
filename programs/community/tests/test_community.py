#!/usr/bin/env python3
"""Tests for the Community program definition and order routing."""
import json
from pathlib import Path
import sys
import unittest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit  # noqa: E402
from gatezero.six_part import assess  # noqa: E402
from gatezero.skill_picker import preview as pick  # noqa: E402
from programs.community import PROGRAM  # noqa: E402


SOURCE = (
    REPO
    / "library"
    / "skills-export-2026-11-28"
    / "community"
    / "hestia_community"
)
PARTS = ("Role", "Context", "Task", "Constraints", "Format", "Examples")
SHARED_GATES = (
    "library/skills/shared/house_patches/SKILL.md",
    "library/skills/shared/prompt_master_gate/SKILL.md",
    "library/skills/shared/heavy_humanizer_gate/SKILL.md",
    "library/skills/shared/scored_gate/SKILL.md",
    "library/skills/shared/feynman_test/SKILL.md",
)


class CommunityProgramTests(unittest.TestCase):
    def test_program_is_neutral_and_loads(self):
        loaded = next(p for p in program_kit.load_all() if p.folder == "community")
        self.assertEqual(loaded, PROGRAM)
        self.assertEqual(PROGRAM.role, "Community")
        self.assertEqual(PROGRAM.index_slug, "hestia")

    def test_skill_has_specific_triggers_and_named_inputs_and_outputs(self):
        skill = PROGRAM.skills[0]
        self.assertGreaterEqual(len(set(skill.triggers)), 3)
        self.assertTrue(all(trigger.startswith(("launch ", "write ", "moderate ", "plan "))
                            for trigger in skill.triggers))
        self.assertTrue(skill.inputs)
        self.assertTrue(skill.outputs)
        self.assertTrue(skill.client_facing)

    def test_export_and_inheritance_are_preserved_in_six_parts(self):
        skill = PROGRAM.skills[0]
        for filename in ("SKILL.md", "INHERITANCE.md"):
            source = (SOURCE / filename).read_text(encoding="utf-8").strip()
            self.assertIn(source, skill.instructions)
        headings = [skill.instructions.index(f"## {part}") for part in PARTS]
        self.assertEqual(headings, sorted(headings))
        self.assertEqual(assess(skill.instructions)["missing"], [])

    def test_canonical_shared_gates_are_referenced_without_copying(self):
        instructions = PROGRAM.skills[0].instructions
        for path in SHARED_GATES:
            with self.subTest(path=path):
                self.assertTrue((REPO / path).is_file())
                self.assertIn(f"`{path}`", instructions)
        self.assertIn("addenda/community.md", instructions)
        self.assertIn("Do not infer its contents", instructions)

    def test_routing_cases_cover_distinct_community_requests(self):
        with (Path(__file__).with_name("routing_cases.json")).open(encoding="utf-8") as fh:
            cases = json.load(fh)
        self.assertGreaterEqual(len(cases), 3)
        self.assertEqual({case["skill"] for case in cases}, {"hestia_community"})
        index = program_kit.index_with_programs(
            json.loads((REPO / "skills" / "skill-index.json").read_text(encoding="utf-8")),
            [PROGRAM],
        )
        for case in cases:
            with self.subTest(order=case["order"]):
                result = pick(case["order"], index)
                self.assertEqual(result["status"], "picked", result)
                self.assertEqual(result["desk"], "Community", result)
                self.assertEqual(result["slug"], "hestia", result)
                self.assertEqual(result["skill"], case["skill"], result)
                self.assertEqual(result["program"], case["program"], result)


if __name__ == "__main__":
    unittest.main()
