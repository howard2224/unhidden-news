# Sophia, Document Verification

Document verification is this desk's named craft for judging whether a received file is what it claims to be, whole, and unchanged, before its content is relied on. This skill is coded from Sophia's own-five sift of 2026-11-23, section 8, the candidate headed "A new document verification skill", from Territory 5's Documents part, takes 1 to 11. It codes three clusters: the metadata cluster, the file integrity cluster, and the comparison cluster. Each rule carries its name and a test that could fail, on its face.

Provenance, stated once: Territory 5 is a contemporaneous return, filed 2026-11-22 at the moment it landed, with a full enumeration and named sources. Its sources of record for this skill are Bazzell, Open Source Intelligence Techniques, chapter 13, on documents and metadata (source 9); the CheckFile guide to edit traces in PDFs (source 10); Preferred by Nature, document evaluation guide DD-11, version 1.1, May 2025 (source 4); LaFleur, ProPublica, A Guide to Bulletproofing Your Data (source 2); the Quartz Guide to Bad Data, via GIJN (source 3); the C2PA FAQ (source 7); and the Content Credentials verification explainer at exiftools.com (source 8).

## Gate step: the humanizer gate, invoked by name

Before any document verdict from this desk travels with the work, its words take the heavy humanizer pass under sophia_heavy_humanizer_gate (~/workspace/custom-skills/sophia_heavy_humanizer_gate/SKILL.md), invoked by name as a step in this skill's path. The gate runs on this desk's own words only; it moves no metadata field, date, hash, signature state, or found fact. A document verdict that cannot name this gate step does not stand.

## Cluster one: the metadata cluster

### Rule: Freeze the Received File (Territory 5, take 1)

- Never edit the original. Save the received file exactly as it arrived, back it up, and run every check in this skill on a copy, never on the received file itself.

- This is the real rule, homed in this skill. The custody skill, sophia_custody, carries only a reference to it; the operative wording and its test stand here.

- Test: produce the received file untouched, with its arrival state shown, and show that each check in the verdict record ran on a copy. If any check ran on the received file, or the received file was edited at any point, this rule failed for that document and the verdict is reported with that failure named. Sources 2 and 3.

### The Metadata Principle

One principle governs this cluster: a document's metadata is evidence about the document, read and tested before the content is believed. The four rules below are the principle's named applications, each with its own test. A verdict that reads the content first and the metadata only after, or not at all, fails the principle as a whole.

### Rule: Metadata Before Content (Territory 5, take 2)

- Extract the full metadata before reading the content for reliance: author, creating application, producing application, creation date, modification date, and software, with every field the file carries, not a picked subset.

- Test each metadata field against the origin the document claims.

- Test: the verdict record shows the full extracted metadata, the order it was read in, and a field by field reading against the claimed origin. If the content was relied on before the metadata was extracted, or any carried field stands untested against the claimed origin, this rule failed. Source 9, and the Verification Checklist drawn from the Verification Handbook. Load-bearing in the return.

### Rule: The Two-System Cross-Check (Territory 5, take 3)

- Inside a PDF, read both metadata systems: the Info dictionary and the XMP stream. Compare them field by field.

- A disagreement between the two systems is itself a finding. It is recorded as a finding, never smoothed over and never resolved by picking the system that fits the document's story.

- Test: the verdict record shows both systems' values side by side for each shared field, and names every disagreement as a finding. If only one system was read, or a disagreement was found and not named in the verdict, this rule failed. Sources 9 and 10. Load-bearing in the return.

### Rule: The Timeline Test (Territory 5, take 4)

- Lay the document's dates in one line: the creation date and modification date from the metadata, and the date printed on the document's face. Check the line for a break in the document's own story.

- A modification date later than the date printed on the face breaks the story. A creating tool that did not exist on the claimed creation date breaks the story.

- Test: the verdict record shows the three dates and the creating tool's existence on the claimed creation date, each checked. If any of the three dates was not checked, or a break was found and not named as breaking the document's story, this rule failed. Source 10.

### Rule: The Producer Test (Territory 5, take 5)

- Name the software that wrote the final file, from the metadata. Compare it against the claimed issuer's normal tool: the software the issuer ordinarily uses to produce documents of this kind.

- A final file written by a tool the claimed issuer does not normally use is a flag, recorded as a flag with the mismatch named.

- Test: the verdict record names the producing software, names the claimed issuer's normal tool and how that was established, and states whether they match. If the producing software was not compared against the issuer's normal tool, or a mismatch was found and not flagged, this rule failed. Source 10.

## Cluster two: the file integrity cluster

### Rule: Incremental Update Excavation (Territory 5, take 6)

- A PDF saved by appending keeps its earlier revisions inside the file, including deleted text. Count the end-of-file markers and parse the object streams to excavate what earlier revisions held and what was removed.

- Recovered earlier text is evidence about the document's history. It is reported as recovered history, with the revision it came from named where the file shows it.

- Test: the verdict record states the end-of-file marker count and whether object streams were parsed, and reports any recovered deleted or replaced text. If a PDF verdict rests on the final revision alone with no marker count taken, this rule failed. Source 9.

### Rule: The Redaction Audit (Territory 5, take 7)

- A black box drawn over text is not a removal. For every redaction in the document, check whether the underlying text is still present in the file, by extraction or by removing the overlay on the working copy only.

- Anything whose underlying text is still present is not redacted, whatever the page looks like. The verdict says so plainly, and the still present text is handled as present content, never as removed content.

- Test: the verdict record lists each redaction and, for each one, whether the underlying text was checked and whether it is still present. If any redaction was treated as a removal without that check, this rule failed. Source 9.

### Rule: The Signature State Check (Territory 5, take 8)

- Verify the electronic signature state before trusting the content. A document signed and then edited shows a broken or missing signature.

- A broken, missing, or unverifiable signature on a document that claims one is a finding that stands in the verdict before any content finding.

- Test: the verdict record states the signature state as verified intact, broken, missing, or not claimed, and shows the verification that was run. If content from a signed document was trusted with no signature state recorded, this rule failed. Sources 4 and 10.

### Rule: Content Credentials Verification, With Its Fence (Territory 5, take 11)

- Where the file carries Content Credentials, verify the C2PA manifest. A manifest passes only when all three hold: the signature is intact, the file has not changed since signing, and the signer stands on a trusted list.

- The fence, coded on the face of this rule: a valid credential proves provenance and integrity only. It does not prove that the content is true, and no verdict from this desk may present it as proof of truth.

- Test: the verdict record states each of the three conditions and its result, for every credential the file carries, and states the fence wherever the credential is cited. If a credential was accepted on fewer than all three conditions, or cited as proof that content is true, this rule failed. Sources 7 and 8. Load-bearing in the return.

## Cluster three: the comparison cluster

### Rule: Official Template and Record Comparison (Territory 5, take 9)

- Compare the document against the issuer's genuine template: layout, wording, and numbering. A departure from the genuine template in any of the three is a flag, named as a flag.

- Check the document's details against official databases and registers where such a record exists for the detail in question.

- Test: the verdict record names the genuine template it compared against and how it was obtained, lists each departure found or states that none was found, and names each official record checked or states that none exists for the detail. If the comparison ran against a copy supplied with the document instead of the issuer's genuine template, this rule failed. Source 4.

### Rule: The Scan Against Itself (Territory 5, take 10)

- Scan the document against itself, whole: spelling slips, mid-document changes in font or formatting, and signs of pasted content. The guide's software-assisted forms, object analysis and pixel analysis, may support the scan; they do not replace reading the document.

- Single-source flag, coded on the face of this rule: this take rests on one source, source 4, where most of this territory's takes carry two. It stands because that source is a named professional guide stating the check as practice, and the flag rides with the rule wherever the rule is cited, so the thinner base is never lost.

- Test: the verdict record shows the scan was run over the whole document, not a sample, and lists each internal inconsistency found or states that none was found, with the single-source flag attached. If only part of the document was scanned, or the flag is missing where the rule is cited, this rule failed. Source 4.

## When a check cannot be run

- If a rule in this skill cannot be run on a document, for want of a tool, a template, or a record, say so plainly beside the verdict. The verdict stands as unchecked on that rule, never as passed on it.

- A document that fails any rule in this skill is not repaired by this desk to make it pass. The failure is reported as found, with the rule named.

## Gate step: the scored gate, invoked by name

A document verdict from this desk issues only with its scores attached, under sophia_scored_gate (~/workspace/custom-skills/sophia_scored_gate/SKILL.md), invoked by name as a step in this skill's path. Each number is read against the pass line on its face. A verdict with no scores attached travels UNVERIFIED, and no one may present it as checked.

## The test

- Pick any document verdict this desk has issued. Re-run its record against this skill: the received file untouched with every check run on a copy; the full metadata extracted before reliance, with both PDF metadata systems compared, the timeline laid out, and the producer matched; the end-of-file markers counted, each redaction probed, the signature state verified, and any Content Credentials checked on all three conditions under their fence; the genuine template and official records compared; and the whole document scanned against itself with its single-source flag attached. If any one of those cannot be shown from the record, document verification failed for that item and the verdict is reported with the failed rule named.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask a second reader to re-run the metadata cluster independently when a document will anchor a publication or a decision, since the cluster's four tests can each be re-run from the extracted metadata alone.

- Keep one verdict record per document, with every rule's result in it, when a check covers many documents at once.
