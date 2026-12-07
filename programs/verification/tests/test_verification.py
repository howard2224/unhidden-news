#!/usr/bin/env python3
"""Tests for the Verification program."""
import json
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
from gatezero import program_kit as K, skill_picker as P  # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    print(("PASS: " if cond else "FAIL: ") + name + ("" if cond else " -- " + str(detail)[-400:]))
    if not cond:
        FAILS.append(name)


programs = K.load_all(REPO / "programs")
program = next((p for p in programs if p.folder == "verification"), None)
with (REPO / "skills" / "supervisor" / "AGENT.json").open(encoding="utf-8") as fh:
    agent = json.load(fh)
with (REPO / "skills" / "skill-index.json").open(encoding="utf-8") as fh:
    source_index = json.load(fh)

check("Verification program loads", program is not None, programs)
expected_skills = agent["harvested_skills_inventory"]
check("program contains the complete Supervisor skill inventory",
      program is not None and [skill.name for skill in program.skills] == expected_skills)
check("program index preserves the Supervisor source folder",
      program is not None and program.index_slug == "supervisor")

indexed = {entry["skill"]: entry for entry in source_index["entries"]
           if entry.get("slug") == "supervisor"}
program_skills = {skill.name: skill for skill in program.skills} if program else {}
check("program keeps every distinct indexed trigger",
      program is not None and all(
          set(tuple(P.words(trigger)) for trigger in entry["triggers"])
          <= set(tuple(P.words(trigger)) for trigger in program_skills[entry["skill"]].triggers)
          for entry in indexed.values()
          if entry["skill"] in program_skills
      ))
check("all skills have S2 trigger, input, and output contracts",
      program is not None and all(len(skill.triggers) >= 3 and skill.inputs and skill.outputs
                                  for skill in program.skills))
check("instructions come from neutral skill-specific exports",
      program is not None and all(
          "Bird Dog" not in skill.instructions
          and (REPO / "library" / "skills-export-2026-11-28" / "verification" / skill.name
               / "SKILL.md").read_text(encoding="utf-8") in skill.instructions
          for skill in program.skills
      ))
program_index = K.index_with_programs(source_index, [program] if program else [])
check("all Verification skills are active and indexed under skills/supervisor",
      all(not entry.get("pending") and entry["slug"] == "supervisor"
          for entry in program_index["entries"] if entry.get("desk") == "Verification"))
for skill in program.skills:
    pick = P.preview(skill.triggers[0], program_index)
    check(skill.name + " routes from its trigger",
          pick["status"] == "picked" and pick["skill"] == skill.name, pick)

with (REPO / "skills" / "supervisor" / "rules.json").open(encoding="utf-8") as fh:
    rules = json.load(fh)
check("Supervisor rules remain JSON data",
      isinstance(rules.get("rules"), list) and [rule["id"] for rule in rules["rules"]] == ["R1", "R2", "H1", "H2"])

print("RESULT: %s" % ("FAILED " + ", ".join(FAILS) if FAILS else "OK"))
sys.exit(1 if FAILS else 0)
