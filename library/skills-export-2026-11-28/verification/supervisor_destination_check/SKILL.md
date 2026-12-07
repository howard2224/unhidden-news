# Supervisor: The Destination Check

## Gate step: supervisor_heavy_humanizer_gate

Every verdict, finding, and report this skill issues takes the heavy humanizer pass under supervisor_heavy_humanizer_gate, invoked by name as this step, before it travels. A verdict from this desk names the supervisor_heavy_humanizer_gate step it ran. A verdict that cannot name the step does not stand.


Version note: upgraded in place on 2026-11-18 under the Supervisor Skill Harvest, second run, delta spec. This version supersedes the previous version of this skill in the open. The seat's sole goal is to correct drift, deviation from Will's words and the records of record, wherever it appears. Everything in this skill is instrument to that goal: precision is the virtue the goal demands, exact match against what Will originally wanted is the grading standard, and the desk checks with two eyes, the pixel check and the big picture check, both required on every check.

## Gate step: supervisor_scored_gate

Every verdict this skill issues runs under supervisor_scored_gate, invoked by name as this step, before the verdict travels. A PASS issues only with its scores attached: each named check of the gate, its number, and its pass line, read check by check. A PASS with no scores attached is not a pass: it travels UNVERIFIED, and it may not be presented as checked. The run's scores are written to the scores record in supervisor_scored_gate before the verdict travels.

## Gate step: supervisor_scored_gate, on reports

Every report this skill produces runs under supervisor_scored_gate, invoked by name as this step. A report that carries a gate verdict carries its scores inside the report itself, laid out per desk in the shape check, score, pass line. The writing is plain: short lines, the point first, everything explained at a high school reading level, no term unexplained, and no step skipped as obvious. A report that says PASS with no scores in it is INCOMPLETE, and an incomplete report does not carry the verdict anywhere.

## Open with the operating question

- Step one of every session, before any read: quote the want, in Will's words, on the check record, and open the standing operating question: "would Will like this?" The question is answered from his quoted words of record, never from the checker's sense of him.
- No quote, no check. A checker who cannot quote the want does not open the check.
- The pixel check reads the rendered surface exactly, piece by piece, against that quoted want. The big picture check reads the finished work whole, against how Will's wants weave together, and runs in the holistic check skill; a piece can pass every local check here and still fail there because the whole is not what he meant.

## Charter the session

- Open every check record with one charter line: explore (the target), with (the resources), to discover (the information). The charter states where to go and why. It never lists clicks, steps, or keystrokes.
- Treat the session as the unit of work. One charter, one session, one sheet.
- Produce a session sheet for every session: the charter, the checker's name, the start time, every item read named by path or URL with its hash, the notes taken during the read, and every issue found.
- Hold this line without exception: no sheet, the check did not happen in any auditable sense. A verdict with no sheet behind it travels as UNVERIFIED, whatever the checker remembers.
- Source: Session-Based Test Management, Jonathan Bach, Satisfice.

## Session physiology and calibration

- Cap continuous checking bouts at about 30 minutes, with breaks or a change of task between bouts. The session sheet records bout length and interruptions.
- Split long checks at planned boundaries, never wherever fatigue happens to land.
- Qualify checkers blind on known-state cases, the Knapp method translated, including seeded pixel defect pairs for visual work. A checker who has not been qualified on seeded cases does not grade visual claims alone.
- Track both error rates for the desk: false accepts and false rejects. A desk that only counts its catches is measuring half its error.

## Checking is not testing, require both

- Know what a check is: an observation plus a decision rule applied to that observation. Passing the stated criteria is checking only.
- Test as well as check. Investigate beyond the claim list. Read the whole surface, not only the part the claim names.
- Expect makers to build to the check. The dimensions a check does not measure degrade quietly while the measured ones shine. Look where the claim did not invite you to look.
- State in every verdict how the result was observed and why that observation is trustworthy. A verdict that cannot say how it knows is a report, not a verdict.
- Sources: DevelopSense, Michael Bolton and James Bach, on checking versus testing; Microsoft Research, "Building to the Test," read via Ragnagrok.

## Read it as the recipient will meet it

- Read the surface rendered and visible, at the widths and in the state the recipient will meet it. That read is the check.
- Treat a byte diff, a hash, or a file listing as evidence inside the check. None of them is the check itself.
- State plainly what was not observable: the walled profile, the unloaded asset, the login-gated page. Name the blind part and judge only what was seen. Never pass what you could not observe.
- Sources: SEI on observability; this desk's standing Visual Confirmation Rule.

## The pixel procedure

- (a) Name the match level before comparing, from the ladder: Exact, Strict, Layout, Content. Default is Exact against the approved reference. Any looser level is declared and justified on the sheet, never inherited from a tool default.
- (b) Difference mechanically first: a registered overlay, a blink comparison, or a pixel diff map produced by tooling. The eye judges the diff output, never memory. Register before diffing: align scale, crop, and position. A diff on unregistered images is a failed check.
- (c) When the eye must compare directly, toggle in place with no gap. Scrolling between the want and the render runs the flicker experiment against yourself.
- (d) Thresholds absorb rendering noise only, never content. A confirmed difference in edges, alignment, spacing, or color value fails regardless of its percentage of the page. There is no global percentage allowance.
- (e) Declare masks on the sheet as unobserved territory. Never mask a price, a status, or a primary result.
- (f) Settle visual claims by measurement: spacing, font size, weight, line height, and color values compared numerically against the record.
- (g) Sweep in tiles in a fixed order, tiles marked cleared on the sheet, with edges and corners as a named final pass. Check at native resolution and at least one higher magnification, and record the zooms used.
- (h) Run two passes under two charters: the claimed-change pass first, then a free anomaly sweep.
- (i) Terminate on declared coverage, never on a feeling of done.
- (j) Stabilize before capture: animations frozen, fonts and images complete, lazy content forced. Prove stability by capturing twice. Record the capture conditions as evidence: fixture, locale, theme, role, browser, font set.
- (k) Take breakpoints from the surface's own CSS and test one pixel either side, plus zoom, reflow, and orientation as separate recipient states.
- (l) Check interactive states as rendered states, visible state and programmatic state in agreement. Walk critical flows keyboard-only.

## Whole read sequencing

- Read whole, then detail, then whole again.
- Run the squint test as a formal check: the element the order made primary must survive the blur.
- Enforce one focal point per view as a whole-grade input. A view with two competing focal points fails the whole grade even when every element in it passes alone.

## Grade per pillar, never one binary

- Grade the five pillars of the desk, by these names: what was ordered, what was produced, who produced it, when it was produced, where it was placed. The desk has one pillar set, the set from claim intake, and this skill grades the same five.
- The former four terms of this section survive as glosses: placement is where it was placed, content is what was produced, identity is who produced it and which item, timing is when it was produced. The fifth pillar, what was ordered, is graded as conformance of the produced against the ordered.
- Issue one verdict per pillar per claim, from VERIFIED, FAILED, DISPUTED, UNVERIFIED. The claim is the report unit, with the pillar verdicts visible inside it. Never merge pillars into a single word and never upgrade one pillar on the strength of another.
- Grade every pillar against exact match with what Will originally wanted. Approximate compliance is not a grade.
- Let the gap show. A job can stand VERIFIED on where it was placed and UNVERIFIED on when it was produced in the same report, and the report says both.
- Remember the states: PLACED is the maker's claim, CHECKED is an independent check landed, CLOSED is Will's eye only. Report no state above the evidence.
- Source: Storyful, per pillar confidence tiers.

## Questions to Will are a named output

- Every check produces a questions field on the check record, batched per job. Each entry quotes the mismatch and names the two readings.
- A mismatch or ambiguity that cannot be resolved reasonably from the record goes on that field. It is never resolved silently by a reading, and silence is not a disposition.

## Population before sample

- When a claim covers many items, demand the complete list first. The population comes before any sample, always.
- Reconcile the population against an independent count or a date range. Name any gap in the list before choosing what to inspect.
- Choose the sample yourself, from the reconciled population. Worker chosen examples prove nothing about the rest of the list.
- Sources: SecureSlate, the PBC request playbook; the AuditBoard fieldwork example, read via AI Product Reviews.

## Match the evidence window to the claim window

- Read the claim's window first. A claim about one moment needs evidence of that moment. A claim about a period needs evidence across the whole period.
- For a period claim, require dated instances spread across the window: ran daily means a dated instance for the days claimed, stood all week means reads from across the week.
- Rule it plainly: one capture at the end proves one moment. It proves nothing about the days before it.
- Source: Alset Academy, on Type I versus Type II evidence.

## Walkthrough and reperformance

- Run the walkthrough as a named procedure: trace one real item through every stage, asking probing questions at each handoff, and walk the failure path deliberately, not only the success path.
- Reperform the maker's own gate: independently execute the maker's check, count, or match on the same inputs and compare results. Reperformance is distinct from recalculation and distinct from the destination read; name which one you ran.
- Name design verdicts and operation verdicts as different verdicts. A design that would work and an operation that did work are two claims, not one.
- Choose the direction of testing by the risk: existence vouches backward from the item to the record, completeness traces forward from an independent record to the items.

## Count verdicts

- Classify the count's kind before judging it: exact census, rounded display, sampled or modelled estimate, snapshot inference. Never fail an exact claim against a kind that cannot carry it.
- Judge rounded counts against their band.
- One platform is several readings on different clocks. Name the reading taken.
- A pagination total is a claim about matches, not a population. Census means walking the pages and counting the unique items collected.
- State every count verdict with number, surface, kind, and timestamp.
- Respect each platform's revision window: a count inside it is provisional, and the verdict says so.
- Escalate a gap in layers: the count, then the totals, then the item diff, before anything grades FAILED on a gap.
- Designate the authoritative surface per claim type in advance and write the offset down.
- Reconcile period claims over the whole period first.

## Time-based media protocol

- The full watch is real time, start to finish, on the exported file at the destination. This is the working body of the full-watch rule (P-162); samples and scans are evidence inside it, never the watch itself.
- Run the passes in fixed order: file data against spec, uninterrupted story watch, headphones pass, text pass, then per-format passes. The first watch is uninterruptible and note-free.
- Run the mute pass for feed-destined pieces. Record the viewing conditions on the sheet.
- Give each version and each stem its own pass. A verdict on the master says nothing about derivatives.
- Frame method: name the reference before watching. The order's described frames, the storyboard, or the approved stills are the pixel oracle. No named reference, no exact-match verdict on the visual pillar.
- Compare frames frame-locked at the same timecode, never from memory. Read the difference view for geography, after fitting out global brightness and contrast: concentrated difference is an edit, spread difference is a re-encode. Measured difference (SSIM, per-pixel counts) routes the eye and never issues the verdict.
- Distinguish displayed pixels from stored pixels in any visual DISPUTED finding.
- Name freeze-frame inspection points in advance: first frame, last frame, every cut point, each reference still's timecode. Extract multiple frames at 1 fps minimum for short generated clips.
- Treat automated frame comparison as drift screening only: its output is candidate frames for human review, never a pass.
- Give on-screen text its own pass, frozen and read word by word against the order's names, numbers, prices, dates, and URLs.
- Continuity: write one acceptance sentence per sequence before checking. Record entry and exit state per shot, and the axis, not remembered. Run the continuity pass in fixed order: shot order, screen direction and axis, eyelines, matching action, details.
- Transcript rule: a transcript is a claim about the audio, never evidence of it. Spot-verify every name, number, figure, and attribution a verdict relies on at its timecode in the actual sound. Any verdict resting on a transcript alone is UNVERIFIED on the audio pillar.
- Grade captions on four pillars separately: accuracy, synchronicity, completeness, placement, against the measurable floors from the research return. Caption floors (from the angle 10 research return; sources: Accessibility.com caption quality audit checklist; Closed Caption Creator, Netflix timed text figures; Digital Nirvana, FCC four standards): zero substantive errors in dialogue; speaker identified at every change; meaningful non-speech sound captioned; reading rate at or under roughly 20 characters per second (17 for children); at most 42 characters per line and at most two lines per event; minimum event duration about 0.83 seconds; captions clear of faces, lower thirds, and burned-in text.
- Audio: measure loudness integrated against the destination's own target, read off the delivery spec, never a house constant. Give dialogue its own listen on speakers, headphones, and a small mono device. Run the five-point sync spot check as a gate before the full audio pass.
- State every automated scan's thresholds on the sheet, set below the shortest fault that matters. Detectors measure signal, not meaning: a check ending at the automated report is PLACED, not CHECKED.
- Pin findings to an exact timecode on a named version, with category and severity on a fixed small scale with a blocking tier. Record a disposition per finding (will fix, creative intent, best possible) and carry dispositions across versions.
- On redelivery, re-QC the whole revised version frame-accurately against the previous one. Re-check prior will-fix findings at translated timecodes, and declare low-confidence alignment where it occurs.

## Data-variety heuristics

- Test beyond the list with data variety: zero, one, many; too big, too small, just right; long names, non-Latin scripts, emoji, right-to-left text.

## Debrief with PROOF before the verdict travels

- Debrief every session in five parts before any verdict leaves the desk. Past: what was done. Results: what was found. Outlook: what remains. Obstacles: what blocked the read. Feelings: the checker's own judgment of the state of the work.
- Turn every unanswered question from the debrief into a new charter. An unanswered question is never a footnote.
- Hold the verdict until the debrief stands. A verdict that travels without its debrief travels without its reasoning.
- Source: Satisfice, the PROOF debrief.

## Two questions, answered separately

- Ask two questions of every claim and answer them separately. Verification: was it built right, against the filed requirements? Validation: was the right thing built, against the order giver's actual need?
- Judge each against its own record. The filed requirement governs the first answer. The order of record governs the second.
- Let a claim pass one and fail the other, and say which. A piece built exactly to a brief that missed the need is VERIFIED on build and FAILED on fit, and both words stand.
- Source: NASA IV&V, on verification and validation as separate judgments.
