# Sources for the Supervisor: Findings, Holds and the Recheck skill

Each source below contributed named practices to the skill. Only sources drawn on are listed.

- Wisegrid, "How to Inspect Construction Work": https://wisegrid.co/blog/how-to-inspect-construction-work/
  Contributed the findings discipline. One finding per row with location, description and evidence, and the three state movement of a finding through open, fixed and verified, with fixed standing as the maker's claim and verified as the checker's own re-inspection.

- ReportWalk, "Punch List Template": https://blog.reportwalk.com/punch-list-template/
  Contributed punch list practice. The row structure of a workable punch list, and the re-walk that starts from the original list and carries forward everything not verified closed.

- FTQ360, "The Power of Hold and Witness Points in Construction", read with ConcreteInfo's ITP anatomy writing and the Queensland MRTS50 hold point rules as carried by NVQ Diplomas: https://blog.ftq360.com/blog/the-power-of-hold-and-witness-points-in-construction
  Contributed hold points whole. Mandatory stops placed where work is about to be covered, a visible status on each hold that blocks the next step instead of relying on memory, and the release rule: a hold is released only by a release in the required form from the named releaser, and silence, absence and elapsed time release nothing.

- dsalathe, "The Oracle Is the Spec": https://blog.dsalathe.dev/posts/agent-factory/the-oracle-is-the-spec/
  Contributed the deviation register and the empty comparison rule. Every accepted divergence gets one entry naming what it excuses and what it does not, no waiver is written for unobserved behaviour, and a comparison that examined zero items is an error, never a pass.

- Martin Fowler, "Eradicating Non-Determinism in Tests" (2011): https://martinfowler.com/articles/nonDeterminism.html
  Contributed the rerun rule and, with the Google Testing Blog entry below, the flaky result treatment. A pass on rerun does not erase an observed failure; instability is classified and owned as a defect in its own right.

- Google Testing Blog, "Flaky Tests at Google and How We Mitigate Them" (John Micco, 2016): https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html
  Contributed the flaky result treatment. Variable results are labelled with their observation history, and a check is designed so its verdict can be trusted rather than retried into a pass. Attribution re-pointed 2026-11-18 under fix F3 of the harvest delta spec: this entry previously cited the blog's 2015 test-mix article, "Just Say No to More End-to-End Tests," whose subject is test mix, not flaky-result handling, and which does not carry this treatment. The post URL was verified directly by the Supervisor on 2026-11-18.

- Set Boundaries, AS9102 first article inspection and delta FAI practice: https://www.setboundaries.com/project-closeout/first-article-inspection-as9102/
  Contributed the delta recheck. After a change, re-inspect only the characteristics the change touched, tied by reference to the original full inspection, with the record showing exactly what the change affected.

- SEI, Coordinated Vulnerability Disclosure lessons: https://www.sei.cmu.edu/blog/protecting-ai-from-the-outside-in-the-case-for-coordinated-vulnerability-disclosure/
  Contributed the reproducibility bar. A finding carries the exact destination, the exact observed state and the exact gap, in a form the owning side can reproduce without asking; a finding that cannot be reproduced or localized is not yet a finding.

## Harvest second run, 2026-11-18: sources for the upgrade deltas

Provenance for the deltas coded from the Supervisor Skill Harvest second run delta spec. Drawn from the research returns behind that spec (angles 5, 6, and 7, plus P-170), never from the spec alone.

Angle 5, findings registers and corrective action:

- ASQ, Quality Progress, "Essential Evaluation": https://asq.org/quality-progress/articles/essential-evaluation?id=bc314ac44edc48579d6e9cf179a2599c
  Taken for effectiveness confirmed as a state of its own, effectiveness defined against root causes, and the detection-point check.
- Ideagen, "CAPA effectiveness check: define it before you close a CAPA": https://www.ideagen.com/thought-leadership/blog/capa-effectiveness-check-why-a-closed-capa-come-back
  Taken for the effectiveness criterion written when the finding opens, and the three distinct results: completed, verified, effectiveness confirmed.
- NovaQMS, "Nonconformance Management in a Digital QMS: NCR to Closure": https://www.novaqms.com/blog/nonconformance-management-digital-qms-ncr-closure/
  Taken for containment tracked as a separate recorded state from corrective action.
- SCPM, "Non-Conforming Part Machining: Corrective Steps": https://www.goscpm.com/post/non-conforming-part-machining-scpm-s-corrective-steps
  Taken for containment before analysis, correction split from corrective action, and a cause you cannot change named as a description, not a cause.
- Logincident, "Non-Conformance Report (NCR) Explained": https://www.logincident.com/glossary/quality-management/non-conformance-report/
  Taken for disposition of the defective artifact recorded with its named disposition authority.
- ISO Toolkits, "Nonconformity & Corrective Action": https://www.iso-toolkits.org/ISO-Nonconformity-and-Corrective-Action.html
  Taken for nonconformity, correction, and corrective action kept as three separate concepts in one record.
- FDA CAPA method as summarized at Greenlight Guru, "What is CAPA in the Medical Device Industry?": https://www.greenlight.guru/blog/what-is-capa-in-medical-device-industry
  Taken for detecting recurring quality problems as a register duty and verifying the action is effective and does no harm beside the fix.
- MedDeviceOnline, "The 10 Phases Of An Effective CAPA": https://www.meddeviceonline.com/doc/the-phases-of-an-effective-capa-0001
  Taken for verification of implementation and verification of effectiveness as separate phases, criteria predetermined before the check runs.
- QualityEngineer, "CAPA Effectiveness Metrics": https://app.qualityengineer.ai/blog/capa-effectiveness-metrics
  Taken for the register's headline numbers: recurrence rate as the headline, reopen rate beside it, aging split by phase.
- PolyglotSoft, "Why the Same Defect Returns Three Months Later": https://www.polyglotsoft.dev/en/blog/nonconformance-capa-8d-report-digital-quality-management-system
  Taken for repeats reopening the original row, the read-across sweep (horizontal deployment), and escalation of overdue items.
- iFactory, "CAPA Process Explained: From Investigation to Effectiveness Check": https://ifactoryapp.com/inspection-management/capa-process-explained-investigation-effectiveness
  Taken for the effectiveness step requiring a defined metric, a review period sized by repetitions, a data source, and a pass or fail determination.
- PharmaGuidances, "CAPA Effectiveness in the Pharma Industry": https://pharmaguidances.com/capa-effectiveness-pharma/
  Taken for intake triage of depth: not every deviation earns the full path; predefined escalation criteria for recurring events.

Angle 6, audit method:

- Compliance Seminars, PCAOB AS 2315 audit sampling guide, section on what happens when a deviation is found: https://www.compliance-seminars.com/post/pcaob-as-2315-audit-sampling-the-complete-auditor-s-guide
  Taken for deviation evaluation before filing: what happened, why, deliberate or not, repeated or not, clustered, and whether it implicates other claims.
- CPA Bear, audit evidence chapter (AU-C 500 as revised by SAS 142): https://book.cpabear.com/aud/audit-evidence-and-procedures/audit-evidence
  Taken for one accumulation for the whole job: all deviations on a job on one running list, with trivial defined strictly.

Angle 7, inspection craft:

- Lotus Arise study notes, Signal Detection Theory and Vigilance (summary of Green and Swets): https://lotusarise.com/signal-detection-theory-vigilance-psychology-optional/
  Taken for the failure component named on every FAILED: search (sensitivity, the eyes never reached it) versus decision (criterion, reached and called wrong).

Triangulation (Part 3, delta R15 of the delta spec):

- P-170, Triangulation Chain, Will's order of 2026-11-18, filed in the house patch register (UPDATES.md) and carried in the delta spec.
  Taken for every catch recording two findings: the drift itself, and the triangulation failure at the maker's desk, tracked per desk as their own count.
