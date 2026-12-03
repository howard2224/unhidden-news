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
The script writes the whole site at the folder root:
`index.html`, one page per story under `stories/`, a hub per beat
under `beats/` with the Good News front at `good-news/`, `feed.xml`,
`sitemap.xml`, `news-sitemap.xml`, `robots.txt`, `404.html`, the
assets, and `stories.json`, the dataset the render stands on. Both
sitemaps generate inside this same pass from the same dataset the
pages render from, so a sitemap can never disagree with the story
set the site serves; the news sitemap carries the last two days of
stories as the dataset stands at the run.

The script then runs the census: every picked story's source link
stands in its story page and in the index, every picked story is
linked from the index and from its beat hub, every story page's
NewsArticle schema parses and matches its record (headline, dates,
image field exactly where the record carries one, no logo field),
the sitemap's story count matches the picked set, no unpicked
story stands anywhere (no page, no index or hub link, no feed
item, no sitemap entry), and the signup gate state matches the
flag (below). The script prints a JSON report (record total,
picked and unpicked counts, the picked set's marks split) and
exits non-zero on any miss.

Fences the build holds: story text is the record's text, never
rewritten; source links stand exactly as the record carries them;
the Take never merges into the article text; disclosure wording on
carried-over stories stands exactly as the records carry it (the
News desk conforms wording in the Space, and a re-pull carries the
conformed wording here; no build-side cure exists or stands to be
made); no Gate Zero mark stands on this surface.

Dates, one rule from the one record: a story's publish value is its
`published_date` where the record carries one, else its
`created_at`; its modified value is its `fetched_at` only where the
record shows a later update, else the publish value. Page, schema,
and sitemaps all render from those two values, so the three agree.

### 3. State files: carry forward, never regenerate

Two files are state, not output. Any fresh build folder receives
both before `build.py` runs, and the six-hour pipeline preserves
both across runs:

- `slug-registry.json` (site root; ships with the site build).
  Maps each story id to its URL slug. Slugs stand assigned over
  the whole record before the picked-set filter runs, so an
  unpicked story keeps its slug in the registry for the cycle
  that picks it. A story's URL is `/stories/<id>-<headline-slug>/`,
  and the first slug an id receives is the slug the id keeps on
  every later run, even if the headline is edited afterward.
  Never delete or regenerate this file; a lost registry breaks
  every published URL.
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

Cadence (Will's ruling, 2026-12-03): the site's road is a SIX
HOUR picked cycle, in place of the hourly full-feed road this
runbook first named. One cycle is the whole road in order: pull
(step 1), filter to the picked set and render with census
(step 2), push to the GitHub Pages destination, and verify at
the live address (the served front page carries the picked set
only, the picked count standing in its totals). The desk's
pickbest runs on the Space side on its own six-hour schedule
beside the Space's hourly refresh, which stands untouched: the
refresh is the record's own cadence and keeps the full record
current for the pick to draw from, while the site renders only
what the pick has marked. An out-of-cycle run lands when the
News desk calls one for a lead story; a failed run or a failed
census stops the cycle before the push and reports at once with
its cause. The signup flag opens only per section 4. Titles and descriptions on the pages stand as
placeholders of record, filled from each story's own headline and
summary, until the Writing gate's wording lands through the Search
desk's lane.
