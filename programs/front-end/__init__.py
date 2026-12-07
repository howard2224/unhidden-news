"""Front-End program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill


_REPO = Path(__file__).resolve().parents[2]
_EXPORT = _REPO / "library" / "skills-export-2026-11-28" / "front-end"
_SHARED = _REPO / "library" / "skills" / "shared"
_GATES = {
    "front_end_design_tool_rule": "design_tool_rule",
    "front_end_feynman_test": "feynman_test",
    "front_end_first_coding_rule": "first_coding_rule",
    "front_end_scored_gate": "scored_gate",
    "front_end_heavy_humanizer_gate": "heavy_humanizer_gate",
    "front_end_prompt_master_gate": "prompt_master_gate",
}


def _instructions(name, triggers, outputs):
    source_path = _EXPORT / name / "SKILL.md"
    parts = []
    if source_path.is_file():
        parts.append(f"Complete Front-End source `{source_path.relative_to(_REPO)}`:\n\n"
                     + source_path.read_text(encoding="utf-8"))
        scores = source_path.parent / "scores.md"
        if scores.is_file():
            parts.append(f"Companion scores `{scores.relative_to(_REPO)}`:\n\n"
                         + scores.read_text(encoding="utf-8"))
    if name in _GATES:
        shared = _SHARED / _GATES[name]
        gate = shared / "SKILL.md"
        if not gate.is_file():
            raise FileNotFoundError(gate)
        parts.append(f"Use the canonical shared gate `{gate.relative_to(_REPO)}` "
                     "without copying or forking it.")
        addendum = shared / "addenda" / "front-end.md"
        if addendum.is_file():
            parts.append(f"Front-End addendum `{addendum.relative_to(_REPO)}`:\n\n"
                         + addendum.read_text(encoding="utf-8"))
        if name == "front_end_scored_gate":
            common = shared / "addenda" / "shared.md"
            parts.append(f"Shared scored-gate addendum `{common.relative_to(_REPO)}`:\n\n"
                         + common.read_text(encoding="utf-8"))
    if not parts:
        raise FileNotFoundError(source_path)
    return f"""## Role
Perform `{name}` as a neutral, engine-agnostic Front-End skill, without adopting a persona.

## Context
{chr(10).join(parts)}

## Task
Apply the complete source and applicable shared gates above to the requested Front-End work.

## Constraints
Preserve all source rules, facts, limits, evidence requirements, ownership, and unresolved states. Historical names describe the source record, not a persona. When a source names a removed local gate, use its canonical shared gate and Front-End addendum instead; do not read a removed copy. Do not invent evidence, approvals, or verdicts.

## Format
Follow the source's required format and return {", ".join(outputs)}, keeping missing evidence and unresolved matters explicit.

## Examples
For example, “{triggers[0]}” requests this skill; apply its full source and gates to the supplied materials.
"""


_SKILLS = [
    ("front_end_accessibility_method", ["audit front-end focus and motion", "review page labels and error states", "check website keyboard accessibility"], ["page", "accessibility_requirements"], ["accessibility_findings", "remediation"]),
    ("front_end_checkout_method", ["review checkout page friction", "improve the checkout form flow", "audit a front-end checkout"], ["checkout", "offer"], ["checkout_review", "changes"]),
    ("front_end_css_method", ["review front-end css architecture", "build responsive css for a page", "audit website styling rules"], ["page", "styles"], ["css_review", "implementation"]),
    ("front_end_design_tool_rule", ["check front-end design tool sequence", "use the design tool before page coding", "review the front-end design tool rule"], ["page_brief", "design_state"], ["design_tool_check", "next_steps"]),
    ("front_end_feynman_test", ["test website copy for first-read clarity", "check a front-end page for simple understanding", "review page clarity at a glance"], ["page_copy", "audience"], ["clarity_verdict", "findings"]),
    ("front_end_finish_gate_method", ["run the front-end finish gate", "check a website is finished before delivery", "review page completion evidence"], ["page", "completion_evidence"], ["finish_verdict", "remaining_work"]),
    ("front_end_first_coding_rule", ["check the front-end record before coding", "resolve conflicting website rules before a patch", "establish coherent page state before building"], ["existing_state", "proposed_change"], ["coherence_review", "conflicts"]),
    ("front_end_first_frame_thumbnails", ["plan the video first frame and thumbnail", "check thumbnail against the opening frame", "design a thumbnail promise for footage"], ["footage", "platform"], ["first_frame", "thumbnail_spec"]),
    ("front_end_format_retention", ["plan video format and retention", "choose video pacing from proven examples", "review episode structure for viewer retention"], ["footage", "lane_examples"], ["format_spec", "retention_plan"]),
    ("front_end_friction_surfaces", ["audit sales page friction surfaces", "find buyer friction across web surfaces", "review conversion friction on a website"], ["sales_surfaces", "buyer_context"], ["friction_findings", "recommendations"]),
    ("front_end_front_end", ["build a complete video packaging brief", "check the one promise across video packaging", "align video format hook title and thumbnail"], ["footage", "project", "platform"], ["format_spec", "hook_set", "packaging", "qc"]),
    ("front_end_headline_presell", ["review a landing page headline and presell", "write a web headline with presell", "audit the headline promise before the offer"], ["offer", "page_copy"], ["headline_review", "presell"]),
    ("front_end_homepage_placement", ["review homepage placement for an offer", "plan where homepage sections belong", "audit the homepage placement sequence"], ["homepage", "offer"], ["placement_plan", "findings"]),
    ("front_end_hooks", ["write ranked video opening hooks", "match spoken hook and on-screen text", "review a video hook with proven examples"], ["footage", "examples"], ["hook_options", "evidence"]),
    ("front_end_landing_method", ["build a landing page method", "product page", "a product page", "build a landing page", "waitlist page", "review landing page structure and conversion", "audit a landing page implementation"], ["landing_page", "offer"], ["landing_page_spec", "review"]),
    ("front_end_longform_video_pages", ["review long-form sales video pages", "plan a longform video page structure", "audit a video sales page"], ["page", "video", "offer"], ["page_review", "recommendations"]),
    ("front_end_performance_method", ["audit front-end page performance", "improve website loading performance", "review page speed and rendering"], ["page", "performance_evidence"], ["performance_findings", "improvements"]),
    ("front_end_pricing_page_surface", ["review pricing page surfaces", "audit a website pricing page", "plan a pricing page presentation"], ["pricing_page", "offer"], ["pricing_review", "recommendations"]),
    ("front_end_proof_surfaces", ["audit proof surfaces on a sales page", "place verified proof on a website", "review evidence behind page claims"], ["page", "proof"], ["proof_review", "unsupported_claims"]),
    ("front_end_scored_gate", ["score the front-end gate checks", "record website gate scores and pass lines", "review front-end scored verdict"], ["gate_results", "pass_lines"], ["scores", "gate_verdict"]),
    ("front_end_shortform_front_end", ["package a short-form video opening", "review shorts and reels front-end", "plan a shortform video hook and format"], ["footage", "platform"], ["shortform_spec", "hook"]),
    ("front_end_titles_packaging", ["write video titles against the footage", "build a video title and description package", "review video packaging for title honesty"], ["footage", "platform"], ["title_options", "packaging"]),
    ("front_end_typography_method", ["review front-end typography and readability", "choose responsive website type styles", "audit page typography hierarchy"], ["page", "type_styles"], ["typography_review", "type_spec"]),
    ("front_end_verification_method", ["verify a front-end change at its destination", "check website implementation against the brief", "record evidence for a page verification"], ["page", "requirements", "evidence"], ["verification_result", "unresolved_items"]),
    ("front_end_heavy_humanizer_gate", ["humanize front-end page copy", "run the humanizer gate on website text", "check front-end copy for mechanical phrasing"], ["page_copy", "locked_content"], ["humanizer_verdict", "checks"]),
    ("front_end_prompt_master_gate", ["structure a front-end build brief as a prompt", "run prompt master on a website plan", "check the front-end prompt and humanizer sequence"], ["order", "page_context"], ["structured_prompt", "gate_sequence"]),
]

PROGRAM = Program(
    role="Front-End",
    folder="front-end",
    job="web pages, front-end implementation, and video packaging",
    index_slug="janus",
    skills=[
        Skill(name, triggers, _instructions(name, triggers, outputs),
              produces=", ".join(outputs), inputs=inputs, outputs=outputs)
        for name, triggers, inputs, outputs in _SKILLS
    ],
)
