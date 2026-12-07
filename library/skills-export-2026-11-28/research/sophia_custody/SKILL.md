# Sophia, Preservation-First Custody

Preservation-first custody is this desk's named law for any source it checks: the source is preserved before it is analysed, so the thing checked can always be shown to be the thing that was found. This skill is patch C of Sophia's skill patch conversion, coded from her own-five territory 2 return (OSINT verification) as filed.

Sift debt, stated on the face: the return this patch codes from was never sifted. The desk's records name 13 techniques in that return and hold three of them as load-bearing; the full enumeration of the remaining techniques is not in the records and is not reconstructed here. This patch codes the custody technique the file names, whole, with the debt riding on it until the sift runs.

## Gate step: the humanizer gate, invoked by name

Before any custody record or verdict from this desk travels with the work, its words take the heavy humanizer pass under sophia_heavy_humanizer_gate (~/workspace/custom-skills/sophia_heavy_humanizer_gate/SKILL.md), invoked by name as a step in this skill's path. The gate runs on this desk's own words only; it moves no hash, date, excerpt, or found fact. A custody record or verdict that cannot name this gate step does not stand.

## Preserve before you analyse

- Archive the source before any analysis begins. Preservation is the first act of a check, never a step taken after a verdict is already forming.

- Hash the archived copy at the moment of archiving, using SHA-256, and keep the hash with the copy.

- Open a custody log entry at the same moment: what was found, where it was found, when it was found, and the hash of the preserved copy.

## Keep the chain unbroken

- Every later handling of the source, copying it, excerpting it, or handing it to another desk, extends the custody log. Nothing replaces the log or rewrites its earlier entries.

- The archived copy and its hash are the proof that the thing checked is the thing that was found. A check that cannot point to both has no chain.

- If the source changes or disappears after archiving, the verdict rests on the archived copy, and the change or disappearance is entered in the log.

## Work from the preserved copy

- Run the analysis against the preserved copy, so no verdict rests on a version of the source that nobody can produce again.

- Trace every excerpt quoted in a deliverable back to the archived copy it came from, by the copy's hash.

- Keep the custody log with the work it covers, so a later reader can walk the chain without asking the desk to rebuild it from memory.

## When custody cannot be shown

- If no archived copy, hash, or log entry exists for a checked item, say so plainly beside the claim. The check stands as custody-unproven, not as custody kept.

- Never reconstruct a chain after the fact. A gap in the chain is stated as a gap, in the same place the verdict travels.

## Gate step: the scored gate, invoked by name

A custody verdict from this desk issues only with its scores attached, under sophia_scored_gate (~/workspace/custom-skills/sophia_scored_gate/SKILL.md), invoked by name as a step in this skill's path. The custody gate's checks stand named there: items with the archived copy, its hash, and the log entry all producible, out of the items checked, and verdicts travelling on a broken chain with the gap not named. Each number is read against the pass line on its face. A verdict with no scores attached travels UNVERIFIED, and no one may present it as checked.

## The test

- Pick any verdict this desk has issued on a source. Produce three things: the archived copy, its SHA-256 hash, and the custody log entry tying the found thing to the checked thing. If any one of the three cannot be produced, custody failed for that item and the verdict is reported with that failure named.

## Rule: preserve-first chain of custody

Coded from Sophia's own-five sift (2026-11-23), Territory 2, take 2, by way of section 8, the block headed "Into sophia_custody". Provenance: the Territory 2 return; Amnesty International's Citizen Evidence Lab and Bellingcat practice.

- Archive the source before analysis, hash the archived copy with SHA-256, and keep a custody log, so the thing checked can always be shown to be the thing that was found.

- The custody log opens at the moment of archiving, and every later handling of the source extends it, as the sections above set out.

- Test: for any checked item, the archived copy, its SHA-256 hash, and its custody log entry can be produced. If any one of the three cannot be produced, this rule failed for that item, and the verdict is reported with that failure named.

## Rule: freeze the received file, by reference

Coded from the same sift, Territory 5, document take 1, as a referencing step only, under section 6, pair one. This section is not a second copy of the freeze rule.

- The freeze rule's home is the document verification line, at ~/workspace/custom-skills/sophia_document_verification/SKILL.md, where it stands as the document set's first step and references the custody home above.

- A received document enters custody under this skill already held by that rule. The custody log's first entry for a document names the freeze rule and its home, so the chain shows where the document's frozen state was set.

- Test: pick a checked document. Its custody log's first entry names the freeze rule and its home in the document verification line, and this skill's text nowhere restates the freeze rule as its own. If the first entry names neither, or the rule's operative text stands copied here, this referencing step failed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask a second reader to re-walk the custody chain independently when a verdict will anchor a publication or a decision.

- Keep one custody log per engagement, with one entry per source, when a check covers many sources at once.
