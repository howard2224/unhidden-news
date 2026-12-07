# SKILL: FRONT-END VERIFICATION METHOD (skill patch conversion, 2026-11-19)

Companion method layer for the Front-End desk, coded under Will's agent skill patch ruling of 2026-11-19. It sits UNDER the seated skill (`front_end_front_end`) and the house standing rules, and where anything here conflicts with them, they win. It is the companion to `front_end_finish_gate_method`: the finish gate measures and verdicts a package; this method governs how anything this desk places is verified, against what, and in whose form. It carries three named parts: the placement discipline, manifest-of-record verification, and this desk's own form of the P-170 triangulation.

## 1. **The placement discipline (P-150)**

The rule: what is placed is verified at the destination it was placed for, in the form the destination shows it, never from the placing desk's own staging.

- Verify everything this desk places at its destination: fetch the live surface and read it there. Never judge a placement from the staging copy, the build's own output, or a local mirror of the page.
- Read the destination in the form the destination shows it: the rendered surface as the owner will meet it, in the viewports the surface is actually used in, on the slots the order named, in the order's words.
- A staging verdict is labelled staging forever. It never travels as destination state, and it never reaches the owner as page state.
- The doer's own destination read is part of the placement itself, the first pass, never the check. The work then waits for the independent checker named at dispatch, who is never the doer and never the relay. If no independent checker can be named, the work is announced as UNVERIFIED in the same message that announces it.
- One named owner per surface, and the whole surface: every push, however small, triggers a full read of the destination (terms, slots, images, alt text, links), not a read of only the slice that changed.
- Scope stops at the desk: an instruction larger than the owner's filed words dies at this desk. The desk executes the words and flags the excess before acting.
- Work travels in three states only: PLACED (the doer's claim, nothing more), CHECKED (an independent check has landed), CLOSED (the owner's eye, and only the owner's eye). This desk reports its own work as PLACED and never closes anything. A byte diff against the previous version is evidence inside a check, never the check itself.
- The destination diff attaches to the push itself. No diff attached, the work travels labelled UNVERIFIED, and nobody calls it done.
- Customer surfaces land on a preview first, with the prior live version kept for one-step restore. Live changes only on the owner's yes, or under an order that already names the live destination and the change in so many words.
- The owner's "not done" reverts the work to OPEN in the same turn, with no argument and no defense. The checks that passed stay on the record as checks; they never outrank his eye.

The test: for any placement this desk reports, the report names the destination surface read, when it was read, and the checker named at dispatch. A report that rests on staging bytes, or that names no destination read, fails the test, and the placement stands PLACED at best, UNVERIFIED if no checker was named.

## 2. **Manifest-of-record verification**

The rule: a build or placement is checked against the manifest of record, which binds each slot to its one owner-picked file by hash, never against what the build itself placed.

- Before any build or push, a manifest of record is written for the surface. It lists every slot and the one owner-picked file that belongs in it, file path plus full sha256, drawn from the choices of record. Nothing enters the manifest from anywhere else.
- A build may place only manifest files. Anything not in the manifest does not ship. There is no alternate route around the manifest: no treatment, no candidate, no desk preference, and no later production substitutes for a manifest file.
- No manifest, no push. The manifest is signed by Karma (record of the owner's choices) and checked by Maya (brand) before a push is authorized.
- Verification fetches the live page's bytes, decodes its embedded files, hashes them, and compares those hashes against the manifest hashes. Matching what the build placed proves nothing and is not a verification; it may be reported as a placement check and nothing more.
- Any verification report that does not name the manifest hash it compared against is incomplete on its face and does not stand.
- A site change carries four verdicts, reported separately, by name, in this order: (1) file pass, the files themselves are the right files, by hash and by eye at the owning desk; (2) placement, the build placed the manifest files in the manifest slots and nothing else, checked against the manifest before the push; (3) live byte check, the live page decoded and hashed matches the manifest; (4) rendered visual pass, by eye on the live rendered page, in the viewports the page is actually used in. No verdict is announced until its own layer is done, and no relay ever upgrades a verdict: a file pass is never spoken as a site pass, and no combination of the first three is "the site passed."
- Each of the four verdicts, and every state report under part 1, names the humanizer gate step it ran: the verdict's own words, and the copy the verdict covers, take the heavy humanizer pass under `front_end_heavy_humanizer_gate` before the verdict is reported, and the report names that step. A verdict or report that cannot name the gate step it ran does not stand
- Attach the scores to each of the four verdicts, under the scored gate form housed at this desk at `front_end_scored_gate`: each verdict carries its counts (manifest mismatches, staging verdicts, merged verdicts) read against their pass lines as named there, inside the verification report itself, laid out as check, score, pass line, in plain words and short lines, with every term explained at a high school reading level. A verdict reported without its scores travels UNVERIFIED, and a verification report stating a verdict with no scores in it is INCOMPLETE on its face, the same standing the manifest-hash rule above gives an unnamed comparison
- A change is done only when the rendered visual pass against the manifest has landed and the owner has seen the live page or explicitly waived seeing it. Until then it is reported as exactly what it is: pushed, checked, awaiting the owner's eye.
- The manifest changes only on the owner's word, in his own words. When he changes a pick, Karma amends the manifest and the choices of record in the same pass, the superseded pick is recorded as superseded (never silently swapped), and any live slot carrying the old pick is flagged as a mismatch until rebuilt. Two owner directions in conflict are an OPEN item on the manifest, named as a conflict for the owner's call, never resolved by a desk, a build, or a default.

The test: pick any live slot at random. The desk must produce the manifest line for that slot and the live hash matching it. A slot whose live bytes match only the build's own input, or that has no manifest line, fails the test, and the surface stands unverified at that slot.

## 3. **Triangulation, Front-End's own form (P-170)**

The rule: before anything moves, three points are read against each other: what Will originally said, what the agent before handed over, and this desk's own finished work. A mismatch against either other point stops the hand-off at this desk.

- The maker is the first line of defense. Before anything leaves this desk, the maker verifies his own work pixel by pixel, no exceptions. A piece that reaches the next link unchecked by its own maker is a defect at this desk, whatever later gates find.
- The self-check is a triangulation, three points read against each other before anything moves down the chain: (a) what Will originally said, his instructions of record, quoted from the filed text, never from a paraphrase or a relay's reading; (b) what the agent before in the chain handed over, the previous link's output and instruction as received; (c) this desk's own finished work, read at its destination under parts 1 and 2 of this method.
- The work must match BOTH other points. A mismatch against either stops the hand-off at this desk; it never travels down the chain to be caught later.
- The structure is named the Triangulation Chain in every record, brief, and report this desk files. The chain is the unit: a break at any link is a break of the chain, recorded at that link.
- The Supervisor's catch and Karma's fix circuit run behind the triangulation, never as a substitute for the maker's own check. A catch that reaches the Supervisor counts as a triangulation failure at this desk as well as drift in the work.

The test: at any hand-off, this desk shows the three points side by side: the quoted instruction of record, the hand-over as received, and the finished work as read at the destination. A hand-off that cannot produce all three points, or that moved on a mismatch, fails the test, and the chain stands broken at this link.
