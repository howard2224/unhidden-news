# Sources for the Supervisor: Claim Intake and the Oracle skill

The sources the intake method was drawn from. Only sources actually used are listed.

- Set Boundaries, "First Article Inspection, AS9102": https://www.setboundaries.com/project-closeout/first-article-inspection-as9102/
  Contributed the ballooning discipline and the three form structure: number every characteristic on the order, notes and referenced documents included, then account for identity, inputs and characteristics in that order.

- QA-Report, "First Article Inspection Process": https://blog.qa-report.com/blog/first-article-inspection-process
  Contributed the process framing for ballooning a requirement set into a completeness checklist before inspection begins, so coverage is proven against the list rather than argued afterward.

- SEI Blog, "The Challenges of Testing in a Non-Deterministic World": https://insights.sei.cmu.edu/sei_blog/2017/01/the-challenges-of-testing-in-a-non-deterministic-world.html
  Contributed the oracle requirement: a check is only as sound as the explicit standard it judges against, and a claim with no oracle is unverifiable by definition.

- NASA, IV&V Overview: https://www.nasa.gov/ivv-overview
  Contributed the independence frame: the checker is named separately from the maker, forms its own read of the requirement, and judges the deliverable against the requirement of record rather than the maker's account of it.

- Lisa Crispin, "Experiment: Example Mapping": https://lisacrispin.com/2016/06/02/experiment-example-mapping/
  Contributed the red card rule: a question nobody in the room can answer marks the item not ready to build or to check, and the question is raised before work starts, not discovered after.

- Ministry of Testing, "Using an Agile Definition of Done to Promote a Quality Culture": http://www.ministryoftesting.com/articles/using-an-agile-definition-of-done-to-promote-a-quality-culture
  Contributed the author absent test and the treatment of vague criteria: an expected result must be clear without its author present to explain it, and unclear criteria are a defect to report.

- First Draft News, "Verification as a Process": https://firstdraftnews.org/articles/verification-as-a-process-tools-and-techniques-to-get-to-the-truth/
  Contributed the pillar split, adapted from its five pillars of verification: grade what was ordered, what was produced, who produced it, when, and where it was placed as separate questions.

- Duke Reporters' Lab, Fact-Checking: https://reporterslab.org/category/fact-checking/
  Contributed the fixed claim record format, modelled on ClaimReview structure: claim as stated, claimant, rating and date in one standard shape, so patterns across many checked claims become visible.

## Harvest second run, 2026-11-18: sources for the upgrade deltas

Provenance for the deltas coded from the Supervisor Skill Harvest second run delta spec. Drawn from the research returns behind that spec (angles 4 and 11, plus P-170), never from the spec alone.

Angle 4, requirements quality and traceability:

- INCOSE Guide to Writing Requirements v4, summary sheet (INCOSE Requirements Working Group): https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2
  Taken for the set level audit of the ballooned list (duplication, conflict, completeness judged as set characteristics), the banned term scan, the singularity split, and rationale kept in its own field.

- Jama Software, INCOSE Requirements Writing Guide: Rules and Checklists: https://www.jamasoftware.com/legacy/requirements-management-guide/writing-requirements/incose-requirements-writing-guide/
  Taken for the statement level and set level rules in practice, including glossary discipline behind the standing glossary check.

- NASA Software Engineering Handbook, SWE-052 and SWE-059, bidirectional traceability: https://swehb.nasa.gov/plugins/viewsource/viewpagesrc.action?pageId=16450285 and https://swehb.nasa.gov/plugins/viewsource/viewpagesrc.action?pageId=16449675
  Taken for the orphan sweep: the backward trace run beside the forward trace, every element of the finished work walked back to a numbered claim.

- NASA Systems Engineering Handbook extract (traceability definitions, requirements management, self-derived requirements, verification matrix): https://github.com/dim-pan/blueprint/blob/HEAD/resources/extracts/nasa_se_handbook_extract.md
  Taken for verification method assigned at intake and for the treatment of self-derived (unnecessary) claims.

- NASA Systems Engineering Handbook requirements checklist mapping: https://www.reusecompany.com/wp-content/uploads/2020/10/NASA-Reqs-Checklist-mapping-by-TRC-metrics.pdf
  Taken for the necessity question on derived claims and the traceability review questions at intake.

- Hitt, How to Build a Requirements Traceability Matrix: https://se.hitthosting.com/blog/requirements-traceability-matrix-guide
  Taken for suspect verdicts: links and verdicts flagged suspect when the wording changes after evidence was gathered, and for verification method tagging.

- Ajisegiri, Model-Based Systems Engineering and Requirements Traceability: https://www.abdulmalikajisegiri.com/research/mbse-requirements-traceability
  Taken for typed links on the claim record (forward trace proves coverage, backward trace proves necessity) and for evidence re-earned after change.

- QA Sphere, Requirements Traceability Matrix: Template and How to Build One: https://qasphere.com/blog/requirements-traceability-matrix/
  Taken for the backward trace finding orphans and for every gap getting a recorded decision.

Angle 11, instruction weaving and interaction:

- IETF Internet-Draft, FI Problem Statement (Crespo and Logrippo, SIPPING WG): https://datatracker.ietf.org/doc/html/draft-cl-sipping-fi-problem-00
  Taken for the interaction frame behind the benchmark interaction pairs: independently sound wants interfering in combination, sorted by detection, avoidance, resolution.

- Jia and Atlee, Run-Time Management of Feature Interactions (University of Waterloo): https://cs.uwaterloo.ca/~jmatlee/Papers/CBSE03.pdf
  Taken for the shared data scan idea carried into intake: wants that modify the same shared thing collide, and the collision is named at intake.

- Holarch, How to Write Good System Requirements: https://holarch.app/guides/how-to-write-requirements/
  Taken for set level characteristics and rationale practice at intake.

- Carson, Formalizing Requirements Verification and Validation (INCOSE 2018): https://www.incose.org/wp-content/uploads/legacy/presentation/IS2018-pdf/6-6-1.pdf
  Taken for the set judged on completeness, consistency, feasibility, and correctness as a set.

- Jama Software, INCOSE Requirements Writing Guide: Rules and Checklists: https://www.jamasoftware.com/legacy/requirements-management-guide/writing-requirements/incose-requirements-writing-guide/
  Taken for grouping related requirements to expose gaps and conflicts, and for glossary discipline.

- Visure Solutions, How to Handle Conflicting Requirements in Business Systems: https://visuresolutions.com/alm-guide/conflicting-requirements/
  Taken for conflict causes named at intake and the resolution sequence that ends in a question to the order giver, not a private ranking.

- ICSoft, Requirements Engineering Guide: https://www.icsoft.org/software-engineering/requirements-engineering/
  Taken for analysis as the hunt for duplicates, contradictions, and impossible combinations, with conflicts kept explicit and rationale recorded.

- Hassine, Requirements Negotiation Strategies (KFUPM lecture material): https://www.scribd.com/document/727652692/9-RequirementsNegotiation
  Taken for conflict handled as identify, analyze cause, resolve, and document the resolution and its rationale.

- Easterbrook and Nuseibeh, Managing Inconsistencies in an Evolving Specification (RE95): http://www.cs.toronto.edu/~sme/papers/1995/csrp358.pdf
  Taken for resolved and unresolved inconsistencies both kept on the record.

- Easterbrook, Finkelstein, Kramer and Nuseibeh, Coordinating Distributed ViewPoints: http://www0.cs.ucl.ac.uk/staff/A.Finkelstein/papers/cera.pdf
  Taken for inconsistency treated as a broken relationship rule, which is what the typed links on the claim record make visible.

- Van Lamsweerde, Building Formal Requirements Models for Reliable Software (KAOS): https://webperso.info.ucl.ac.be/~avl/files/avl-AdaEurope.pdf
  Taken for obstacle analysis by negating goals, run at intake against derived and colliding claims.

- Lesta, Schaefer and Winkelmann, Detecting and Explaining Conflicts in Attributed Feature Models (FMSPLE 2015): https://arxiv.myfastools.com/pdf/1504.03483.pdf
  Taken for shrinking a conflict toward its minimal conflicting set before it is escalated.

- CSI, O-PAS Requirements Traceability Matrix Guide: https://csi-automation.com/opas-requirements-traceability-verification-matrix/
  Taken for suspect verdicts: evidence validity reassessed after a change, and regression selected from the record rather than by memory.

- SALIENS, GEO Supplier Requirements Traceability Matrix: https://geo.oxfordintelligence.co.uk/insights/geo-supplier-requirements-traceability-matrix
  Taken for superseded wants kept on the record: original wording retained, clarifications linked instead of overwritten, superseded never deleted.

Triangulation (Part 2, clause C5 of the delta spec):

- P-170, Triangulation Chain, Will's order of 2026-11-18, filed in the house patch register (UPDATES.md) and carried in the delta spec.
  Taken for triangulation at intake: the maker's three-point check as the first line, this desk's catch as the second line and never a substitute, a claim without the maker's triangulation evidence incomplete on its face, and the sift standard restated against a world where the maker was supposed to catch it first.
