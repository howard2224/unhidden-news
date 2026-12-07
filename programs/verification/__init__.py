from gatezero.program_kit import Program, Skill, skill_text
from gatezero.six_part import format_skill

def _instructions(skill_name):
    return skill_text("verification", skill_name)


PROGRAM = Program(
    role="Verification",
    folder="verification",
    index_slug="supervisor",
    job="a fact check of the work",
    skills=[
        Skill(
            "supervisor_adversarial_pass",
            ["verify", "double-check", "fact check", "challenge a completion claim"],
            _instructions("supervisor_adversarial_pass"),
            produces="a fact check of the work",
            inputs=["completion_claim", "order_of_record", "destination_evidence"],
            outputs=["adversarial_findings", "disconfirming_reads", "verdict"],
        ),
        Skill(
            "supervisor_claim_intake",
            ["claim intake", "name the oracle", "balloon the order"],
            _instructions("supervisor_claim_intake"),
            produces="numbered checkable claims with named oracles",
            inputs=["completion_claim", "order_of_record", "maker_evidence"],
            outputs=["numbered_claims", "oracle", "claim_records"],
        ),
        Skill(
            "supervisor_destination_check",
            ["destination check", "inspect the live destination", "check delivered work"],
            _instructions("supervisor_destination_check"),
            produces="destination reads and per-claim verdicts",
            inputs=["numbered_claims", "order_of_record", "destination", "evidence"],
            outputs=["destination_reads", "pillar_verdicts", "session_sheet"],
        ),
        Skill(
            "supervisor_evidence_standard",
            ["evidence standard", "assess evidence reliability", "evaluate check evidence"],
            _instructions("supervisor_evidence_standard"),
            produces="an evidence assessment for each claim",
            inputs=["claims", "order_of_record", "destination", "evidence"],
            outputs=["evidence_assessment", "reliance_judgment", "verdict_support"],
        ),
        Skill(
            "supervisor_findings_register",
            ["findings register", "track verification findings", "recheck a fixed finding"],
            _instructions("supervisor_findings_register"),
            produces="tracked findings, holds, and recheck verdicts",
            inputs=["findings", "destination_state", "fix_evidence"],
            outputs=["finding_rows", "hold_status", "recheck_verdicts"],
        ),
        Skill(
            "supervisor_handoff_check",
            ["check this hand-off", "is this plan haiku-proof", "check plan readability",
             "haiku bar check"],
            _instructions("supervisor_handoff_check"),
            produces="checker findings and cold-run trips for a plan",
            inputs=["plan_file", "handoff_note"],
            outputs=["checker_findings", "cold_run_trips", "verdict"],
        ),
    ],
)

for skill in PROGRAM.skills:
    skill.instructions = format_skill(PROGRAM.role, skill.produces, skill.instructions,
                                      skill.triggers, skill.inputs, skill.outputs)
