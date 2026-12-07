#!/usr/bin/env python3
"""Tests for the Audience program."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit, skill_picker, six_part
from programs import audience
from programs.audience import PROGRAM


EXPORT = REPO / "library" / "skills-export-2026-11-28" / "audience"
HUMANIZER = "annapurna_heavy_humanizer_gate"
SHARED = "library/skills/shared/heavy_humanizer_gate/SKILL.md"
PROMPT = "annapurna_prompt_master_gate"
SHARED_PROMPT = "library/skills/shared/prompt_master_gate/SKILL.md"


class AudienceProgramTests(unittest.TestCase):
    def test_inventory_and_contract(self):
        loaded = next(p for p in program_kit.load_all() if p.folder == "audience")
        self.assertEqual(loaded, PROGRAM)
        self.assertEqual(PROGRAM.role, "Audience")
        self.assertEqual(PROGRAM.index_slug, "annapurna")
        self.assertEqual({s.name for s in PROGRAM.skills},
                         {p.parent.name for p in EXPORT.glob("*/SKILL.md")} | {HUMANIZER})
        for skill in PROGRAM.skills:
            with self.subTest(skill=skill.name):
                self.assertGreaterEqual(len({tuple(skill_picker.words(t)) for t in skill.triggers}), 3)
                self.assertTrue(skill.inputs and skill.outputs)
                self.assertNotEqual(skill.instructions.strip(), program_kit.STUB)
                self.assertFalse(six_part.assess(skill.instructions)["missing"])

    def test_export_and_shared_gate(self):
        for skill in PROGRAM.skills:
            with self.subTest(skill=skill.name):
                self.assertIn(SHARED, skill.instructions)
                if skill.name == HUMANIZER:
                    shared = REPO / SHARED
                    addendum = shared.parent / "addenda" / "audience.md"
                    self.assertTrue(shared.is_file())
                    self.assertIn(addendum.read_text(encoding="utf-8"), skill.instructions)
                    self.assertNotIn(shared.read_text(encoding="utf-8"), skill.instructions)
                    self.assertNotIn("skills-export-2026-11-28/audience/annapurna_heavy_humanizer_gate",
                                     skill.instructions)
                    self.assertIn("Run Prompt Master first, then the humanizer before any action or outgoing words",
                                  skill.instructions)
                else:
                    source = (EXPORT / skill.name / "SKILL.md").read_text(encoding="utf-8")
                    self.assertIn(source, skill.instructions)
                    if skill.name == PROMPT:
                        self.assertTrue((REPO / SHARED_PROMPT).is_file())
                        self.assertIn(SHARED_PROMPT, skill.instructions)
                    scores = EXPORT / skill.name / "scores.md"
                    if scores.is_file():
                        self.assertIn(scores.read_text(encoding="utf-8"), skill.instructions)

    def test_missing_required_sources_raise_validation_error(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("annapurna_signal_reading", PROMPT):
                with (self.subTest(name=name), patch.object(audience, "_EXPORT", root),
                      patch.object(audience, "_SHARED", root / "shared")):
                    with self.assertRaisesRegex(ValueError, "Audience program missing required source") as error:
                        audience._instructions(name, ["example"], ["result"])
                    self.assertIn(str(root / name / "SKILL.md"), str(error.exception))
            with patch.object(audience, "_SHARED", root):
                with self.assertRaisesRegex(ValueError, "Audience program missing required source") as error:
                    audience._instructions(HUMANIZER, ["example"], ["result"])
                self.assertIn(str(root / "heavy_humanizer_gate" / "SKILL.md"), str(error.exception))
                gate = root / "heavy_humanizer_gate"
                gate.mkdir()
                (gate / "SKILL.md").write_text("shared gate", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "Audience program missing required source") as error:
                    audience._instructions(HUMANIZER, ["example"], ["result"])
                self.assertIn(str(gate / "addenda" / "audience.md"), str(error.exception))
                with self.assertRaisesRegex(ValueError, "Audience program missing required source") as error:
                    audience._instructions(PROMPT, ["example"], ["result"])
                self.assertIn(str(root / "prompt_master_gate" / "SKILL.md"), str(error.exception))

    def test_routing_and_legacy_skill(self):
        index = skill_picker.load_index()
        cases = json.loads(Path(__file__).with_name("routing_cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len({case["skill"] for case in cases}), 3)
        for case in cases:
            with self.subTest(order=case["order"]):
                result = skill_picker.preview(case["order"], index)
                self.assertEqual(result["status"], "picked")
                self.assertEqual(result["desk"], "Audience")
                self.assertEqual(result["slug"], "annapurna")
                self.assertEqual(result["skill"], case["skill"])
        for skill in PROGRAM.skills:
            for trigger in skill.triggers:
                with self.subTest(skill=skill.name, trigger=trigger):
                    result = skill_picker.preview(trigger, index)
                    self.assertEqual(result["status"], "picked")
                    self.assertEqual(result["skill"], skill.name)
        legacy = skill_picker.preview("grow the audience", index)
        self.assertEqual(legacy["status"], "picked")
        self.assertEqual(legacy["skill"], "engagement_craft")


if __name__ == "__main__":
    unittest.main()
