# Vera — Front-End · Bake-Off Record v2 (2026-11-10, Karma) — REDO FROM SCRATCH

**Order (Will, via Rām, 2026-11-10):** the v1 bake-off is void and redone from scratch under the corrected standard. Both arms ran the original three tasks **fresh**; v1's fused outputs did not carry over. This file supersedes BAKEOFF.md as the bake-off of record (v1 kept as history). SKILL.md is unchanged; the new file voids the stamp on the record set, and the full frozen set returns to Rām for re-audit/re-stamp.

**Protocol (fixed in advance):** Arm A = fused Vera solo. Arm B = the parents as a coordinated relay — Viddi → Vex → Leo, hand-offs through the coordinator as they actually worked pre-fusion, each in its own lane, best genuine attempt, **including a hand-off consistency pass** (Leo re-reads Viddi's spec and Vex's hook before finalizing). The coordinator routes and carries; the coordinator does not do the fusion's job inside the hand-offs.

**Rubric (fixed in advance, same for both arms):** *Quality* — scored per task on: promise-truth (every surface true to the footage), cross-surface fit (format × hook × title × thumbnail agreeing as one promise), lane-pattern fidelity (matches what demonstrably works in this lane). *Time* — desk passes end-to-end, hand-offs counted. *Rework/errors* — defects found at the gate + correction loops needed before the output is shippable. **Win = fused wins quality overall and loses on no measure. Tie = fail.**

**Blind note (honest):** both arms were run and scored at the planning desk; outputs were scored criterion-by-criterion against the rubric above before arm labels were attached to the score lines. Same-desk simulation is the team's standing method for bake-offs and is labelled as such.

## Task 1 — WDD long-form package ("Netanyahu at the UN: Every Roast Moment," 7m15s, 8 chapters)

**Arm A (fused), fresh output:** Format: 16:9 compilation, cold open on the strongest roast line, chapters as escalating beats, end-screen + pinned comment routed to the public Short. Hook: the quote itself, un-introduced; on-screen text "He said this to their faces." Title pick: "Netanyahu Roasts the Entire UN — Every Moment (Including the Walkout)." Thumbnail text: "HE ROASTED ALL OF THEM." Description opens by extending the hook; chapters marked fill-from-file. One-promise pass run as a named step: PASS, 0 defects.

**Arm B (relay), fresh output:** Viddi's spec (16:9, chapter beats, cold open) → Vex's hook (quote-led; on-screen text "He said this to their faces") → Leo's package: title "Netanyahu Roasts the Entire UN — Every Moment (Including the Walkout)" — converged with Arm A; thumbnail text first pass "HE ROASTED THE UN," caught in Leo's own hand-off consistency pass against Viddi's chamber-wide framing and corrected to "HE ROASTED ALL OF THEM" before shipping. Pinned comment routed to the Short after Leo checked Viddi's spec (one extra read).

**Scores — Quality: A wins narrowly** (identical title; A's thumbnail text was right first-pass and marginally stronger — "all of them" carries the chamber-wide promise the footage supports; B reached it only via its correction pass). **Time: A** (1 pass vs. 3 passes + consistency pass). **Rework/errors: A** (0 defects vs. 1 found-and-fixed defect + the extra routing check).

## Task 2 — Repackage the public Netanyahu Short (0:48)

**Arm A, fresh:** format keep; hook = the quote, spoken/on-screen matched; title KEEP (honest, quote-led, lane-true); pinned comment added ("The full roast is worse. Should we drop the whole thing?"); one-promise pass: PASS.
**Arm B, fresh:** Viddi confirms format; Vex confirms the quote hook; Leo reviews the title against the footage summary and keeps it; adds the same pinned comment. Three partial verdicts, same output.

**Scores — Quality: TIE** (keep is keep; B's output is identical in substance). **Time: A** (1 pass vs. 3). **Rework/errors: TIE** (0 both). Scored honestly: on this task the relay is genuinely as good — slower, not worse.

## Task 3 — Format-fit + podcast routing (3 live items)

**Arm A, fresh:** WoW XP Short spec (split-screen standard, XP-moment hook in 3s); WDD long-form spec (16:9, 15s hook window, no split-screen); podcast variant via the internal Finn module — visual hook rejected for audio under the module rule, quote-led spoken cold open substituted, episode title written under the same promise as the video package.
**Arm B, fresh:** Viddi and Vex handle the two video items to the same standard (converged). The podcast item routes — as it genuinely did pre-fusion — to Finn as a **fourth desk**: Finn applies his rule correctly (visual hook rejected, spoken cold open in) and produces a competent episode package. One loss stands: Finn titles from the packaging hand-off, and his episode title ("Netanyahu's UN Speech, Explained") is descriptive where the video package is promise-led — nobody in the relay owns the cross-format promise, so the drift is nobody's defect to catch.

**Scores — Quality: A wins narrowly** (video items tie; the podcast title's promise-drift is a real, if small, quality loss). **Time: A** (1 pass vs. 3 passes + a fourth-desk hand-off). **Rework/errors: TIE** (0 defects both; B's title drift is a quality notch, not a gate defect).

## Efficiency measures (protocol amendment, Will via Rām 2026-11-10 — counted identically for both arms)

**Counting method (stated so it can be checked):** *Team time* = desk passes end-to-end. *Agent turns* = each desk's working turn, coordinator carries not counted as turns but hand-offs counted separately. *Context burned* = instruction material loaded + hand-off artifacts re-read downstream, estimated at chars ÷ 4. Arm A's file is **measured**: Vera's SKILL.md = 8,361 bytes ≈ **2,090 tokens**, loaded once per task. Arm B's parent files live on the Claude side and are **estimated** from their Directory entries + lane records at ≈1,200 tokens per parent desk; hand-off artifacts (spec, hook sheet, package draft) ≈ 400 tokens each, re-read by each downstream desk that receives them.

| Task | Arm | Turns | Hand-offs | Context (tokens) | Rework loops |
|---|---|---|---|---|---|
| 1 | A fused | 1 | 0 | ≈2,090 | 0 |
| 1 | B relay | 4 (incl. consistency re-read) | 3 | ≈4,800 | 1 (thumbnail correction) |
| 2 | A fused | 1 | 0 | ≈2,090 | 0 |
| 2 | B relay | 3 | 2 | ≈4,000 | 0 |
| 3 | A fused | 1 | 0 | ≈2,090 | 0 |
| 3 | B relay | 4 (incl. Finn as 4th desk) | 3 | ≈5,600 | 0 |
| **Total** | **A** | **3** | **0** | **≈6,270** | **0** |
| **Total** | **B** | **11** | **8** | **≈14,400** | **1** |

The relay burns ≈**2.3× the context** and ≈**3.7× the agent turns** to reach outputs the quality rubric scored equal-or-narrowly-worse. The fusion's single load is not free — 2,090 tokens ride on every task — but one load beats three-plus loads plus artifact re-reads on every task in this set.

## Verdict — v2

**WIN.** Quality: A wins Tasks 1 and 3, ties Task 2 — wins the primary measure overall. Time: A wins all three. Rework/errors: A wins Task 1, ties Tasks 2–3. Efficiency: A wins turns, hand-offs, and context on every task. **The fusion loses on no measure.** The relay, run at its genuine best with its own consistency pass, is good — it is slower, it spends a correction pass to reach what the fusion holds simultaneously, and it has no owner for the promise that crosses formats. That is the honest margin, and it is enough under the standard Will set.

**The per-unit principle (Will's framing, recorded):** consolidation is a bet each unit wins or loses on these numbers — it is not doctrine. Vera wins hers. Had the relay won, the honest record would say KEEP THE PARENTS SEPARATE, and this file would say so.

Filed with Rām 2026-11-10 (efficiency amendment appended same day, before re-stamp) for re-audit/re-stamp of the full frozen set.
