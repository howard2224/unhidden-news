# Sources for the Supervisor: The Destination Check skill

Each source below was drawn on for the section of the skill named beside it. Only sources actually used are listed.

- Jonathan Bach, "Session-Based Test Management," Satisfice: https://www.satisfice.us/articles/sbtm.pdf
  Taken for the charter line (explore the target, with the resources, to discover the information), the session as the unit of work, the session sheet as the auditable record, and the PROOF debrief (Past, Results, Outlook, Obstacles, Feelings).

- Michael Bolton and James Bach, "The Logic of Verification," DevelopSense: https://www.developsense.com/presentations/TheLogicOfVerification.pdf
  Taken for the distinction between checking and testing: a check is an observation plus a decision rule, and passing stated criteria never substitutes for investigating beyond them.

- Storyful, "Key checks to ensure you don't publish" (verification notes): https://storyfulvideo.substack.com/p/key-checks-to-ensure-you-dont-publish
  Taken for per pillar confidence grading: each element of a claim graded on its own tier, so one strong element never carries a weak one.

- SecureSlate, "Audit Evidence Requests: A Practical Playbook": https://getsecureslate.com/blog/audit-evidence-requests
  Taken for population before sample: demand the complete list first, reconcile it, and let the checker, not the worker, choose what gets inspected.

- Alset Academy, "SOC 2 Readiness, Chapter 4: Evidence Auditors Want": https://academy.alset.app/guides/soc2-readiness-4
  Taken for matching the evidence window to the claim window: a point in time claim takes point in time evidence, and a period claim takes dated evidence across the whole period.

- NASA IV&V Program overview: https://www.nasa.gov/ivv-overview
  Taken for the two separate judgments: verification (built right, against the filed requirements) and validation (the right thing built, against the actual need), answered separately because a claim can pass one and fail the other.

- Ragnagrok, "What You Check, Not What You Asked For," on Microsoft Research, "Building to the Test": https://blog.ragnagrok.com/en/2026-10-30-lo-que-chequeas-no-lo-que-pediste
  Taken for the warning that makers build to the check: when an oracle is visible, work conforms to what the oracle measures, so the checker must also read the dimensions the claim did not invite.

- AI Product Reviews, AuditBoard review: https://aiproduct.reviews/reviews/auditboard-ai
  Taken for the AuditBoard fieldwork example cited in the population before sample section: fieldwork evidence requested as a complete population and reconciled before any item is inspected. Added 2026-11-18 under fix F1 of the harvest delta spec; the citation stood in the skill without its source entry.

- Software Engineering Institute, "Repeating Tests in a (Non-)Deterministic World": https://www.sei.cmu.edu/blog/repeating-tests-in-a-non-deterministic-world/
  Taken for the SEI observability line cited in the read it as the recipient will meet it section: a check judges only what the surface makes observable, and the unobservable part is named, never passed. Added 2026-11-18 under fix F1 of the harvest delta spec; the citation stood in the skill without its source entry.

## Harvest second run, 2026-11-18: sources for the upgrade deltas

Provenance for the deltas coded from the Supervisor Skill Harvest second run delta spec. Drawn from the research returns behind that spec (angles 1, 6, 7, 9, 10), never from the spec alone.

Angle 1, destination verification and the pixel procedure:

- Applitools documentation, advanced configuration and match levels: https://applitools.com/docs/eyes/sdks/puppeteer/advanced
  Taken for the match level ladder (Exact, Strict, Layout, Content) and the rule that the level is named before comparing, never inherited from a tool default. Vendor source, weighed as a vendor source: workflow discipline taken, performance claims left.
- Applitools documentation, maintaining visual tests over time: https://applitools.com/docs/eyes/playwright/guides/maintaining-tests
  Taken for baseline discipline across versions.
- Test Automation U, Applitools reviewing results chapter: https://testautomationu.applitools.com/applitools-selenium-java-1/chapter5.html
  Taken for diff review practice: the eye judges the diff output.
- QABattle, Applitools tutorial with baseline acceptance practice: https://www.qabattle.com/blog/applitools-tutorial
  Taken for baseline acceptance as a declared act.
- QABattle, Percy screenshot review workflow: https://www.qabattle.com/blog/percy-visual-testing
  Taken for screenshot review workflow and declared coverage.
- Wopee, Visual Testing: The Complete Guide: https://wopee.io/blog/ultimate-guide-to-visual-testing/
  Taken for visual testing method across the pixel procedure.
- Netguru, visual testing for mobile apps: https://www.netguru.com/blog/visual-testing-mobile-tools
  Taken for recipient states on mobile surfaces.
- UMA Technology, Visual Regression Testing with Playwright: http://umatechnology.org/visual-regression-testing-tools-and-techniques-a-practical-guide/
  Taken for baselines and tooling practice in the pixel procedure.
- Rizwan Saleem, visual regression pipeline strategies, dev.to: https://dev.to/therizwansaleem/visual-regression-testing-for-modern-web-apps-strategies-tooling-and-a-practical-pipeline-124j
  Taken for pipeline practice: register before diffing, capture conditions recorded.
- TestDino, AI visual regression testing guide: https://testdino.com/blog/ai-visual-regression-testing
  Taken for the comparison engine and threshold survey behind the threshold rule.
- SitePatent, which screen widths to test, from real device data: https://sitepatent.com/blog/website-screen-widths-to-test
  Taken for widths taken from the surface's own reality rather than habit.
- MutqanSoft, Responsive Testing: viewports, breakpoints, zoom and reflow: https://www.mutqansoft.sa/tools/qa/roadmap/responsive-testing
  Taken for breakpoints, zoom, and reflow as separate recipient states.
- Design Toolkit, How to Test Responsive Design: https://www.designtoolkit.online/how-to/test-responsive-design/
  Taken for responsive read practice.
- Pluro, ARIA and keyboard accessibility practical guide: https://pluro.ai/how-aria-and-keyboard-accessibility-can-boost-conversions/
  Taken for interactive states checked as rendered states and critical flows walked keyboard-only.
- PHPKingdom, accessibility testing for web components: https://www.phpkingdom.com/tutorials/web-components/accessibility-testing/
  Taken for visible and programmatic state in agreement.
- Syntaqx, Manual and Exploratory Testing (heuristics and tours): https://www.syntaqx.com/docs/quality/exploratory-testing
  Taken for the free anomaly sweep as a second pass under its own charter.
- Ministry of Testing, Test Heuristics Cheat Sheet: https://www.ministryoftesting.com/articles/test-heuristics-cheat-sheet
  Taken for the data-variety heuristics: zero, one, many; too big, too small, just right; long names, non-Latin scripts, emoji, right-to-left text.
- Nirmal, Pixel Perfect Web Design in 2026: https://www.nirmal.com.au/exactly-pixel-perfect-web-design/
  Taken for pixel-level comparison practice.
- OverlayQA, What Is Design QA: https://overlayqa.com/blog/what-is-design-qa/
  Taken for design QA as a named pass against the approved reference.
- Thinknfree, Figma to Code QA guide: https://thinknfree.com/figma-to-code-the-ultimate-guide-to-100-pixel-perfect-ui/
  Taken for visual claims settled by measurement against the record.
- We Are Volume, Ensuring Pixel-Perfect Translation from Design to Web: https://wearevolume.com/ensuring-pixel-perfect-translation-from-design-to-web/
  Taken for measurement of spacing, type, and color values against the design of record.
- FreeDiffChecker, How to Compare Two Images: A Visual QA Guide: https://www.freediffchecker.com/guides/compare-images-online
  Taken for registered overlay and diff map practice.
- Sight-Size, The Blink Comparator: https://www.sightsize.com/basics/the-blink-comparator/
  Taken for toggle in place with no gap: the blink comparison.
- BodegaOne, Layout, hierarchy, and reading patterns: https://www.bodegaone.ai/learn/guides/layout-hierarchy-reading
  Taken for whole read sequencing and the focal point rule.
- Gestalt Reviewer skill (perception audit process): https://github.com/iceinvein/agent-skills/blob/HEAD/skills/gestalt-reviewer/SKILL.md
  Taken for the squint test as a formal whole-grade check.
- Visual Design Foundations (hierarchy, spacing, gestalt applied): https://bthek1.github.io/Front_End/UI_UX/visual_design_foundations.html
  Taken for hierarchy and spacing read as whole-grade inputs.
- UX Encyclopedia, Gestalt Principles and Visual Perception: https://ux.detroit3d.com/foundations/gestalt-visual-perception.html
  Taken for the whole, detail, whole reading order.
- DevSquad, How to Conduct a UI Audit: https://devsquad.com/blog/ui-audit
  Taken for sweep coverage declared in tiles and marked cleared.
- Codex Skills, UI Design Review (computed style inventory method): https://codexskills.dev/skills/design/ui-design-review/
  Taken for computed values compared numerically against the record.
- Badri Dutta, UI/UX Design Checklist: https://badridutta.com/design/ui-ux-design-checklist
  Taken for edges and corners as a named final pass.

Angle 6, audit method:

- CPA Exams Mastery, walkthroughs, reperformance and inspection of controls: https://cpaexamsmastery.com/aud/internal-control-testing-and-evaluation/walkthroughs-reperformance-and-inspection/
  Taken for the walkthrough as a named procedure and reperformance as a distinct act from recalculation.
- LegalClarity, AU-C 330, performing audit procedures in response to assessed risks: https://legalclarity.org/how-auditors-respond-to-risks-under-au-c-section-330/
  Taken for direction of testing chosen by the risk.
- LegalClarity, inquiry, observation, inspection and reperformance compared: https://legalclarity.org/inquiry-observation-inspection-and-reperformance/
  Taken for the four procedure kinds kept distinct on the record.
- LegalClarity, audit walkthroughs under PCAOB AS 2201: https://legalclarity.org/how-to-perform-an-effective-audit-walkthrough/
  Taken for probing questions at each handoff of the walkthrough.
- Attesta, walkthroughs that test design, not just describe it: https://attesta.runox.ai/blog/attesta-walkthroughs-that-test-design
  Taken for design verdicts and operation verdicts named as different verdicts. Search-visible text only; the page open failed, and the entry says so.

Angle 7, inspection craft and checker measurement:

- Judi E. See, Visual Inspection: A Review of the Literature, Sandia National Laboratories 2012: https://www.osti.gov/servlets/purl/1055636
  Taken for session physiology: bouts capped at about 30 minutes, search strategy, and stopping policy, the inspection craft baseline named in the delta spec.
- Nishka Research, Knapp Kits in Inspection Workflows: https://nishkaresearch.com/knapp-kits-in-inspection-workflows-manual-and-automated-integration-across-pharma-operations/
  Taken for seeded calibration: checkers qualified blind on known-state cases, including seeded pixel defect pairs.
- iFactory, Best Human Error Rate in FMCG Manual Quality Inspection: https://mail.ifactoryapp.com/industries/fmcg/best-human-error-rate-in-fmcg-manual-quality-inspection
  Taken for tracking both error rates, miss rate and false reject rate, for the desk.
- Field Operators' Visual Inspection, AHFE 2024: https://openaccess-api.cms-conferences.org/articles/download/978-1-964867-08-3_9
  Taken for interruptions recorded on the session sheet and rest restoring vigilance.
- Bias Atlas, Change Blindness: Did It Replicate?: https://www.conyso.com/biases/bias/change-blindness/
  Taken for toggle in place with no gap: scrolling between surfaces runs the flicker paradigm against the checker.
- UI/UX Atlas, Attention, Change Blindness and Inattentional Blindness: https://www.uiuxatlas.com/lessons/foundations/attention-change-blindness-and-inattentional-blindness
  Taken for the practitioner rules behind mechanical difference first.
- Drury and Prabhu, Training for strategy in visual search: https://www.researchgate.net/publication/223685942_Training_for_strategy_in_visual_search
  Taken for the fixed-order tile sweep: systematic search trained beats natural search.

Angle 9, counts and populations:

- YouTube views not updating, Redexa guide synthesising YouTube Help: https://redexa.getcertsprint.com/guides/youtube-views-not-updating
  Taken for platform readings on different clocks and revision windows.
- When to judge a Short's numbers, Everpop: https://everpop.app/blog/how-long-until-a-short-gets-views
  Taken for a count inside the revision window graded provisional.
- YouTube subscriber count rounding and surface speeds, BrandID: https://brandid.app/youtube-subscriber-count/
  Taken for rounded counts judged against their band.
- YouTube profile-level views discrepancy, Emplifi documentation: https://docs.emplifi.io/platform/latest/home/youtube-profile-level-views-discrepancy
  Taken for one platform as several readings; the reading taken is named.
- Atom feed vs video page views, UMA Technology: http://umatechnology.org/why-a-youtube-atom-feed-can-show-fewer-views-than-the-video-page/
  Taken for the authoritative surface designated per claim type in advance.
- Unexpected pageInfo in YouTube Data API v3, CopyProgramming: https://copyprogramming.com/howto/unexpected-pageinfo-from-youtube-data-api-v3
  Taken for a pagination total as a claim about matches, not a population.
- Should a paginated API return an exact total count, DevObs: https://www.devobs.io/articles/qa-exact-total-count/
  Taken for classifying the count's kind before judging it.
- HN Search reports 29,152 matches but returns 1,000, UMA Technology: http://umatechnology.org/hn-search-can-report-29152-matches-but-return-only-1000/
  Taken for census as walking pages and counting unique items collected.
- Paging results and countMode, Nima docs: https://docs.getnima.io/docs/api/pagination/
  Taken for count kinds stated on the verdict.
- Data Quality and Reconciliation Framework, Medium (Lakshman): https://medium.com/@lakshman798/data-quality-reconciliation-framework-511a07f660c1
  Taken for escalating a gap in layers: count, then totals, then the item diff.
- Silent Data Quality Failures: 6 Reasons Reports Don't Match, Hammad Tariq: https://www.thehammadtariq.com/blog/silent-data-quality-failures
  Taken for period claims reconciled over the whole period first.
- Why Your Analytics Tools Never Agree on the Numbers, Atticus Li: https://atticusli.com/blog/posts/data-discrepancy-nobody-reconciles/
  Taken for the offset between surfaces written down in advance.
- Why your data in Vista Social might differ from native analytics, Vista Social support: https://support.vistasocial.com/hc/en-us/articles/4407368711067-Why-your-data-in-Vista-Social-might-differ-from-your-native-analytics
  Taken for naming the reading taken on social surfaces.
- Live Instagram follower tracker limits, LiveInstagram: https://liveinstagram.net/instagram/tracking-instagram-followers-real-time-tools-limits/
  Taken for snapshot inference named as its own count kind.
- Follower count checker, why counts differ across tools, IGFollowers: https://igfollowers.io/follower-count-checker
  Taken for count verdicts stating number, surface, kind, and timestamp.
- The Marketer's Guide to Parameters and Statistics, Swydo: https://www.swydo.com/blog/parameters-vs-statistics/
  Taken for census versus sample classification.
- Why two Matomo reports show different numbers, Matomo/Openmost docs: https://documentation.openmost.com/en/matomo/reports/tools/why-metrics-differ
  Taken for modelled estimates never judged as exact censuses.
- Data Sampling in GA4, OWOX: https://www.owox.com/blog/articles/data-sampling-in-ga4
  Taken for sampled or modelled estimates as a named count kind.

Angle 10, time-based media:

- CineVision, "Video QC: A Practical Quality Control Guide for Delivery": https://cinevision.ai/blogs/video-qc/
  Taken for the fixed pass order and the full watch on the exported file at the destination.
- RecReview, "Final QC Checklist Before You Deliver a Video": https://rec.review/en/blog/final-qc-checklist
  Taken for per-format passes after the master pass.
- RecReview, "What Is Video QC? What It Checks and When": https://rec.review/en/blog/video-quality-control
  Taken for each version and stem getting its own pass.
- LA Post House, film and TV QC process: https://www.laposthouse.com/video-quality-control-process.html
  Taken for per-audio-stem passes and the severity scale with a blocking tier.
- Netflix Studio Partner, Branded Content QC Fix Notes: https://studiopartner.netflix.net/studio/asset-qc-fix-notes
  Taken for dispositions recorded per finding and carried across versions, and redelivery QC.
- Infinite Creation, "Automated QC for Broadcast Delivery": https://infinitecreation.io/tutorial-broadcast-qc-automation
  Taken for automation limits: thresholds stated on the sheet, set below the shortest fault that matters.
- Southworks, AI QC pipeline for recorded live content: https://www.southworks.com/blog/ai-quality-control-pipeline-recorded-live-content
  Taken for detectors measuring signal, not meaning; a check ending at the automated report is PLACED, not CHECKED.
- Auto QC, version control and fix inheritance across revisions: https://www.autoqc.app/resource/blog/version-control
  Taken for re-QC on redelivery compared frame-accurately against the previous version.
- OnSpecQC, QC checks catalogue: https://onspecqc.com/qc-checks/
  Taken for freeze-frame inspection points named in advance.
- Media Creation Agency, "How to review a video edit": https://www.mediacreationagency.com/field-notes/how-to-review-a-video-edit
  Taken for the first watch uninterrupted and note-free.
- Quest Studio, "AI Video Quality Control Checklist Before You Publish": https://queststudio.io/blog/ai-video-quality-control-checklist
  Taken for named passes, including the mute pass for feed-destined pieces.
- Viton journal, "Accepting a finished video: five checks in order": https://journal.viton13.com/how-to-accept-a-finished-video
  Taken for file data against spec as the first pass.
- Editlock, "Video QC checklist: what to check before you send a cut": https://www.editlock.io/blog/video-qc-checklist-before-client/
  Taken for viewing conditions recorded on the sheet.
- CineQC Methodology, Marc Warfield: https://dynamicvibe.net/cineqc/methodology
  Taken for measured difference routing the eye, difference geography, and displayed pixels versus stored pixels distinguished.
- CineVision, "Side-by-Side Video Comparison Guide": https://cinevision.ai/blogs/side-by-side-video-comparison/
  Taken for frame-locked comparison at the same timecode.
- AI cinematic b-roll skill: https://github.com/fatihtoprakk/scaefy-video-production/blob/HEAD/skills/ai-cinematic-broll/SKILL.md
  Taken for the named reference (approved stills) as the pixel oracle for frames.
- AI film pipeline video QA skill: https://github.com/a0339x/ai-film-pipeline/blob/HEAD/video-qa/SKILL.md
  Taken for multi-frame extraction at 1 fps minimum for short generated clips, and automated comparison as screening only.
- Blackspot: https://tryblackspot.com/
  Taken for the on-screen text pass and frame-rate-aware defect scanning as screening.
- FilmFreebies Academy, continuity and axis of action: https://academy.filmfreebies.com/photography-composition/continuity-and-axis-of-action/
  Taken for the axis recorded, not remembered, and screen direction in the continuity pass order.
- ProdSlate, "Continuity Mistakes and How to Avoid Them": https://www.prodslate.com/blog/continuity-mistakes-and-how-to-avoid-them
  Taken for entry and exit state per shot.
- Bythen, "Continuity Editing Examples": https://www.bythen.ai/blog/continuity-editing-examples
  Taken for the continuity pass in fixed order: order, direction, eyelines, action.
- StoryToShot, AI video continuity checklist: https://www.storytoshot.com/blog/ai-video-continuity-review-screen-direction-props
  Taken for one acceptance sentence per sequence written before checking.
- Accessibility.com, "Video Caption Quality Audit Checklist": https://www.accessibility.com/blog/video-caption-quality-audit-checklist
  Taken for captions graded on accuracy, synchronicity, completeness, and placement as separate pillars.
- Closed Caption Creator, "How to QC Closed Captions and Subtitles": https://www.closedcaptioncreator.com/blog/articles/how-to-qc-closed-captioning-and-subtitles.html
  Taken for the measurable floors behind the four caption pillars.
- Digital Nirvana, "FCC Closed Captioning Rules for TV & Streaming": https://digital-nirvana.com/blog/fcc-caption-rules-tv-streaming-guidelines/
  Taken for the four FCC standards, accuracy, synchronicity, completeness, placement, the ground the caption floors in the skill cite. The angle 10 research return cited this piece under its earlier title, "How FCC's Closed Captioning Standards Improve Media Accessibility"; the live page carrying that substance today stands under the title above. URL verified live by the Supervisor on 2026-11-18.
- DaVinci Resolve Club, audio levels and LUFS: https://davinciresolveclub.com/davinci-resolve-audio-levels-lufs/
  Taken for loudness measured against the destination's own delivery target and the dialogue listen.
- YT Summarizer blog, why transcripts diverge from audio: https://blog.ytsummarizer.app/blog/youtube-transcript-doesnt-match-audio
  Taken for the transcript rule: a transcript is a claim about the audio, never evidence of it.
