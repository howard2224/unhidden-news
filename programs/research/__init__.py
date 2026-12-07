"""Neutral Research program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill, skill_text


_EXPORT_DIR = (
    Path(__file__).resolve().parents[2]
    / "library"
    / "skills-export-2026-11-28"
    / "research"
)


def _instructions(name: str, context: str) -> str:
    source_name = name.replace("research_", "sophia_", 1)
    source = skill_text("research", source_name)
    source = source.replace("Sophia", "Research").replace("sophia_", "research_")
    for exported_skill in _EXPORT_DIR.iterdir():
        source = source.replace(
            f" (~/workspace/custom-skills/{exported_skill.name}/SKILL.md)", ""
        )
    source = source.replace(
        "~/workspace/custom-skills/prompt_master/",
        "library/skills/shared/prompt_master/",
    )
    source = source.replace(
        "The house's skill_harvest_formation skill stays the house's procedure "
        "and is not merged into this skill",
        "The house's skill_harvest_formation procedure at "
        "library/skills/shared/skill_harvest_formation/SKILL.md remains the "
        "house procedure and is referenced, not copied into this skill",
    )
    for shared_name in ("heavy_humanizer_gate", "scored_gate", "custody",
                        "document_verification"):
        source = source.replace(
            f" (~/workspace/custom-skills/sophia_{shared_name}/SKILL.md)", ""
        )
    return (
        "## Role\n"
        "A neutral Research program capability; do not adopt a persona.\n\n"
        "## Context\n"
        f"{context}\n"
        "Complete exported instruction text from the corresponding SKILL.md under "
        "library/skills-export-2026-11-28/research/ or its consolidated shared skill "
        "and addendum.\n\n"
        "## Task\n"
        f"{context}\n\n"
        f"{source.rstrip()}\n\n"
        "## Constraints\n"
        "Apply every source rule, fence, ordering requirement, named check, and failure "
        "state without weakening or omitting it.\n\n"
        "## Format\n"
        "Use the deliverables, labels, and formats required by the source instructions.\n\n"
        "## Examples\n"
        "Treat every worked example and test in the source instructions as an acceptance "
        "example for this skill."
    )


PROGRAM = Program(
    role="Research",
    folder="research",
    job="research and source verification",
    index_slug="sophia",
    skills=[
        Skill(
            "research_custody",
            ["archive this source before analysis", "preserve a copy and hash it",
             "create a chain of custody log"],
            _instructions("research_custody", "Preserve source material and document its custody."),
            produces="a preserved source, hash, and custody record",
            inputs=["source_material", "analysis_request"],
            outputs=["archived_copy", "sha256_hash", "custody_log"],
        ),
        Skill(
            "research_data_verification",
            ["verify this dataset before using numbers", "check this spreadsheet's data quality",
             "recompute totals and check missing values"],
            _instructions("research_data_verification", "Verify datasets before relying on their figures."),
            produces="a verified dataset and reproducible data diary",
            inputs=["dataset", "methodology", "analysis_request"],
            outputs=["verification_record", "recomputed_totals", "data_diary"],
        ),
        Skill(
            "research_dispatch_filing",
            ["review these research assignments before dispatch",
             "file each return when it arrives",
             "check the brief includes every boundary"],
            _instructions("research_dispatch_filing", "Gate research dispatches and file each return."),
            produces="a gated dispatch and honestly labelled return files",
            inputs=["assignment_list", "briefs", "returns"],
            outputs=["dispatch_gate", "filed_returns", "filing_gaps"],
        ),
        Skill(
            "research_document_verification",
            ["verify this document's metadata and integrity",
             "check a file's signature and redactions",
             "compare this document with the official template"],
            _instructions("research_document_verification", "Verify document origin, integrity, and comparison."),
            produces="a document verification record",
            inputs=["document", "claimed_origin", "comparison_records"],
            outputs=["metadata_checks", "integrity_checks", "document_verdict"],
        ),
        Skill(
            "research_feynman_test",
            ["make this report clear at a glance", "check whether this explanation is simple",
             "rewrite this finding so anyone understands"],
            _instructions("research_feynman_test", "Test whether research findings are simply understood."),
            produces="a clear presentation of verified findings",
            inputs=["research_report", "intended_reader"],
            outputs=["clear_report", "readability_check"],
        ),
        Skill(
            "research_first_coding_rule",
            ["check the current state before coding",
             "resolve conflicting records before building",
             "reconcile drift before applying a patch"],
            _instructions("research_first_coding_rule", "Establish a coherent record before coding or patching."),
            produces="a coherent baseline and conflict resolution record",
            inputs=["current_state", "coding_request"],
            outputs=["coherent_baseline", "conflict_log", "verified_changes"],
        ),
        Skill(
            "research_harvest_plain_report",
            ["write the closing report for this research harvest",
             "summarize what the research sift kept and cut",
             "prepare a plain report with findings and destination"],
            _instructions("research_harvest_plain_report", "Close each harvest with a complete plain report."),
            produces="a plain-language harvest report",
            inputs=["harvest_results", "sift_decisions", "gate_scores"],
            outputs=["closing_report", "sift_record", "report_destination"],
        ),
        Skill(
            "research_heavy_humanizer_gate",
            ["humanize this research writing", "check this response for plain human language",
             "review wording before it leaves the research desk"],
            _instructions("research_heavy_humanizer_gate", "Apply the research wording gate before communication."),
            produces="humanized research wording with gate results",
            inputs=["outgoing_text", "protected_facts"],
            outputs=["humanized_text", "gate_checks", "gate_scores"],
        ),
        Skill(
            "research_lateral_reading",
            ["trace this claim back to its original source",
             "check a source by reading beyond its page",
             "verify this claim with lateral reading"],
            _instructions("research_lateral_reading", "Verify sources through lateral reading and upstreaming."),
            produces="a source judgment with claim provenance",
            inputs=["claim", "source_page"],
            outputs=["upstream_source", "source_checks", "claim_judgment"],
        ),
        Skill(
            "research_prompt_master_gate",
            ["structure this research task as a prompt",
             "write the six-part brief before research",
             "check the prompt before taking action"],
            _instructions("research_prompt_master_gate", "Put each research thought into the six-part prompt form."),
            produces="a six-part research prompt and gate sequence",
            inputs=["request", "governing_order", "roster"],
            outputs=["six_part_prompt", "roster_check", "gate_sequence"],
        ),
        Skill(
            "research_record_of_record",
            ["answer this from the record of record",
             "resolve conflict with the filed record",
             "verify which record defines this"],
            _instructions("research_record_of_record", "Answer record questions from the stated authority hierarchy."),
            produces="a sourced answer with its authority level",
            inputs=["question", "candidate_records"],
            outputs=["sourced_answer", "authority_level", "verification_status"],
        ),
        Skill(
            "research_scored_gate",
            ["score these research gate checks",
             "attach scores to this research verdict",
             "check the pass lines for each gate"],
            _instructions("research_scored_gate", "Issue research gate verdicts only with scored checks."),
            produces="a scored gate verdict",
            inputs=["gate_checks", "observations"],
            outputs=["scored_verdict", "check_results", "pass_line_results"],
        ),
    ],
)
