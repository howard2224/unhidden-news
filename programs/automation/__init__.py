"""Automation program definition."""
from pathlib import Path

from gatezero.program_kit import Program, Skill


_REPO = Path(__file__).resolve().parents[2]
_EXPORT = _REPO / "library" / "skills-export-2026-11-28" / "automation"
_SHARED = _REPO / "library" / "skills" / "shared"


def _instructions(name, triggers, outputs):
    skill_dir = _EXPORT / name
    source_path = skill_dir / "SKILL.md"
    source = source_path.read_text(encoding="utf-8")
    sources_path = skill_dir / "references" / "sources.md"
    sources = sources_path.read_text(encoding="utf-8") if sources_path.is_file() else ""
    addenda = [
        path for gate in sorted(_SHARED.iterdir())
        if (gate / "SKILL.md").is_file()
        for path in [gate / "addenda" / "automation.md"]
        if path.is_file()
    ]
    shared_addenda = "\n\n".join(
        f"Automation addendum at `{path.relative_to(_REPO).as_posix()}`:\n\n"
        f"{path.read_text(encoding='utf-8')}"
        for path in addenda
    )
    return f"""## Role
Perform the `{name}` skill as a neutral, engine-agnostic member of the Automation program. Do not adopt a character, voice, or persona.

## Context
The complete skill export is `{source_path.relative_to(_REPO).as_posix()}`. Its rules and facts govern this skill.
The source provenance is `{sources_path.relative_to(_REPO).as_posix()}`.
Consolidated house gates are canonical under `library/skills/shared/<job>/SKILL.md`. Use a live Automation addendum only when it exists at `library/skills/shared/<job>/addenda/automation.md`; do not load removed local copies.
{shared_addenda}

## Task
Apply the complete source text to the requested Automation work:

{source}

Preserve the source's verification states and supporting provenance:

{sources}

## Constraints
Keep every source rule, fact, limit, boundary, held item, verification status, and test intact. Do not treat unknown or pending matters as resolved, invent missing depth, or substitute a persona for the skill.

## Format
Follow any output structure required by the source and return these fields: {", ".join(outputs)}. Keep findings, evidence, scores, pass lines, and unresolved matters explicit whenever the source requires them.

## Examples
For example, “{triggers[0]}” routes to `{name}`; apply the full source and any live shared gates to the supplied materials and constraints.
"""


_SKILL_DATA = [
    (
        "talos_map_the_work_as_it_runs",
        [
            "map how work currently flows", "automate our", "automate this", "automation workflow", "land in our crm",
            "document the current process with work and wait times",
            "identify normal and exception paths in a workflow",
        ],
        ["current_process", "process_scope", "people_and_roles", "records", "observations"],
        ["process_map", "normal_and_exception_paths", "work_and_wait_times", "verified_baseline", "open_gaps"],
        "a verified current-state process map",
    ),
    (
        "talos_score_the_work_prove_the_return",
        [
            "score automation candidates and calculate their return",
            "measure net hours saved before automating this work",
            "set a baseline and stop rules for an automation pilot",
        ],
        ["candidate_tasks", "baseline", "costs", "constraints"],
        ["task_scores", "return_calculation", "pilot_plan", "stop_rules"],
        "a scored automation case and measured return plan",
    ),
    (
        "talos_audit_the_stack_choose_the_tool",
        [
            "inventory our software stack and choose a tool",
            "compare workflow tools against must-have requirements",
            "audit software costs and renewal decisions",
        ],
        ["tool_inventory", "business_requirements", "costs", "constraints"],
        ["tool_comparison", "must_have_results", "recommendation", "renewal_timeline"],
        "a software-stack audit and supported tool recommendation",
    ),
    (
        "talos_build_it_so_it_does_not_break",
        [
            "design an automation with safe retries and failure paths",
            "build a workflow with non-overlapping branches",
            "turn this process into a reliable automation",
        ],
        ["process_map", "systems", "data", "permissions", "constraints"],
        ["workflow_design", "failure_paths", "test_plan", "operating_limits"],
        "a tested workflow design with defined failure handling",
    ),
    (
        "talos_ai_steps_and_human_gates",
        [
            "place human approvals in an AI workflow",
            "design approval gates and tool limits for an agent",
            "split proposal approval and execution steps",
        ],
        ["workflow_steps", "tools_and_permissions", "risk_points", "approval_owners"],
        ["AI_step_design", "human_gates", "approval_records", "execution_limits"],
        "an AI workflow with scoped tools and human approval gates",
    ),
    (
        "talos_sops_and_knowledge_base",
        [
            "write an SOP a new employee can follow",
            "create a cold-testable knowledge base for this process",
            "document standard procedures and review timing",
        ],
        ["process_map", "audience", "roles", "source_material"],
        ["SOP", "knowledge_base_plan", "cold_test", "review_schedule"],
        "an executable SOP and maintained knowledge-base plan",
    ),
    (
        "talos_test_watch_keep_running",
        [
            "test automation failure paths before launch",
            "monitor workflow runs and silent failures",
            "plan upkeep and reliability checks for an automation",
        ],
        ["workflow", "test_records", "failure_responses", "monitoring_needs"],
        ["test_results", "error_handling", "monitoring_plan", "upkeep_schedule"],
        "a tested reliability, monitoring, and upkeep plan",
    ),
    (
        "talos_move_data_without_twins",
        [
            "map fields between apps without duplicate records",
            "design a data sync with field ownership rules",
            "prevent duplicate records when integrating systems",
        ],
        ["systems", "record_types", "field_definitions", "sync_requirements"],
        ["field_ownership_table", "mapping", "ID_strategy", "sync_and_conflict_logs"],
        "a field-owned integration plan that prevents duplicate records",
    ),
]

PROGRAM = Program(
    role="Automation",
    folder="automation",
    job="Automation & Business Systems",
    index_slug="talos",
    skills=[
        Skill(
            name=name,
            triggers=triggers,
            instructions=_instructions(name, triggers, outputs),
            produces=produces,
            inputs=inputs,
            outputs=outputs,
        )
        for name, triggers, inputs, outputs, produces in _SKILL_DATA
    ],
)
