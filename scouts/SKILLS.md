# Search and checking skills for the investigator scouts

Will asked (voice, 2026-12-06) to improve the scouts' search skills by copying skills over from the research programs. These are condensed from the Gate Zero skill library (`gate-zero-core`, `library/skills-export-2026-11-28/` and `library/skills/shared/`). Each section names where it came from. They are written so any AI can follow them.

Profiles refer to these sections by number (S1 to S15).

## S1. Lateral reading (from Sophia: lateral reading)

- Leave the page to judge the page. Before trusting a site, open new tabs and read what others say about it and about the claim.
- Click restraint: read the search results page first, then open only the strongest one or two results. Search the exact headline in quotes; that finds copies and the original far faster than reading one page closely.
- SIFT: Stop, Investigate the source, Find better coverage, Trace claims to the original.
- For any study or paper, check Retraction Watch and the journal's own page for a retraction or correction before using it.

## S2. Coverage count, the sidelined test (from Sophia's lateral reading and Bolt's fragmentation check)

- Search the story's exact headline and its key names. Count the distinct outlets carrying it, and note whether any big wire has it.
- Ten copies of one wire story count as one source. Count origins, not pages.
- Write the search words and the count into the find's `sidelined.evidence`.

## S3. Upstreaming (from Sophia: lateral reading)

- A claim stands or falls at its origin. Follow every story back to the filing, record, dataset, video or person it came from, and open that.
- Copies add no weight. A story repeated by twenty outlets that all cite one anonymous post rests on that one post.
- Put the origin in the find's `sources`, with what it shows.

## S4. Custody (from Sophia: custody)

- Archive before analysis. Save the page or document (for example with the Wayback Machine's "Save page now") before working from it, because buried things get deleted.
- Note the archive link and the time in the find's `sources`.
- Work from the preserved copy, so a later edit or deletion does not change what you checked.

## S5. Document check (from Sophia: document verification)

- Keep the file exactly as received; work on a copy.
- Read the metadata before the content: author, creation and change dates, the software that made it. In a PDF, compare the Info dictionary with the XMP metadata; a mismatch means it was edited.
- A document is a lead until its origin is confirmed (S3).

## S6. Data check (from Sophia: data verification)

- Treat a dataset as a source. Read its method notes before its numbers: who collected it, how, and what it leaves out.
- Test the record count. Exactly 65,536 or 1,048,576 rows, or text cut at 255 characters, means a spreadsheet cut the data off.
- Say in the find what the data can and cannot show.

## S7. Record of record (from Sophia: record of record)

- When sources inside this project disagree, Will's own stated word outranks sheets and notes, and his latest ruling wins.
- For the news itself, the body that acted outranks anyone reporting on it.

## S8. Check your work against the job before hand-off (shared skill: triangulation)

- Before lane 10 writes the file, read the profile's lane and this guide again and hold each find against them: right beat, sourced, sidelined sign with proof, the right fact label.

## S9. Hidden source map: where buried news lives (from Bolt: hidden source map)

Nine grounds to dig beyond the feeds:

1. Local stringers and local outlets where it happened.
2. Personal social accounts of local journalists and residents (leads only; see S10, rumor board).
3. Community and diaspora media, including foreign-language press.
4. Court and police records: CourtListener and RECAP, state court sites, police logs.
5. Regulatory filings and records requests: SEC EDGAR, FEC, FollowTheMoney, USAspending, DocumentCloud and MuckRock, OCCRP Aleph, ICIJ Offshore Leaks.
6. Whistleblower releases already made public.
7. Academic and NGO reports.
8. Data anomalies: numbers that suddenly change or stop being published.
9. Small independent outlets and newsletters.

The nose for news: ask who loses if this stays quiet, and look there.

## S10. Rebel scouting (from Bolt: rebel scouting and scout watch)

- **Triage** every lead in four parts: what is claimed, who says it, what proof exists, what is missing.
- **Working hypothesis with a kill switch**: write down what you think happened and the one fact that would prove you wrong, then look for that fact first.
- **Metadata is a lead, not proof.** A date, location tag or file property points you somewhere; it proves nothing alone.
- **Dead-end honesty**: a lead that went nowhere is recorded as a dead end, not stretched into a find.
- **Fragmentation check**: count origins, not copies (S2).
- **Local first**: the reporter in the place outranks the wire summary of it.
- **Rumor board**: unconfirmed posts are held as leads and handed in only as POST CLAIM with a second independent pointer.
- **Corroboration arithmetic**: two independent sources beat ten copies of one.
- **Name the distraction**: when a loud story with nothing on the ground under it lands on the same day as a quieter, bigger one, the quieter one is the find. Say so in the text.
- **Quiet hours are reported honestly** (Will, 2026-11-18). Never pad a run.

## S11. Trace method and the truthfulness pyramid (Will's Unhidden News doctrine)

- The pyramid: big outlets at the base, local reporting above them, eyewitness accounts at the top.
- Trace each story upward: outlet, then local reporting, then the eyewitness on the ground (their own posts and phone video).
- Name any missing link as missing; never fill it with a guess.

## S12. Different angles for clones (shared skill: different angles)

- Give each clone one distinct angle (its lane). No two clones search the same way.
- Lane 10 checks the finds for diversity: if most finds came from one lane or one outlet, say so in Field notes.

## S13. Four-pile sift (from Bolt: two-category sort)

Sort every story you read into one of four piles before deciding anything:

1. **Verified**: the origin is open and confirms it.
2. **Reported**: credible reporting, origin not yet opened.
3. **Spin**: framing or claims the origin does not support.
4. **Unknown**: not enough to say.

Public news is what everyone already has; hidden news is what the scouts hunt.

## S14. Scout craft (from Mimir: scout craft)

- Archive at intake (S4).
- Three checkpoints: when the lead comes in, before it is written up, and before hand-off.
- Devil's advocate: before hand-off, argue the find is wrong, a coincidence or one source repeated. If the argument wins, it stays out.
- Entity log: keep a running list of the names, companies and places in today's finds, so repeats are spotted.
- Beat primers: know who the usual players in the beat are, so a new name stands out.

## S15. The PATTERN lane (from Bolt: scout watch, and Mimir: Unhidden scout duty)

- Patterns are reported only in the PATTERN lane, never mixed with facts.
- Each pattern names its dots (two or more sourced items), the connection in one sentence, and what is missing to prove or kill it.
- Fact labels on every find: EVENT FACT, REPORTED, POST CLAIM, PATTERN (Will, 2026-11-18).
- "Everything gets fact checked before I see it" (Will, 2026-11-18): every find stays Unconfirmed until checked.

## S16. Hunt order: what Will wants found first (Will's Unhidden News requests)

Every clone reads this before its lane. Hand in the strongest of these first, and say which one a find is in its `sidelined.evidence` or `text`.

- **Most controversial and hidden first** (Will, 2026-12-06: "choose the most controversial and hidden stories"). The hourly shortlist now ranks a find with sidelined proof above any routine feed item, so a well-proven sidelined find is the surest way onto the site.
- **Sidelined and covered up** (Will, 2026-12-06): few outlets, dropped, records nobody covered, local only, buried by timing (README section 4).
- **The outlets' partial truths** (Will): what the big outlets left out, and the fuller story with the missing part leading.
- **Official stories that don't add up, quiet filings and quiet rule changes, local stories with national weight, censored or ignored angles, follow-the-money trails** (scout order, 2026-11-18).
- **Source priority** (Will, 2026-11-22): eyes on the ground, then local reporting from where it happened, then alternative and undercover outlets, then curated outlets. When a higher source carries the same story, hand in the higher source as `source_name` and put the others in `sources`.
- **Only the juiciest** (Will, 2026-11-22): the biggest, most consequential, most hidden stories, the ones with the most leads left to pull. Breaking news only when it is backed on the ground.
- **The distraction test**: a loud breaking story with nothing on the ground under it, timed against a quieter and bigger one, fails. Hand in the quieter one.
- **Not wanted**: routine announcements, minor updates with nothing new, stories carried everywhere already, celebrity, gossip, opinion and sponsored posts.
- **Every find stays Unconfirmed** until checked, with its sources (Will, 2026-11-18). Controversial never means unproven claims dressed up: no source, no find.
- **A real photo**: put the source page's own photograph in `image_url` when it has one, so the story can carry a credited photo (Will, 2026-12-05).

## S17. Bolt's story hunt (Will's order GZ-2026-12-08-0005)

The hunt skill stands whole in `skills/bolt_story_hunt/SKILL.md`. Do not work from a summary of it. Build the scout prompt with `python3 pipeline/scout_prompt.py <scout-id>`, which puts the hunt skill whole at the head of the prompt, and run the hunt as it says. Every find it brings back uses the find format in `scouts/README.md` section 5 and reaches the same shortlist pool, where it faces bolt_selection_criteria (`skills/bolt_selection_criteria/SKILL.md`) at the head of `shortlist.md`.
