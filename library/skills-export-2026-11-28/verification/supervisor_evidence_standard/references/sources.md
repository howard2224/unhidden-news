# Sources for the Supervisor: The Evidence Standard skill

Each source below contributed a named part of the standard. Only the parts listed were taken.

- Pretesh Biswas, ISO 19011 clause 6.4.7, collecting and verifying information: https://preteshbiswas.com/2023/12/05/6-4-7-collecting-and-verifying-information/
  Contributed the admissibility rule: only information that can itself be verified counts as evidence, and where verification is weak the checker sets reliance lower and documents that judgment.

- Internal Auditor magazine, "Curse of the Happy Workpapers": https://internalauditor.theiia.org/en/voices/20202/curse-of-the-happy-workpapers/
  Contributed the stop rule: sufficiency and usefulness bound the file, volume is not proof, and padding a record with confirming material is a failure mode with a name.

- Corporate Compliance Seminars, external vs. internal audit evidence (PCAOB AS 1105 and IIA Standard 14.1 compared): https://www.compliance-seminars.com/post/external-vs-internal-audit-evidence-what-auditors-need-to-know-about-reliability-sufficiency-and
  Contributed the reliability hierarchy: evidence the checker obtains directly and evidence from independent sources outrank anything the audited party supplies, and poor quality evidence does not improve with quantity.

- Berkeley Protocol on Digital Open Source Investigations, UC Berkeley Human Rights Center and UN OHCHR: https://humanrights.berkeley.edu/publications/berkeley-protocol-on-digital-open-source-investigations/
  Contributed the preservation core only: capture the original state, hash it, log the time and tooling, and work on copies so later changes cannot rewrite what the check saw.

- Bellingcat Online Investigation Toolkit: https://bellingcat.gitbook.io/toolkit
  Contributed the triangulation discipline: confidence comes from multiple genuinely independent lines of evidence agreeing, never from one strong looking source repeated.

- IFCN Code of Principles, the commitments: https://ifcncodeofprinciples.poynter.org/the-commitments
  Contributed the corrections commitment and the transparency standard: verdicts are corrected openly in the place they were issued, with sources shown in enough detail for a third party to replicate the check.

- QA-Report blog, inspection documentation best practices, citing NRC inspection guidance: https://blog.qa-report.com/blog/inspection-documentation-best-practices
  Contributed the reconstructability test: a record must let a knowledgeable third party rebuild the decision logic, written as observation, measurement, instrument or method, and the governing clause cited by number.

## Harvest second run, 2026-11-18: sources for the upgrade deltas

Provenance for the deltas coded from the Supervisor Skill Harvest second run delta spec. Drawn from the research returns behind that spec (angles 2, 6, and 7), never from the spec alone.

Angle 2, evidence standards in depth, from digital forensics:

- SWGDE, Best Practices for Digital Evidence Collection, 18-F-002-2.0 (2025): https://www.swgde.org/wp-content/uploads/2025/07/2025-06-30-Best-Practices-for-Digital-Evidence-Collection-18-F-002-2.0.pdf
  Taken for the custody log after the snapshot, unique identifiers at collection, and disposition and retention at the close of the record. Read directly, sections 3, 5, 6, 9, 13, 14.
- Kandi Brian, Documenting Forensic Evidence Actions: Timestamps, Tool Versions, and Analyst Identifiers: https://kandibrian.com/articles/documenting-forensic-evidence-actions-timestamps-tools.html
  Taken for actions stamped with tool name, exact version, and actor, and for notes amended without overwriting the original.
- TrueScreen, Chain of Custody for Digital Evidence in US Courts: https://truescreen.io/articles/chain-of-custody-digital-evidence-us-proceedings/
  Taken for the two-hash protocol and the custody line shown unbroken from capture to verdict. The court rules it cites are background; the custody practice is what was taken.
- CyberTech Acceleration, FRE 902(13) and 902(14): A Guide for Product Builders: https://cybertechacceleration.com/fre-902-13-14
  Taken for authenticate is narrower than prove: a hash match closes identity of the capture, never the truth of the claim.
- Focal Forensics, Audio Chain of Custody: A Forensic Checklist: https://focalforensics.com/blog/audio-chain-of-custody-checklist
  Taken for custody logging of every transfer, access, copy, and analysis, contemporaneously.
- Computer Forensics Lab, Forensic Imaging Explained: https://computerforensicslab.co.uk/forensic-imaging-explained-securing-digital-evidence/
  Taken for working on copies and leaving the captured original untouched.
- Spectra Forensics, What Is a Hash Value in Digital Forensics: https://www.spectraforensics.com/knowledge-base/hash-value
  Taken for two algorithms recorded at capture, SHA-256 primary plus a second value as insurance, hashes stored separately from the thing hashed.
- GIAC/SANS Reading Room, The Value of Contemporaneous Notes (Enoka, GCIH Gold paper): https://www.giac.org/paper/gcih/29109/contemporaneous-notes-requirement-security-professionals/150989
  Taken for custody entries logged at the time of the act, not reconstructed later.
- Cam Adkins' notes, Forensic Soundness and Repeatability: https://notes.camadkins.com/cs/forensics/forensic-soundness-and-repeatability
  Taken for the prudent person test aimed at reproducibility, not repeatability: a different checker with a different copy of the tool.
- DFRTI, The Digital Evidence Lifecycle: https://www.dfrti.com/standards-and-compliance/digital-evidence-lifecycle
  Taken for instrument validation and the surface state documented before touching it.
- dev.to practitioner post, Trusted Timestamps (RFC 3161): https://dev.to/gentlyding/trusted-timestamps-rfc-3161-how-to-anchor-a-hash-chain-so-no-one-can-rewrite-the-past-8ce
  Taken for clock verification against an authoritative reference, offset recorded at session start.
- UnixTime research, RFC 3161 Timestamping for Audit Evidence: https://www.unixtime.com/research/10-iso-27001-knowledge-base/rfc-3161-timestamping-for-audit-evidence/
  Taken for source surface time zone recorded beside UTC.
- CERTO, forensic web page acquisition worked example: https://certo.acquisizioniforensi.com/web-page-acquisition-example
  Taken for the checker's own capture footprint logged, and deviations documented in the same pass.

Angle 6, audit method:

- CPA Bear, audit evidence chapter (AU-C 500 as revised by SAS 142): https://book.cpabear.com/aud/audit-evidence-and-procedures/audit-evidence
  Taken for the inconsistency protocol: conflicting lines widen the check automatically, and the inconsistency is documented even when the verdict is unchanged.
- SA 500 exposure draft text via TaxGuru, paragraphs 11 and A57 on inconsistent evidence: https://taxguru.in/chartered-accountant/exposure-draft-standard-auditing-500-audit-evidence.html
  Taken for the same inconsistency duty, at the paragraph level.
- Shah Teelani and Associates, professional skepticism in PCAOB audits (AS 1000): https://usa.shahteelani.com/professional-skepticism-pcaob-audit/
  Taken for skepticism visible on the record: challenges, responses, and contradictory evidence considered, with why it did or did not move the verdict.
- ACUA resource page on professional skepticism for internal auditors: https://acua.org/resource/professional-skepticism/
  Taken for suspend judgment on entry as a stated rule.
- IIA Global Internal Audit Standards, Domain II tool, Standard 4.3 Professional Skepticism text: https://www.iia.nl/bijlagen/122e3855-cb9e-437e-9d88-146b586b551c/download
  Taken for the skepticism standard stated as procedure, not temperament.
- Compliance Seminars, PCAOB AS 2315 audit sampling guide, section on what happens when a deviation is found: https://www.compliance-seminars.com/post/pcaob-as-2315-audit-sampling-the-complete-auditor-s-guide
  Taken for a signature is not a review: approval evidence tested for a meaningful review behind it, and an approval recorded after the act it gated is a finding.
- EduRev, testing controls notes, procedure reliability ranking and inquiry limits: https://edurev.in/t/493971/cpa-us-isc-testing-controls
  Taken for inquiry ranked lowest among procedures, behind the second-read rule's insistence on reads over accounts.

Angle 7, inspection craft and checker measurement:

- Six Sigma Study Guide, Attribute Agreement Analysis: https://sixsigmastudyguide.com/attribute-agreement-analysis/
  Taken for checker error accounting: miss rate and false alarm rate tracked for the desk.
- MRP Group, Attribute agreement analysis: https://www.mrpgroup.net/methods/attribute-agreement-analysis
  Taken for the agreement panel reported whole, and the warning that kappa alone hides the rates that matter.
- LearnLeanSigma, Attribute Agreement Analysis: Appraisers and Kappa: https://www.learnleansigma.com/guides/attribute-agreement-analysis/
  Taken for blinded replicate reads behind the second-read rule, and the panel of observed agreement, kappa, miss rate, and false alarm rate.
- Judi E. See, Visual Inspection: A Review of the Literature, Sandia National Laboratories 2012: https://www.osti.gov/servlets/purl/1055636
  Taken for the second-read rule's baseline: a single careful read is evidence, never proof, on anything that matters. Named in the delta spec as the Sandia baseline for double checking.
