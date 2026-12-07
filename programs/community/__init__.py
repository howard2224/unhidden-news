"""Community program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill, skill_text


_REPO = Path(__file__).resolve().parents[2]
_SOURCE = (
    _REPO
    / "library"
    / "skills-export-2026-11-28"
    / "community"
    / "hestia_community"
)
_SHARED_GATES = (
    "library/skills/shared/house_patches/SKILL.md",
    "library/skills/shared/prompt_master_gate/SKILL.md",
    "library/skills/shared/heavy_humanizer_gate/SKILL.md",
    "library/skills/shared/scored_gate/SKILL.md",
    "library/skills/shared/feynman_test/SKILL.md",
)


def _instructions():
    skill = skill_text("community", "hestia_community").strip()
    inheritance = (_SOURCE / "INHERITANCE.md").read_text(encoding="utf-8").strip()
    shared = "\n".join(f"- `{path}`" for path in _SHARED_GATES)
    return f"""## Role
Perform Community program work as a neutral, engine-agnostic Gate Zero skill. Do not adopt a character, voice, or persona.

## Context
The complete exported skill and its inheritance record follow. Their rules, facts, boundaries, and open items govern this work.

{skill}

{inheritance}

The canonical shared house gates are referenced here and are not copied into this skill:
{shared}
The requested `addenda/community.md` is not present under `library/skills/shared` in this checkout. Do not infer its contents or substitute a removed copy; keep this missing source explicit wherever it affects the work.

## Task
Complete the requested Community work against the supplied community record, using the full source text above.

## Constraints
Preserve every source rule, fact, limit, held item, named fence, test, and ownership statement. Keep unresolved matters explicit, honor the lane boundaries, and use the canonical shared gates by reference.

## Format
Follow the source's output forms and required structures. Return the requested deliverable, record updates, and unresolved items or referrals.

## Examples
For example, “launch an owner-operated customer community” routes to this skill. Apply the full source text and relevant shared gates to the supplied record and constraints.
"""


PROGRAM = Program(
    role="Community",
    folder="community",
    job="community design, launch, operations, member care, and events",
    index_slug="hestia",
    skills=[
        Skill(
            name="hestia_community",
            triggers=[
                "launch an owner-operated customer community", "launch a paid community", "launch an online community", "plan a paid community",
                "write a weekly member engagement rhythm",
                "moderate a community member dispute",
                "plan a run of show for a community event",
            ],
            instructions=_instructions(),
            produces="a community plan, operating deliverable, or member-care action",
            client_facing=True,
            inputs=[
                "community_record",
                "request",
                "audience_and_voice_samples",
                "capacity_constraints",
            ],
            outputs=[
                "community_deliverable",
                "community_record_updates",
                "unresolved_items_and_referrals",
            ],
        )
    ],
)
