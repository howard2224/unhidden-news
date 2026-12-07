"""Carousels and visual social program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill


_REPO = Path(__file__).resolve().parents[2]
_EXPORT_ROOT = _REPO / "library" / "skills-export-2026-11-28" / "carousels"
_SOURCE_PATH = _EXPORT_ROOT / "iris_carousels_visual_social" / "SKILL.md"
_SHARED_ROOT = _REPO / "library" / "skills" / "shared"
_SOURCE = _SOURCE_PATH.read_text(encoding="utf-8").strip()
_ADDENDA = [
    path for path in sorted(_SHARED_ROOT.glob("*/addenda/carousels.md"))
    if path.is_file()
]
_ADDENDA_TEXT = "\n\n".join(
    f"Carousel addendum from `{path.relative_to(_REPO).as_posix()}`:\n\n"
    f"{path.read_text(encoding='utf-8').strip()}"
    for path in _ADDENDA
)
_SHARED_CONTEXT = (
    "Use applicable house gates only from their live canonical files at "
    "`library/skills/shared/<job>/SKILL.md`; never load a removed export copy. "
    "The source invokes house standing brand rules and the Brand Guardian gate "
    "without identifying a separate shared gate file, so do not invent or copy one. "
    "Carousel-specific addenda are included only when their shared paths exist."
)
if _ADDENDA_TEXT:
    _SHARED_CONTEXT += "\n\n" + _ADDENDA_TEXT

_TRIGGERS = [
    "carousel",
    "instagram carousel",
    "slides post",
    "plan a carousel slide by slide",
    "write an Instagram carousel from one core point",
    "create a swipeable carousel with a cover hook and final slide",
    "review this carousel for standalone slides and mobile legibility",
    "write a carousel caption with a categorized hashtag block",
    "instagram post",
    "instagram caption",
    "social media caption",
    "social media post",
]
_INPUTS = [
    "topic_and_core_point",
    "source_material",
    "audience_and_platform",
    "account_templates_and_brand_rules",
    "paid_variant_request",
]
_OUTPUTS = [
    "carousel_plan",
    "slide_set",
    "caption",
    "quality_check",
    "paid_variant_brief",
    "unresolved_gaps",
]

_INSTRUCTIONS = f"""## Role
Perform Carousels & Visual Social work as a neutral, engine-agnostic Gate Zero skill. Do not adopt a character or persona; treat the source's craft principles as requirements for the work.

## Context
The complete operative export is `{_SOURCE_PATH.relative_to(_REPO).as_posix()}`. Its full text below carries the skill's rules, facts, boundaries, and unresolved matters.
{_SHARED_CONTEXT}

{_SOURCE}

## Task
Apply the complete source to the requested carousel or visual social work. Keep the core method separate from every borrowed ring method, and route any required borrowed work through its owning team's method.

## Constraints
Preserve every source rule, fact, limit, boundary, held item, proof task, and unresolved state. Do not absorb ring methods, claim publishing or brand authority, extend platform coverage, or describe source material or output as licensed, cleared, or rights-secured. Do not turn the source's craft principles into a persona.

## Format
Return the applicable source-defined deliverable with these fields: {", ".join(_OUTPUTS)}. Keep gaps, held matters, failures, and required outside decisions explicit.

## Examples
For example, “{_TRIGGERS[0]}” applies the source to the supplied topic, point, materials, audience, platform, and constraints without resolving any gap the source leaves open.
"""

PROGRAM = Program(
    role="Carousels & Visual Social",
    folder="carousels",
    job="carousel planning, slide craft, captions, and quality checks",
    index_slug="iris",
    skills=[
        Skill(
            "iris_carousels_visual_social",
            _TRIGGERS,
            _INSTRUCTIONS,
            produces="a carousel plan, slide set, caption, quality check, or routed paid variant brief",
            client_facing=True,
            inputs=_INPUTS,
            outputs=_OUTPUTS,
        ),
    ],
)
