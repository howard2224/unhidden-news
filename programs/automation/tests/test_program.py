#!/usr/bin/env python3
"""Tests for the Automation program definition and order routing."""
import json
from pathlib import Path
import sys
import unittest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit, skill_picker, six_part  # noqa: E402
from programs.automation import PROGRAM  # noqa: E402


EXPORT = REPO / "library" / "skills-export-2026-11-28" / "automation"
EXPECTED = {
    "talos_ai_steps_and_human_gates",
    "talos_audit_the_stack_choose_the_tool",
    "talos_build_it_so_it_does_not_break",
    "talos_map_the_work_as_it_runs",
    "talos_move_data_without_twins",
    "talos_score_the_work_prove_the_return",
    "talos_sops_and_knowledge_base",
    "talos_test_watch_keep_running",
}
PARTS = ("Role", "Context", "Task", "Constraints", "Format", "Examples")


class AutomationProgramTests(unittest.TestCase):
    def test_program_loads_all_exported_skills(self):
        loaded = next(p for p in program_kit.load_all() if p.folder == "automation")
        self.assertEqual(loaded, PROGRAM)
        self.assertEqual(PROGRAM.role, "Automation")
        self.assertEqual(PROGRAM.index_slug, "talos")
        self.assertEqual({skill.name for skill in PROGRAM.skills}, EXPECTED)

    def test_skills_preserve_export_and_provenance_in_six_parts(self):
        shared_root = REPO / "library" / "skills" / "shared"
        automation_addenda = [
            path for gate in sorted(shared_root.iterdir())
            if (gate / "SKILL.md").is_file()
            for path in [gate / "addenda" / "automation.md"]
            if path.is_file()
        ]
        for skill in PROGRAM.skills:
            with self.subTest(skill=skill.name):
                source_dir = EXPORT / skill.name
                source = (source_dir / "SKILL.md").read_text(encoding="utf-8")
                provenance_path = source_dir / "references" / "sources.md"
                headings = [skill.instructions.index(f"## {part}") for part in PARTS]
                self.assertEqual(headings, sorted(headings))
                self.assertFalse(six_part.assess(skill.instructions)["missing"])
                self.assertIn(source, skill.instructions)
                self.assertIn(provenance_path.read_text(encoding="utf-8"), skill.instructions)
                self.assertIn("library/skills/shared/<job>/SKILL.md", skill.instructions)
                self.assertIn("library/skills/shared/<job>/addenda/automation.md", skill.instructions)
                self.assertNotIn("library/skills/talos/", skill.instructions)
                self.assertNotEqual(skill.instructions.strip(), program_kit.STUB)
                self.assertGreaterEqual(len(set(skill.triggers)), 3)
                self.assertTrue(skill.inputs)
                self.assertTrue(skill.outputs)
                for output in skill.outputs:
                    self.assertIn(output, skill.instructions)
                for addendum in automation_addenda:
                    self.assertIn(addendum.read_text(encoding="utf-8"), skill.instructions)

    def test_sample_orders_route_to_automation_skills_and_keep_legacy_fallback(self):
        original = json.loads((REPO / "skills" / "skill-index.json").read_text(encoding="utf-8"))
        index = program_kit.index_with_programs(original, [PROGRAM])
        cases = json.loads((Path(__file__).with_name("routing_cases.json")).read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 3)
        self.assertEqual({case["skill"] for case in cases}, EXPECTED)

        coded_build = next(
            entry for entry in index["entries"]
            if entry.get("skill") == "talos_build_it_so_it_does_not_break"
            and entry.get("_program_kit")
        )
        self.assertEqual(coded_build["_fallback"]["skill"], coded_build["skill"])
        self.assertEqual(coded_build["_fallback"]["slug"], "talos")
        self.assertFalse(coded_build["_fallback"].get("pending", False))

        for case in cases:
            with self.subTest(order=case["order"]):
                result = skill_picker.preview(case["order"], index)
                self.assertEqual(result["status"], "picked", result)
                self.assertEqual(result["desk"], "Automation", result)
                self.assertEqual(result["slug"], "talos", result)
                self.assertEqual(result["skill"], case["skill"], result)
                self.assertEqual(result["program"], case["program"], result)


if __name__ == "__main__":
    unittest.main()
