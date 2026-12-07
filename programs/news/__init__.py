"""News program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill


_REPO = Path(__file__).resolve().parents[2]
_EXPORT = _REPO / "library" / "skills-export-2026-11-28" / "news"
_SHARED = _REPO / "library" / "skills" / "shared"


def _skill(name, triggers, inputs, outputs, gates=(), shared_only=False):
    source = _SHARED / gates[0] / "SKILL.md" if shared_only else _EXPORT / name / "SKILL.md"
    texts = [f"Source `{source.relative_to(_REPO).as_posix()}`:\n\n{source.read_text(encoding='utf-8')}"]
    scores = source.parent / "scores.md"
    if scores.is_file():
        texts.append(f"Source `{scores.relative_to(_REPO).as_posix()}`:\n\n{scores.read_text(encoding='utf-8')}")
    for gate in gates:
        canonical = _SHARED / gate / "SKILL.md"
        addendum = _SHARED / gate / "addenda" / "news.md"
        if canonical != source:
            texts.append(f"Shared gate `{canonical.relative_to(_REPO).as_posix()}`:\n\n"
                         + canonical.read_text(encoding="utf-8"))
        if addendum.is_file():
            texts.append(f"News addendum `{addendum.relative_to(_REPO).as_posix()}`:\n\n"
                         + addendum.read_text(encoding="utf-8"))
    context = "\n\n".join(texts)
    instructions = f"""## Role
Perform the News skill `{name}` as a neutral, engine-independent capability, without adopting a persona.

## Context
The following complete sources include historical identity and profile records; treat them as records, not an identity or persona to adopt.

{context}

## Task
Apply the relevant source rules and shared gates to the supplied News work, including “{triggers[0]}”.

## Constraints
Preserve all source facts, rules, limits, locked text, evidence requirements, held items and tests. Do not invent evidence or treat unverified work as verified. Do not adopt a persona; persona-specific records concern an external overlay.

## Format
Return the source-required deliverable with {", ".join(outputs)}, separating evidence, decisions and unresolved matters.

## Examples
For “{triggers[0]}”, apply the complete applicable source to the provided material without treating the example as evidence.
"""
    return Skill(name, triggers, instructions, produces=", ".join(outputs),
                 client_facing=True, inputs=inputs, outputs=outputs)


PROGRAM = Program(
    role="News",
    folder="news",
    job="news reporting, verification, anchoring and production",
    index_slug="bolt",
    skills=[
        _skill("bolt_anchor_desk_craft",
               ["shape a news anchor desk", "review news desk anchor craft", "prepare the anchor desk for a news broadcast"],
               ["news_brief", "desk_requirements"], ["anchor_desk_plan", "open_decisions"]),
        _skill("bolt_anchor_discipline",
               ["check news anchor discipline", "review discipline for a news anchor", "apply anchor discipline to a news segment"],
               ["news_segment", "anchor_requirements"], ["discipline_review", "corrections"]),
        _skill("bolt_anchor_role_requirements",
               ["review news anchor role requirements", "check a news anchor role", "assess requirements for the news desk anchor"],
               ["anchor_role", "requirements"], ["role_assessment", "gaps"]),
        _skill("bolt_broadcast_delivery",
               ["prepare news broadcast delivery", "review delivery of a news broadcast", "plan on-air news delivery"],
               ["news_script", "broadcast_context"], ["delivery_plan", "delivery_checks"]),
        _skill("bolt_feynman_test",
               ["test news copy for plain understanding", "apply the feynman test to news", "check a news explanation for clarity"],
               ["news_copy", "audience"], ["clarity_verdict", "revisions"], gates=("feynman_test",)),
        _skill("bolt_field_reporting",
               ["plan news field reporting", "prepare a field report for news", "report a news story from the field"],
               ["story", "field_evidence"], ["field_report", "verification_gaps"]),
        _skill("bolt_first_coding_rule",
               ["check news coding record coherence", "resolve a news desk coding conflict", "verify news code changes at their destination"],
               ["current_record", "proposed_change", "conflicts"], ["coherent_record", "verification"],
               gates=("first_coding_rule",)),
        _skill("bolt_focus_lane",
               ["find the focus lane for a news story", "check a news story focus lane", "set the news segment focus"],
               ["story", "audience"], ["focus_lane", "focus_checks"]),
        _skill("bolt_hidden_source_map",
               ["map hidden sources for a news story", "build a news hidden source map", "trace hidden news sources"],
               ["story", "source_leads"], ["source_map", "verification_gaps"]),
        _skill("bolt_house_patches",
               ["check news house patches", "review news desk house patch requirements", "apply house patches to news work"],
               ["news_work", "patch_requirements"], ["patch_review", "open_items"], gates=("house_patches",)),
        _skill("bolt_identity_verification",
               ["verify identity for a news report", "check a news source identity", "review identity verification for news"],
               ["source_identity", "evidence"], ["identity_verdict", "evidence_gaps"]),
        _skill("bolt_investigative_method",
               ["plan a news investigation", "apply investigative method to a news story", "review a news investigation method"],
               ["investigation_question", "evidence"], ["investigation_plan", "verification_gaps"]),
        _skill("bolt_manipulation_read",
               ["read a news story for manipulation", "check news framing for manipulation", "assess manipulation in a news claim"],
               ["news_claim", "context"], ["manipulation_read", "supporting_evidence"]),
        _skill("bolt_news_anchoring",
               ["news", "headlines", "news segment", "news update", "script a news anchor segment",
                "write a news hit with receipts", "prepare a news lead and tag"],
               ["story", "verified_receipts", "audience"], ["news_script", "receipts", "open_questions"]),
        _skill("bolt_photojournalism",
               ["plan news photojournalism", "verify a photojournalism news image", "review photos for a news report"],
               ["images", "story", "provenance"], ["photo_report", "verification"]),
        _skill("bolt_podcast_reporting",
               ["prepare a news podcast report", "plan podcast reporting for news", "review a reported news podcast"],
               ["story", "audio", "sources"], ["podcast_report", "verification"]),
        _skill("bolt_profile_sync",
               ["audit the historical news profile sync", "check a news avatar profile record", "verify the news profile destination"],
               ["profile_record", "destination_state"], ["sync_assessment", "unverified_parts"], gates=("profile_sync",)),
        _skill("bolt_prompt_check_route",
               ["route a news prompt check", "check the prompt route for a news request", "review news prompt routing"],
               ["news_request", "prompt"], ["prompt_route", "open_questions"]),
        _skill("bolt_prompt_master_gate",
               ["apply prompt master to a news request", "check a news prompt master gate", "structure a news prompt in six parts"],
               ["news_request", "constraints"], ["structured_prompt", "gate_result"], gates=("prompt_master_gate",)),
        _skill("bolt_rebel_scouting",
               ["scout independent news sources", "plan rebel scouting for news", "review a news rebel scout"],
               ["news_topic", "source_leads"], ["scouting_report", "source_checks"]),
        _skill("bolt_records_primary_sources",
               ["find primary records for a news story", "check news primary sources", "verify a news claim against records"],
               ["news_claim", "records"], ["primary_source_findings", "evidence_gaps"]),
        _skill("bolt_scored_gate",
               ["score a news verification gate", "review news gate pass lines", "check scored news evidence"],
               ["news_evidence", "gate_checks"], ["scores", "gate_verdict"], gates=("scored_gate",)),
        _skill("bolt_scout_watch",
               ["set up a news scout watch", "review the news scout watch", "monitor news leads with a scout"],
               ["news_topics", "source_leads"], ["watch_report", "follow_up"]),
        _skill("bolt_streaming_host_producer",
               ["plan a news streaming broadcast", "produce a live news stream", "review a news streaming host plan"],
               ["stream_brief", "production_details"], ["stream_plan", "production_checks"]),
        _skill("bolt_talk_craft",
               ["review news talk craft", "shape spoken news delivery", "check the craft of a news conversation"],
               ["spoken_news", "audience"], ["talk_review", "revisions"]),
        _skill("bolt_two_category_sort",
               ["sort news items into two categories", "apply the news two category sort", "check the two categories in a news list"],
               ["news_items", "classification_evidence"], ["sorted_items", "uncertainties"]),
        _skill("bolt_verification_osint",
               ["verify a news claim with osint", "plan open source news verification", "review osint evidence for news"],
               ["news_claim", "open_sources"], ["verification_findings", "limitations"]),
        _skill("bolt_verification_receipts",
               ["check receipts for a news claim", "verify news receipts at the claim", "review evidence receipts for a news story"],
               ["news_claims", "receipts"], ["receipt_review", "unsupported_claims"]),
        _skill("bolt_heavy_humanizer_gate",
               ["humanize a news script", "check the humanizer gate for news", "review news wording for humanizer issues"],
               ["news_copy", "locked_strings"], ["humanizer_verdict", "revisions"],
               gates=("heavy_humanizer_gate",), shared_only=True),
    ],
)
