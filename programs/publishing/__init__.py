"""Publishing program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill


_REPO = Path(__file__).resolve().parents[2]
_EXPORT = _REPO / "library" / "skills-export-2026-11-28" / "publishing"
_SHARED = _REPO / "library" / "skills" / "shared"
_GATES = {
    "narada_first_coding_rule": "first_coding_rule",
    "narada_feynman_test": "feynman_test",
    "narada_heavy_humanizer_gate": "heavy_humanizer_gate",
    "narada_prompt_master_gate": "prompt_master_gate",
    "narada_scored_gate": "scored_gate",
}
_REMOVED = {"narada_heavy_humanizer_gate", "narada_prompt_master_gate"}


def _read(path):
    text = path.read_text(encoding="utf-8")
    for phrase in ("Work as Narada, Platforms.", "Work as Narada, the Platforms desk.",
                   "Work as Narada at the Platforms, Publishing & Repurposing desk."):
        text = text.replace(phrase, "Work at the Publishing desk.")
    return text


def _instructions(name, triggers, outputs):
    parts = []
    if name not in _REMOVED:
        source = _EXPORT / name / "SKILL.md"
        parts.append(f"Publishing source `{source.relative_to(_REPO).as_posix()}`:\n\n{_read(source)}")
        scores = source.parent / "scores.md"
        if scores.is_file():
            parts.append(f"Scores record `{scores.relative_to(_REPO).as_posix()}`:\n\n{_read(scores)}")
    if name in _GATES:
        shared = _SHARED / _GATES[name]
        canonical = shared / "SKILL.md"
        if not canonical.is_file():
            raise FileNotFoundError(canonical)
        parts.append(f"Use the canonical shared gate `{canonical.relative_to(_REPO).as_posix()}`.")
        addendum = shared / "addenda" / "publishing.md"
        if addendum.is_file():
            parts.append(f"Publishing addendum `{addendum.relative_to(_REPO).as_posix()}`:\n\n{_read(addendum)}")
        elif name in _REMOVED:
            raise FileNotFoundError(addendum)
    for gate in ("heavy_humanizer_gate", "prompt_master_gate"):
        canonical = _SHARED / gate / "SKILL.md"
        if not canonical.is_file():
            raise FileNotFoundError(canonical)
        parts.append(f"When the source names the {gate} house gate, use `{canonical.relative_to(_REPO).as_posix()}` and its Publishing addendum.")

    return f"""## Role
Perform `{name}` as a neutral, engine-agnostic Publishing skill, without adopting a persona.

## Context
{chr(10).join(parts)}

## Task
Apply the complete source and shared-gate requirements to the requested Publishing work.

## Constraints
Preserve every source rule, fact, limit, test, ownership statement and unresolved state. Historical names identify records, not personas. Use the canonical shared gates and their Publishing addenda rather than removed local copies. Do not invent evidence, approvals, scores, platform confirmation or settled decisions.

## Format
Follow the source's required format and return: {", ".join(outputs)}. Keep evidence, gate results and unresolved matters explicit.

## Examples
For example, “{triggers[0]}” routes to this skill; apply its full requirements to the supplied work.
"""


_SKILLS = [
    ("narada_consistency_craft",
     ["check consistency across publishing surfaces", "review a recurring thumbnail system", "align product images across a publishing series"],
     ["publishing_assets", "series_rules"], ["consistency_review", "discrepancies"], "a publishing consistency review"),
    ("narada_feynman_test",
     ["check a publishing brief for plain understanding", "test whether this post plan is easy to understand", "explain this publishing plan simply"],
     ["publishing_work", "audience"], ["understanding_review", "clarity_gaps"], "a publishing clarity check"),
    ("narada_first_coding_rule",
     ["check publishing code coherence before building", "resolve conflicting publishing skill patches", "verify the publishing coding state before changes"],
     ["current_state", "proposed_changes"], ["coherence_review", "conflicts"], "a publishing coding coherence review"),
    ("narada_heavy_humanizer_gate",
     ["humanize this publishing caption", "check publishing copy with the humanizer gate", "review the natural voice of this post plan"],
     ["publishing_copy", "audience"], ["gate_verdict", "scores"], "a publishing humanizer gate result"),
    ("narada_platforms",
     ["build a platform distribution matrix", "plan a thirty day publishing calendar", "audit a cross platform content spread"],
     ["finished_content", "platforms", "publishing_constraints"], ["distribution_matrix", "calendar", "unresolved_items"], "a platform distribution plan"),
    ("narada_prompt_master_gate",
     ["structure this publishing brief as a prompt", "check the prompt sequence for a post plan", "prepare a six part publishing prompt"],
     ["publishing_request", "governing_order"], ["structured_prompt", "gate_result"], "a structured publishing prompt"),
    ("narada_publishing_policy",
     ["verify a post before publishing", "check platform confirmation and live link", "triangulate this publishing package"],
     ["publishing_package", "instructions", "platform_evidence"], ["policy_checks", "publication_state"], "a publishing policy check"),
    ("narada_repurposing_pipeline",
     ["repurpose a long video into shorts", "repurpose this", "build a platform native clipping pipeline", "turn this long form source into short clips",
      "repurpose", "repurposing", "publish", "schedule the post"],
     ["source_content", "rights", "target_platforms"], ["clip_plan", "versions", "publishing_log"], "a repurposing pipeline"),
    ("narada_scored_gate",
     ["score this publishing gate", "record publishing checks against pass lines", "review the scores for a post verdict"],
     ["publishing_gate", "checks", "evidence"], ["scores", "gate_verdict"], "a scored publishing gate"),
    ("narada_shortform_account_health",
     ["diagnose a short form account before recovery", "review tiktok account distribution health", "assess instagram and threads account health"],
     ["account", "platform_evidence", "symptoms"], ["diagnosis", "recovery_plan"], "a short-form account diagnosis"),
    ("narada_unhidden_news_source",
     ["check the unhidden news source for this clip", "find publishing ideas in unhidden news", "verify the source of a news repurposing idea"],
     ["source_material", "clip_or_idea"], ["source_check", "origin_record"], "a publishing source check"),
    ("narada_x_facebook_publishing",
     ["plan publishing on x and facebook pages", "check x posting limits before publishing", "prepare a facebook page publishing route"],
     ["platform", "post", "account_access"], ["publishing_plan", "platform_checks"], "an X or Facebook publishing plan"),
    ("narada_youtube_publishing",
     ["upload to youtube", "publish on youtube", "youtube upload", "check youtube studio release settings"],
     ["video", "youtube_studio_state", "release_plan"], ["upload_plan", "publishing_log"], "a YouTube publishing plan"),
]

PROGRAM = Program(
    role="Publishing",
    folder="publishing",
    job="platform publishing, distribution and repurposing",
    index_slug="narada",
    skills=[
        Skill(name, triggers, _instructions(name, triggers, outputs), produces=produces,
              inputs=inputs, outputs=outputs)
        for name, triggers, inputs, outputs, produces in _SKILLS
    ],
)
