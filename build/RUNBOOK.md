# Unhidden News website: build runbook

The ground-up Unhidden News website for news.followyourwill.com,
plain HTML/CSS/JS rendered from the article records by one build
script. The Space stays the living desk surface and the source of
record for every story; this site renders from the desk's story
output and never edits a story on its own side.

## One pass, end to end

### 1. Pull

From the Unhidden News Space (slug `unhidden-news`), using the
Space's own published actions:

1. Invoke `getstats` and note the totals (total, per mark, per
   source type, per beat).
2. Invoke `listarticles` in slices that stay under the action's
   100-item cap, split by `mark` (the split of record: Proven, then
   Unconfirmed), each with `limit: 100` and `sort: newest`.
3. Save each slice's full JSON result into `build/input/`, one file
   per slice (the files of record: `listarticles-proven.json`,
   `listarticles-unconfirmed.json`). Replace the files whole on a
   re-pull; never edit article text inside them.
4. Check the pull before building: unique article ids across the
   slices must equal the `getstats` total, and the per-mark counts
   must match `getstats`. Note the count of records carrying
   `site_pick` standing true: that is the set the render carries.
   If a slice hits the cap, split it further (by `sourceType`,
   then by `beat`) until no slice is capped.

### 2. Render, sitemaps, census

```
cd ~/workspace/rt12-staging/unhidden-news-web-2026-11-30
python3 build/build.py
```

The script loads the pull slices (falling back to the data
foundation's `stories.json` only when no slices stand in
`build/input/`), assigns slugs over the whole record (so the
registry keeps every id's slug whole), and then applies the
picked-set filter: only records carrying the News desk's pick
mark, `site_pick` standing true, render. The desk's pickbest
action sets the mark on the Space side and the pick accumulates,
so the site carries the picked set as it grows, cycle over cycle.

Standing then runs through the publish ledger (section 3): a
picked story's page stands in the render when the ledger records
it published on or before the render's day, or when this cycle's
allowance admits it (the cadence, section 6). Every admitted story
also carries an article page at `/articles/<id>-<slug>/`, the
fuller telling built from the same record in the article
standard's shape: the record's facts at full length, its coverage
picture with who covered the story and who missed it, the check
standing in plain words, Bolt's Take under its own name, and the
sources list at the end (the original source linked first, every
addressed receipt linked, dockets and documents named in the text
where no address stands), with the share ways standing in the
closing stretch beside the sources (X, Facebook, WhatsApp, and
email, each a plain share-intent link carrying the article's own
canonical address, plus the copy-link way beside them as a
reader's tool; no platform scripts, no trackers, no widgets). An
article is admitted only where the story's record is complete for
the article standard; where the record lacks what the article
needs, the article holds, named in the cycle report as held for
the record, and the story page stands regardless. The weave
computes in the same pass: each article links to its story page,
its beat hub, and its related set (same beat first, shared subject
second, never random, never newest by default), each story page
links to its article where the article stands, and the hubs link
down to every article they hold. The front page carries the day's
stories in pick-rank order (the stories the publish ledger
admitted for the render day, on the ledger's basis), each headline the hyperlink
to its article where the article stands and to its story page
where it does not; the catalogue stands behind the front page,
and the front page's sections below the day's stories keep their
standing forms over the catalogue.

The publish gate (2026-12-06, order GZ-2026-12-06-0038): no
article goes live until four things stand on the record.
(1) The image: a real credited photograph, with its credit and
its alt text standing on the record, or a Road A overlay entry
standing for the story in build/source-images.json; the site's
branded card never satisfies this leg. (2) The sources:
source_url standing, the address the article's sources list
builds from, the original source first. (3) The date: a date
the face of the post can show, resolvable from the record
itself, a placeable published_date or a standing created_at.
(4) The commentary: Bolt's Take standing on the record. One
standing is not a Take: the refresh road stamps a generated
commentary onto the stories it adds (the template commentary,
Will's ruling, 2026-12-06), and a stamped commentary counts
as no commentary at this leg, exactly as an empty field does.
The builder names the stamp by its boilerplate markers: the
closing note that says the take was written from the story's
coverage picture, the coverage sentence naming the missed
outlet groups, the beat sentence, and the two mark sentences;
the closing note alone trips the rule, and otherwise at
least two of the generated sentences must stand. Every run's
report names each record in the pull carrying the stamp
(template_commentary_ids), so the cleaning batches work
from names, and a story cleaned of the stamp still holds at
this leg until a real Take stands. The builder refuses a live publish missing any one of
the four: the article holds, named held for the record in the
cycle report, and the report names what is missing per held
record (the publish gate's missing legs, in the report's
articles_held_missing map); the story page stands regardless.
The gate binds new admissions and catalogue completions;
standing articles are not re-gated. Two writer-level gates in
the pipeline stand in front of it: in pipeline/pick.py, the
Analyst's writing step (record()) writes Bolt's Take from the
pick's take field into every pipeline record's commentary, and
the pipeline's publish road refuses a record whose commentary
stands empty (the commentary gate); and the same writing step
requires the record's image fields standing, and the publish
road refuses a record whose image fields do not stand (the
image gate). A pipeline record carries its sources and its
date by construction, and its Take and its picture by those
writer gates, so a pipeline record reaches the builder with
the four legs standing. The script writes the whole site at the folder root:
`index.html`, one page per story under `stories/`, one page per
article under `articles/`, a hub per beat
under `beats/` with the Good News front at `good-news/`, `feed.xml`,
`sitemap.xml`, `news-sitemap.xml`, `robots.txt`, `404.html`, the
assets, and `stories.json`, the dataset the render stands on. Both
sitemaps generate inside this same pass from the same dataset the
pages render from, so a sitemap can never disagree with the story
set the site serves; the news sitemap carries the last two days of
stories as the dataset stands at the run, article entries riding
it beside their stories inside the same window, and the standard
sitemap carries every standing article beside its story.

The two-step verification cure (Will's order, 2026-12-17):
where a story's check note was overwritten by the fallback
boilerplate, the cure runs in two steps, in order. First,
the real verification note written by the desk stands in
place of the boilerplate. Then the Proven label on the
article is corrected to match it, so the label and the
explanation agree in public and neither one calls the other
a lie. The plain-words order lands on this cure too: every
real verification note written under this cure uses plain
down to earth words a reader understands at a glance, what
was checked and what the proof shows, in short plain
sentences. The word "receipts" is out everywhere; proof,
evidence, and facts stand in its place. The boilerplate's
own wording, "check the receipt yourself", dies with the
boilerplate.

The script then runs the census: every standing story's source link
stands in its story page and in its article page, every standing story is
linked from the index and from its beat hub, every story page's
NewsArticle schema parses and matches its record (headline, dates,
image field exactly where the record carries one, and the
publisher's url and logo standing as MOVE 4 sets them),
the sitemap's story count matches the standing set, no unpicked
story stands anywhere (no page, no index or hub link, no feed
item, no sitemap entry), no picked-but-unadmitted story stands
anywhere either, every article stands exactly where the ledger
admits it and carries its sources list with the original source
first, all four share ways and the copy-link way each holding its
own canonical address, its schema in the standard's shape with the
article's own address as its main entity, and its pair links both
ways, the weave's orphan, dead-end, and unreachable counts over
the rendered set stand at zero with no page deeper than three
steps from the homepage, and the signup gate state matches the
flag (below). The script prints a JSON report (record total,
picked and unpicked counts, the picked set's marks split, and the
cycle block: the day, the stretch, the cycle's share, the admitted
and held story ids, the article landings, the held-for-record and
held-for-cadence ids, and the day's running counts) and
exits non-zero on any miss. The ledger is written back only when
the census passes, so a failed cycle records nothing it did not
land.

Fences the build holds: story text is the record's text, never
rewritten; source links stand exactly as the record carries them;
the Take never merges into the article text; disclosure wording on
carried-over stories stands exactly as the records carry it (the
News desk conforms wording in the Space, and a re-pull carries the
conformed wording here; no build-side cure exists or stands to be
made); no Gate Zero mark stands on this surface.

Images (Will's order, 2026-12-03): every story page and every
article page carries an image, and that image is the page's link
thumbnail (og:image, twitter:image, and the schema image field,
one value in all three). A story's image stands by one of three
roads, in this order: the record's own image under the standing
credit rule; a real image recovered from the story's own source,
carried in build/source-images.json (an overlay the build
consults where the record carries no renderable image; the pass
that fills it is recorded in build/source-images.md, and the
overlay never edits the record); and, where no real image stands,
the site's own branded card, generated inside the render at
assets/cards/card-<id>.png with the ring mark of record, the
wordmark, and the story's headline, credited to the site itself
so it never reads as a sourced photograph. The front page's
thumbnail is the standing branded card at assets/cards/front.png.
The census asserts the whole shape on every run, and the cycle
report's images_by_road counts the split.

The image hunt, its fallback, and the bar on made images
(Will's ruling, 2026-12-05): when a story needs an image and
no road above has one standing, the hunt runs in this order.
First, hunt for a real photograph of the event itself. A
photograph counts as the event's own only where it can be
verified as that event: the source's own story photograph,
read by eye as the Road A pass at build/source-images.md
works them, or a wire photograph of the event itself, as
story 201's Associated Press photograph of the signing.
Where no photograph of the event itself can be verified, a
credited image that represents the story is acceptable: the
story moves to pick candidacy on that image, and the image
stands on the page as a representative image, never
presented as the event itself. The bar for that fallback
is a related image (Will's ruling, 2026-12-05): any real,
credited photograph related to the story clears it, and a
story is not held imageless while a related photograph
stands available. On both roads the credit
line names the image's true origin: the photographer, the
wire, or the source it was recovered from, in the form the
pass of record carries. One bar stands over every road and
every slot, for Unhidden News as a whole: no AI-generated
image ever carries a news story, not as the event, not as a
representative image, not in any slot. Every story image is
a real photograph with a credit line naming its true
origin. A story may carry more than one image (Will's
ruling, 2026-12-05): where a story's weight calls for more
photographs, the story carries the photographs the weight
calls for, not a single image by default. The standing bars
hold on every image the story carries: each is a real
photograph, never AI-generated, and each credit stands
with its own image, naming that image's true origin. The
branded card of the third road above is not an
image of the story at all: it is the site's own card,
credited to the site itself, and it stands under its own
rule, untouched by this one.

The erasure cure (2026-12-03): no figure-hiding handler stands
on any image the build emits. An earlier form hid the whole
figure (picture, alt text, and credit line) the moment an image
load failed in a reader's browser, so a failed load silently
rewrote a page into an imageless one. That handler stands
removed in the builder, and the census asserts its absence on
every rendered page: a load that fails now leaves the figure,
its alt text, and its credit line standing, and the failure
reads as a failure.

The first-day-card loading cure (Kali audit second-wave item 5,
2026-12-03): the first card below the day count line loads its
image eager with high fetch priority; every other figure on the
site stays lazy, the lead included. The card's slot is a
reserved 3:2 space standing directly under the line, and lazy
left it blank for about 300px at phone width until the reader
scrolled near enough to start the load. The eager load starts
with the page, so the slot stands filled before the reader
scrolls there. The fixture asserts the shape (Case S).

The source-link standing note (Kali audit medium item 1,
2026-12-03): where a story's source address stands on the
record but does not open (the host refuses the request, as
Reuters's bot wall answers 401 on story 178), the receipt line
names that standing in plain words beside the link, on every
surface the receipt line stands. The notes stand in
build/source-link-notes.json, an overlay in the same class as
the image overlay: pipeline state the build consults, never a
record edit, and an entry applies only where the entry's
source_url matches the record's source_url exactly, so a note
can never land beside a different link and a re-pull carrying
a cured address drops the note on its own. The link itself
stands exactly as the record carries it. The pass is recorded
in build/source-link-notes.md.

The record-cure overlay (order GZ-2026-12-07-0012,
2026-12-06): the Space record offers no action that writes a
supplied text field onto a standing story, so a supplied
field lands in build/source-cures.json, an overlay in the
same class as the two above. One entry per story, keyed by
the story's id, carrying the field values it cures
(meta_description, published_date, headline) with the value's
source named on the entry. The builder consults the overlay
ahead of the record's own fields for those fields at serve
time and at census time, so the served text, the text the
census reads, and the text the census measures stay one
string: a page serves the description of record whole (the
overlay's text where one stands, else the record's stored
meta_description), a supplied date completes a record that
carries a bare month or no date (a date lands only where a
source of record states the day; no day is ever guessed), and
a cured headline stands at every surface the record's
headline serves (the slug derivation alone keeps the record's
own headline, because a story's address stands from the first
slug it receives). The record itself is never edited from
this desk. The road and its standing entries are recorded in
build/source-cures.md. The same cure carries two census
additions: the band is measured on the served string in both
directions, every under-band standing named in the run's
report, excused or not; and a wholeness test stands beside
the band, a served description that does not end a sentence
failing the census by name, with no standing excused (the
pool skill's section 5 governs: a description is never cut
mid-thought; the record-side cure is whole descriptions
written at band length, landing through this overlay).

The article-link cure (2026-12-03): a story's headline links
to its article where the article stands and to its story page
where it does not, on every surface: every card, the front
page's rail, and the Good News page's lead. The rule first
stood only on the front page's lead and the day's cards, and
every other card defaulted to the story page, so a story whose
article stood read as a story with no road onward. The census
asserts the rule over the rendered set, card by card, and bars
any link to the article address of a story whose article does
not stand.

The one URL shape (traffic plan MOVE 2, 2026-12-03): a story's
canonical address is its article's address where the article
stands and its story page's address where it does not, read
from one helper (canonical_url_for) by every surface that
names the pair: canonical tags, both sitemaps (each story
listed once, at its canonical address), and the feed (link
and guid alike). Where the article stands, the story address
holds a forwarding stub (a canonical link to the article, an
instant meta refresh, and one visible line linking the
headline to the article); GitHub Pages serves static files
only and offers no redirect mechanism, so no server 301
stands on this host, and the stub is the strongest forwarding
the host carries. No page links to a stub address: the
article page's backlink roads to the front page and its weave
carries no story-page item, since a link back would loop. The
census asserts the shape whole (the stub census per story and
across pages, feed and sitemap agreement, the weave running
over canonical pages with stubs asserted as forwarding
pages). The cycles render from this same builder, so the rule
holds across cycles with no cycle-side change; when a held
story's article lands in a later cycle, the same rule stubs
its story page in that cycle's render on its own.

Metadata and markup (traffic plan MOVE 4, 2026-12-03): four
standings ride every render from this same builder. (1) A
story's meta description (the head's meta description,
og:description, and twitter:description, one value in
head_html) runs about 150 to 160 characters: the band stands
named in the builder (META_DESC_MIN, META_DESC_MAX) and the
trim (meta_desc) cuts the record's own summary at a sentence
end inside the window where one stands, else at the last word
boundary inside it, inventing and rewording nothing; a summary
already inside the band stands whole. This supersedes wording
item 2 for the head's meta slots only: the schema description
still carries the summary whole, and the census asserts both
(the trimmed form and its band on the meta slot, the whole
summary in the schema). (2) Story and article pages carry
og:type "article"; every other surface keeps "website", and
the forwarding stubs carry no social tags. (3) The NewsArticle
publisher block carries the publisher's url and a logo
ImageObject naming /assets/logo.png, superseding the earlier
no-logo census fence on that slot; the logo file is the ring
mark of record scaled straight to 512 by 512 (never redrawn),
written by the build from the same hash-verified source as
the favicon, and the census asserts the publisher values and
the file. (4) Every feed item carries its pubDate, resolved by
the feed date rule (feed_pub_dt): the publish value where it
can be placed in time, else the record's created_at (story
83's road: its published_date stands month-only, "2026-11",
and its created_at carries the moment, agreeing with the
ledger's admission date), else the ledger's admission
standing as the last resort; the census asserts a pubDate on
every feed item, so a story no road can date fails the run
instead of shipping dateless. The news sitemap's part of the
move stands as MOVE 2 left it and is recorded here so the
count is named: before MOVE 2 the news sitemap listed each
story in its window twice (a story entry and an article entry
for every article-standing story); it now lists each story
once, at its canonical address, and the census asserts the
addresses themselves unique beside the shape counts.

The logo of record (Will's order, 2026-12-06,
GZ-2026-12-06-0070): the site's logo and favicon both carry
the image Will uploaded himself, a gold lightning bolt on a
black field, filed in the repo at assets/logo-master.png
with its bytes unchanged (sha256 e3eff0e9, the file as
sent). The build verifies the master by its hash on every
run. The publisher logo at /assets/logo.png is generated
from the master: the square crop that centers the bolt on
its black field (LOGO_CROP_BOX in build.py, stated against
the verified master), scaled to 512 by 512; a crop and a
scale only, never a redraw. The favicon at /favicon.ico is
a genuine multi-size ICO (16, 32, 48, 96, 144) built from
the same crop, kept at build/favicon-source.ico, hash-pinned
in the builder, and copied byte for byte to the site root
where its hash verifies. The 96 and 144 entries joined the
set under order GZ-2026-12-07-0024, after Will's screenshot
showed Google serving the generic globe for the site: the
three smaller entries stood at the floor of Google's rule
that a favicon be a multiple of 48 pixels square, and the
two larger entries, both multiples of 48, carry the set
past argument. This supersedes item (3) above in its
first standing (the ring mark in the logo slot) and the
2026-12-05 favicon standing (the bolt glyph PNG shipped
under the .ico name). The ring mark of record still
governs the branded cards only.

The band contract, whole (cure, 2026-12-03): the MOVE 4 band
binds in its whole form, after the 18:42 cycle stopped on
story 140. A summary at or under the ceiling stands whole as
the record carries it. A longer summary trims at a sentence
end inside the window. Where no sentence end stands inside
the window, the cut stands at the last sentence end before
the window and runs shorter than the floor, rather than
cutting a thought at a word boundary or inventing words to
fill the band. Where no sentence end stands at or under the
ceiling at all (story 140's summary shape: its summary runs
331 characters and the compound anti-money-laundering spans
indexes 140 to 160, so no boundary stands inside the window
and its first sentence ends at 201), the summary serves
whole, over the ceiling, and the run's report names the
standing per record (meta_descriptions_no_sentence_end_cut);
story 140 itself stands on its stored description and never
reaches the trim. The census asserts the rule in that whole
form: the ceiling on every rendered description, and the
floor only where a sentence end stands inside the window
(band_boundary_stands in the builder). (The form before the
trim conform of 2026-12-06 cut at the last word boundary
inside or before the window; the conform, under the Search
desk's pool reconciliation, cuts at sentence ends only, so
the trim road and the pool skill's rule read as one.) The record and the pull stand untouched by
the cure, as by every pass on this road.

The description band, served measure (cure, 2026-12-03):
the Search desk's full SEO pass of the same day read eight
standing article descriptions over the 160 ceiling on the
live site (182, 44, 147 at 165; 152, 89 at 163; 148, 98 at
162; 144 at 164) while the census passed. The mechanism:
the trim and the census measured the raw text, but the page
serves the escaped form, and esc turns an apostrophe into
five characters (&#x27;), an ampersand into five (&amp;),
and a quote into six (&quot;); every one of the eight
carried apostrophes the raw measure never counted, so each
raw length stood inside the band while its served length
stood over the ceiling. The cure: the trim chooses its cut
in served measure, so the ceiling binds the description as
it stands on the page, absolutely, with no path past it;
where no sentence end stands inside the window in served
measure, the cut runs short from the last sentence end
before it, under the floor, as the band contract above
already ruled.
The census measures the description attribute as it stands
in each rendered page, and its scope is the whole standing
set: the story and article censuses run over every standing
story and article page in every run, cycles included, so
an out-of-band description surfaces in the first run that
renders it, not only in the run that published it. The
band binds story and article page descriptions; the
homepage, the hubs, and the other surfaces carry their own
descriptions under their own rules, as the Search desk's
pass rules. The record and the pull stand untouched.

The visible date (cure, 2026-12-04): every post carries
its date on its face. Will's read of the live site found no
dates on the new posts, and the census of record settled
why: the reader-facing date read published_date alone, so
a story whose record carries none (the fresh admissions
among them) stood dateless on every surface a reader
meets, and no surface carried a date at the headline at
all; the dates a reader could not see stood machine-side
only (schema, the published_time meta, the sitemaps, the
feed). The cure: the visible date resolves on the feed
cure's cascade (feed_pub_dt) -- the publish value where it
can be placed in time, else the record's created_at, else
the publish ledger's admission standing -- resolved once
in main() against the ledger, stored on the record as
reader_date, and stripped from the stories.json dataset
with the slug, as a build working rather than a record
field. It stands in two places on a post's own pages: in
the kicker row at the headline (the Good News card's
standing span form) and as the metaline's last bit under
the summary, the metaline being the one line every card
and post surface carries, so the lead, every card, the
story page, and the article page all carry it. A
month-only publish value falls through to created_at;
no day is ever guessed, and a story no road can date
fails the census instead of shipping dateless, as with
the feed. The census asserts the date over the whole
standing set in every run: at the headline and in the
metaline on every full story page and every article
page, and in the metaline on the index and hub cards.
The forwarding stubs carry no date, as they carry no
post body: the date stands on the canonical article page
each stub names. The record and the pull stand
untouched.

The Today section and the light front page (cures,
2026-12-05): Will's read found the day's stories too far
down the front page, and the page long to read. The day
section's basis is the publish ledger: the day's stories
are the stories the ledger admitted for the render day
(story_published standing at the day under an admission
basis, the cycle's or the named catch-up's; the cycle's
own day count is a different figure and reads the cycle
basis alone), resolved by day_set_from_ledger in the
builder in pick-rank order. The record's own picked_date no longer
gates the section: admitted stories have repeatedly
carried no picked_date of their admission day (story
121's pick day moved by the owner's swap; story 81
admitted on the ledger with none), so the section stood
absent on days the site did publish, and the day's
stories rode scattered inside the Blind Spot stream.
The section stands directly under the lead story and
above the Blind Spot stream, carrying the day's admitted
stories in the day's order (the lead is the day's first
story; the section's cards carry the rest) with the
standing count line; the three-tiers explainer stands
below the section, between it and the Blind Spot stream.
The day's stories stand in the lead and the section and
nowhere else on the page: the Blind Spot stream and the
Fall carry the rest of the catalogue, never a second
standing. The page's lead and cards stand light in the
same pass: image with its credit, headline, summary, and
the metaline. The full take and the full check note
stand on the story's own pages, where they already live,
and the coverage bar with its lane labels stands there
too; a blindspot card on the front page carries the
one-line blind spot statement in the lane list's place.
The census asserts the shape whole in every run: the
section's standing, place, set, and order, the explainer
below it, no day story duplicated in the streams, and no
full take, full check note, or lane list anywhere on the
page. The fixture carries the case as Case U, including
the 81 shape. The record, the pull, and the ledger stand
untouched by the pass.

The image fit (cure, 2026-12-05): Will's read found the
images did not fit their slots, and the visual census of
record settled why. Every figure stood in a fixed-shape
slot (3:2 on a card, 16:9 at the lead and the article head)
under object-fit: cover, so the slot cropped every image
whose own shape differed. The shape most images arrive in,
the 1200x630 share graphic, lost a fifth of its width to
the 3:2 slot: the branded cards' headlines clipped at both
edges (the Veterans, Lead Azide, Suburban, Robinhood, and
Eritrea cards on the standing page), text-bearing source
graphics clipped the same way, a panorama lost over half
its width, and a portrait photograph showed only its
middle band. The cure: the image stands whole inside its
slot under object-fit: contain, one rule on every surface.
The slot keeps its standing shape; its ground is the
page's band for a photograph, so the matting reads as
matting, and a branded card's slot (the cardfit class,
standing on the card road's figures only) takes the
card's own ink ground, so the card letterboxes whole on
its own ground and the bars read as the card's field. The
census asserts the shape whole in every run: the contain
rule stands in the CSS and no cover rule stands, the
cardfit ground stands exactly on the card road's figures
across the rendered pages, and every generated card file
stands at the composed card size. A remote image's own
aspect is not the build's to measure, so the contain rule
is the fit's guarantee for photographs, and a visual pass
reads the fit by eye at both widths when the rule changes.
The fit rule cures cropping only: a source that serves a
non-image for an image address (story 174's source serving
an HTML page at its webp address, found by the same census)
stands outside this cure, on the Road A pass's ground. The
record, the pull, and the ledger stand untouched by the
pass.

Image resizing (Will's ruling, 2026-12-06: "The images
always need resizing"): the contain rule above is the
safety net, not the fit itself. Every photograph placed on
the site is resized to fit its slot as a standing step of
the build, so a photograph meets its slot at the slot's own
shape and no matting or cropping stands between the reader
and the picture. The slots: the card slot stands at 3:2,
and the lead slot and the article head slot stand at 16:9
(the standing CSS geometry). The step runs inside build.py,
over the standing set, before the render, on every run,
cycles included:

1. For every story the photograph roads carry (the record's
   own image, or a Road A recovery in
   build/source-images.json), take the source photograph
   from its standing address.
2. Produce two derivatives with PIL: the card derivative at
   900 by 600 (the 3:2 slot) and the head derivative at
   1280 by 720 (the 16:9 slot). A source wider or taller
   than the slot is cropped around its focus center (the
   image's center weighted toward its busiest band, so the
   subject stands inside the window) and resized straight
   to the slot's size; a source already at the slot's
   aspect takes a straight resize with no crop.
3. The derivatives stand under the site's assets in one
   naming shape: assets/img/story-<id>-card.jpg and
   assets/img/story-<id>-head.jpg. The pages reference the
   card derivative in every card slot and the head
   derivative in the lead and article head slots; the head
   derivative is also the story's link thumbnail (og:image,
   twitter:image, and the schema image field, one value in
   all three).
4. The step keeps a manifest at build/img-derivatives.json
   naming the source address each derivative was made from.
   A run reuses a derivative whose source stands unchanged,
   with both files standing at the slot sizes, and remakes
   only what moved; the manifest is build state in the
   overlay's class, never a record edit.
5. A source the step cannot fetch, or whose bytes are not
   an image the build can decode, names its story on the
   fallback road: the story renders its standing address
   under the contain rule, and the run's report names the
   story and the cause in its resize_fallbacks map, every
   run, never silently. Two standings of record: story 174's
   source serves an HTML page at its image address, so 174
   stands on the fallback road until the Road A recovery
   lands a real photograph for it; and an AVIF source (story
   47's overlay photograph) decodes through ffmpeg, which
   the step falls to where PIL cannot identify the bytes,
   with heif-convert behind it. A story that leaves the
   fallback road (its source cured, or a recovery landed)
   takes its derivatives on the next run on its own.
6. The branded cards stand outside the step whole: a card
   is the site's own composed graphic, not a photograph, and
   it keeps its own geometry (1200 by 630) and its own
   ground (the cardfit class, standing on the card road's
   figures only, takes the ink ground #121212 under the
   contain rule, so the card letterboxes whole on its own
   field). The photograph slot's ground is the page's band.

The census asserts the whole shape on every run: the
contain rule stands in the CSS and no cover rule stands;
the cardfit ground stands exactly on the card road's
figures across the rendered pages, in both directions; and
every photograph the step carries stands with both
derivatives at the slots' exact sizes, while a story named
on the fallback road carries none. The fixture carries the
step's cases as Case X (a wide source, a tall source, a
matching source, and an unfetchable-named source whose
bytes are not an image). The derivative files are binaries:
on the push-files road they travel the GitHub web-upload
road and are committed before the text push that references
them, each verified serving; on the repo's own git publish
road they ride the tree whole. The record, the pull, and
the ledger stand untouched by the step.

The follow block (Will's order, 2026-12-07,
GZ-2026-12-07-0039: "Put active social profiles on news
site."): every page the build renders carries one follow
block, rendered from one standing place in the builder
(follow_html, riding the footer's road), standing as its
own element above the footer on the masthead ink ground.
Each profile in the block is named in plain words with its
working link. The block carries exactly the verified set
of record (SOCIAL_PROFILES in build.py): a profile joins
the set only when its address stands confirmed by the News
desk from a live account read AND verified live again in
the build run that places it (the address answers and the
page it lands on carries the Unhidden News profile). A
profile that does not verify live in the placing run stays
off the page and stands named in that run's landing report,
never linked on a guess; it joins the set in a later run
whose live read carries it. The placing run (2026-12-07)
placed eight: Facebook, Instagram, X, YouTube, Bluesky,
Mastodon, Medium, Substack. Held off the set in that run,
each named in its report: Threads (no profile stands for
the handle yet; its creation is staged behind the
Instagram sign-in, and it joins only when the profile
stands and the News desk confirms its address on a fresh
read), Reddit and Rumble (the run's live read met the
platforms' bot walls and could not carry either profile,
so the run's verification test stood unmet for both). The
gated set stands off the page whole on the order: TikTok
(the ban appeal standing), LinkedIn (starts on Will's
word), Tumblr, Pinterest, Discord (not created). The
census asserts the shape whole in every run: the block
standing on every rendered page the footer stands on (the
forwarding stubs carry no footer and pass by), every
profile of the set linked in its standing form, and no
link outside the set standing anywhere in the block. The
wider footer band build stands under its own open ruling;
this block does not pre-empt it.

The profile post shape (Will's ruling, 2026-12-07,
~09:28 CT: on Will's personal profile, no story posts
twice.): the profile share of the Page post, the shape
of order GZ-2026-12-06-0056, stands superseded whole.
Each story carries two Facebook pieces: the Page post,
and one direct post on Will's personal profile. The
direct profile post carries both links in its typed
text, the Page post's link and the article's link on
the news site, alongside the standing post shape (the
story's own photograph with its credit in the text,
Bolt's Take whole and leading, the description beside
it). No share of the Page post stands on the profile
in any turn from the ruling forward. Story 262's share
landed at about 9:24 AM, ahead of the ruling, verified
once on the profile, and stands in the landed set under
the ruling's own terms; no share ran after the ruling,
and shares landed before the ruling stand as they landed.

The X exception (Will's ruling, 2026-12-07, ~12:13 CT:
X posts run link-free.): on X, no article link stands
inside the post, so no per-post charge rides on it. The
post keeps the standing shape (the story's own
photograph with its credit in the text, Bolt's Take
whole and leading, the description beside it), and the
post text ends by sending readers to the link in the
bio; the X profile's website field holds the news
site. Every other platform keeps the standing shape
with the article link alongside. The funding call on
job J8 closes on this ruling; no funding spent.

Story 119's image (note, 2026-12-03): story 119 stands on
the house card by the standing rule; its record carries no
image and never has; its source offers no story image, its
only share image being the company's own brand card, the
barred class weighed and set aside in the Road A pass of
record at build/source-images.md; no source image exists
to restore and none was swapped away. When the item
surfaces in a cycle, the cycle report names this standing.

Dates, one rule from the one record: a story's publish value is its
`published_date` where the record carries one, else its
`created_at`; its modified value is its `fetched_at` only where the
record shows a later update, else the publish value. Page, schema,
and sitemaps all render from those two values, so the three agree.

### 3. State files: carry forward, never regenerate

Three files are state, not output. Any fresh build folder receives
all three before `build.py` runs, and the six-hour pipeline preserves
all three across runs:

- `slug-registry.json` (site root; ships with the site build).
  Maps each story id to its URL slug. Slugs stand assigned over
  the whole record before the picked-set filter runs, so an
  unpicked story keeps its slug in the registry for the cycle
  that picks it. A story's URL is `/stories/<id>-<headline-slug>/`,
  and the first slug an id receives is the slug the id keeps on
  every later run, even if the headline is edited afterward.
  Never delete or regenerate this file; a lost registry breaks
  every published URL.
- `publish-ledger.json` (site root; ships with the site build).
  The admission record: one entry per picked story, carrying its
  pick day (the record's own `picked_date` as the basis, null on
  the catalogue picks that predate the field), the day its story
  page first stood with the basis for that date, and the day its
  article page first stood. The ledger is the cadence's memory:
  the day's admission count is read off it, standing is read off
  it, and a cycle writes back only what that cycle itself admitted,
  in the same run that first renders it, after the census passes.
  Never delete or regenerate this file; a lost ledger loses the
  day counts and the first-published dates with it.
- `build/settings.json`. The build flags. The build reads this
  file and never writes it, so a flag's state survives every run.

### 4. The signup flag: three states

`SIGNUP_OPEN` in `build/settings.json`, default `false`.

- **Closed** (the default): no form, no dead control, and no
  signup wording stands on any page.
- **Interim open into the tray**: the deploy may open the flag
  under the Email desk's interim ruling, since the newsletter has
  not launched and no subscriber is owed an issue. The form is a
  collection tray only: the Space's store is the only consent
  record. In this state the form's copy stands at its ceiling,
  which is the copy this build carries: the form may say the
  newsletter is coming and invite the address; the form may NOT
  say "you are subscribed," "you are on the list," or promise any
  issue, date, or welcome; the confirmation page says the signup
  was received and the subscription will be confirmed before the
  first issue, and nothing stronger.
- **Fully open**: after the read-back test lands (below).
  Stronger copy routes through the Writing desk before any word
  changes; no hand edit opens this state.

The read-back test, which must pass at deploy before the form
opens to the public: one test address goes through the form, is
synced into the Space's record with the public site source marked,
is read back by the Email desk, and is then unsubscribed in the
same row.

Pipeline conditions the ruling binds, named whole:

- Tray addresses are counted nowhere as subscribers and are named
  as tray addresses in every count.
- On sync, each address enters the Space's record with its
  ORIGINAL submission date and time as the signup date, with the
  source marked as the public site.
- The read-back test must land before the first send is built,
  and the form closes if a send is being built while addresses
  sit only in the tray.
- If the API access cannot be had at all, the form comes off the
  site, and the tray addresses are carried in by hand if a lawful
  road exists or written off as never subscribed, stated plainly,
  and never mailed from the tray.

### 5. Rendered read

Serve the folder and read the index at phone and desktop widths,
one story page, and the Good News front:

```
cd ~/workspace/rt12-staging/unhidden-news-web-2026-11-30
python3 -m http.server 8932 &
CHROME=~/.cache/ms-playwright/chromium_headless_shell-1254/chrome-headless-shell-linux64/chrome-headless-shell
$CHROME --no-sandbox --ignore-certificate-errors --window-size=1440,900 --screenshot=build/reads/read-desktop.png http://localhost:8932/
$CHROME --no-sandbox --ignore-certificate-errors --window-size=390,844  --screenshot=build/reads/read-phone.png   http://localhost:8932/
```

The feed's filter state rides in the URL hash, so a filtered view
can be read the same way (for example `/#mark=Proven` loads the
feed with the Proven view applied). Read the screenshots: masthead
whole, lead story and its Take panel standing, Good News section
standing, cards whole, no clipped or overlapping text.

### 6. Deploy (a separate leg, not this build)

The hosting leg takes the folder as built to the verified
GitHub Pages destination (repo howard2224/unhidden-news, served
at news.followyourwill.com): the whole folder, `slug-registry.json`
included, with `build/` carried as pipeline state for the next
run. The Netlify copy stands as staging only.

Cadence (Will's rulings, 2026-12-03, in their final steered
form): the site's road is a SIX HOUR picked cycle, in place of
the hourly full-feed road this runbook first named. One cycle is
the whole road in order: pull (step 1), admit against the ledger
and render with census (step 2), push to the GitHub Pages
destination, and verify at the live address (the served front
page carries the day's picks at its head and the standing
catalogue behind them). One guard stands at the head of every
local cycle, named here after the 2026-12-06 divergence: before
the render, compare the tree's build/build.py against repo
main's build/build.py (the git blob hashes). Where the two
differ, the cycle stops before the push and reports the
divergence by name; the builder is never edited in a cycle,
and a builder change lands on its own push first, so the tree
and the repo head carry one builder before any cycle builds on
it. The Actions road carries its own form of the same guard:
pipeline/run.sh resets its checkout to the newest main before
every build attempt. The desk's pickbest runs on the Space
side on its own six-hour schedule beside the Space's hourly
refresh, which stands untouched: the refresh is the record's own
cadence and keeps the full record current for the pick to draw
from, while the site renders only what the pick has marked and
the ledger has admitted.

The publishing number is TWELVE a day, across everything:
twelve picked stories admitted to the site per day
(America/Chicago), counted by story on the publish ledger. Each
admitted story carries its hyperlink on the front page and its
article as the same publish; the article does not count
separately against the twelve, it rides with its story, subject
to the held-for-record rule (an article whose record is
incomplete holds, named by id in the cycle report, and the pair
completes on the day the article lands). The cap is a ceiling,
not a quota: a day whose pick stands short of twelve admits what
the pick holds and no more. Correction note: the number stood at
ten a day under the ruling's earlier form of 2026-12-03 (itself
the close of a discussion whose recommended figure was twelve
pairs a day); Will's word of the same day, on Kali's read that
twelve a day is fine for Google, with ten at day and two at
night, moved the cap to twelve, and the ten stands in this note
and the ruling's history only.

The twelve land on a weighted rhythm, the frequency rising
during the day and thinning overnight: the day splits into two
stretches on the standing cycle anchors (about 00:42, 06:42,
12:42, and 18:42 Central). The overnight stretch carries the
00:42 cycle with an allowance of two; the daytime stretch
carries the 06:42, 12:42, and 18:42 cycles with an allowance of
ten, spaced evenly across them as four, three, three. Each cycle
admits its even share of its stretch's remaining allowance over
the stretch's remaining cycles, rounded up, and five admissions
stand as the outer ceiling on any one cycle, so no cycle floods
the day. (An earlier flat share, three-three-two-two across the
four cycles, stands superseded by this weighted rhythm and
governs nothing.) Admissions fill in pick-rank order: importance
first, Proven before Unconfirmed at equal standing, a blind spot
ahead, one Good News slot held, aim_attention ahead at equal
standing; the Iowa pair stands first in the expansion queue when
their pick lands. Excess holds to a later cycle, named by id in
the cycle report, which also states the stretch, the cycle's
share, and the day's running count of story admissions and
article landings, so the day's total publish count reads plainly
against the twelve. Catalogue article completions (articles for
stories already standing) ride the same cycles under the
per-cycle governor of five, in queue order, and are counted in
the report beside the day's story admissions. On the road's
first day, which began mid-day 2026-12-03 after the overnight
stretch had passed, the day's twelve spread evenly over the
day's remaining cycles instead, a partial day under the new
rhythm; from the next full day the weighted rhythm runs whole.
The front page carries the day's twelve: the stories the ledger
admitted for the render day, in pick-rank order; where the day
stands short of twelve, the front page carries what the day
holds and its count line says so, never backfilling from
earlier days.

A render-only run (`python3 build/build.py --render-only`)
renders the standing admitted set exactly as the ledger records
it, admitting nothing and writing the ledger never; the census
and fixture run whole in that mode. Design and audit fix passes
land through this mode, so a pass over the standing set never
moves the cadence. The cycle report of a render-only run carries
`render_only: true` and zero admissions.

The named catch-up (Will's ruling, 2026-12-05): beside the
cycle stands a second admission road. A named catch-up runs
only on the owner's direct order naming the story set, and
it is invoked by name, never inferred: after the pull (step
1), run `python3 build/build.py --catch-up ID,ID,...` with
the ordered ids in place of the cycle's admission step. The
run admits exactly the named stories that stand picked and
unpublished, each with its article where the record is
complete for the article standard (an incomplete record
holds its article, named in the report as held for the
record, and the story page stands regardless), and a named
story whose story page already stands takes its article
completion on this road. The cadence numbers govern cycles
only and never bind a named catch-up: the twelve a day, the
stretch allowances, and the per-cycle governor of five all
stand untouched for cycles, and a named set larger than the
governor is admitted whole. The ledger records each
admission under the basis "admitted by named catch-up",
articles riding or completing under the same naming, so
the record shows the road each admission took, and the
cycle's own day counts, which read the cycle basis alone,
never move for a catch-up admission. The run's report names
the set on its face: the named ids, the ones already
standing, and any named id not admitted, with its reason
(not picked, or not in the pull). The census binds a
catch-up run exactly as it binds a cycle, and the ledger
is written back only when the census passes, so a failed
catch-up records nothing it did not land. A catch-up
admission stands in its admission day's front-page day set
on the same ledger basis as a cycle admission.

The fast road (Will's order, 2026-12-06, GZ-2026-12-06-0067):
beside the cycle and the named catch-up stands a third
admission road, for one story at a time. Its trigger is a
scout find from an independent source at importance 8 or
above. Independent stands in the scout order's terms (the
scout order stands on its face in PICKS.md and in
scouts/README.md): independent sources stand first in every
scout pass, ahead of outlet pickup -- the witness and local
tier, and the independent outlets of record, the repo's scout
source list at pipeline/sources.json, before wire and outlet
aggregation. A find at that standing does not wait for the
six-hour cycle or the pick pass. Will's order is the
authorization for the fast road's publishes; no per-story
owner order stands between a qualifying find and its publish,
as one does on the catch-up road. On the scout's delivery the
chain runs in order:

1. Verification: the find is checked, its mark set (Proven or
Unconfirmed, never upgraded past the check), and its check
note written on the record.
2. The image, under the four rulings of 2026-12-05: the
event's own photograph first; where none verifies, a real
credited representative photograph; any related real credited
photograph is better than none; and more than one photograph
where the story's weight calls for it. No AI-generated image
ever carries a story, and the credit names the photograph's
true origin.
3. Bolt's Take at entry: the commentary stands on the record
as the record is entered, in the Take form (the receipts
lined up plain, then who benefited, then the closing
question).
4. The record complete and entered: headline, summary,
sources, a date the face of the post can show, and the pick
mark standing, so the record stands in the pull as a picked
record carrying every leg the gate reads.
5. The publish gate, whole: after the pull (step 1), run
`python3 build/build.py --fast ID` with the one story's id
in place of the cycle's admission step. The invocation
judges the trigger from the record (importance and the
independent standing, read as above) and runs the publish
gate whole -- the image, the sources, the date, and the
commentary, with the article-standard fields beside them.
Where any leg misses, the run refuses the story with the
leg named and admits nothing, story or article: on this
road the gate stands before the publish, not beside it.
6. Publish: the single-story out-of-cycle build and push,
on the same hosting leg as a cycle. The ledger records the
admission under the basis "admitted by fast road (order
GZ-2026-12-06-0067)", its article riding under the same
naming, so the record shows the road the admission took.

The cadence numbers govern the cycle's day set only and
never bind the fast road: the twelve a day, the stretch
allowances, and the per-cycle governor of five all stand
untouched for cycles, and the six-hour cycle keeps carrying
the regular day set unchanged; the fast road is an addition,
not a change to the cycle. A named story already standing
takes its article completion on this road where the gate
passes whole. The run's report names the story's standing in
its fast block: admitted, already standing, or refused, with
the reason and any missing legs on its face. A refused story
waits where it stands: cure the record and invoke the road
again, or let the ordinary pick carry the story in its own
time. Speed on this road comes from removing waiting, never
from skipping checks: the gate and the freshness checks
stand whole, exactly as on the other roads. One road stands
per run: --fast with --catch-up or --render-only in one run
fails the run before anything is admitted.

The bench (rule, 2026-12-04): the bench is the set of stories
the desk has picked and the site has not yet published --
picked on the record, standing in no ledger entry's published
standing. The desk marks its picks before the day's first
cycle runs, so each day opens with the day's bench standing;
a cycle then admits from the bench against the day's
allowance, and what the allowance does not reach stays on the
bench for a later cycle. Every run counts the bench before
anything is admitted and carries the count on its report, on
every road alike (a cycle, a named catch-up, a render-only
pass): `bench_at_start`, the bench's size at the run's start,
with the bench's ids beside it; and `pool_unpicked`, the
pull's records the desk has not picked, with
`pool_unpicked_pictured` naming how many of those carry a
photograph (on the record or through a Road A entry) and so
stand ready for the pick to mark. The floor rule: the bench
never stands at zero while pictured admissible stories stand
unpicked. Where a run opens on exactly that standing -- the
bench at zero and pictured stories waiting in the pool -- the
run's report carries the headline EMPTY BENCH on its face,
ahead of the run's account of itself, and the run admits
nothing new, because nothing stands picked for it to admit.
The headline fires on that one condition and no other: a
bench at zero with no pictured story in the pool is a quiet
pool, and the report carries the counts with no headline. A
report whose bench stands above zero, or whose pool holds
nothing pictured, is never read as an empty bench. This is
the guard against the silent pick day (December 5, 2026,
when no pick pass ran and three cycles reported clean over
an empty bench): a day the pick does not run now reads as an
empty bench on the face of the first cycle's report, and the
desk answers it by running the pick, never by reading the
cycle as clean. One standing apart: where the bench reads zero
and pictured stories wait but the ledger shows the day's
admissions already at the day's allowance, the day stands
complete rather than the pick missing, and the report carries
a DAY COMPLETE line in place of the headline, naming the day's
admitted count and leaving the waiting pictured stories as
the next day's ground.

An out-of-cycle run lands when the News desk calls one for a
lead story; a failed run or a failed census stops the cycle
before the push and reports at once with its cause. The signup
flag opens only per section 4. Titles and descriptions on the
pages stand as placeholders of record, filled from each story's
own headline and summary, until the Writing gate's wording lands
through the Search desk's lane.

## The fast road (Will's ruling, 2026-12-06, order GZ-2026-12-06-0067)

Beside the six-hour cycle stands a shorter road for one kind
of find. The trigger: a find from an independent source,
standing at importance 8 or above. A find that meets the
trigger does not wait for its cycle, and does not wait for
a pick pass. It runs one short chain, in this order:
verification, image, Take, publish gate, publish. The chain
starts when the find lands, and each step hands to the next
with no scheduled wait between them: the two waits the road
removes are the cycle wait and the pick-pass wait, named as
such.

The checks stand whole on the fast road. The publish gate
keeps its four legs: (1) the image, (2) the sources, (3)
the date, (4) the commentary. The freshness checks stand
as they stand for the cycle. The road's speed comes from
removing waiting only; no check is skipped, shortened, or
read lighter because the road is fast. A fast-road record
that fails a leg holds exactly as a cycle record holds,
named in the report with its missing legs.

The regular set is untouched by this road: a story that
does not meet the trigger still travels the six-hour picked
cycle on the standing cadence, and the cycle's allowances
and counts govern it as before. A fast-road publish counts
against the day's twelve like a publish on any road, on
the publish ledger's basis.

### The baseline the fast road beats

The waits below are the standing delays on the regular
road, as the News desk's record names them (2026-12-06).
The fast road exists to beat them for a triggered find, by
removing the wait, never by removing a check.

1. The scout interval: up to about three hours by day,
   and longer overnight, on the ten-search rhythm.
2. The pick pass: historically late or absent; on
   December 5 it never ran.
3. The cycle wait: up to six hours after a pick, while a
   picked story waits for its cycle.
4. The hand waits between the steps: entry, image hunt,
   Take, pull, build, and push.
5. The approval-card waits on pushes.
