# Record cures, 2026-12-06: supplied fields for standing stories

Under order GZ-2026-12-07-0012 (the Unhidden News site SEO
optimization), the Search desk's live audit and the News desk's
mechanism finding named one defect under three faces: the pages
serve each story's summary cut at a word boundary, not the
record's stored meta_description, so descriptions end
mid-sentence while the record's own conform pass finds the
stored texts in band; and four stories carry no whole publish
date on their records, so the schema serves a bare month or
nothing where the story's source of record states a day.

## The road

The Space record offers no action that writes a supplied text
field onto a standing story. A supplied field therefore lands
in build/source-cures.json, an overlay in the same family as
build/source-images.json and build/source-link-notes.json:
pipeline state the build consults, never a record edit, and
the record itself is never edited from this desk. One entry
per story, keyed by the story's id. An entry carries the field
values it cures (meta_description, published_date, headline)
and a source line naming where the values came from. The builder
consults the overlay ahead of the record's own fields for
meta_description, published_date, and headline at serve time
and at census time, so the served text, the text the census
reads, and the text the census measures stay one string. (The
one read that does not consult the overlay: the slug
derivation, which keeps the record's own headline, because a
story's address stands from the first slug it receives even if
the headline is cured afterward.) A story with
no entry serves its record's own fields unchanged. A date
lands only where a source of record states the day; no day is
ever guessed.

## Standing entries (the dates, 2026-12-06)

- 137 (Live Nation stock sales): published_date 2026-11-17.
  The record carries the bare month "2026-11". Source: the
  story's source page (www.ticketnews.com), which carries the
  published stamp 2026-11-17T13:00:56+00:00; the day supplied
  by the News desk from that page.
- 89 (the Lancet retraction): published_date 2026-11-21. The
  record carries no published_date. Source: The Lancet
  retraction notice, as carried in the record's verification.
- 119 (Veterans Guardian): published_date 2026-11-23. The
  record carries no published_date. Source: the source
  article's own published stamp at veteranservices.com. The
  basis is the source article's publication day; the ruling
  itself issued November 10, 2026.
- 122 (Amazon overcharge claim): published_date 2026-11-28.
  The record carries no published_date. Source: the source
  article's own published stamp at ppc.land.

## Standing entries (the descriptions and headlines, 2026-12-06)

The Writing gate's passed rewrites for the day's picks stand
as meta_description entries, word for word as the gate's
filings carry them: stories 211, 212, 213, 216, 217, 221, 223,
and 227 from the gate's picks-batch filing of 2026-12-06;
stories 214 and 215 from the gate's earlier passed filing of
the same day, carried as that batch's rewrites in the
picks-batch filing; and story 44, whose entry's road stands
in the next paragraph. Stories 219 and 224 stand whole and untouched, no
entries, as the gate ruled. Story 140 stands whole as held
(153 characters, one complete sentence): no cure and no entry
by the gate's verdict; the serve-the-stored-text cure carries
it.

Three of the batch's entries stand at trimmed forms. The
first filed forms of stories 211, 216, and 44 served over
the ceiling on the escaped measure (161, 162, and 162 served
characters), the gate's counts having run on the raw text;
the Writing gate trimmed the three and the Search and SEO
desk verified them on the served measure (156, 159, and 159
served, in band), and the entries carry the trimmed forms,
each entry's source naming that verification. Story 44's
road ran in two steps: the gate's one-word cure under its
verdict of 2026-12-06 first restored the possessive in "Mary
Peltola's win" the record's stored text dropped, and the
trim then dropped the word "on" before November 19.

Three cured headlines stand as headline entries, each under
the Writing gate's ruling and the News desk's agreement of
2026-12-06: story 211 (the SPM exam named), story 213 (the
Institute's own name standing), and story 212 (Barkin Ladi
named first). The builder serves a cured headline at every
surface the record's headline serves, and the census reads
the served headline as it reads the served description.

## Standing entries (batch 2 descriptions and one headline, 2026-12-06)

The Writing gate's batch 2 filing of 2026-12-06 stands as
meta_description entries for 24 stories, word for word as
the filing carries them, each verified on the served measure
in band before it was filed: stories 89, 98, 133, 142, 144,
147, 152, 154, 164, 174, and 182 from the filing's first set,
and stories 47, 93, 135, 137, 155, 171, 172, 173, 178, 179,
180, 186, and 189 from its second set. Each entry's source
names that filing, passed whole and verified at the Search
and SEO desk on the served measure. Stories 89 and 137
already carried date entries in this file; their entries now
carry the batch 2 description beside the date, each source
line naming both standings.

One more cured headline stands as a headline entry, under
the Writing gate's ruling and the News desk's agreement of
2026-12-06: story 142, "Dawn Richard Lawsuit Against Sean
Combs: Ruling", an insertion only, every standing word of
"Dawn Richard Lawsuit Ruling" kept in its order.

The batch's two repo-side stories took their passed texts in
their records instead of the overlay, the record itself being
their road: stories 100008 and 100006, whose stored
meta_description fields in build/input/repo-picks.json now
carry the Writing gate's batch 1 texts of 2026-12-06, word
for word.

## Standing entries (batch 3 description, 2026-12-07)

The Writing gate's batch 3 filing of 2026-12-07 stands as a
meta_description entry for one story: 237, the San Antonio
painter shooting, whose record carries no description of
record and whose summary holds no sentence end at or under
the ceiling, so no lawful cut stood. The gate's text was
written from the record's summary as the News desk supplied
it, and keeps the record's two accounts standing in conflict,
the witness's and ICE's, upgrading neither. The text stands
at 159 served characters, in band, verified on the served
measure at this desk on filing. The batch as first asked
carried story 247 beside 237; 247 stands down whole as a
duplicate of story 173, as the News desk's narrowing states,
and no entry stands for it.

## Standing entries (batch 4 descriptions, 2026-12-07)

The Writing gate's batch 4 filing of 2026-12-07 stands as
meta_description entries for two stories: 261, the Concord
grand jury pair who refused to answer on James Chambers,
and 262, CENTCOM's account of a US aircraft mistakenly
targeting a US F-16 near the Strait of Hormuz. Each record
carries no description of record and each summary is one
sentence running past the ceiling with its only sentence
end at its end, so no lawful cut stood for either. Story
261's text was written from the record's summary as the
News desk supplied it and upgrades nothing past the
piece's own reporting; story 262's text was written from
the record's summary as Front-End's bench sweep supplied
it, and keeps the account standing as CENTCOM's account,
named as theirs. The texts stand at 156 and 158 served
characters, both in band, verified on the served measure
at this desk on filing. Story 247 stood in the batch as
first swept; 247 stands as a duplicate of story 173 on
the record surface's call, and no entry stands for it.

## Standing entries (batch 4 supplement, story 247, 2026-12-07)

The Writing gate's batch 4 supplement filing of 2026-12-07
stands as a meta_description entry for one story: 247, the
SEC suit against American Ventures of Austin, on the News
Anchor desk's narrow reversal. Story 247's duplicate ruling
on publication stands whole: the story never publishes, and
its article stays held. The entry stands as a machine
unblock only. Story 247's pick flag never moved under the
News desk's unpick (site_pick true, picked_date null), so
the cycle census failed on its missing description and
stopped the whole cycle; this entry cures that census
standing so the stuck flag cannot hold the site's push. The
text was written from the record's summary as the News desk
supplied it, keeps the summary's own hedges standing (at
least on the sum raised, roughly on the markups), and frames
the charge as the SEC's suit speaking, not as a settled
fact. The text stands at 159 served characters, in band,
verified on the served measure at this desk on filing. The
flag cure at the record's own surface remains the root fix
and stays owed by name.

## Standing entries (job J10, story 201, 2026-12-07)

The Writing gate's J10 filing of 2026-12-07, under order
GZ-2026-12-07-0034, stands as a meta_description entry for
one story: 201, President Trump signing the BAAJA law. The
record carries no description of record, and the summary's
own text defeated the cut road: the summary names the bill
as "H.R." with its number, and the cut logic took the period
in "H.R." for a sentence end, so the live page served the
stub "President Trump signed H.R." and nothing more. The
gate's text minds the same trap inside its own lines: no
abbreviation carrying a period stands anywhere in it, and
the bill stands under its short name of record, BAAJA, so
the cut logic finds no false sentence end to take. The text
was written from the record's summary as the News desk
supplied it, word for word in substance: the signing and
its date, the NEPA review streamlining, the strict agency
deadlines, and the challengers' 150 days to file suit. The
text stands at 160 served characters, in band, verified on
the served measure at this desk on filing. The job's
verdict rides on the served page read back whole.

## Standing entries (hand-run batch, stories 204 and 207, 2026-12-07)

The Writing gate's hand-run batch filing of 2026-12-07
(news-descriptions-hand-run-batch-gate-thoth-2026-12-07.md),
filed under the hand operation of order GZ-2026-12-07-0040,
stands as two entries, each carrying a meta_description and
a published_date together. Story 204, the Commons committee
letter to Anthropic over the unredacted METR evaluation,
takes published_date 2026-12-02, the News Anchor desk's
read of the story's own source page (the innoparkit page's
own stamp); the record carries no date for the story, so
the overlay supplies the date leg whole. Story 207, the
R21 malaria vaccine study in The Gambia and Burkina Faso,
takes published_date 2026-11-19, the News Anchor desk's
read of the Medical Xpress page's own stamp; the record
carries only the bare month 2026-11, so the overlay
supplies the day. Each gate text was written from the
record's summary as the News desk supplied it and passed
at the gate on the served measure: 151 served for story
204, 159 served for story 207, each in band, verified on
the served measure at the Search desk's road as the gate
filed them. The pair publishes through the hand run beside
story 260, and the run's verdict rides on the served pages
read back whole.

## Standing entry (story 277, 2026-12-07)

The Writing gate's filing of 2026-12-07
(news-story-277-description-gate-thoth-2026-12-07.md)
stands as one entry, carrying a meta_description only.
Story 277, President Tinubu's direction to the security
agencies to investigate the Barkin Ladi killings in
Plateau, carries no stored description on its record, and
the record's summary stands outside the band as the build
serves it, so the 12:42 CT cycle failed on census
277:meta-description-band and landed nothing. The gate
text was written from the record's summary as the News
desk supplied it, the record's three facts standing whole
(the direction to investigate, more personnel sent to the
area, and no arrests announced), and passed at the gate on
the served measure: 158 served, in band. The entry stands
filed under the hand operation of order GZ-2026-12-07-0040
for the cycle's rerun, and the run's verdict rides on the
served page read back whole.

## Standing entry (story 196, 2026-12-07)

The Writing gate's filing of 2026-12-07
(news-story-196-description-gate-thoth-2026-12-07.md)
stands as one entry, carrying a meta_description only.
Story 196, the Indigenous rangers restoring Australian
desert country by cultural burning, stands hand-picked by
the Anchor desk under Will's good-news direction, its
photograph set on the record at that desk (the Simpson
Desert satellite image from the Mongabay coverage,
credited to the MODIS Land Rapid Response Team, NASA GSF,
via Wikimedia Commons, the representative road named).
The gate text was written whole from the record's summary
as the News desk supplied it, the summary's hedges
standing (about on the ranger count, roughly on the
hectares), and passed at the gate on the served measure:
157 served, in band. The entry stands filed under the
hand operation of order GZ-2026-12-07-0040, and the run's
verdict rides on the served page read back whole.

## Standing entry (story 283, 2026-12-07)

The Writing gate's filing of 2026-12-07
(news-story-283-description-gate-thoth-2026-12-07.md)
stands as one entry, carrying a meta_description only.
Story 283, the Education Department's handling of
complaints about schools and sexual violence, carries no
stored description on its record, and the record's summary
stands outside the band as the build serves it, so the
18:42 CT cycle failed on census 283:meta-description-band
and landed nothing. The gate text was written whole from
the record's summary as the News desk supplied it, the
record's three figures standing whole (more than 200
complaints, investigations opened in only 29, fault found
once), with the summary's hedge on the first, and passed
at the gate on the served measure: 154 served, in band.
The entry stands filed under the hand operation of order
GZ-2026-12-07-0040 for the cycle's rerun, and the run's
verdict rides on the served page read back whole.

## Standing entry (story 294, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-stories-294-293-descriptions-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 294, the count of Trump second-term pardons filed
through the normal Justice Department process, carries a
record summary that stands outside the band as the build
serves it, so the overnight cycle failed on census
294:meta-description-band and landed nothing. The gate
text was written whole from the record's summary as the
News desk supplied it, the headline's fact standing whole
(only 10 of about 1,600 pardoned people filed a petition),
the source named as the record names it (ProPublica), and
the summary's hedge standing on the count, and passed at
the gate on the served measure: 150 served, in band. The
entry stands filed under the hand operation of order
GZ-2026-12-07-0040 for the cycle's rerun, and the run's
verdict rides on the served page read back whole.

## Standing entry (story 293, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-stories-294-293-descriptions-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 293, the Gaza tents flooded or damaged by three
storms since November 7, carries a record summary that
stands outside the band as the build serves it, so the
overnight cycle failed on census 293:meta-description-band
and landed nothing. The gate text was written whole from
the record's summary as the News desk supplied it, the
counter named as the record names it (the Gaza Government
Media Office), both figures standing whole (103,630 tents,
more than 220,000 displaced people), and the summary's
hedge standing on the people count, and passed at the gate
on the served measure: 152 served, in band. The entry
stands filed under the hand operation of order
GZ-2026-12-07-0040 for the cycle's rerun, and the run's
verdict rides on the served page read back whole.

## Standing entry (story 302, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-stories-302-300-295-descriptions-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 302, the Commerce Department paying Vulcan Elements
35 million dollars in full against its own spending rule,
carries a record summary that stands outside the band as
the build serves it, so the 06:42 cycle failed on census
302:meta-description-band and landed nothing. The gate
text was written whole from the record's summary as the
News desk supplied it, the Trump Jr. link and all three
figures standing whole (about 42 million spent against a
50 million dollar rule, 35 million paid in full), the
summary's hedge standing on the spending, and passed at
the gate on the served measure: 157 served, in band. The
entry stands filed under the hand operation of order
GZ-2026-12-07-0040 for the cycle's rerun, and the run's
verdict rides on the served page read back whole.

## Standing entry (story 300, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-stories-302-300-295-descriptions-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 300, the cracked wall that collapsed on a displaced
family's tent in Gaza City, carries a record summary that
stands outside the band as the build serves it, so the
06:42 cycle failed on census 300:meta-description-band
and landed nothing. The gate text was written whole from
the record's summary as the News desk supplied it, both
of the record's facts standing whole (the collapse and
its toll, and Hamad Hospital's suspension of outpatient
care after its generator failed), and passed at the gate
on the served measure: 156 served, in band. The entry
stands filed under the hand operation of order
GZ-2026-12-07-0040 for the cycle's rerun, and the run's
verdict rides on the served page read back whole.

## Standing entry (story 295, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-stories-302-300-295-descriptions-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 295, ProPublica and The New Yorker tracing how Ohio
Medicaid home care fraud claims became a weapon in
immigration politics, carries a record summary that stands
outside the band as the build serves it, so the 06:42
cycle failed on census 295:article-meta-description-band
and landed nothing. The gate text was written whole from
the record's summary as the News desk supplied it, the
spending share and the population share standing side by
side as the record sets them (38 percent of the spending,
about 10 percent of the population), the co-publication
named, the summary's hedge standing on the population
share, and passed at the gate on the served measure: 160
served, in band. The entry stands filed under the hand
operation of order GZ-2026-12-07-0040 for the cycle's
rerun, and the run's verdict rides on the served page read
back whole.

## Standing entry (story 282, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-story-282-description-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 282, the Pentagon under Pete Hegseth cutting the
military sexual assault prevention team, carries a record
summary that stands outside the band as the build serves
it, with no sentence-end cut standing in the window, so
the urgent fix run held the story on the description leg
alone and its article did not complete. The gate text was
written whole from the record's summary as the News desk
supplied it, both of the record's facts standing whole
(the cut to the prevention team, with the summary's hedge
standing on the cut at more than 40 percent, and the
ended plan to hire 2,500 prevention workers), and passed
at the gate on the served measure: 156 served, in band.
The entry stands filed under the hand operation of order
GZ-2026-12-07-0040 for the completion run, and the run's
verdict rides on the served page read back whole.

## Standing entries (stories 285 and 281, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-stories-285-281-descriptions-gate-thoth-2026-12-08.md)
stands as two entries, each carrying a meta_description
only. Story 285, the Galapagos air base upgrade, carries a
record summary that stands outside the band as the build
serves it, so the gate text was written whole from the
record's summary as the News desk supplied it, the
documents, the upgrade, the pause, and the reason for it
all standing, with the record's hedge on the atrocities
(reported), and passed at the gate on the served measure:
150 served, in band. Story 281, the Balkh names check,
carries a record summary that stands outside the band as
the build serves it, so the gate text was written whole
from the record's summary as the News desk supplied it,
both outlets' standings standing as the record sets them
(no evidence of an official ban on one side, the verbal
instruction reports stood by on the other), and passed at
the gate on the served measure: 159 served, in band. Both
entries stand filed under the hand operation of order
GZ-2026-12-07-0040 for the completion run, and the run's
verdict rides on the served pages read back whole.

## Standing entry (story 287, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-story-287-description-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 287, the federal court filings against Fawn and
Keith Weaver, carries a record summary that stands
outside the band as the build serves it, so the gate
text was written whole from the record's summary as the
News desk supplied it, the claims standing framed as
the filings' allegations throughout (the fabricated
tens of millions in sales, the loans mislabelled as
revenue, and the reported revenue nearly tripled),
never as settled fact, and passed at the gate on the
served measure: 155 served, in band. The entry stands
filed under the hand operation of order
GZ-2026-12-07-0040 for the rerun, and the run's verdict
rides on the served page read back whole.

## Standing entry (story 307, 2026-12-08)

The Writing gate's filing of 2026-12-08
(news-story-307-description-gate-thoth-2026-12-08.md)
stands as one entry, carrying a meta_description only.
Story 307, the undercover agent who faked grief over
the killing of Alex Pretti to win entry to the Direct
Action Minnesota Signal chats, carries a record summary
that stands outside the band as the build serves it, so
the gate text was written whole from the story's facts
as the News desk supplied them (the agent, the false
name, the faked grief, the man whose killing it used,
and the chats it won entry to all standing as the record
carries them), and passed at the gate on the served
measure: 154 served, in band. The entry stands filed
under the hand operation of order GZ-2026-12-07-0040
for the completion run, and the run's verdict rides on
the served page read back whole.

## Standing entries (stories 330, 335, 326, and 325, 2026-12-09)

The Writing gate's filing of 2026-12-09
(news-stories-330-335-326-325-descriptions-gate-thoth-2026-12-09.md)
stands as four entries, each carrying a meta_description
only. Story 330, the dismantled Health Department system
for fighting health misinformation, carries a record
summary that stands outside the band as the build serves
it, so the gate text was written whole from the record's
summary as the News desk supplied it (the CDC and NIH
teams disbanded in early 2025, the grants cancelled, and
the ready raw milk warning campaign frozen), and passed
at the gate on the served measure: 157 served, in band.
Story 335, the Gaza winter storm field count, carries a
record summary that stands outside the band as the build
serves it, so the gate text was written whole from the
record's summary as the News desk supplied it, the
figures standing as the ministry's field count reports
them (1,033 shelter sites damaged since December 2,
nearly 56,700 families affected, Khan Younis hit
hardest), and passed at the gate on the served measure:
154 served, in band. Story 326, the ICE hunger strikes,
carries a record summary that stands outside the band as
the build serves it, so the gate text was written whole
from the record's summary as the News desk supplied it,
the two accounts standing as accounts (the detainees'
claims on one side, with the hedge on the centers at
least eight, and the department's reply to NPR on the
other), and passed at the gate on the served measure:
156 served, in band. Story 325, the San Antonio ICE
shooting, carries a record summary that stands outside
the band as the build serves it, so the gate text was
written whole from the record's summary as the News desk
supplied it, the record's two accounts standing in
conflict (the three witnesses and the bystander video on
one side, the agency's account on the other), neither
upgraded, and passed at the gate on the served measure:
154 served, in band. All four entries stand filed under
the hand operation of order GZ-2026-12-07-0040 for the
rerun, and the run's verdict rides on the served pages
read back whole.

## Standing entry (story 341, 2026-12-09)

The Writing gate's filing of 2026-12-09
(news-story-341-description-gate-thoth-2026-12-09.md)
stands as one entry, carrying a meta_description only.
Story 341, the first seven images from the Nancy Grace
Roman Space Telescope, carries a record summary that
stands outside the band as the build serves it, so the
gate text was written whole from the record's summary
as the News desk supplied it (the December 7 release,
the telescope's full name, and the Milky Way mosaic of
10 billion pixels and 300 million stars standing as the
record carries them), the story standing as Will's
direct pick, and passed at the gate on the served
measure: 157 served, in band. The entry stands filed
under the hand operation of order GZ-2026-12-07-0040
for the rerun, and the run's verdict rides on the
served page read back whole.

## Standing entry (stories 308 and 322, 2026-12-09)

The Writing gate's filing of 2026-12-09
(news-stories-308-322-descriptions-gate-thoth-2026-12-09.md)
stands as two entries, each carrying a meta_description
only. Story 308, the Dow plant in Hahnville, carries a
record summary that stands outside the band as the build
serves it, so the gate text was written whole from the
record's summary as the News desk supplied it, both
discharge figures standing as the record states them,
each with its own hedge (about 55,000 pounds of
1,4-dioxane to air and about 25,000 pounds to the river,
the largest discharge reported to EPA in nearly 30
years), and passed at the gate on the served measure:
159 served, in band. Story 322, the Malaysia deportation
of Myanmar nationals, carries a record summary that
stands outside the band as the build serves it, so the
gate text was written whole from the record's summary
as the News desk supplied it (the 1,450 deported, the
33 children, the three Myanmar navy ships, and the
December plan all standing, with the record's hedge on
the plan's figure: more than 6,500), and passed at the
gate on the served measure: 152 served, in band. Both
entries stand filed under the hand operation of order
GZ-2026-12-07-0040 for the rerun, and the run's verdict
rides on the served pages read back whole.

## Standing entry (stories 343, 342, and 323, 2026-12-09)

The Writing gate's filing of 2026-12-09
(news-stories-343-342-323-descriptions-gate-thoth-2026-12-09.md)
stands as three entries, each carrying a meta_description
only. Story 343, the Oklahoma oil wells mapped by
ProPublica and The Frontier, carries a record summary
that stands outside the band as the build serves it, so
the gate text was written whole from the record's
summary as the News desk supplied it, the mapped count
and the six wells under Kiefer High School standing,
with the record's hedge on the count (more than 30,000),
and passed at the gate on the served measure: 152
served, in band. Story 342, the killings at the Halawa
tent camp in Jabalia, carries a record summary that
stands outside the band as the build serves it, so the
gate text was written whole from the record's summary
as the News desk supplied it (the two killed standing,
one an eight year old girl, and the same day's flooding
of the tent encampments across Gaza), and passed at the
gate on the served measure: 154 served, in band. Story
323, the Plateau attack toll, carries a record summary
that stands outside the band as the build serves it, so
the gate text was written whole from the record's
summary as the News desk supplied it (the latest count
standing: 106, with 3 still missing, up from 98 buried
and 11 missing), the text naming the story's
Unconfirmed standing outright (no official police toll
has confirmed it), and passed at the gate on the served
measure: 151 served, in band. All three entries stand
filed under the hand operation of order
GZ-2026-12-07-0040 for the rerun, and the run's verdict
rides on the served pages read back whole.

## Standing entry (stories 336 and 351, 2026-12-09)

The Writing gate's filing of 2026-12-09
(news-stories-336-351-descriptions-gate-thoth-2026-12-09.md)
stands as two entries, each carrying a meta_description
only. Story 336, the Kenya High Court ruling on the US
Kenya health and data deal, carries a record with no
stored meta_description, so the gate text was written
whole from the record's summary as the News desk supplied
it, both grounds of the ruling standing named, as the
record carries them (no public participation and no
privacy assessment), and passed at the gate on the served
measure: 154 served, in band. Story 351, the House
Intelligence Committee report on the CIA and the Havana
syndrome findings, carries a record with no stored
meta_description, so the gate text was written whole
from the record's summary as the News desk supplied it
(the interference and the cover up standing as the
report states them, and the two criminal referrals
standing with them), and passed at the gate on the
served measure: 155 served, in band. Both entries stand
filed under the hand operation of order
GZ-2026-12-07-0040 for the rerun, and the run's verdict
rides on the served pages read back whole.

## Standing entry (story 379, 2026-12-10)

The Writing gate's filing of 2026-12-10
(news-story-379-description-gate-thoth-2026-12-10.md)
stands as one entry, carrying a meta_description only.
Story 379, the Nvidia and Jensen Huang story, stands as
Will's own pick under order GZ-2026-12-10-0020, and its
record carries no stored meta_description, so the gate
text was written whole from the record's summary as the
News desk supplied it, the resignation, the forfeiture
with the record's hedge on the figure, and the return
eleven days later standing as the summary carries them,
and passed at the gate on the served measure: 151
served, in band. The entry stands filed under order
GZ-2026-12-10-0020 for the article build, and the run's
verdict rides on the served page read back whole.

## Standing entry (stories 373 and 374, 2026-12-10)

The Writing gate's filing of 2026-12-10
(news-stories-373-374-descriptions-gate-thoth-2026-12-10.md)
stands as two entries, each carrying a meta_description
only. Story 373, Judge Noel Wise's ruling on the ICE
body camera videos, carries a record with no stored
meta_description, so the gate text was written whole
from the record's summary as the News desk supplied it,
the ruling, the unsealed filing, and the rejected leak
claim standing as the order carries them, and passed at
the gate on the served measure: 153 served, in band.
Story 374, Nvidia's delayed 10-Q and the Megaspeed
subpoena, carries a record with no stored
meta_description, so the gate text was written whole
from the record's summary as the News desk supplied it,
the subpoena and the probes standing as the filing
discloses them, and passed at the gate on the served
measure: 153 served, in band (raw 148, the served count
carrying the one apostrophe's escape growth). Cure of
record, 2026-12-10: the text first filed carried the
curly apostrophe, which the builder serves literally,
and the served measure fell to 148, under the floor;
the words stand unchanged and the apostrophe stands in
the straight form the count of record assumes. Both
entries stand filed under the 06:42 cycle cure of
2026-12-10 for the completion builds, and the run's
verdict rides on the served pages read back whole.

## Standing entry (stories 388, 389, and 391, 2026-12-10)

The Writing gate's filing of 2026-12-10
(news-stories-388-389-391-descriptions-gate-thoth-2026-12-10.md)
stands as three entries, each carrying a meta_description
only. Story 388, storms collapsing war damaged buildings
in Gaza, carries a record with no stored meta_description,
so the gate text was written whole from the record's
summary as the News desk supplied it, the four killed,
the two children among them, and the buildings at risk of
collapse standing as the report carries them, and passed
at the gate on the served measure: 152 served, in band.
Story 389, the GBI arrest of Georgia assistant district
attorney Kevin Stroberg, carries a record with no stored
meta_description, so the gate text was written whole from
the record's summary as the News desk supplied it, the
arrest on the charges and the same day firing standing as
the report carries them, and passed at the gate on the
served measure: 155 served, in band. Story 391, Albania's
travel ban on former defense minister Olta Xhacka and the
jailing of her husband Artan Gaci, carries a record with
no stored meta_description, so the gate text was written
whole from the record's summary as the News desk supplied
it, the travel ban, the jailing, and the kickbacks
standing as alleged, as the record carries them, and
passed at the gate on the served measure: 155 served, in
band. No apostrophe stands in any of the three texts, so
the raw and served counts are the same in each. All three
entries stand filed under the 18:42 cycle cure of
2026-12-10 for the completion builds, and the run's
verdict rides on the served pages read back whole.

## Standing entry (story 276, 2026-12-11)

The Writing gate's filing of 2026-12-11
(news-story-276-description-gate-thoth-2026-12-11.md)
stands as one entry, carrying a meta_description
only. Story 276, the federal judge's order of a bond
hearing within 30 days for Antonio Companioni, a
legal resident held by ICE for over a year, carries
a record whose stored meta_description ends
mid-sentence, so the gate text was written whole
from the record's summary as the News desk supplied
it, the bond hearing and the release standing as
the order carries them, and passed at the gate on
the served measure: 153 served, in band. No
apostrophe stands in the text, so the raw and
served counts are the same. The entry stands filed
under the 00:42 cycle cure of 2026-12-11 for the
completion build, and the run's verdict rides on
the served page read back whole.

## Standing entry (stories 408, 400, and 390, 2026-12-11)

The Writing gate's filing of 2026-12-11
(news-stories-408-400-390-descriptions-gate-thoth-2026-12-11.md)
stands as three entries, each carrying a
meta_description only. Story 408, the gunmen's raid
on a secondary school in Ogga, Kogi, where 25
students were abducted and teacher Seun Abraham
was killed, carries a record with no stored
meta_description, so the gate text was written
whole from the record's summary as the News desk
supplied it, the police search and rescue standing
as the record carries it, and passed at the gate
on the served measure: 153 served, in band. Story
400, the Senate questioning of Lt. Gen. Patrick
Frank over the nearly 400 page review of the
March 1 drone strike that killed six US soldiers
and cleared Army leadership, carries a record with
no stored meta_description, so the gate text was
written whole from the record's summary as the
News desk supplied it, and passed at the gate on
the served measure: 154 served, in band. Story
390, the House vote of 197 to 224 blocking the
rule that carried the defense bill and the three
year Section 702 renewal, carries a record with no
stored meta_description, so the gate text was
written whole from the record's summary as the
News desk supplied it, both bills stalled before
the Christmas break standing as the record carries
them, and passed at the gate on the served
measure: 152 served, in band. No apostrophe stands
in any of the three texts, so the raw and served
counts are the same in each. The entries stand
filed under the 06:42 cycle cure of 2026-12-11
for the completion builds, and the run's verdict
rides on the served pages read back whole.

## Standing entry (story 299 date, 2026-12-11)

The maintenance sweep of 2026-12-11 (Will's maintenance
standing order, routed by General Planning) found story
299's record carrying the bare month 2026-12 as its
published_date, and the article page serving that bare
month whole as its schema datePublished, the one invalid
date across all 94 article pages. The entry stands as
one entry carrying a published_date only: 2026-12-08,
the day stated in the dateline of the story's own
source page (the Beyond Pesticides Daily News Blog
post), read at the source in the sweep; the record's
own created_at and picked_date both stand at
2026-12-08 beside it. No description stands in the
entry, so the record's stored text serves untouched,
and no record was edited. The cure follows the road
stories 207 and 137 took before it.

## Standing entry (stories 417 and 416, 2026-12-11)

The Writing gate's filing of 2026-12-11
(news-stories-417-416-descriptions-gate-thoth-2026-12-11.md)
stands as two entries, each carrying a
meta_description only. Story 417, the investigation
that found 226 possible breaches of Belgium's ban
on military shipments to Israel, with the government
telling its lawyers to refer the case, carries a
record with no stored meta_description, so the gate
text was written whole from the record's summary as
the News desk supplied it, and passed at the gate
on the served measure: 154 served, in band. The
text carries one straight apostrophe, in Belgium's,
and its served count stands computed with the
escape growth on that apostrophe. Story 416, the
cyberattacks that took unemployment portals offline
in at least six states, with 112 people in New
Jersey having personal data compromised and a
federal probe open, carries a record with no stored
meta_description, so the gate text was written
whole from the record's summary as the News desk
supplied it, and passed at the gate on the served
measure: 155 served, in band. No apostrophe stands
in story 416's text, so the raw and served counts
are the same there. The entries stand filed under
the 12:42 cycle cure of 2026-12-11 for the
completion builds, and the run's verdict rides on
the served pages read back whole.

## Standing entry (stories 278 and 274, 2026-12-11)

The Writing gate's filing of 2026-12-11
(news-stories-278-274-descriptions-gate-thoth-2026-12-11.md)
stands as two entries, each carrying a
meta_description only. Both stories stand as the
catalogue's two standing holds: each record's story
page stood on the site from the December 7 cycle
while its article waited, first on the image leg
and then on the description leg. Story 278,
Princeton researcher Eva Yi Xie released from ICE
detention around midnight after a federal judge
ordered it, with her asylum case still pending,
carries a record with no stored meta_description,
so the gate text was written whole from the
record's summary as the News desk supplied it, and
passed at the gate on the served measure: 150
served, in band. Story 274, the strike on the
alleged drug boat in the Caribbean on December 6
that killed two people, with SOUTHCOM not saying
what drugs the boat allegedly carried, carries a
record with no stored meta_description, so the
gate text was written whole from the record's
summary as the News desk supplied it, and passed
at the gate on the served measure: 153 served, in
band. The boat and its cargo stand as alleged in
story 274's text, both times, as the record
carries them. No apostrophe stands in either text,
so the raw and served counts are the same in each.
The entries stand filed for the completion build
of 2026-12-11, and the run's verdict rides on the
served pages read back whole.

## Standing entry (stories 409, 399, and 381, 2026-12-11)

The Writing gate's filing of 2026-12-11
(news-stories-409-399-381-descriptions-gate-thoth-2026-12-11.md)
stands as three entries, each carrying a
meta_description only. All three stories stand as
the 18:42 cycle's held articles: each record's
story page stood on the site while its article
waited, first on the image leg and then on the
description leg. Story 409, prosecutors warning
Bluesky it is a crime not to hand over anonymous
ICE critics, with the ACLU asking a court for
emergency relief ahead of a December 17 hearing,
carries a record with no stored meta_description,
so the gate text was written whole from the
record's summary as the News desk supplied it, and
passed at the gate on the served measure: 160
served, in band. Story 399, Senator Blumenthal and
Representative Takano demanding two investigations
after a ProPublica report tied VA staff cuts to
delayed care and two veteran deaths, carries a
record with no stored meta_description, so the
gate text was written whole from the record's
summary as the News desk supplied it, and passed
at the gate on the served measure: 157 served, in
band. Story 381, House Democrats demanding DHS put
ICE officers on leave at once after a watchdog
found more than 2,200 officers got up to 45
percent less in person training, carries a record
with no stored meta_description, so the gate text
was written whole from the record's summary as the
News desk supplied it, and passed at the gate on
the served measure: 156 served, in band. No
apostrophe stands in any of the three texts, so
the raw and served counts are the same in each.
The entries stand filed under the 18:42 cycle cure
of 2026-12-11 for the completion build, and the
run's verdict rides on the served pages read back
whole.

## Standing entry (stories 313 and 333, 2026-12-12)

The Writing gate's filing of 2026-12-12
(news-stories-313-333-descriptions-gate-thoth-2026-12-12.md)
stands as two entries, each carrying a
meta_description only. Both stories stand as the
failed 00:42 cycle's census holds: the cycle of
2026-12-12 stopped before its push on these two
descriptions, and the cure rerun carries both.
Story 313, the Lancet withdrawing a 2006 paper
linking an infant death to codeine in breast milk
after a SickKids inquiry found important
toxicology results had been omitted, carries a
record whose standing description ended
mid-sentence, so the gate text was written whole
from the record's summary as the News desk
supplied it, stands whole in the broken text's
place, and passed at the gate on the served
measure: 160 served, in band. Story 333, a King
County judge ordering Albertsons to pay $900
million after a trial found its pharmacies helped
create a public nuisance over opioid
prescriptions, carries a record with no stored
meta_description, so the gate text was written
whole from the record's summary as the News desk
supplied it, and passed at the gate on the served
measure: 152 served, in band. No apostrophe stands
in either text, so the raw and served counts are
the same in each. The entries stand filed under
the failed 00:42 cycle cure of 2026-12-12 for the
completion build, and the run's verdict rides on
the served pages read back whole.

## Standing entry (story 412, 2026-12-12)

The Writing gate's filing of 2026-12-12
(news-story-412-description-gate-thoth-2026-12-12.md)
stands as one entry, carrying a
meta_description only. Story 412 stands as one
of the 06:42 cycle's two held articles: the
story page stood on the site from the cycle
while the article waited on the image leg and
the description leg. Story 412, Colombia
saying an airstrike on a camp in Antioquia
killed 20 FARC dissidents working with the
Gulf Clan cartel, and two more fighters were
captured there, carries a record with no
stored meta_description, so the gate text was
written whole from the record's summary as the
News desk supplied it, and passed at the gate
on the served measure: 153 served, in band.
The claim stands as Colombia's saying, as the
record carries it. No apostrophe stands in the
text, so the raw and served counts are the
same. The entry stands filed under the 06:42
cycle cure of 2026-12-12 for the completion
build, and the run's verdict rides on the
served page read back whole.

## Standing entry (stories 184, 465, 434, 462, and 442, 2026-12-12)

The Writing gate's filing of 2026-12-12
(news-stories-184-465-434-462-442-descriptions-gate-thoth-2026-12-12.md)
stands as five entries, each carrying a
meta_description only. All five stories stand
as the failed 18:42 cycle's census cures: the
cycle of 2026-12-12 stopped before its push on
the census failures 184 on the description
band, 434 on the description not standing
whole, and 465 on the article description
band, and the cure rerun carries the five
gate texts. Story 184, a UN briefing for
25 November 2026 listing a large Ebola
outbreak in the Congo among its leading
stories, alongside Gaza airstrike deaths and
severe flooding, carries a record with no
stored meta_description, so the gate text was
written whole from the record's summary as
the News desk supplied it, and passed at the
gate on the served measure: 156 served, in
band. Story 465, both defense bills cutting
Hegseth's travel money by up to 25 percent,
and 75 percent over the boat strike video,
unless the Pentagon sends the records,
carries a pick step description on this
entry, on which the failed cycle's census
failed on the article description band, so
the gate text was written whole from the
record's summary as the News desk supplied
it, replaces the pick step text on the
entry, and passed at the gate on the served
measure: 159 served, in band. Story 434, a
researcher finding flaws in six countries'
border systems that exposed passport and
visa data for millions, including world
leaders and Sam Altman, carries a record
whose standing description did not stand
whole, so the gate text was written whole
from the record's summary as the News desk
supplied it, stands whole in its place, and
passed at the gate on the served measure:
152 served, in band; its article stays held
on the commentary leg at the News desk,
because its commentary is the refresh
template whole, and the entry stands filed
now so the description cure stands ready
for the commentary cure. Story 462, blasts
at a Serbian explosives factory on
December 12 killing at least 11 people and
injuring more than 1,770, with officials
saying sabotage has not been ruled out,
carries a pick step description on this
entry, so the gate text was written whole
from the record's summary as the News desk
supplied it, replaces the pick step text on
the entry, and passed at the gate on the
served measure: 159 served, in band. Story
442, Tesla and SpaceX ending merger talks
on December 7 after disagreement over
valuation and other terms, and Tesla
dissolving its special committee, the SEC
filings saying so, carries a record with no
stored meta_description, so the gate text
was written whole from the record's summary
as the News desk supplied it, and passed at
the gate on the served measure: 160 served,
in band. Stories 465 and 434 each carry one
straight apostrophe, and their served
counts stand computed with the escape growth
on that apostrophe; the other three carry
no apostrophe, so their raw and served
counts are the same. The entries stand
filed under the failed 18:42 cycle cure of
2026-12-12 for the completion build, and
the run's verdict rides on the served pages
read back whole.

## Standing entry (stories 489, 315, 266, 305, and 423, 2026-12-13)

The Writing gate's filing of 2026-12-13
(news-stories-489-315-266-305-423-descriptions-gate-thoth-2026-12-13.md)
stands as five entries, each carrying a
meta_description only. All five stories stand
as the failed 06:42 cycle's census cures: the
cycle of 2026-12-13 stopped before its push on
the census failures 315 on the description not
standing whole and 305 on the description
band, its four admitted stories held on the
image leg, and the cure rerun carries the five
gate texts. Story 489, South Africa's military
chief blocking police arrests of six Special
Forces men accused of murdering a Hawks
investigator, while six accused were promoted,
carries a pick step description on this
entry, so the gate text was written whole
from the record's summary as the News desk
supplied it, replaces the pick step text on
the entry, and passed at the gate on the
served measure: 159 served, in band. Story
315, OpenAI Foundation's first Form 990
putting its assets at about $167 billion at
the end of 2025, a paper figure described as
making it the biggest US charity, carries a
record whose standing description did not
stand whole, on which the failed cycle's
census failed on the description not standing
whole, so the gate text was written whole from
the record's summary as the News desk supplied
it, stands whole in its place, and passed at
the gate on the served measure: 160 served, in
band. Story 266, Freedom Holding shares
falling 25.4 percent in one session after the
SEC filed a civil fraud case against the
company and its founder, wiping out $2.8
billion, carries a record with no stored
meta_description, so the gate text was written
whole from the record's summary as the News
desk supplied it, and passed at the gate on
the served measure: 157 served, in band. Story
305, a women-led movement of 1.77 million
farmers through APCNF winning Social Impact
of the Year at the NDTV Indian of the Year
Awards 2026 in New Delhi on 7 December,
carries a record with no stored
meta_description, on which the failed cycle's
census failed on the description band, so the
gate text was written whole from the record's
summary as the News desk supplied it, and
passed at the gate on the served measure: 159
served, in band. Story 423, about 111,000
people in South Sudan expected to face
catastrophic hunger from April, with famine
risk in eight areas, the Phase 5 figure rising
from 73,000, carries a record with no stored
meta_description, so the gate text was written
whole from the record's summary as the News
desk supplied it, and passed at the gate on
the served measure: 158 served, in band. The
article itself stays held on the commentary
leg at the News desk, because its commentary
is the refresh template whole, and the entry
stands filed now so the description cure
stands ready for the commentary cure. Stories
489 and 315 each carry one straight
apostrophe, and their served counts stand
computed with the escape growth on that
apostrophe; the other three carry no
apostrophe, so their raw and served counts are
the same. The entries stand filed under the
failed 06:42 cycle cure of 2026-12-13 for the
completion build, and the run's verdict rides
on the served pages read back whole.

## Standing to land through this road

Further batches of the gate's rewrites (the queue behind this
batch) land as entries in build/source-cures.json the same
way, each with its source named on the entry. Until an entry
stands, the record's own stored text serves.
