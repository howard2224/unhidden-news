#!/usr/bin/env python3
"""Tests for the SEO program and its exported instructions."""
import json
import os
os.environ.setdefault("GZ_CATCH_ALL", "off")  # tests of the held path (Kali, 2026-12-04, PLAN job 3)
import contextlib
import io
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest import mock

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit, skill_picker
from programs import seo

PROGRAM = seo.PROGRAM

EXPORT = REPO / "library" / "skills-export-2026-11-28" / "seo"
PARTS = ("Role", "Context", "Task", "Constraints", "Format", "Examples")


class SEOProgramTests(unittest.TestCase):
    def test_inventory_and_metadata(self):
        loaded = next(p for p in program_kit.load_all() if p.folder == "seo")
        self.assertEqual(loaded, PROGRAM)
        self.assertEqual((loaded.role, loaded.index_slug), ("SEO", "guru"))
        self.assertEqual(
            {s.name for s in loaded.skills},
            {path.parent.name for path in EXPORT.glob("*/SKILL.md")} | {"guru_heavy_humanizer_gate"},
        )
        for skill in loaded.skills:
            with self.subTest(skill=skill.name):
                self.assertGreaterEqual(len(set(skill.triggers)), 3)
                self.assertTrue(skill.inputs)
                self.assertTrue(skill.outputs)
                self.assertNotEqual(skill.instructions.strip(), program_kit.STUB)

    def test_source_instructions_and_six_parts(self):
        for skill in PROGRAM.skills:
            with self.subTest(skill=skill.name):
                headings = [skill.instructions.index(f"## {part}\n") for part in PARTS]
                self.assertEqual(headings, sorted(headings))
                if skill.name == "guru_heavy_humanizer_gate":
                    source = (REPO / "library/skills/shared/heavy_humanizer_gate/addenda/seo.md"
                              ).read_text(encoding="utf-8")
                else:
                    source = (EXPORT / skill.name / "SKILL.md").read_text(encoding="utf-8")
                source = re.sub(r"\bdevi\b", "voice-seat", source, flags=re.IGNORECASE)
                source = re.sub(r"\bbolt\b", "voice-seat", source, flags=re.IGNORECASE)
                self.assertIn(source, skill.instructions)
                if skill.name in ("guru_heavy_humanizer_gate", "guru_prompt_master_gate"):
                    gate = skill.name.removeprefix("guru_")
                    shared_path = REPO / "library" / "skills" / "shared" / gate / "SKILL.md"
                    self.assertIn(f"library/skills/shared/{gate}/SKILL.md", skill.instructions)
                    self.assertNotIn(shared_path.read_text(encoding="utf-8"), skill.instructions)
                scores = EXPORT / skill.name / "scores.md"
                if scores.is_file():
                    self.assertIn(scores.read_text(encoding="utf-8"), skill.instructions)
                self.assertNotRegex(skill.instructions, r"(?i)\b(?:devi|bolt)\b")

    def test_missing_sources_are_reported_and_held(self):
        skill = next(s for s in PROGRAM.skills if s.name == "guru_search_content")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(seo, "_EXPORT", Path(tmp)):
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                instructions = seo._instructions(skill.name, skill.triggers, skill.outputs)
            self.assertEqual(instructions, program_kit.STUB)
            self.assertIn("ERROR: SEO/guru_search_content", errors.getvalue())
            self.assertIn("guru_search_content/SKILL.md", errors.getvalue())
            pending = program_kit.Skill(skill.name, skill.triggers, instructions,
                                        inputs=skill.inputs, outputs=skill.outputs)
            index = program_kit.index_with_programs(
                {"entries": []}, [program_kit.Program("SEO", "seo", "search", [pending])]
            )
            self.assertEqual(skill_picker.preview(skill.triggers[0], index)["status"], "held")

    def test_missing_export_does_not_break_picker_loading(self):
        target = EXPORT / "guru_search_content" / "SKILL.md"
        original_read = Path.read_text

        def read_text(path, *args, **kwargs):
            if path == target:
                raise FileNotFoundError("missing test export")
            return original_read(path, *args, **kwargs)

        errors = io.StringIO()
        # Harness fix (Kali, 2026-12-03): load_index() now loads once per process and
        # caches the result, so this test's deliberately broken load stood in the cache and
        # made the next test see guru_search_content as pending. The cache is cleared
        # before the broken load and again after it; no assertion changed.
        skill_picker._INDEX_CACHE.clear()
        self.addCleanup(skill_picker._INDEX_CACHE.clear)
        with mock.patch.object(Path, "read_text", read_text), contextlib.redirect_stderr(errors):
            index = skill_picker.load_index()
        self.assertIn("ERROR: SEO/guru_search_content", errors.getvalue())
        self.assertEqual(skill_picker.preview("build a search intent map", index)["status"], "held")
        self.assertEqual(skill_picker.preview("rank on google", index)["skill"],
                         "search_intent_and_topical_systems")

    def test_empty_export_is_pending(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(seo, "_EXPORT", Path(tmp)):
            path = Path(tmp) / "guru_search_content"
            path.mkdir()
            (path / "SKILL.md").write_text("", encoding="utf-8")
            self.assertEqual(seo._instructions("guru_search_content", ["search"], ["result"]),
                             program_kit.STUB)

    def test_missing_shared_files_are_reported_and_held(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(seo, "_SHARED", Path(tmp)):
            for name in ("guru_heavy_humanizer_gate", "guru_prompt_master_gate"):
                with self.subTest(skill=name):
                    skill = next(s for s in PROGRAM.skills if s.name == name)
                    errors = io.StringIO()
                    with contextlib.redirect_stderr(errors):
                        instructions = seo._instructions(name, skill.triggers, skill.outputs)
                    self.assertEqual(instructions, program_kit.STUB)
                    self.assertIn(f"ERROR: SEO/{name}", errors.getvalue())
                    self.assertIn("SKILL.md", errors.getvalue())

    def test_missing_humanizer_addendum_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(seo, "_SHARED", Path(tmp)):
            gate = Path(tmp) / "heavy_humanizer_gate"
            gate.mkdir()
            (gate / "SKILL.md").write_text("shared gate", encoding="utf-8")
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                instructions = seo._instructions("guru_heavy_humanizer_gate", ["humanize"], ["verdict"])
            self.assertEqual(instructions, program_kit.STUB)
            self.assertIn("addenda/seo.md", errors.getvalue())

    def test_routing_cases_and_legacy_skill(self):
        index = skill_picker.load_index()
        cases = json.loads(Path(__file__).with_name("routing_cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len({case["skill"] for case in cases}), 3)
        for case in cases:
            with self.subTest(order=case["order"]):
                result = skill_picker.preview(case["order"], index)
                self.assertEqual(result["status"], "picked", result)
                self.assertEqual((result["desk"], result["slug"], result["skill"], result["program"]),
                                 ("SEO", "guru", case["skill"], case["program"]))
        for skill in PROGRAM.skills:
            for trigger in skill.triggers:
                with self.subTest(trigger=trigger):
                    result = skill_picker.preview(trigger, index)
                    self.assertEqual((result["status"], result["skill"]), ("picked", skill.name), result)
        legacy = next(e for e in index["entries"] if e["skill"] == "search_intent_and_topical_systems")
        self.assertFalse(legacy.get("pending", False))
        self.assertFalse(legacy.get("_program_kit", False))
        self.assertEqual(skill_picker.preview("rank on google", index)["skill"], legacy["skill"])


if __name__ == "__main__":
    unittest.main()
