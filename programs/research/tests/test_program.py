#!/usr/bin/env python3
"""Tests for the neutral Research program and its routing cases."""
import json
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from gatezero import program_kit as K, skill_picker as P  # noqa: E402
from programs.research import PROGRAM  # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    print(("PASS: " if cond else "FAIL: ") + name + ("" if cond else " -- " + str(detail)[-400:]))
    if not cond:
        FAILS.append(name)


check("Research program loads", any(p.folder == "research" and p.role == "Research"
                                    for p in K.load_all()))
check("program has all twelve exported Research skills", len(PROGRAM.skills) == 12,
      [skill.name for skill in PROGRAM.skills])
check("skills have customer-facing trigger phrases and named inputs and outputs",
      all(len(skill.triggers) >= 3 and all(t.strip() for t in skill.triggers)
          and skill.inputs and skill.outputs for skill in PROGRAM.skills))
parts = ("## Role", "## Context", "## Task", "## Constraints", "## Format", "## Examples")
check("every skill has all six instruction parts and full exported text",
      all(all(part in skill.instructions for part in parts)
          and "Complete exported instruction text from the corresponding SKILL.md" in skill.instructions
          and "INSTRUCTIONS PENDING" not in skill.instructions
          for skill in PROGRAM.skills))
research_addenda = {
    "research_heavy_humanizer_gate":
        "This artifact is Research's own coded form of the heavy humanizer gate",
    "research_prompt_master_gate":
        "This file is Research's desk's own coded form of the Prompt Master hardwiring",
}
check("consolidated gate instructions include the Research addenda",
      all("## Research addendum" in next(skill.instructions for skill in PROGRAM.skills
                                         if skill.name == name)
          and text in next(skill.instructions for skill in PROGRAM.skills if skill.name == name)
          for name, text in research_addenda.items()))
check("house skill-formation gate is referenced from shared library, not copied",
      "library/skills/shared/skill_harvest_formation/SKILL.md" in
      next(skill.instructions for skill in PROGRAM.skills
           if skill.name == "research_dispatch_filing"))
check("program role and instructions are persona neutral",
      PROGRAM.role == "Research"
      and all("Sophia" not in skill.instructions for skill in PROGRAM.skills))

with (REPO / "skills" / "skill-index.json").open(encoding="utf-8") as fh:
    legacy_index = json.load(fh)
index = K.index_with_programs(legacy_index, [PROGRAM])
entries = {entry["skill"]: entry for entry in index["entries"]}
check("existing legacy landscape scan remains available",
      entries.get("niche_landscape_scan", {}).get("slug") == "sophia")
check("coded Research skills share the existing legacy folder slug",
      all(entries[skill.name]["slug"] == "sophia" for skill in PROGRAM.skills))
check("all program skills can be picked from their trigger phrases",
      all(any(P.preview(trigger, index).get("skill") == skill.name for trigger in skill.triggers)
          for skill in PROGRAM.skills))

with (Path(__file__).with_name("routing_cases.json")).open(encoding="utf-8") as fh:
    routing_cases = json.load(fh)
live_index = P.load_index()
check("routing cases include at least three sample orders", len(routing_cases) >= 3)
check("each sample order routes to its declared Research skill",
      all(case["skill"] in {skill.name for skill in PROGRAM.skills}
          and case["program"] == case["skill"]
          and P.preview(case["order"], live_index).get("skill") == case["skill"]
          for case in routing_cases), routing_cases)

print("RESULT: %s" % ("FAILED " + ", ".join(FAILS) if FAILS else "OK"))
sys.exit(1 if FAILS else 0)
