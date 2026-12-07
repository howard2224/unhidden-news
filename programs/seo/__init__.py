"""Neutral Search and SEO Content program definition."""
from pathlib import Path
import re
import sys

from gatezero.program_kit import Program, Skill, STUB, skill_text


_REPO = Path(__file__).resolve().parents[2]
_EXPORT = _REPO / "library" / "skills-export-2026-11-28" / "seo"
_SHARED = _REPO / "library" / "skills" / "shared"


def _neutralize(source):
    source = re.sub(r"\bdevi\b", "voice-seat", source, flags=re.IGNORECASE)
    return re.sub(r"\bbolt\b", "voice-seat", source, flags=re.IGNORECASE)


def _read_required(path, name):
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"ERROR: SEO/{name} cannot read required instruction file {path}: {exc}",
              file=sys.stderr)
        return None


def _instructions(name, triggers, outputs):
    gate = {
        "guru_heavy_humanizer_gate": "heavy_humanizer_gate",
        "guru_prompt_master_gate": "prompt_master_gate",
    }.get(name)
    source_path = _EXPORT / name / "SKILL.md"
    if gate:
        shared = _SHARED / gate / "SKILL.md"
        shared_text = _read_required(shared, name)
        if not shared_text or not shared_text.strip():
            return STUB
        if gate == "heavy_humanizer_gate":
            source_path = _SHARED / gate / "addenda" / "seo.md"
        if gate == "heavy_humanizer_gate":
            source = _read_required(source_path, name)
        else:
            try:
                source = skill_text("seo", name, export_dir=_EXPORT, shared_dir=_SHARED)
            except (ValueError, OSError) as exc:
                print(f"ERROR: SEO/{name} cannot read required instruction file {source_path}: {exc}",
                      file=sys.stderr)
                source = None
        if source is None or not source.strip():
            return STUB
        source = (f"Apply the canonical shared gate at `library/skills/shared/{gate}/SKILL.md`.\n"
                  f"Apply the SEO-specific instructions below alongside it:\n\n{source}")
    else:
        try:
            source = skill_text("seo", name, export_dir=_EXPORT, shared_dir=_SHARED)
        except (ValueError, OSError) as exc:
            print(f"ERROR: SEO/{name} cannot read required instruction file {source_path}: {exc}",
                  file=sys.stderr)
            source = None
        if source is None or not source.strip():
            return STUB
    scores = _EXPORT / name / "scores.md"
    if scores.is_file():
        source += "\n" + scores.read_text(encoding="utf-8")
    source = _neutralize(source)
    return f"""## Role
Perform this Search and SEO Content skill as a neutral, engine-agnostic capability, without a persona.

## Context
The SEO-specific source is `{source_path.relative_to(_REPO).as_posix()}`.
Its rules and facts govern this skill.

## Task
Apply the following source to the requested search and SEO work:

{source}

## Constraints
Preserve the source's rules, facts, boundaries, required gates, pass lines, and unresolved matters.
Do not treat an unverified result as a pass or invent access, evidence, or approval.

## Format
Follow the source's required formats and labels; provide {", ".join(outputs)}.
Keep evidence, gaps, and unresolved items distinct.

## Examples
For example, “{triggers[0]}” requests this skill. Apply the source's examples and tests to the supplied material.
"""


_SKILLS = [
    (
        "guru_search_content",
        ["build a search intent map", "audit our website for search capture",
         "write a search optimized pillar page"],
        ["site_or_property", "audience", "search_data", "content"],
        ["intent_map", "search_content", "findings_and_gaps"],
        "search intent, SEO content, and search capture work",
        True,
    ),
    (
        "guru_feynman_test",
        ["make this seo report easy to understand", "check this search finding for clarity",
         "explain these keyword results simply"],
        ["search_finding", "audience"],
        ["clarity_verdict", "plain_language_revisions"],
        "a plain-language search finding review",
        False,
    ),
    (
        "guru_first_coding_rule",
        ["check the seo setup for conflicting states", "resolve search configuration conflicts before coding",
         "establish a coherent seo baseline"],
        ["current_search_state", "proposed_changes"],
        ["coherent_baseline", "conflicts_and_replacements"],
        "a coherent search configuration before building",
        False,
    ),
    (
        "guru_heavy_humanizer_gate",
        ["humanize this seo report", "check search copy for mechanical phrasing",
         "make this keyword report sound natural"],
        ["search_copy", "locked_content"],
        ["humanizer_verdict", "scores", "revisions"],
        "a humanizer gate for search work",
        False,
    ),
    (
        "guru_house_patches",
        ["check the search handoff against the original request",
         "assign different angles to seo research", "teach back this search concept"],
        ["original_request", "handoff", "search_work"],
        ["conduct_checks", "handoff_findings"],
        "search desk conduct and handoff checks",
        False,
    ),
    (
        "guru_prompt_master_gate",
        ["structure this seo request as a prompt", "turn this search audit into a six part prompt",
         "frame a keyword research dispatch"],
        ["search_request", "constraints"],
        ["structured_prompt", "clarifications"],
        "a structured prompt for search work",
        False,
    ),
    (
        "guru_scored_gate",
        ["score this seo audit against its pass lines", "record search gate checks and scores",
         "verify the numbers behind this seo verdict"],
        ["search_artifact", "gate_checks", "pass_lines"],
        ["check_scores", "gate_verdict", "scores_record"],
        "a scored search gate verdict",
        False,
    ),
]


PROGRAM = Program(
    role="SEO",
    folder="seo",
    job="search intent, SEO content, and search capture",
    index_slug="guru",
    skills=[
        Skill(name, triggers, _instructions(name, triggers, outputs),
              produces=produces, client_facing=client_facing, inputs=inputs, outputs=outputs)
        for name, triggers, inputs, outputs, produces, client_facing in _SKILLS
    ],
)
