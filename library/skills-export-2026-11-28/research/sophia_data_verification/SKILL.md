# Sophia, Data Verification

Data verification is this desk's named law for any dataset it relies on: a dataset is checked the way a claim is checked, before any number drawn from it is trusted or published. This skill is coded from Sophia's own-five sift of 2026-11-23, section 8, the block headed "A new data verification skill", from Territory 5's Data takes 13 to 23 as sifted in that file's section 5. Sources of record behind the takes: (1) Segnini's dataset chapter in the Verification Handbook for Investigative Reporting, via Poynter; (2) LaFleur, ProPublica, A Guide to Bulletproofing Your Data; (3) the Quartz Guide to Bad Data, via GIJN; (6) CMU Software Engineering Institute on Benford's law.

## Gate step: the humanizer gate, invoked by name

Before any data verdict or diary from this desk travels with the work, its words take the heavy humanizer pass under sophia_heavy_humanizer_gate (~/workspace/custom-skills/sophia_heavy_humanizer_gate/SKILL.md), invoked by name as a step in this skill's path. The gate runs on this desk's own words only; it moves no figure, count, hash, date, or found fact. A data verdict that cannot name this gate step does not stand.

## The intake cluster

### The dataset as a source (take 13)

- Treat the dataset as a source, not as truth. Verify it the way a claim from a trusted contact is verified, with respect and with checks. Load-bearing in the return. Source 1.

- Test: a reliance record that presents a dataset's figures with no verification step named fails this rule. The record must name the checks run on the dataset itself before any figure from it is used.

### Methodology before numbers (take 14)

- Read the metadata and the methodology before the numbers. The small print states what is missing and what is estimated; if the source will not give the methodology, that refusal is a red flag. Load-bearing in the return. Sources 1 and 2.

- This rule is coded as the data application of the metadata principle, per section 5, pair five of the sift: one principle, two objects. The document application reads a file's metadata against its claimed origin; this data application reads a dataset's stated method against its numbers. The two applications stand separately and are never merged into one test.

- Test: a reliance record whose first examined material is the figures themselves, with no methodology read recorded before them, fails this rule. A source that refuses its methodology is recorded as a red flag, and any use of its numbers carries that flag.

### Reverse-engineering the collection (take 15)

- Reverse-engineer the collection. Reconstruct how the data was gathered and check whether every reporting unit gathered it the same way. Source 1.

- Test: a reliance record that cannot state, unit by unit, how the data was gathered, or that shows two reporting units gathering the same field by different methods with the difference unreconciled, fails this rule.

## The soundness cluster

### The record count test (take 16)

- Count the records against the count you should have. Tool limits leave fingerprints: a set at exactly 65,536 or 1,048,576 rows, or text fields cut at 255 characters, may be truncated wearing a complete face. Sources 2 and 3.

- Test: a dataset standing at exactly 65,536 rows, exactly 1,048,576 rows, or with text fields ending uniformly at 255 characters, relied on with no truncation check recorded, fails this rule.

### Extremes and ranges (take 17)

- Test the extremes and the ranges. Read the highest and lowest entries, ask whether each is possible, and check field ranges for values no real record could hold. Sources 1 and 2.

- Test: a reliance record that names no highest and lowest entry examined, or that carries a value outside the possible range of its field with the value unexplained, fails this rule.

### Duplicates before summing (take 18)

- Hunt duplicates before summing. A duplicated row inflates every total built on it and changes nothing visibly. Sources 1 and 3.

- Test: any total computed from a dataset with no duplicate hunt recorded before the summing fails this rule. A duplicate found after a total was published reopens that total.

### Recomputed totals (take 19)

- Recompute the totals and reconcile. Add the parts and compare against the published aggregate; a stated total stored inside the data double counts itself when the column is summed. Sources 2 and 3.

- Test: a published aggregate that differs from the recomputed sum of its parts, with the difference unreconciled, fails this rule. A stated total row found inside a summed column, counted in its own total, fails this rule.

### Label consistency (take 20)

- Run the consistency pass on labels. Group and sort by every key field; one entity spelled three ways becomes three entities in every count until the variants are merged. Source 2.

- Test: a count grouped by a key field whose label variants for one entity stand unmerged, so the entity appears as two or more separate entities, fails this rule.

### Missing values (take 21)

- Interrogate missing values. A blank is not a zero, and a zero standing in for missing data is worse than a blank because it enters the arithmetic. Source 3.

- Test: any computation that treats a blank as a zero, or that sums a field where zeros stand in for missing data with that substitution unrecorded, fails this rule.

## The Benford's law digit test (take 22)

- Run the Benford's law digit test on large number sets. Leading digit 1 appears about 30.1 percent of the time, and leading digit 9 about 4.6 percent of the time, in naturally occurring numbers spanning orders of magnitude; a set that departs from the curve earns a deeper look. Load-bearing in the return. Source 6.

- The fence, coded on the face of this rule: the test does not hold for identifiers, for assigned numbers, or for data confined to a narrow range. A departure from the curve in any of those three classes is not a finding and is never reported as one.

- Test: a reliance record for a large, naturally occurring number set spanning orders of magnitude, with no digit distribution compared against the Benford curve, fails this rule. A record that reports a Benford departure on identifiers, assigned numbers, or narrow range data fails this rule under its fence.

## The data diary (take 23)

- Keep a data diary. Every step taken on the data is written down in order as it is taken, so the work can be re-run and a later error can be found. Source 2.

- Cross-references, per section 5, pairs two and three of the sift: the diary is kin to the replication packet held in verify_source_content_claims, and kin at one remove to the custody log held in sophia_custody (~/workspace/custom-skills/sophia_custody/SKILL.md). The three stay homed separately and each references the others: the packet ships with a verdict, the custody log records the chain of a preserved source, and the diary is kept during work on a dataset. None counts another's evidence.

- Test: pick any figure this desk has published from a dataset. Produce the diary and re-run the figure from its steps alone. A figure whose steps cannot be re-run from the diary, or a dataset worked with no diary kept, fails this rule.

## Gate step: the scored gate, invoked by name

A data verdict from this desk issues only with its scores attached, under sophia_scored_gate (~/workspace/custom-skills/sophia_scored_gate/SKILL.md), invoked by name as a step in this skill's path. The checks stand named there in this desk's scored gate form; each number is read against the pass line on its face. A verdict with no scores attached travels UNVERIFIED, and no one may present it as checked.

## The test

- Pick any dataset this desk has relied on. Produce four things: the intake record naming the dataset as a source with its methodology read and its collection reconstructed, the soundness record showing the count, extremes, duplicates, totals, labels, and missing values all checked, the Benford result or the fence ground that exempted the set, and the data diary. If any one of the four cannot be produced, data verification failed for that dataset and the reliance is reported with that failure named.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask a second reader to re-run the diary independently when a figure will anchor a publication or a decision.

- Keep one diary per dataset, with one entry per step in the order taken, when a check covers many datasets at once.
