"""Audience program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill, skill_text


_REPO = Path(__file__).resolve().parents[2]
_EXPORT = _REPO / "library" / "skills-export-2026-11-28" / "audience"
_SHARED = _REPO / "library" / "skills" / "shared"
_SHARED_HUMANIZER = "library/skills/shared/heavy_humanizer_gate/SKILL.md"
_SHARED_PROMPT = "library/skills/shared/prompt_master_gate/SKILL.md"


def _read_required(path):
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ValueError(f"Audience program missing required source: {path}") from exc


def _instructions(name, triggers, outputs):
    if name == "annapurna_heavy_humanizer_gate":
        _read_required(_SHARED / "heavy_humanizer_gate" / "SKILL.md")
        addendum = _read_required(_SHARED / "heavy_humanizer_gate" / "addenda" / "audience.md")
        task = (
            f"Apply the canonical house gate at `{_SHARED_HUMANIZER}` to Audience work. "
            "Run Prompt Master first, then the humanizer before any action or outgoing words, "
            "including posts, captions, briefs, reports, scripts, funnels, and audience-facing "
            "material. Include its repetition scan and scored gate step. Apply the Audience "
            f"addendum at `library/skills/shared/heavy_humanizer_gate/addenda/audience.md`:\n{addendum}"
        )
    else:
        try:
            source = skill_text("audience", name, export_dir=_EXPORT, shared_dir=_SHARED)
        except ValueError as exc:
            raise ValueError(f"Audience program missing required source: {_EXPORT / name / 'SKILL.md'} ({name})") from exc
        scores = _EXPORT / name / "scores.md"
        if scores.is_file():
            source += "\n" + scores.read_text(encoding="utf-8")
        if name == "annapurna_prompt_master_gate":
            _read_required(_SHARED / "prompt_master_gate" / "SKILL.md")
            task = (f"Apply the shared prompt gate at `{_SHARED_PROMPT}` and the retained "
                    f"Audience-specific instructions below:\n{source}")
        else:
            task = f"Apply the complete exported instructions below:\n{source}"
    return f"""## Role
Perform this Audience skill as a neutral, engine-independent capability, not a persona.

## Context
The Audience source supplies the skill's rules and facts.
The house humanizer gate is referenced at `{_SHARED_HUMANIZER}`, not copied.

## Task
{task}

## Constraints
Preserve all applicable source rules, facts, tests, limits, evidence requirements, and unresolved decisions.
Do not treat pending or unverified material as approved.

## Format
Follow the source's required formats and verdicts. Return {", ".join(outputs)}, keeping missing evidence and
unresolved decisions explicit.

## Examples
For example, “{triggers[0]}” requests this skill. Apply the source's examples to the supplied material without
inventing facts or treating an example as evidence.
"""


_SKILLS = [
    ("annapurna_audience_growth",
     ["analyze our audience growth", "grow our following", "instagram following", "grow our audience", "more followers", "build an audience growth verdict", "review channel audience signals"],
     ["channel_data", "audience_evidence", "baseline"], ["verdict_sheet", "next_feed", "checkpoint"]),
    ("annapurna_campaign_alignment",
     ["check audience campaign alignment", "align this campaign with audience demand", "review campaign fit for viewers"],
     ["campaign", "audience_evidence"], ["alignment_findings", "campaign_actions"]),
    ("annapurna_feynman_test",
     ["test audience copy for clarity", "check if viewers understand this message", "simplify this audience explanation"],
     ["audience_message", "audience_context"], ["clarity_verdict", "corrections"]),
    ("annapurna_first_coding_rule",
     ["settle audience records before coding", "resolve conflicting audience instructions", "establish the audience coding baseline"],
     ["audience_records", "conflicts"], ["settled_baseline", "required_changes"]),
    ("annapurna_give_away_installation",
     ["design an audience giveaway installation", "plan a giveaway people can install", "build a useful audience giveaway"],
     ["audience_need", "giveaway_concept"], ["installation_plan", "giveaway_checks"]),
    ("annapurna_heavy_humanizer_gate",
     ["humanize this audience post", "check audience captions for repetition", "review audience writing for mechanical phrasing"],
     ["audience_draft", "context"], ["humanizer_verdict", "revisions"]),
    ("annapurna_launch_sunset_gates",
     ["set audience launch kill criteria", "plan a channel sunset", "review audience launch and sunset gates"],
     ["launch_plan", "economics", "audience_evidence"], ["gate_verdict", "sunset_plan"]),
    ("annapurna_live_teardown",
     ["plan a live audience teardown", "design a live teardown session", "review this live teardown format"],
     ["teardown_subject", "audience", "session_constraints"], ["teardown_plan", "follow_up"]),
    ("annapurna_membership_community",
     ["design an audience membership community", "plan a paid audience community", "review community membership retention"],
     ["audience", "membership_offer", "community_data"], ["community_plan", "retention_checks"]),
    ("annapurna_prompt_master_gate",
     ["frame this audience request as a prompt", "prepare an audience prompt brief", "structure an audience work request"],
     ["request", "audience_context"], ["structured_prompt"]),
    ("annapurna_scored_gate",
     ["score this audience gate", "record audience gate pass lines", "check audience gate scores"],
     ["gate_checks", "evidence"], ["scores", "gate_verdict"]),
    ("annapurna_session_packaging",
     ["package an audience session", "plan the audience session offer", "review session packaging for viewers"],
     ["session", "audience", "offer"], ["session_package", "follow_up"]),
    ("annapurna_signal_reading",
     ["read audience behavior signals", "interpret viewer demand signals", "analyze audience signal patterns"],
     ["audience_signals", "baseline", "evidence"], ["signal_reading", "next_actions"]),
    ("annapurna_small_rooms",
     ["plan a small audience room", "design an intimate audience gathering", "grow through small community rooms"],
     ["audience", "room_purpose", "constraints"], ["room_plan", "follow_up"]),
    ("annapurna_synthetic_disclosure",
     ["disclose synthetic content to viewers", "check audience ai disclosure", "label generated content for the audience"],
     ["content", "production_method", "audience"], ["disclosure", "disclosure_review"]),
    ("annapurna_talk_funnels",
     ["build an audience talk funnel", "design a talk to offer funnel", "plan a speaking funnel for viewers"],
     ["talk", "audience", "offer"], ["funnel_plan", "gate_checks"]),
    ("annapurna_trades_challenge",
     ["design a trades audience challenge", "plan a challenge for tradespeople", "build a trades community challenge"],
     ["trade", "audience", "challenge_goal"], ["challenge_plan", "success_checks"]),
    ("annapurna_unhidden_news_source",
     ["find the unhidden news source", "check unhidden news sourcing", "identify the original unhidden news source"],
     ["news_item", "source_material"], ["source_record", "verification_status"]),
]


PROGRAM = Program(
    role="Audience",
    folder="audience",
    job="audience, growth, and engagement",
    index_slug="annapurna",
    skills=[
        Skill(name, triggers, _instructions(name, triggers, outputs),
              produces=outputs[0].replace("_", " "), inputs=inputs, outputs=outputs)
        for name, triggers, inputs, outputs in _SKILLS
    ],
)
