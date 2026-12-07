# Sources

Each source below contributed named practices to the skill. Only sources actually used are listed.

- https://www.nasa.gov/ivv-overview : NASA IV&V program overview; independence on the technical, managerial, and resource axes, and the defect discovery posture (report findings, never repair) come from here, under IEEE Std 1012 parameters.
- https://fs.blog/inversion/ : Farnam Street on inversion; the inverted verdict question (ask what would make the claim false, then look there) is taken from here.
- https://sive.rs/book/ChecklistManifesto : Derek Sivers' notes on Gawande's The Checklist Manifesto, carrying Daniel Boorman's rules; the DO-CONFIRM pause point, the five to nine killer items limit, and communication checks as checklist items come from here.
- https://blog.ragnagrok.com/en/2026-10-30-lo-que-chequeas-no-lo-que-pediste : summary of Microsoft Research, "Building to the Test"; the audit past the check rule (makers build to the visible oracle while unmeasured dimensions degrade) is taken from here.
- https://judithcurry.com/2017/07/03/what-is-red-teaming/ : quoting Red Team Journal's laws and posture; Law 1 (resistance grows with the stakes) and Law 9 (red teaming challenges assumptions, it does not forecast) are taken from here. Honest note: the Red Teaming Laws were read via quoting sources like this one, because the journal's own laws page returned 404 on a direct fetch.
- https://gembakai.us/playbook/documentation/guides/pre-mortem : the pre-mortem procedure summary, after Gary Klein (HBR, 2007) and the prospective hindsight research of Mitchell, Russo and Pennington (1989); the silent, independent reason writing and the roughly 30 percent figure come from here.

## Harvest second run, 2026-11-18: sources for the upgrade deltas

Provenance for the deltas coded from the Supervisor Skill Harvest second run delta spec. Drawn from the research returns behind that spec (angles 3, 6, 7, and 8), never from the spec alone.

Angle 8, red team practice:

- UFMCS Red Team Handbook, April 2012 (public release copy): https://docslib.org/download/11319707/red-team-handbook
  Taken for the Key Assumptions Check, Devil's Advocacy, and Team A/Team B procedures at their source sections, and the fallacy catalogue behind deconstructing the maker's argument.
- The Applied Critical Thinking Handbook (UFMCS): https://matrix.jamesarcher.co/files/virtual-library/HomePages/The%20Applied%20Critical%20Thinking%20Handbook.pdf
  Taken for the written charter's technique discipline and structured challenge procedure.
- Dr. Mark Mateski, "A Short Introduction to Red Teaming" (Red Team Journal founder, via Project White Horse): http://www.projectwhitehorse.com/pdfs/Ed9/5.%20A%20Short%20Introduction%20to%20Red%20Teaming.pdf
  Taken for dose discipline: pass depth stated against the stakes.
- Decidenda, "Red team: Judgment Playbook": https://www.decidenda.com/method/red-team
  Taken for Devil's Advocacy kept distinct from red team analysis proper.
- CIA, A Tradecraft Primer (2009), reference extract: https://github.com/blevene/structured-analysis-skill/blob/HEAD/docs/library/01-tradecraft-primer-2009.md
  Taken for the assumption grading vocabulary behind the Key Assumptions Check.
- anacatalyst, "Red-Teaming Analysis" skill: https://github.com/alexander-newton/anacatalyst/blob/HEAD/skills/red-teaming-analysis/SKILL.md
  Taken for worked procedures for Devil's Advocacy and Team A/Team B.
- Micah Zenko, Red Team (2015), six best practices, full text: https://raw.githubusercontent.com/LosAngelesMediaNation/Hacking-related-books/master/Red%20Team%20-%20How%20to%20Succeed%20by%20Thinking%20Like%20the%20Enemy%20by%20Micah%20Zenko.pdf ; practitioner summary: https://www.100daysofredteam.com/p/how-to-ensure-that-the-red-team-is-setup-for-success
  Taken for top cover recorded in advance and the charter's standing.
- Lorikeet Security, "Red Team Rules of Engagement: The Complete Guide to Scoping, Legal Authorization, and Deconfliction": http://lorikeetsecurity.com/blog/red-team-rules-of-engagement
  Taken for the written charter whole: sponsor, objective, scope in and out with the out list outranking, authorized techniques, validity window, who knows, deconfliction contact, stop conditions.
- CodeAnt, "Red Team Authorization Letter: Key Differences and Must-Haves": https://codeant.ai/blogs/red-team-authorization-letter-guide
  Taken for authorization recorded before the pass, not reconstructed after it.
- Peach Cyber, "Rules of Engagement": https://www.peachcyber.com/published/1-rto/foundations/reporting/rules-of-engagement/
  Taken for the charter's section table as the record's shape.
- InfoSec Institute, "Red Team Operations: Report structure and content": https://infosecinstitute.com/resources/penetration-testing/red-team-operations-report-structure-and-content/
  Taken for layered reporting with the unsettled claims in the top layer.
- cbug, "Red Team Report" template: https://www.cbughunter.fun/skills/reporting/redteam-report-template
  Taken for the six-part anatomy of a finding: subject, observations, description, impact, recommendation, proof.
- UnderDefense, "Red Team Assessment: Scope, Process, Deliverables": https://underdefense.com/blog/red-team-assessment/
  Taken for audience-layered reporting and the replay on high stakes failures.
- SnapSec, "How to Build an Effective Vulnerability Remediation Process After a Pentest": https://blog.snapsec.co/remediation-process/
  Taken for triage before a finding becomes work, and the adversarial retest probing sibling cases before closure.
- Daydream, PCI DSS 11.4.4 remediation guidance: https://learn.daydream.ai/requirements/pci-dss-11-4-4
  Taken for risk acceptance as a formal record: reason, justification, compensating control, approver, review date.
- FixTheVuln, "Vulnerability Tracking Guide": https://fixthevuln.com/vuln-tracking.html
  Taken for closure states and exception records: nothing closes on the maker's word.

Angle 3, structured analytic techniques:

- US Government, A Tradecraft Primer: Structured Analytic Techniques for Improving Intelligence Analysis, CIA Center for the Study of Intelligence, March 2009: https://www.Cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf and full text extract at https://github.com/blevene/structured-analysis-skill/blob/HEAD/docs/library/01-tradecraft-primer-2009.md
  Taken for the Key Assumptions Check and Devil's Advocacy as written protocols. Honest note carried from the return: a direct fetch of the primer text was rate limited mid-run; the content was worked from the extract and from multiple independent summaries that agree with each other.
- Richards J. Heuer Jr., Psychology of Intelligence Analysis, CIA Center for the Study of Intelligence, 1999, chapter 8: https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/
  Taken for ACH's front half: rival readings, evidence for and against including absences, least inconsistency, and the attack on the front runner.
- Kent Center Occasional Papers Vol. 1 No. 1 (CIA, September 2002), on MacEachin's Linchpin Analysis: https://webarchive.library.unt.edu/web/20121016202734mp_/https://www.cia.gov/library/kent-center-occasional-papers/pdf/OPNo1.pdf
  Taken for the linchpin premise named inside the Key Assumptions Check.
- ACH tutorial, Analysis Toolbox: https://www.analysistoolbox.com/tutorials/analysis-of-competing-hypotheses
  Taken for evidence consistent with every hypothesis named as zero diagnostic value.
- ACH guide, Intelligence Notes: https://www.intelligencenotes.com/08-Guides--and--Manuals/Analytical-Frameworks/Analysis-of-Competing-Hypotheses
  Taken for the sensitivity step: the one or two reads the outcome turns on, re-read first.
- Key Assumptions Check reference page: https://mattdot.github.io/sats4llms/concepts/key-assumptions-check
  Taken for the KAC evaluation process as a checklist.
- Structured Analytic Techniques framework: https://github.com/sleuthco/clawshield-public/blob/HEAD/standalone/agents/lens/knowledge/frameworks/structured-analytic-techniques.md
  Taken for the dangerous assumptions list behind the check.
- CogSecSkills SAT primer: https://github.com/docxology/cogsecskills/blob/HEAD/docs/ageint/structured-analytic-techniques.md
  Taken for the assumption classes: solid, caveated, unsupported, key uncertainty.
- Maltego blog, Improving your Intelligence Analysis with Structured Analytic Techniques: https://www.maltego.com/blog/improving-your-intelligence-analysis-with-structured-analytic-techniques/?ref=sourcesmethods.com
  Taken for the techniques applied as procedure rather than vocabulary.
- Constantin Poindexter, Stealing From the Spooks: https://constantinpoindexter.com/blog/stealing-from-the-spooks-structured-analytic-techniques-for-law-enforcement-crime-analysis/
  Taken for Devil's Advocacy and Team A/Team B process steps in practitioner form.
- George Mason GGS 684 lecture deck on the primer: http://2017ggs684.pbworks.com/w/file/fetch/120063741/2015%20684%202%20-%20Structured%20Analytic.pdf
  Taken for Devil's Advocacy and Team A/Team B process steps.
- Red-teaming analysis skill: https://github.com/alexander-newton/anacatalyst/blob/HEAD/skills/red-teaming-analysis/SKILL.md
  Taken for the two-team form on genuinely DISPUTED verdicts, both cases presented with no forced winner.
- Linchpin analysis summary, Military Wiki: http://military.wikia.org/wiki/Intelligence_analysis
  Taken for the linchpin premise's signpost discipline.
- CIA tradecraft red team worked example: https://www.ora-ai.app/lenses/artifact-evaluation-by-stance/cia-tradecraft-red-team/
  Taken for premises stacked inside a single sentence, separated before testing.
- Devil's Advocacy dossier (Nemeth research on authentic vs. assigned dissent), Thinking Framework Skills: https://thinking-framework-skills.productonpurpose.com/library/devils-advocacy/
  Taken for the guard coded with Devil's Advocacy: genuine dissent recorded as dissent, an assigned counter-case weighted by its evidence alone.
- Leaders Loop, Bias mitigation: pre-mortems, red-teaming and devil's advocate: https://leadersloop.com/toolkit/bias-mitigation-pre-mortems-red-teaming/
  Taken for the three challenge forms kept distinct from each other.
- ACH framework page with controlled trial results: https://thinking-framework-skills.productonpurpose.com/frameworks/think-analysis-of-competing-hypotheses/
  Taken for the boundary on the method: the scored matrix is not coded, on the trial evidence.
- ACH evidence dossier: https://github.com/product-on-purpose/thinking-framework-skills/blob/HEAD/frameworks/analysis-of-competing-hypotheses/dossier.md
  Taken for the same boundary, evidenced.
- Wilcox and Mandel, Critical Review of the Analysis of Competing Hypotheses Technique: https://www.researchgate.net/publication/370682606_Critical_Review_of_the_Analysis_of_Competing_Hypotheses_Technique_Lessons_for_the_Intelligence_Community
  Taken for the critical limit on ACH, the reason the front half is coded and the scored form is not.

Angle 6, audit method:

- Shah Teelani and Associates, professional skepticism in PCAOB audits (AS 1000): https://usa.shahteelani.com/professional-skepticism-pcaob-audit/
  Taken for expect first, then look, and the disconfirming search named on every check record.
- ACUA resource page on professional skepticism for internal auditors: https://acua.org/resource/professional-skepticism/
  Taken for the disconfirming search as a designed read, separate from the confirming reads.
- CPA Exams Mastery, walkthroughs, reperformance and inspection of controls: https://cpaexamsmastery.com/aud/internal-control-testing-and-evaluation/walkthroughs-reperformance-and-inspection/
  Taken for reading the maker's work against an expectation formed independently first.

Angle 7, inspection craft:

- Lotus Arise study notes, Signal Detection Theory and Vigilance (summary of Green and Swets): https://lotusarise.com/signal-detection-theory-vigilance-psychology-optional/
  Taken for sensitivity versus criterion diagnosis before any checker is corrected or stood down.
- Wolfe and Horowitz 2007, Low target prevalence is a stubborn source of errors in visual search tasks: https://www.academia.edu/92227213/Low_target_prevalence_is_a_stubborn_source_of_errors_in_visual_search_tasks
  Taken for rotation of the uninvited reads: a checker who always looks in the same places trains the makers and himself.
