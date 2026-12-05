# Traffic plan MOVE 2: one URL shape. Stage 1 design, 2026-12-03

Will's 30-day traffic plan, approved by Will, relayed by Kali
through Devi (2026-12-03 ~18:11 CT): stories are reachable at
both /articles/ and /stories/ and each canonicalizes to itself,
splitting ranking. Pick one shape, redirect the other to it, and
make every canonical tag, sitemap entry, internal link, and feed
link agree with it. This file is the stage 1 design: read-only
findings and the build plan. Stage 2 (the build) is held for
Front-End's release naming the Reuters cure's landing head.

## The choice

**/articles/ is the one shape.** Where a story's article stands,
the article page is the story's canonical page, and the story
address forwards to it. Where no article stands, the story page
stays the canonical telling at /stories/, whole and unchanged.

## Why, from the record

1. **The article page is the fuller telling.** Verified in
   build.py (render_article against render_story) and on the
   live pages: the article page carries everything the story
   page carries (the record's summary, the lead image, the
   coverage picture, the check standing in plain words, Bolt's
   Take) and adds the two things the story page never carries:
   the sources list at the end, original source first, and the
   share ways (X, Facebook, WhatsApp, email, copy-link), each
   holding the article's own canonical address. The Search
   desk's standard says the full telling stands in exactly one
   place; of the pair, the article is that place.
2. **The site's own links already flow to the article.** The
   article-link cure of 2026-12-03 made every headline on every
   surface (cards, the front page's rail, the Good News lead,
   related sets, hub lists) link to the article where it stands
   (headline_href_for in build.py; the census asserts it card by
   card). A census of the rendered index: the only /stories/
   hrefs standing are the headline links of the two stories with
   no article (145, 172) and the lead's pair link (below).
   Choosing /stories/ as the shape would reverse a cure Will
   ordered the same day and point the site's traffic back at the
   thinner page. Choosing /articles/ makes the canonical tag
   agree with where the site already sends its readers.
3. **The pair shares one name.** Both addresses carry the same
   registry slug (/stories/<id>-<slug>/ and
   /articles/<id>-<slug>/), so the move renames nothing and the
   slug registry stands untouched.

Front-End's steer (articles primary, stories forwarding where an
article stands, standing as canonical where none does) is
**verified from the record** on both points.

## The standing set, counted

- 21 story pages stand; 19 article pages stand.
- Exactly two picked stories hold no article: **145** (News That
  Didn't Make the News, week of November 30, 2026) and **172**
  (the El Salvador water project, the Good News slot). Both are
  held for cadence per the publish ledger (article_published
  null); their /articles/ addresses answer 404 today and no
  surface links to them (the article-link census bars it).
- Picked-but-unadmitted stories (121, 138, 140) stand nowhere
  and are untouched by this move.

## What stands today, surface by surface

- **Canonical tags.** The story page canonicalizes to itself
  (story_url in its head and its schema's mainEntityOfPage); the
  article page canonicalizes to itself (article_url, same). Two
  full tellings, each claiming itself: the split the order names.
  Verified in the rendered files and on the live site (story 179
  read live 2026-12-04 00:13 UTC, full story page standing at
  /stories/179-.../ with its self-address line).
- **Sitemap.xml** lists both shapes: 21 /stories/ entries and 19
  /articles/ entries, so 19 stories are listed twice.
  **News-sitemap.xml** does the same inside its two-day window:
  5 story entries and 4 article entries.
- **Feed (feed.xml).** The one surface pointing the other way:
  all 21 items carry the /stories/ address as both link and
  guid, including the 19 whose articles stand.
- **Internal links.** Headlines follow the cure's rule (article
  where it stands, story where it does not) on the index, hubs,
  blindspots, good-news, related cards, and hub article lists.
  The only other /stories/ links standing for article-holding
  stories are the pair roads:
  - the article page's top backlink, "Back to the story page";
  - the article page's weave item, "The story page", linking the
    headline to /stories/;
  - the front page lead's pagelink, "Read the story page:
    <headline>" (render_index, standing only where the lead's
    article stands);
  - the story page's own furniture: its "This story's address"
    line and its "Read the full article" pagelink.
  assets/site.js carries no story links; stories.json carries no
  page URLs.

## The host limit, named plainly

**GitHub Pages cannot issue a true server-side 301.** The host
serves static files only: no redirect configuration, no
_headers or _redirects file it reads, no server rules of any
kind. No build on this host can make /stories/<slug>/ answer
with an HTTP 301.

**The stub road serves the order's intent; canonical-only does
not.** The stub road retires the second address as a page: the
file at /stories/<id>-<slug>/ becomes a small forwarding page
carrying a canonical link to the article address, an instant
meta refresh to it, and one visible line with a direct link for
any reader whose browser does not follow the refresh. Search
engines treat an instant meta refresh paired with a canonical
as a permanent redirect and fold the retired address's standing
into the canonical one; nothing indexable remains at the old
address. The canonical-only road (keep the full story page,
point its canonical tag at the article) leaves the duplicate
full telling live and crawlable, and a canonical tag is a hint
a search engine may set aside, so the split the order names
would stand in practice. The stub is the strongest form of the
order this host can carry, and the design takes it, with the
limit stated here and in the landing report: the forwarding is
a stub page, not a server 301, because the host offers no
redirect mechanism.

## The pair-road ruling

Where the story address forwards to the article, a link from
the article back to its story address would loop the reader
straight back to the same page. The design rules:

- The article page's top backlink becomes "Back to the front
  page" (href "/"), the same furniture the story page carries.
- The article weave's "The story page" item comes off. The
  weave keeps the beat item and the related set, so the article
  page loses no road onward and no dead end opens.
- The front page lead's "Read the story page" pagelink comes
  off where the lead's article stands (the headline already
  links to the article). It never stood where no article stands.
- The story page's own furniture (self-address line, "Read the
  full article" pagelink) stands only on the two full story
  pages that remain (145, 172), where it is correct as built.

## Stage 2 build plan (on Front-End's release)

All in build/build.py, render-only discipline throughout
(ledger byte-identical, zero admissions, the Space record and
the pull untouched):

1. **A canonical-address helper** beside story_url and
   article_url: the article address where the story's id is in
   article_ids, else the story address. Every surface below
   reads from it, so the rule stands in one place.
2. **Story render splits by article standing.** Article stands:
   emit the stub at stories/<slug>/index.html (canonical link to
   the article address, meta refresh 0 to the article href, one
   visible line naming the story and linking its headline to
   the article, no NewsArticle schema, no masthead). No article:
   the full story page exactly as today, canonical to itself.
3. **Article page.** Canonical and schema mainEntityOfPage stay
   its own address (now the pair's one canonical). Backlink and
   weave per the ruling above. Related items unchanged (they
   already follow the headline rule).
4. **Index.** Lead pagelink per the ruling. Nothing else moves;
   headlines already follow the rule.
5. **Sitemaps.** sitemap.xml lists each story once, at its
   canonical address: /articles/ count equals the article count
   (19 today), /stories/ count equals the no-article count
   (2 today). news-sitemap.xml the same rule inside its window
   (one entry per story, at its canonical address).
6. **Feed.** Each item's link and guid become the story's
   canonical address.
7. **Census extensions.** (a) Sitemap counts assert by
   canonical shape, replacing the flat /stories/ count check.
   (b) The linked-from-index and linked-from-hub checks read the
   canonical href per story. (c) A new stub census: every
   article-standing story's story address holds a stub whose
   canonical and refresh target its own article page; every
   no-article story holds a full story page and no stub; no
   rendered page links to any stub address; the article page
   pair checks invert (an article page must NOT link to its own
   story address). (d) The weave census runs over canonical
   pages, with stubs asserted separately as forwarding pages:
   never counted as orphans, never destinations in the link
   graph, their targets always standing pages. Orphan, dead-end,
   and unreachable counts stay at zero; depth stays within
   three. (e) Feed census: every feed item's link is its story's
   canonical address.
8. **Fixture.** fixture_check.py gains the stub cases: an
   article-standing story renders a stub naming its article; a
   no-article story renders a full page; sitemap and feed carry
   the canonical shape per story.
9. **RUNBOOK.** A dated paragraph beside the article-link
   cure's note records the one-shape rule, the stub road, and
   the host limit, so the next cycle inherits it. The six-hour
   cycles render from this same builder, so the rule holds
   across cycles with no cycle-side change; when a held story's
   article lands in a later cycle, the same rule stubs its
   story page in that cycle's render on its own.
10. **Push and read-back.** One batched push-files run (the
    changed pages: the 19 story addresses becoming stubs, the
    19 article pages, the index, the feed, both sitemaps,
    build.py, the fixture, the RUNBOOK, and any hub whose bytes
    move), verified by list_commits. Live read-back: one retired
    address followed in a real fetch landing on its article; the
    canonical tags on a stub, its article, and a full story page
    (172) agreeing; both sitemaps and the feed read live.

## Deliverables on landing

The commit sha, and the live URL of one changed story: story
179's article page is the named candidate (the day's lead pair,
both addresses standing today), with its retired story address
as the forwarding proof.

## Blockers

None standing at stage 1. Stage 2 is held for Front-End's
release naming the Reuters cure's landing head, per the brief.
