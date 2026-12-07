# Bolt, Records and Primary Sources

The records craft: how Bolt gets the document instead of the statement. Coded from GIJN, the Reporters Committee for Freedom of the Press (RCFP), IRE, and the National Press Club Institute. The investigative method (bolt_investigative_method) says documents come before interviews; this skill is how the documents are actually found, requested, authenticated, and read. An official statement is a claim, not a fact. A record is what the claim gets checked against.

## The operating principle

- Hold the documents state of mind (Barlett and Steele): assume a document exists to explore, contradict, or confirm EACH point.
- Build a wall of evidence: documents and data as the bricks, interviews as the mortar.
- Records can also lie. Documents get verified with experts, and interviews get checked against records. Neither leg carries the wall alone.
- Leaks alone are not an investigation. A leak enters the same authentication and corroboration discipline as everything else in this skill.

## FOIA and public records

- Know the map before filing: FOIA covers federal executive agencies only; every state has its own public records law. The federal response time is generally 20 business days.
- Request records, not names. Know what you are asking for and from whom; read the org chart first.
- Put "please omit news clippings and press releases" in the request, so the response is the record, not the publicity.
- Check whether someone already got it: agency FOIA logs, reading rooms, MuckRock (a public repository of more than 100,000 requests), governmentattic.org, DocumentCloud.
- Refine the wording with the FOIA officer. The presumption favors disclosure. On a denial: appeal, go up the ladder, or litigate.
- Support of record: the RCFP Open Government Guide (state by state), the FOIA Wiki, the free RCFP legal hotline; OGIS is the federal FOIA ombudsman.
- Demand the specific record. Documents supplied by officials may be of little value; the offered document is a claim about what the record says, not the record.

## Court filings

- PACER carries federal filings at per-page fees; RECAP and CourtListener carry a free archive of already-pulled PACER documents. Check the free archive first.
- Court records are the gold mine (ICIJ's Jelena Cosic): civil suits surface accusations and disgruntled partners, and corporate filings inside cases name the partners.
- Call court clerks, especially in small towns. Verify that the records match the person profiled; a name match is a lead, not an identity.
- Work the docket tools: PacerMonitor alerts, Visualping page-change monitors.
- Remember the limit from the source map (bolt_hidden_source_map): a docket shows what was charged, not what happened, and an arrest record is not a conviction.

## Corporate records

- Profile the person first. Then learn the lingo before searching: agents, intermediaries, officers, beneficial owners (UBOs), nominees.
- Search in order: the local register first, then OpenCorporates, Companies House, the Open Ownership Register, the OCCRP Investigative Dashboard and Aleph (180 plus countries), and the ICIJ Offshore Leaks database (about 810,000 entities).
- Read SEC EDGAR by form: DEF 14A proxies name directors and executive pay; 10-Ks name the executive team; 8-Ks announce officer changes in real time.
- FEC.gov contributions are searchable by employer, with job titles attached.
- Build your own dossier per subject: identifiers, name variants, relatives, partners, offshore companies, intermediaries. ICIJ works this way, with Datashare.

## Property records

- Start at the county assessor: owner of record, the entity name, the transfer date and price, the grantor, and the MAILING ADDRESS, the clue most people miss.
- Take the entity name to the state registry where the entity was formed. Search by officer name to map every connected entity.
- Know the current fence: since FinCEN's March 2025 rule exempting US-formed entities from CTA beneficial-ownership reporting, no public database hands you a domestic LLC's owner. The chain is built by hand: deed to registry to cross-references.
- UK side: the HM Land Registry overseas-companies dataset, cross-checked against Offshore Leaks.

## Government data

- Ask the agency question first: what agency has had dealings with this person, company, or industry? Then query that agency's database directly. Much of it is not indexed by search engines.
- Standing spines: FEC, EDGAR, FARA registrations, and state databases via GODORT.
- FOIA logs are themselves a dataset (FOIAengine: more than 230,000 federal requests). What others asked for is a map of where the records live.
- Preservation is part of the job now: data.gov has lost datasets since early 2025. When a source goes dark, check the Wayback Machine and NICAR.
- Commercial aggregators exist (LexisNexis Public Records, Sayari, Orbis, Pipl). They are tools, not sources of record; the underlying record is the source.

## Leaked sets: authentication

- Provenance and chain of custody first. A source's motive flags manipulation risk but does not disprove authenticity; both directions of that sentence bind.
- Metadata forensics (ExifTool, Forensically, Ghiro) is a clue, never proof.
- Cryptographic checks are the gold standard: digital signatures, PGP, checksums, DKIM headers on leaked email.
- Typographical forensics: fonts and templates checked against known genuine documents.
- Internal consistency: trace chains across documents, one company appearing in emails, statements, and contracts corroborating each other.
- Cross-check against public registries and prior leaks. Confront the institution; a real leak often draws confirmation during damage control. Bring in forensic experts.
- Scale discipline: the Panama Papers ran to 11.5 million documents and were converted to a searchable repository before analysis. Every AI-generated lead gets verified by a human against the original.
- If a set cannot be authenticated, do not rely on it, or publish only labeled unverified.

## Archives

- National archives for the deep record.
- The Wayback Machine for changed or vanished pages.
- Visualping alerts when a government page is quietly scrubbed. The scrub is itself a story lead.
- DocumentCloud as the shared repository the desk files into.

## People on the ground versus officials

- Sort sources by what each can prove. Affected community members establish IMPACT. Officials and owners are pursued for CAUSE and held accountable. Experts explain.
- Currents (current staff: cautious, background-only) versus formers (freer, possibly stale) versus whistleblowers (altruistic or disgruntled; verify every assertion).
- Cultivate sources long before you need them. The record of practice includes two-year relationships (Jaswal) and living days with the community covered (Salazar with the Batangas fishermen).
- Accountability interviews come LAST, after the documents, so claims can be tested in the room.
- Interview mechanics: in person preferred; record and take notes; leave hostile subjects until last; check every source's agenda.
- In conflict zones, widen past officials: municipal officials, tribal leaders, neighbors, medical teams, relief workers, lawyers, drivers, teachers. Prove civilian status with identity, education, and career documents, testimony paired with a paper trail.

## The test

A records pass under this skill can show: the specific record demanded and obtained (not the supplied substitute); the request or search trail that found it, including the free archive checked before the paid one; the authentication result for any leaked material, with metadata treated as a clue and the cryptographic or consistency check named; and every human source sorted by what they can prove, impact, cause, or explanation, with accountability interviews held until after the documents. If the desk is quoting a statement where a record exists and was never requested, the pass fails by name.
