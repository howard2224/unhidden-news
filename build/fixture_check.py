#!/usr/bin/env python3
"""Fixture verification for the image contract (CONFORM items I1 to I8
plus the credit rule), run against build.py's own renderers with
scratch records. No real story is touched and no image is fetched:
the fixture URLs are inert strings the renderers place or withhold.

Cases:
  A. image_url + image_credit + image_alt: the image renders, the
     credit line reads "Image: " plus the image_credit, the alt is
     the image_alt word for word, the schema carries the image, and
     og:image and twitter:image stand.
  B. image_url + source_name only: the image renders, the credit
     line reads "Image: " plus the source_name, the alt is the
     headline derivation.
  C. image_url + neither image_credit nor source_name: the
     record's photograph renders nowhere (an image that cannot be
     credited never stands as a sourced photograph), and the
     branded card road carries the story instead (figure, card
     credit, schema image and share tags all carrying the card).
  D. no image_url: the branded card road carries the story
     (updated 2026-12-03 under the image standing: every story
     carries an image; the typographic-only treatment is retired).
  M. the Road A overlay and the branded cards: an overlay entry
     carries a story whose record is imageless (its figure, credit,
     alt, schema image and share tags all standing on the overlay
     values); the card generators draw real PNG files at the
     standing size; the front page carries its standing card as
     its link thumbnail.
  N. the Road A credit cure (2026-12-03): where a story's record
     already carries its image but its credit is truncated, an
     overlay entry carrying the same image address and the whole
     credit cures the credit line while the road, the image, and
     the alt stand unchanged; an entry naming a different image
     never moves the record's credit.
  E. the picked-set filter: a record with site_pick standing true is
     kept; records with the mark false or absent are dropped by
     picked_only, and the dropped records render nowhere on the
     index built from the kept set.
  F. the navigation cure: a beat holding no picked story stands
     outside the standing set, so neither its hub address nor its
     nav entry renders on the index or on a story page, while a
     standing beat's hub address does render.
  K. the masthead count cure (audit item 4): a beat page carrying
     one story reads "1 story" in its masthead and its count line,
     never "1 stories"; a two-story beat reads "2 stories".
  L. the Blindspots page (audit items 2, 3, 5, 8, 11): the page
     renders in the hub form with its one h1, its own counts, and
     the blind story standing on it; every page's nav links to it;
     the outlet explainer stands on the index and on no story page;
     the masthead's anchor line stands in the combined form with
     the second naming nowhere in the block; the icon link stands
     in the head.
  O. the erasure cure (2026-12-03): no rendered surface carries
     the figure-hiding onerror handler. A story page, an article
     page, and the index all render their figures with no handler
     standing, and the figure markup itself (both variants) is
     handler-free, so a load that fails in a reader's browser
     leaves the figure, its alt text, and its credit line
     standing instead of erasing them.
  P. the source-link standing note (Kali audit medium item 1,
     2026-12-03): where a story's source address stands on the
     record but does not open, an entry in the link-notes overlay
     naming that exact address appends its plain-words note to
     the receipt line beside the link, on the story page and the
     article page; an entry naming a different address never
     appends, and a story with no entry renders its receipt line
     exactly as before.
  Q. the one URL shape (traffic plan MOVE 2, 2026-12-03): an
     article-standing story's story address renders the
     forwarding stub naming its article (canonical link, instant
     refresh, one visible line linking the headline); a
     no-article story renders its full story page canonical to
     itself; the canonical helper, the sitemap, and the feed
     carry the one shape per story; and the article page
     carries no road back to its story address, its backlink
     roading to the front page instead.
  R. metadata and markup (traffic plan MOVE 4, 2026-12-03): a
     long summary's meta description trims into the named band
     at a sentence end where one stands in the window, runs
     short from the last sentence end before the window where
     none stands, and serves whole where no sentence end
     stands at or under the ceiling, inventing nothing and
     cutting no thought (the trim conform, 2026-12-06); a short
     summary's stands whole; story and article pages carry
     og:type
     article; the publisher block in both schemas carries its
     url and logo while the schema description stays whole; and
     the feed dates an item whose published_date stands
     month-only from its created_at, and one no record date can
     place from the ledger's admission standing.
  S. the first day card loads eager (Kali audit second-wave
     item 5, 2026-12-03): the first card below the day count
     line carries its image eager with high fetch priority, so
     its reserved slot stands filled before the reader scrolls
     there; every other figure on the index stays lazy, the
     lead included, and the eager form carries no handler.
  T. the visible date (cure, 2026-12-04): a post carries its
     date on its face, in the kicker row at the headline and
     as the metaline's last bit, on the standing date basis:
     a placeable published_date carries it; where none stands
     (the fresh-admission shape) created_at carries it; a
     month-only published_date falls through to created_at,
     never a guessed day; and the stored resolution main()
     leaves on the record (the ledger's last resort) stands
     where it stands.
  U. the Today section and the light front page (cures,
     2026-12-05): the day set stands on the ledger's basis --
     a story admitted for the day stands in it on its ledger
     standing alone, though its record carries no picked_date
     of that day (story 81's shape), and a story the ledger
     has not admitted stands nowhere in it, whatever its
     record's pick day says. On the page the Today section
     stands under the lead and above the Blind Spot stream
     with the tiers explainer below it; the day's stories
     stand once and not again in the streams below; and no
     card or lead carries the full take, the full check note,
     or the lane list, the one-line blind spot statement
     standing in the lane list's place on blindspot cards.
  V. the named catch-up (Will's ruling, 2026-12-05): a named
     set larger than the per-cycle governor is admitted whole
     on the catch-up road, every admission carrying the
     catch-up basis, while an unnamed run over the same bench
     still caps at the governor; a named story already
     standing takes its article completion on the catch-up
     road; a named story whose record is incomplete holds its
     article for the record while its story stands; a named
     id that is not picked, and one not in the pull at all,
     are admitted never and named in the run's catch_up
     block; and a catch-up admission stands in its admission
     day's day set on the ledger basis.
  W. the publish gate (Will's order, 2026-12-06,
     GZ-2026-12-06-0038): no article goes live until four legs
     stand on the record -- the image (a real credited
     photograph with credit and alt standing, or a Road A
     overlay entry; the branded card never satisfies it), the
     sources (source_url standing), the date (a date resolvable
     from the record), and the commentary (Bolt's Take standing).
     One record per missing leg is refused with that leg named
     by publish_gate_missing, and one complete record passes
     the gate whole. The standing synthetic records that stand
     as article candidates (Cases J and V) carry the four legs
     where their cases mean them to pass.
  X. the resizing step (Will's ruling, 2026-12-06): a wide
     source and a tall source crop to both slots' exact sizes;
     a source already at the head slot's aspect takes a
     straight resize; the step produces both derivatives for a
     pictured story and stands them on the record; and a
     source whose bytes are not an image names its story on
     the fallback road, with no derivative standing and the
     standing address rendering in its slots.
  Y. the bench (rule, 2026-12-04; built 2026-12-06 under
     GZ-2026-12-06-0054; the drafted design named this case U,
     a letter the Today-section cure had already taken, so the
     bench case stands at Y): the bench is the
     picked-and-unpublished set, counted at a run's start;
     bench_at_start and pool_unpicked ride the cycle info of
     every admission road; the floor rule holds (the bench
     never stands at zero while pictured admissible stories
     stand unpicked); and the EMPTY BENCH condition fires on
     exactly that one condition -- a picked record standing
     unpublished clears it, and a pool holding no pictured
     story never raises it. The day-complete case stands
     apart from the pick-missing case: where the ledger
     shows the render day already admitted at the day's
     allowance, the same bench and pool standing carries
     day_complete and raises no headline.
  Z. the fast road (Will's order, 2026-12-06,
     GZ-2026-12-06-0067): a complete record from an independent
     source (the local tier) at importance 8 or above publishes
     through the --fast road's run_fast alone, story and article
     together under the fast basis, counted apart from the
     cycle's day count, and nothing else in the run's set moves;
     a record missing a publish-gate leg is refused with the leg
     named and admitted never, story or article; a record below
     importance 8 is refused on its standing, and an outlet
     record whose source stands outside the independent outlets
     of record is refused on its source, each named in the run's
     fast block; an outlet record whose source stands among the
     independent outlets of record qualifies; and a named id
     that is not picked, and one not in the pull at all, are
     admitted never and named.
  AA. the record-cure overlay and the served string (order
     GZ-2026-12-07-0012, 2026-12-06): an overlay description
     serves whole on the story page's three head slots and
     measures as the served string; an overlay date completes
     a bare-month record at the schema's datePublished; an
     overlay headline stands on the page's title, h1, and
     schema where the record's headline stood; a record with
     no overlay entry serves its stored fields unchanged; a
     hub page carries the front card as its og:image and
     twitter:image; the census's under-band naming excuses the
     run-short summary road and excuses no description of
     record; the wholeness test passes a description ending a
     sentence and fails one cut mid-thought; and no
     rendered page or byte of the CSS names a Google Fonts
     host, the two families standing declared in the CSS from
     the site's own assets.
  AB. the trim conform (2026-12-06, under the pool
     reconciliation, order GZ-2026-12-07-0012): the summary
     trim cuts at sentence ends only: a sentence end inside
     the window as served is the cut, the served measure
     choosing it where the raw measure falls short of the
     window; where no sentence end stands inside the window
     the trim runs short from the last sentence end before it;
     where no sentence end stands at or under the ceiling the
     summary serves whole, named in the run's report, never
     cut mid-thought; and a description of record serves
     uncut, past the ceiling where it stands.
  AC. the template commentary (Will's ruling, 2026-12-06):
     the refresh road's stamped commentary counts as no
     commentary at the publish gate, refused with the
     commentary leg named; a record with a real Take passes
     the leg; an empty commentary fails it as before; and a
     hand-written Take carrying one echoed boilerplate line
     alone does not trip the match.
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B

NOW = datetime.now(timezone.utc)
SETTINGS = {"SIGNUP_OPEN": False}


def record(**kw):
    base = {
        "id": 9001, "headline": "Fixture headline for the image check",
        "summary": "A fixture summary standing in for a story summary.",
        "commentary": "A fixture take.",
        "verification_note": "Checked against a fixture receipt.",
        "source_url": "https://example.invalid/source",
        "source_name": "Fixture Source",
        "source_type": "outlet", "mark": "Proven",
        "beat": "Science & Tech", "region_group": "Western",
        "country": "", "importance": 5, "is_blindspot": False,
        "covered_by": "Fixture Source", "missed_groups": "none",
        "published_date": "2026-12-01", "created_at": "2026-12-01T00:00:00Z",
        "fetched_at": "2026-12-03T00:00:00Z", "slug": "9001-fixture",
    }
    base.update(kw)
    return base


def schema_of(page):
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
    return json.loads(m.group(1)) if m else {}


def check(name, cond, failures):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        failures.append(name)


def main():
    failures = []
    img = "https://example.invalid/photo.jpg"

    a = record(image_url=img, image_credit="Wire Photographer",
               image_alt="A flooded street in the town center")
    page = B.render_story(a, [a], SETTINGS, NOW)
    card = B.card_html(a, 0)
    check("A story page renders figure", '<figure class="story-img lead">' in page, failures)
    check("A credit names image_credit", "<figcaption>Image: Wire Photographer</figcaption>" in page, failures)
    check("A alt is image_alt word for word", 'alt="A flooded street in the town center"' in page, failures)
    check("A schema image", schema_of(page).get("image") == img, failures)
    check("A og:image", f'<meta property="og:image" content="{img}">' in page, failures)
    check("A twitter:image", f'<meta name="twitter:image" content="{img}">' in page, failures)
    check("A card renders 3:2 slot", '<figure class="story-img"><div class="slot">' in card, failures)
    check("A card credit", "<figcaption>Image: Wire Photographer</figcaption>" in card, failures)

    b = record(image_url=img)
    page = B.render_story(b, [b], SETTINGS, NOW)
    check("B story page renders figure", '<figure class="story-img lead">' in page, failures)
    check("B credit falls back to source_name", "<figcaption>Image: Fixture Source</figcaption>" in page, failures)
    check("B alt is headline derivation",
          'alt="Image accompanying the story: Fixture headline for the image check"' in page, failures)
    check("B schema image", schema_of(page).get("image") == img, failures)

    c = record(image_url=img, source_name="")
    page = B.render_story(c, [c], SETTINGS, NOW)
    card = B.card_html(c, 0)
    check("C uncreditable photograph stands nowhere",
          img not in page and img not in card, failures)
    check("C branded card figure on story page",
          '<figure class="story-img lead cardfit">' in page, failures)
    check("C branded card figure on card", "<figure" in card, failures)
    check("C card credit names the site",
          "<figcaption>Image: Unhidden News</figcaption>" in page, failures)
    check("C schema image is the card",
          schema_of(page).get("image") == B.card_url(c), failures)
    check("C og:image is the card",
          f'<meta property="og:image" content="{B.card_url(c)}">' in page,
          failures)
    check("C twitter:image is the card",
          f'<meta name="twitter:image" content="{B.card_url(c)}">' in page,
          failures)
    check("C suppressed counted by rule",
          B.record_image(c) is False and B.has_image(c) is True
          and B.image_kind(c) == "card", failures)

    d = record()
    page = B.render_story(d, [d], SETTINGS, NOW)
    check("D branded card figure stands",
          '<figure class="story-img lead cardfit">' in page, failures)
    check("D card credit names the site",
          "<figcaption>Image: Unhidden News</figcaption>" in page, failures)
    check("D schema image is the card",
          schema_of(page).get("image") == B.card_url(d), failures)
    check("D og:image is the card",
          f'<meta property="og:image" content="{B.card_url(d)}">' in page,
          failures)

    e_pick = record(id=9002, slug="9002-fixture-picked", site_pick=True)
    e_false = record(id=9003, slug="9003-fixture-unpicked",
                     headline="Unpicked fixture headline", site_pick=False)
    e_absent = record(id=9004, slug="9004-fixture-absent",
                      headline="Absent mark fixture headline")
    kept = B.picked_only([e_pick, e_false, e_absent])
    check("E filter keeps only site_pick true",
          [a["id"] for a in kept] == [9002], failures)
    idx = B.render_index(kept, SETTINGS, NOW)
    check("E picked story stands on index",
          "/stories/9002-fixture-picked/" in idx, failures)
    check("E unpicked renders nowhere on index",
          "/stories/9003-fixture-unpicked/" not in idx
          and "/stories/9004-fixture-absent/" not in idx
          and "Unpicked fixture headline" not in idx
          and "Absent mark fixture headline" not in idx, failures)

    f_pick = record(id=9005, slug="9005-fixture-standing-beat",
                    headline="Standing beat fixture headline", site_pick=True)
    f_empty = record(id=9006, slug="9006-fixture-empty-beat",
                     headline="Empty beat fixture headline",
                     beat="Money & Power", site_pick=False)
    f_kept = B.picked_only([f_pick, f_empty])
    check("F standing set holds only the picked beat",
          B.standing_beats(f_kept) == {"Science & Tech"}, failures)
    f_idx = B.render_index(f_kept, SETTINGS, NOW)
    check("F standing beat hub linked on index",
          "/beats/science-tech/" in f_idx, failures)
    check("F empty beat hub linked nowhere on index",
          "/beats/money-power/" not in f_idx
          and "Money &amp; Power" not in f_idx
          and "Empty beat fixture headline" not in f_idx, failures)
    f_page = B.render_story(f_pick, f_kept, SETTINGS, NOW)
    check("F empty beat hub linked nowhere on story page",
          "/beats/money-power/" not in f_page, failures)
    check("F standing beat hub linked on story page",
          "/beats/science-tech/" in f_page, failures)

    # G: a pictured record's article page, the article standard's
    # whole shape on one page.
    g = record(id=9010, slug="9010-fixture-article", site_pick=True,
               image_url=img, image_credit="Wire Photographer",
               image_alt="A flooded street in the town center")
    gpage = B.render_article(g, [g], {9010}, SETTINGS, NOW)
    gcanon = B.article_url(g)
    genc = B.quote(gcanon, safe="")
    check("G article carries its figure",
          '<figure class="story-img lead">' in gpage, failures)
    check("G article credit line stands",
          "<figcaption>Image: Wire Photographer</figcaption>" in gpage,
          failures)
    check("G sources list stands", '<div class="sources">' in gpage, failures)
    gsi = gpage.find('<div class="sources">')
    gm = re.search(r'<a href="([^"]+)"', gpage[gsi:]) if gsi >= 0 else None
    check("G original source linked first",
          bool(gm) and gm.group(1) == g["source_url"], failures)
    check("G share on X holds the canonical",
          f"https://twitter.com/intent/tweet?url={genc}" in gpage, failures)
    check("G share on Facebook holds the canonical",
          f"https://www.facebook.com/sharer/sharer.php?u={genc}" in gpage,
          failures)
    check("G share on WhatsApp holds the canonical",
          "https://wa.me/?text=" in gpage and genc in gpage, failures)
    check("G share by email holds the canonical in its body",
          "mailto:?subject=" in gpage
          and f"&amp;body={B.quote(g['headline'] + chr(10) + gcanon, safe='')}" in gpage,
          failures)
    check("G copy-link way stands", "data-copy-link" in gpage, failures)
    check("G schema main entity is the article",
          schema_of(gpage).get("mainEntityOfPage", {}).get("@id") == gcanon,
          failures)
    check("G article backlink roads to the front page",
          '<a class="backlink" href="/">' in gpage, failures)
    check("G article carries no link to its story page",
          f'/stories/{g["slug"]}/' not in gpage, failures)
    gstory = B.render_story(g, [g], SETTINGS, NOW, {9010})
    check("G story page links to its article",
          f'href="{B.article_href(g)}"' in gstory, failures)

    # H: an imageless record's article page (the card road carries
    # it under the image standing of 2026-12-03).
    h = record(id=9011, slug="9011-fixture-article-plain", site_pick=True)
    hpage = B.render_article(h, [h], {9011}, SETTINGS, NOW)
    check("H article carries the branded card figure",
          '<figure class="story-img lead cardfit">' in hpage, failures)
    check("H article card credit names the site",
          "<figcaption>Image: Unhidden News</figcaption>" in hpage, failures)
    check("H article sources stand", '<div class="sources">' in hpage, failures)
    check("H article share ways stand",
          f"https://twitter.com/intent/tweet?url={B.quote(B.article_url(h), safe='')}" in hpage,
          failures)
    check("H article schema image is the card",
          schema_of(hpage).get("image") == B.card_url(h), failures)
    check("H article og:image is the card",
          f'<meta property="og:image" content="{B.card_url(h)}">' in hpage,
          failures)

    # I: the sources list and the record's receipts, addressed and not.
    i1 = record(
        id=9012, slug="9012-fixture-receipts", site_pick=True,
        verification_note=("Checked against the filing at "
                           "https://example.invalid/docket-9 and the "
                           "county record."))
    ipage = B.render_article(i1, [i1], {9012}, SETTINGS, NOW)
    check("I addressed receipt stands linked in the sources list",
          '<a href="https://example.invalid/docket-9"' in ipage, failures)
    i2 = record(
        id=9013, slug="9013-fixture-no-address", site_pick=True,
        verification_note=("Checked against the county docket, which "
                           "carries no web address."))
    i2page = B.render_article(i2, [i2], {9013}, SETTINGS, NOW)
    i2si = i2page.find('<div class="sources">')
    i2block = i2page[i2si:i2page.find("</ul>", i2si)] if i2si >= 0 else ""
    check("I unaddressed receipt named in the sources text",
          "county docket" in i2block, failures)
    check("I no invented link stands in the sources list",
          i2block.count('<a href') == 1, failures)

    # J: the admission condition. A complete record's article lands
    # with its story; an incomplete record's article holds for the
    # record while its story page stands regardless.
    j_ledger = {"road_start": "2026-12-02T15:00:00+00:00", "stories": {}}
    j_full = record(id=9020, slug="9020-fixture-full", site_pick=True,
                    picked_date="2026-12-03",
                    image_url=img, image_credit="Wire Photographer",
                    image_alt="A fixture photograph for the full record")
    j_thin = record(id=9021, slug="9021-fixture-thin", site_pick=True,
                    picked_date="2026-12-03", verification_note="",
                    image_url=img, image_credit="Wire Photographer",
                    image_alt="A fixture photograph for the thin record")
    j_standing, j_aids, j_info = B.run_admissions(
        [j_full, j_thin], j_ledger, NOW)
    check("J complete record's article lands with its story",
          9020 in j_aids, failures)
    check("J incomplete record's article holds for the record",
          9021 in j_info["articles_held_for_record"], failures)
    check("J held-for-record story page stands regardless",
          9021 in {a["id"] for a in j_standing}, failures)
    check("J report names what the held record misses",
          j_info["articles_held_missing"] == {"9021": ["verification_note"]},
          failures)

    # K: the singular-count case. One blind story in the beat: the
    # hub's masthead and count line read the singular whole.
    k1 = record(id=9030, slug="9030-fixture-one", site_pick=True,
                is_blindspot=True)
    khub = B.render_hub("Science & Tech", [k1], [k1], SETTINGS, NOW)
    check("K hub masthead reads 1 story, 1 blindspot",
          '<p class="stats">1 story \u00b7 1 blindspot</p>' in khub, failures)
    check("K hub count line reads 1 story",
          '<p class="countline">1 story</p>' in khub, failures)
    check("K hub carries exactly one h1 naming the beat",
          khub.count("<h1") == 1 and "<h1>Science &amp; Tech</h1>" in khub,
          failures)
    k2 = record(id=9031, slug="9031-fixture-two", site_pick=True)
    khub2 = B.render_hub("Science & Tech", [k1, k2], [k1, k2],
                         SETTINGS, NOW)
    check("K two-story hub reads 2 stories, 1 blindspot",
          '<p class="stats">2 stories \u00b7 1 blindspot</p>' in khub2
          and '<p class="countline">2 stories</p>' in khub2, failures)

    # L: the Blindspots page and the masthead items riding with it.
    l_blind = record(id=9032, slug="9032-fixture-blind", site_pick=True,
                     is_blindspot=True)
    l_plain = record(id=9033, slug="9033-fixture-plain", site_pick=True,
                     beat="Courts & Filings")
    lset = [l_blind, l_plain]
    lpage = B.render_blindspots([l_blind], lset, SETTINGS, NOW)
    check("L blindspots page carries the blind story",
          "/stories/9032-fixture-blind/" in lpage, failures)
    check("L blindspots page carries exactly one h1 naming the page",
          lpage.count("<h1") == 1 and "<h1>Blindspots</h1>" in lpage,
          failures)
    check("L blindspots page masthead reads its own counts",
          '<p class="stats">1 story \u00b7 1 blindspot</p>' in lpage, failures)
    l_story = B.render_story(l_blind, lset, SETTINGS, NOW)
    check("L story page nav links to the Blindspots page",
          'href="/blindspots/"' in l_story, failures)
    check("L blindspots page links its own nav",
          'href="/blindspots/"' in lpage, failures)
    check("L no outlet explainer on the story page",
          'class="explainer"' not in l_story, failures)
    l_idx = B.render_index(lset, SETTINGS, NOW)
    check("L outlet explainer stands on the index",
          'class="explainer"' in l_idx, failures)
    l_block = l_story[l_story.find('<header class="masthead">'):
                      l_story.find("</header>")]
    check("L masthead anchor line stands combined",
          B.esc(B.ANCHOR_LINE) in l_block,
          failures)
    check("L second naming nowhere in the masthead block",
          "Gate Zero Agent" not in l_block, failures)
    check("L icon link stands in the story page head",
          '<link rel="icon" type="image/x-icon" href="/favicon.ico">'
          in l_story, failures)

    # M: the Road A overlay road and the branded card generators.
    m_rec = record(id=9040, slug="9040-fixture-overlay", site_pick=True)
    saved_overlay = B._OVERLAY
    B._OVERLAY = {"9040": {
        "image_url": "https://example.invalid/recovered.jpg",
        "image_credit": "Recovered Wire",
        "image_alt": "A plain description of the recovered picture",
    }}
    try:
        mpage = B.render_story(m_rec, [m_rec], SETTINGS, NOW)
        check("M overlay kind", B.image_kind(m_rec) == "overlay", failures)
        check("M overlay figure stands",
              '<figure class="story-img lead">' in mpage
              and "https://example.invalid/recovered.jpg" in mpage,
              failures)
        check("M overlay credit names its origin",
              "<figcaption>Image: Recovered Wire</figcaption>" in mpage,
              failures)
        check("M overlay alt is the recorded description",
              'alt="A plain description of the recovered picture"' in mpage,
              failures)
        check("M overlay schema image",
              schema_of(mpage).get("image")
              == "https://example.invalid/recovered.jpg", failures)
        check("M overlay og:image",
              '<meta property="og:image" '
              'content="https://example.invalid/recovered.jpg">' in mpage,
              failures)
    finally:
        B._OVERLAY = saved_overlay

    # N: the Road A credit cure for a record-carried image.
    n_rec = record(id=9041, slug="9041-fixture-credit-cure",
                   site_pick=True, image_url=img,
                   image_credit="Department for Science, "
                   "Innovation and Technology /",
                   image_alt="A plain description of the fixture picture")
    saved_overlay = B._OVERLAY
    B._OVERLAY = {"9041": {
        "image_url": img,
        "image_credit": "Department for Science, Innovation and "
        "Technology / Wikimedia Commons, CC BY 2.0",
        "image_alt": "A plain description of the fixture picture",
    }}
    try:
        check("N record road stands under a credit cure",
              B.image_kind(n_rec) == "record", failures)
        check("N credit cure carries the whole credit",
              B.effective_credit(n_rec) == "Department for Science, "
              "Innovation and Technology / Wikimedia Commons, CC BY 2.0",
              failures)
        check("N cured image address stands unchanged",
              B.effective_image_url(n_rec) == img, failures)
        check("N cured alt stands unchanged",
              B.effective_alt(n_rec)
              == "A plain description of the fixture picture", failures)
        npage = B.render_story(n_rec, [n_rec], SETTINGS, NOW)
        check("N cured credit line stands on the story page",
              "<figcaption>Image: Department for Science, Innovation "
              "and Technology / Wikimedia Commons, CC BY 2.0</figcaption>"
              in npage, failures)
        check("N dangling slash stands nowhere on the page",
              "Innovation and Technology /</figcaption>" not in npage,
              failures)
    finally:
        B._OVERLAY = saved_overlay
    B._OVERLAY = {"9041": {
        "image_url": "https://example.invalid/other-photo.jpg",
        "image_credit": "Some Other Wire",
        "image_alt": "A plain description of the fixture picture",
    }}
    try:
        check("N entry naming another image never moves the credit",
              B.effective_credit(n_rec) == "Department for Science, "
              "Innovation and Technology /", failures)
    finally:
        B._OVERLAY = saved_overlay
    import tempfile
    from PIL import Image as PILImage
    with tempfile.TemporaryDirectory() as td:
        m_card = Path(td) / "card-9040.png"
        ok = B.generate_story_card(m_rec, m_card)
        check("M story card generates", ok and m_card.exists(), failures)
        if m_card.exists():
            check("M story card is a PNG at the standing size",
                  m_card.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
                  and PILImage.open(m_card).size == (1200, 630), failures)
        m_front = Path(td) / "front.png"
        ok = B.generate_front_card(m_front)
        check("M front card generates", ok and m_front.exists(), failures)
        if m_front.exists():
            check("M front card is a PNG at the standing size",
                  m_front.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
                  and PILImage.open(m_front).size == (1200, 630), failures)
    m_idx = B.render_index([m_rec], SETTINGS, NOW)
    check("M front page thumbnail is the standing card",
          f'<meta property="og:image" content="{B.FRONT_CARD_URL}">'
          in m_idx
          and f'<meta name="twitter:image" content="{B.FRONT_CARD_URL}">'
          in m_idx, failures)

    # Case O: the erasure cure. No rendered surface carries the
    # figure-hiding onerror handler, in either figure variant or
    # on any page form the builder emits.
    o_story = B.render_story(a, [a], SETTINGS, NOW)
    check("O story page carries no onerror handler",
          "onerror" not in o_story
          and '<figure class="story-img lead">' in o_story, failures)
    o_article = B.render_article(g, [g], {9010}, SETTINGS, NOW)
    check("O article page carries no onerror handler",
          "onerror" not in o_article
          and '<figure class="story-img lead">' in o_article, failures)
    check("O index carries no onerror handler",
          "onerror" not in m_idx and "<figure" in m_idx, failures)
    check("O lead figure markup is handler-free",
          "onerror" not in B.story_image_html(a, "lead")
          and 'loading="lazy">' in B.story_image_html(a, "lead"),
          failures)
    check("O feed figure markup is handler-free",
          "onerror" not in B.story_image_html(a, "feed")
          and "<figcaption>Image: " in B.story_image_html(a, "feed"),
          failures)

    # Case P: the source-link standing note. An overlay entry
    # naming the record's own source address appends its note to
    # the receipt line; an entry naming another address, or no
    # entry at all, leaves the receipt line exactly as it stood.
    p_rec = record(id=9050, slug="9050-fixture-link-note",
                   site_pick=True,
                   source_url="https://example.invalid/walled-source",
                   source_name="Walled Wire",
                   verification_note="Could not be checked: the "
                   "receipt itself has not been re-checked here.")
    p_note = ("The source page is not reachable from here right "
              "now (Walled Wire answers 401).")
    saved_notes = B._LINK_NOTES
    B._LINK_NOTES = {"9050": {
        "source_url": "https://example.invalid/walled-source",
        "link_note": p_note,
    }}
    try:
        check("P note resolves for the matching address",
              B.link_note_for(p_rec) == p_note, failures)
        p_story = B.render_story(p_rec, [p_rec], SETTINGS, NOW)
        check("P note stands beside the link on the story page",
              f"Read the coverage at Walled Wire \u2192</a> {p_note}"
              in p_story, failures)
        p_article = B.render_article(p_rec, [p_rec], {9050},
                                     SETTINGS, NOW)
        check("P note stands beside the link on the article page",
              f"Read the coverage at Walled Wire \u2192</a> {p_note}"
              in p_article, failures)
        check("P the link itself stands unchanged",
              'href="https://example.invalid/walled-source"' in p_story,
              failures)
    finally:
        B._LINK_NOTES = saved_notes
    B._LINK_NOTES = {"9050": {
        "source_url": "https://example.invalid/other-source",
        "link_note": p_note,
    }}
    try:
        check("P entry naming another address never appends",
              B.link_note_for(p_rec) == "", failures)
        p_plain = B.render_story(p_rec, [p_rec], SETTINGS, NOW)
        check("P receipt line stands as before under a foreign entry",
              p_note not in p_plain
              and "Read the coverage at Walled Wire \u2192</a></p>"
              in p_plain, failures)
    finally:
        B._LINK_NOTES = saved_notes
    check("P no entry resolves no note",
          B.link_note_for(p_rec) == "", failures)

    # Case Q: the one URL shape (traffic plan MOVE 2, 2026-12-03).
    # The canonical helper names the article's address where the
    # article stands and the story page's where it does not; the
    # stub at a retired story address names its article whole;
    # a no-article story renders its full page; the sitemap and
    # the feed carry the one shape per story; and the article
    # page carries no road back to its story address.
    q_art = record(id=9060, slug="9060-fixture-shaped", site_pick=True)
    q_plain = record(id=9061, slug="9061-fixture-unshaped",
                     headline="Unshaped fixture headline",
                     site_pick=True)
    q_aids = {9060}
    check("Q canonical is the article where it stands",
          B.canonical_url_for(q_art, q_aids) == B.article_url(q_art),
          failures)
    check("Q canonical is the story page where no article stands",
          B.canonical_url_for(q_plain, q_aids) == B.story_url(q_plain),
          failures)
    q_stub = B.render_story_stub(q_art)
    check("Q stub names its article as canonical",
          f'<link rel="canonical" href="{B.article_url(q_art)}">'
          in q_stub, failures)
    check("Q stub refreshes to its article at once",
          '<meta http-equiv="refresh" content="0; url='
          f'{B.article_href(q_art)}">' in q_stub, failures)
    check("Q stub line links the headline to the article",
          f'<a href="{B.article_href(q_art)}">{q_art["headline"]}</a>'
          in q_stub, failures)
    check("Q stub carries no schema and no masthead",
          "NewsArticle" not in q_stub and "masthead" not in q_stub,
          failures)
    q_full = B.render_story(q_plain, [q_plain], SETTINGS, NOW, q_aids)
    check("Q no-article story renders its full page",
          "NewsArticle" in q_full
          and f'<link rel="canonical" href="{B.story_url(q_plain)}">'
          in q_full, failures)
    q_sitemap, _q_news, _q_n1, _q_n2 = B.render_sitemaps(
        [q_art, q_plain], {"Science & Tech": 2}, NOW, q_aids)
    check("Q sitemap lists the shaped story once, at its article",
          q_sitemap.count(B.article_url(q_art)) == 1
          and B.story_url(q_art) not in q_sitemap, failures)
    check("Q sitemap lists the unshaped story at its story address",
          q_sitemap.count(B.story_url(q_plain)) == 1, failures)
    q_feed = B.render_feed([q_art, q_plain], q_aids)
    check("Q feed link and guid carry the canonical shape",
          f"<link>{B.article_url(q_art)}</link>" in q_feed
          and f'<guid isPermaLink="true">{B.article_url(q_art)}</guid>'
          in q_feed
          and f"<link>{B.story_url(q_plain)}</link>" in q_feed
          and B.story_url(q_art) not in q_feed, failures)
    q_article = B.render_article(q_art, [q_art], q_aids, SETTINGS, NOW)
    check("Q article page carries no road to its story address",
          f'/stories/{q_art["slug"]}/' not in q_article
          and '<a class="backlink" href="/">' in q_article, failures)

    # Case R: metadata and markup (traffic plan MOVE 4,
    # 2026-12-03).
    r_long = record(
        id=9070, slug="9070-fixture-meta", site_pick=True,
        summary=("First fixture sentence stands here in full. "
                 "Second fixture sentence also stands in full beside "
                 "the first one here. Third fixture sentence carries "
                 "the summary well past the band with more plain "
                 "words following on behind it in a row."))
    r_src = B.story_desc(r_long)
    r_meta = B.meta_desc(r_long)
    check("R long summary runs short at the last sentence end "
          "before the window",
          len(r_src) > B.META_DESC_MAX
          and r_meta == ("First fixture sentence stands here in "
                         "full. Second fixture sentence also "
                         "stands in full beside the first one "
                         "here.")
          and len(r_meta) < B.META_DESC_MIN
          and B.description_is_whole(r_meta), failures)
    check("R trim invents nothing and cuts at a sentence end",
          r_src.startswith(r_meta)
          and r_meta.endswith((".", "!", "?")), failures)
    r_sent = record(
        id=9071, slug="9071-fixture-meta-sentence", site_pick=True,
        summary=("A fixture opening clause runs on with plain words "
                 "filling the line until it nears the window edge "
                 "today. This sentence ends inside the window cleanly. "
                 "Then a long tail of further fixture words runs "
                 "well beyond the band so the trim must choose."))
    check("R sentence end inside the window is the cut",
          B.meta_desc(r_sent).endswith(
              "This sentence ends inside the window cleanly."),
          failures)
    r_short = record(id=9072, slug="9072-fixture-meta-short",
                     site_pick=True)
    check("R short summary's meta description stands whole",
          B.meta_desc(r_short) == B.story_desc(r_short), failures)
    # The spanning-word case (the cure of 2026-12-03, story
    # 140's shape; the trim conform of 2026-12-06): one long
    # hyphenated compound spans the whole window and no
    # sentence end stands inside it or before it, so no
    # sentence-end cut stands at all; the summary serves whole
    # and the standing is named in the run's report, and the
    # floor does not bind.
    r_span = record(
        id=9073, slug="9073-fixture-meta-span", site_pick=True,
        summary=("word " * 28
                 + "anti-money-laundering-oversight-committee "
                 "and more plain words follow on behind it."))
    r_span_src = B.story_desc(r_span)
    r_span_meta = B.meta_desc(r_span)
    check("R word spanning the window serves whole, no cut stands",
          len(r_span_src) > B.META_DESC_MAX
          and not B.band_boundary_stands(r_span_src)
          and not B.sentence_end_cut_stands(r_span_src)
          and r_span_meta == r_span_src, failures)
    check("R spanning-word standing runs over the ceiling, "
          "named not cut",
          len(r_span_meta) > B.META_DESC_MAX, failures)
    check("R ordinary long text holds a sentence end in the "
          "window",
          B.band_boundary_stands(B.story_desc(r_sent))
          and not B.band_boundary_stands(r_src), failures)
    # The served-measure case (the cure of 2026-12-03, on the
    # Search desk's full SEO pass; the trim conform of
    # 2026-12-06): apostrophes expand as served (each one reads
    # &#x27;, six characters), so a cut's measure is the served
    # form. This summary is one long sentence: no sentence end
    # stands at or under the ceiling, so no cut stands and the
    # summary serves whole, over the ceiling, named in the
    # run's report rather than cut mid-thought. (Case AB holds
    # the served-measure cut: a sentence end that stands inside
    # the window only as served.)
    r_esc = record(
        id=9075, slug="9075-fixture-meta-served", site_pick=True,
        summary=("The town's council took up the river's future "
                 "on Tuesday, and the hearing ran long: farmers, "
                 "mayors, and engineers each took a turn at the "
                 "microphone before the vote was called at last "
                 "in the evening session."))
    r_esc_src = B.story_desc(r_esc)
    r_esc_meta = B.meta_desc(r_esc)
    check("R one-sentence apostrophe summary serves whole, "
          "no cut stands",
          len(B.esc(r_esc_src)) > B.META_DESC_MAX
          and "'" in r_esc_meta
          and r_esc_meta == r_esc_src
          and not B.sentence_end_cut_stands(r_esc_src), failures)
    r_esc_page = B.render_story(r_esc, [r_esc], SETTINGS, NOW)
    r_esc_attr = re.search(
        r'<meta name="description" content="(.*?)">',
        r_esc_page, re.S)
    check("R story page's served description is the whole summary",
          r_esc_attr is not None
          and r_esc_attr.group(1) == B.esc(r_esc_src), failures)
    r_page = B.render_story(r_long, [r_long], SETTINGS, NOW)
    check("R story page meta description is the trimmed form",
          f'<meta name="description" content="{B.esc(r_meta)}">'
          in r_page, failures)
    check("R story page og:type is article",
          '<meta property="og:type" content="article">' in r_page,
          failures)
    r_schema = schema_of(r_page)
    check("R story schema description stays whole",
          r_schema.get("description") == r_src, failures)
    check("R story publisher carries url and logo",
          (r_schema.get("publisher") or {}).get("url")
          == B.PUBLISHER_URL
          and ((r_schema.get("publisher") or {}).get("logo") or {}
               ).get("url") == B.PUBLISHER_LOGO_URL, failures)
    r_article = B.render_article(r_long, [r_long], {9070},
                                 SETTINGS, NOW)
    check("R article page og:type is article",
          '<meta property="og:type" content="article">' in r_article,
          failures)
    check("R article meta description is the trimmed form",
          f'<meta name="description" content="{B.esc(r_meta)}">'
          in r_article, failures)
    ra_schema = schema_of(r_article)
    check("R article publisher carries url and logo",
          (ra_schema.get("publisher") or {}).get("url")
          == B.PUBLISHER_URL
          and ((ra_schema.get("publisher") or {}).get("logo") or {}
               ).get("url") == B.PUBLISHER_LOGO_URL, failures)
    # The feed date roads: a month-only published_date resolves
    # from created_at; a record no date can place resolves from
    # the ledger's admission standing.
    r_month = record(id=9073, slug="9073-fixture-month-only",
                     site_pick=True, published_date="2026-11",
                     created_at="2026-11-25T22:17:14.282Z",
                     fetched_at="2026-11-25T22:17:14.282Z")
    r_feed = B.render_feed([r_month], set())
    check("R month-only item is dated from its created_at",
          "<pubDate>Wed, 25 Nov 2026 22:17:14 +0000</pubDate>"
          in r_feed, failures)
    r_undated = record(id=9074, slug="9074-fixture-undated",
                       site_pick=True, published_date="",
                       created_at="", fetched_at="")
    r_feed2 = B.render_feed([r_undated], set(),
                            {"9074": "2026-11-25"})
    check("R undated item is dated from the ledger standing",
          "<pubDate>Wed, 25 Nov 2026 00:00:00 +0000</pubDate>"
          in r_feed2, failures)
    check("R feed date helper names the same roads",
          B.feed_pub_dt(r_month) is not None
          and B.feed_pub_dt(r_month).day == 25
          and B.feed_pub_dt(r_undated) is None
          and B.feed_pub_dt(r_undated, {"9074": "2026-11-25"}
                            ).day == 25, failures)

    # Case S: the first day card loads eager (Kali audit
    # second-wave item 5, 2026-12-03). The first card below the
    # day count line carries its image eager with high fetch
    # priority, so its reserved 3:2 slot stands filled before
    # the reader scrolls there; every other figure stays lazy,
    # the lead included, and the eager form carries no handler.
    s_lead = record(id=9080, slug="9080-fixture-day-lead",
                    site_pick=True, headline="Day lead fixture")
    s_first = record(id=9081, slug="9081-fixture-day-first",
                     site_pick=True, headline="First day fixture")
    s_second = record(id=9082, slug="9082-fixture-day-second",
                      site_pick=True, headline="Second day fixture")
    check("S eager feed figure carries eager and high priority",
          'loading="eager" fetchpriority="high">' in
          B.story_image_html(s_first, "feed", loading="eager")
          and "onerror" not in
          B.story_image_html(s_first, "feed", loading="eager"),
          failures)
    check("S default feed figure stays lazy with no priority",
          'loading="lazy">' in B.story_image_html(s_first, "feed")
          and "fetchpriority" not in
          B.story_image_html(s_first, "feed"), failures)
    s_idx = B.render_index([s_lead, s_first, s_second], SETTINGS,
                           NOW, day_arts=[s_lead, s_first, s_second],
                           day_total=12)
    check("S index carries exactly one eager image",
          s_idx.count('loading="eager" fetchpriority="high"') == 1,
          failures)
    s_day = s_idx.split(
        '<section aria-label="Today\'s stories">', 1)[1]
    s_day_imgs = re.findall(r'<img[^>]*>', s_day)
    check("S day section holds two card images",
          len(s_day_imgs) == 2, failures)
    check("S first day card image is the eager one",
          len(s_day_imgs) == 2
          and 'loading="eager" fetchpriority="high"'
          in s_day_imgs[0], failures)
    check("S second day card image stays lazy",
          len(s_day_imgs) == 2
          and 'loading="lazy">' in s_day_imgs[1], failures)
    check("S lead figure stays lazy under the eager rule",
          'loading="lazy">' in B.story_image_html(s_lead, "lead"),
          failures)

    # Case T: the visible date (cure, 2026-12-04). A post
    # carries its date on its face: in the kicker row at the
    # headline and as the metaline's last bit, on the standing
    # date basis (reader_date) -- a placeable published_date
    # where the record carries one, else created_at, never a
    # guessed day.
    t_pub = record(id=9090, slug="9090-fixture-dated",
                   published_date="2026-11-25",
                   created_at="2026-11-20T00:00:00Z")
    check("T published_date carries the reader date",
          B.reader_date(t_pub) == "Nov 25, 2026", failures)
    t_page = B.render_story(t_pub, [t_pub], SETTINGS, NOW)
    check("T story page date stands at the headline",
          '<span class="metaline">Nov 25, 2026</span>' in t_page,
          failures)
    check("T story page date stands in the metaline",
          ' \u00b7 Nov 25, 2026</p>' in t_page, failures)
    t_art_page = B.render_article(t_pub, [t_pub], {9090}, SETTINGS, NOW)
    check("T article page date stands at the headline",
          '<span class="metaline">Nov 25, 2026</span>' in t_art_page,
          failures)
    check("T article page date stands in the metaline",
          ' \u00b7 Nov 25, 2026</p>' in t_art_page, failures)
    t_card = B.card_html(t_pub, 0)
    check("T card date stands in the metaline",
          ' \u00b7 Nov 25, 2026</p>' in t_card, failures)
    # The fall-through: no published_date stands, so
    # created_at carries the date -- the fresh-admission shape
    # (the front page's lead story of 2026-12-04 carried no
    # published_date and stood dateless on every surface).
    t_fall = record(id=9091, slug="9091-fixture-fallthrough",
                    published_date=None,
                    created_at="2026-12-03T21:24:22.517Z")
    check("T fall-through reads created_at",
          B.reader_date(t_fall) == "Dec 3, 2026", failures)
    t_fall_page = B.render_story(t_fall, [t_fall], SETTINGS, NOW)
    check("T fall-through date stands on the story page",
          '<span class="metaline">Dec 3, 2026</span>' in t_fall_page
          and ' \u00b7 Dec 3, 2026</p>' in t_fall_page, failures)
    t_fall_card = B.card_html(t_fall, 0)
    check("T fall-through date stands on the card",
          ' \u00b7 Dec 3, 2026</p>' in t_fall_card, failures)
    # The month-only fall-through (story 83's road): a
    # published_date standing month-only cannot be placed in
    # time, so created_at carries the day; the month is never
    # dressed up into a guessed day, and the reader date
    # agrees with the feed's cascade on the same record.
    t_month = record(id=9092, slug="9092-fixture-month-only",
                     published_date="2026-11",
                     created_at="2026-11-25T22:17:14.282Z")
    check("T month-only published_date falls through to created_at",
          B.reader_date(t_month) == "Nov 25, 2026", failures)
    check("T reader date agrees with the feed cascade",
          B.feed_pub_dt(t_month) is not None
          and B.reader_date(t_month) == "Nov 25, 2026", failures)
    # The ledger last resort: where no record date can be
    # placed, the stored resolution main() leaves on the
    # record (resolved against the ledger's admission
    # standing) carries the date.
    t_ledger = record(id=9093, slug="9093-fixture-ledger-date",
                      published_date=None, created_at="",
                      reader_date="Dec 2, 2026")
    check("T stored ledger resolution stands",
          B.reader_date(t_ledger) == "Dec 2, 2026", failures)
    # The index lead carries the date at its headline too.
    t_idx = B.render_index([t_fall], SETTINGS, NOW)
    check("T index lead date stands at the headline",
          '<span class="metaline">Dec 3, 2026</span>' in t_idx,
          failures)
    check("T index lead date stands in the metaline",
          ' \u00b7 Dec 3, 2026</p>' in t_idx, failures)

    # Case U: the Today section and the light front page
    # (cures, 2026-12-05), as the header names them.
    u_today = NOW.astimezone(B.CT).strftime("%Y-%m-%d")
    u_lead = record(id=9101, slug="9101-fixture-u-lead", site_pick=True,
                    headline="U lead fixture", importance=10,
                    picked_date=None)
    u_day_blind = record(
        id=9102, slug="9102-fixture-u-day-blind", site_pick=True,
        headline="U day blind fixture", importance=9, is_blindspot=True,
        picked_date="2026-12-01",
        image_url="https://example.invalid/u-day-blind.jpg")
    u_day_fall = record(id=9107, slug="9107-fixture-u-day-fall",
                        site_pick=True, headline="U day fall fixture",
                        importance=4, picked_date=None)
    u_unadmitted = record(id=9110, slug="9110-fixture-u-unadmitted",
                          site_pick=True, headline="U unadmitted fixture",
                          importance=8, picked_date=u_today)
    u_ledger = {"stories": {
        "9101": {"story_published": u_today,
                 "story_basis": "admitted by cycle"},
        "9102": {"story_published": u_today,
                 "story_basis": "admitted by cycle"},
        "9107": {"story_published": u_today,
                 "story_basis": "admitted by cycle"},
        "9110": {"story_published": None, "story_basis": None},
    }}
    u_set = B.day_set_from_ledger(
        [u_lead, u_day_blind, u_day_fall, u_unadmitted],
        u_ledger, u_today)
    check("U day set stands on the ledger basis",
          [a["id"] for a in u_set] == [9101, 9102, 9107], failures)
    check("U unadmitted pick stands nowhere in the day set",
          9110 not in [a["id"] for a in u_set], failures)
    u_rail = [record(id=9103 + i, slug=f"{9103 + i}-fixture-u-rail",
                     site_pick=True, headline=f"U rail fixture {i}",
                     importance=8 - i)
              for i in range(4)]
    u_blind_old = record(id=9108, slug="9108-fixture-u-blind-old",
                         site_pick=True, headline="U blind old fixture",
                         importance=3, is_blindspot=True)
    u_fall_old = record(id=9109, slug="9109-fixture-u-fall-old",
                        site_pick=True, headline="U fall old fixture",
                        importance=2)
    u_all = [u_lead, u_day_blind] + u_rail + [u_day_fall,
             u_blind_old, u_fall_old]
    u_idx = B.render_index(u_all, SETTINGS, NOW,
                           day_arts=u_set, day_total=len(u_set))
    u_today_sec = '<section aria-label="Today\'s stories">'
    check("U today section stands", u_today_sec in u_idx, failures)
    check("U section order: lead, today, explainer, blind spot",
          -1 < u_idx.find('<section class="leadzone"')
          < u_idx.find(u_today_sec)
          < u_idx.find('class="tiers"')
          < u_idx.find('id="blind-spot"'), failures)
    u_day_text = u_idx.split(u_today_sec, 1)[1].split(
        "</section>", 1)[0]
    check("U day cards stand in the day's order",
          re.findall(r'<h3><a href="([^"]+)"', u_day_text)
          == ["/stories/9102-fixture-u-day-blind/",
              "/stories/9107-fixture-u-day-fall/"], failures)
    check("U count line names the whole day",
          "All 3 of today\u2019s picks stand here." in u_day_text,
          failures)
    u_blind_text = u_idx.split('id="blind-spot"', 1)[1].split(
        "</section>", 1)[0]
    check("U blind stream carries the older blind story only",
          "/stories/9108-fixture-u-blind-old/" in u_blind_text
          and "/stories/9102-fixture-u-day-blind/" not in u_blind_text
          and "/stories/9107-fixture-u-day-fall/" not in u_blind_text,
          failures)
    u_fall_text = u_idx.split(
        '<section aria-label="More stories">', 1)[1].split(
        "</section>", 1)[0]
    check("U fall carries the older story and no day story",
          "/stories/9109-fixture-u-fall-old/" in u_fall_text
          and "/stories/9107-fixture-u-day-fall/" not in u_fall_text,
          failures)
    check("U no full take on the home page",
          'class="take-feed"' not in u_idx
          and 'class="take-lead"' not in u_idx, failures)
    check("U no full check note on the home page",
          'class="receipt"' not in u_idx, failures)
    check("U no lane list on the home page",
          'class="lane-labels"' not in u_idx
          and 'class="bar"' not in u_idx, failures)
    check("U blindspot day card carries the one-line statement",
          "Blind spot \u2013 one lane only." in u_day_text, failures)
    check("U day card carries image, credit, and date",
          "<figcaption>Image: Fixture Source</figcaption>"
          in u_day_text
          and " \u00b7 Dec 1, 2026</p>" in u_day_text, failures)
    check("U full card keeps its take, check note, and lane list",
          'class="take-feed"' in B.card_html(u_fall_old, 0)
          and 'class="receipt"' in B.card_html(u_fall_old, 0)
          and 'class="lane-labels"' in B.card_html(u_fall_old, 0),
          failures)

    # Case V: the named catch-up (Will's ruling, 2026-12-05),
    # as the header names it.
    v_today = NOW.astimezone(B.CT).strftime("%Y-%m-%d")
    v_bench = [record(id=9201 + i, slug=f"{9201 + i}-fixture-v-bench",
                      site_pick=True, headline=f"V bench fixture {i}",
                      importance=10 - i, picked_date="2026-12-04",
                      image_url=img, image_credit="Wire Photographer",
                      image_alt="A fixture photograph for the bench record")
               for i in range(7)]
    v_incomplete = record(id=9209, slug="9209-fixture-v-incomplete",
                          site_pick=True, headline="V incomplete fixture",
                          importance=3, picked_date="2026-12-04",
                          summary="",
                          image_url=img, image_credit="Wire Photographer",
                          image_alt="A fixture photograph for the incomplete record")
    v_standing = record(id=9208, slug="9208-fixture-v-standing",
                        site_pick=True, headline="V standing fixture",
                        importance=2, picked_date="2026-12-01",
                        image_url=img, image_credit="Wire Photographer",
                        image_alt="A fixture photograph for the standing record")
    v_unpicked = record(id=9210, slug="9210-fixture-v-unpicked",
                        site_pick=False, headline="V unpicked fixture",
                        importance=1)
    v_picked = v_bench + [v_incomplete, v_standing]
    v_named = [a["id"] for a in v_bench] + [9209, 9208, 9210, 9999]
    v_ledger = {"road_start": None, "stories": {
        "9208": {"story_published": "2026-12-01",
                 "story_basis": "admitted by cycle",
                 "story_stretch": "daytime",
                 "pick_day": "2026-12-01",
                 "pick_day_basis": "record picked_date",
                 "article_published": None,
                 "article_basis": None},
    }}
    v_all_ids = {a["id"] for a in v_picked} | {9210}
    v_standing_set, v_article_ids, v_info = B.run_catch_up(
        v_picked, v_ledger, NOW, v_named, all_ids=v_all_ids)
    v_entries = v_ledger["stories"]
    v_admitted = [9201 + i for i in range(7)] + [9209]
    check("V named set larger than the governor admitted whole",
          sorted(v_info["admitted_story_ids"]) == sorted(v_admitted)
          and len(v_admitted) > B.CYCLE_GOVERNOR, failures)
    check("V every catch-up admission carries the catch-up basis",
          all(v_entries[str(i)]["story_basis"] == B.CATCH_UP_BASIS
              and v_entries[str(i)]["story_published"] == v_today
              for i in v_admitted), failures)
    check("V articles ride with the admitted stories",
          all(v_entries[str(i)]["article_published"] == v_today
              and v_entries[str(i)]["article_basis"].startswith(
                  B.CATCH_UP_BASIS)
              for i in range(9201, 9208)), failures)
    check("V incomplete record holds its article for the record",
          v_entries["9209"]["story_published"] == v_today
          and v_entries["9209"]["article_published"] is None
          and v_info["articles_held_for_record"] == [9209], failures)
    check("V standing named story takes its article completion",
          v_entries["9208"]["article_published"] == v_today
          and v_entries["9208"]["article_basis"] == (
              B.CATCH_UP_BASIS + ", catalogue completion")
          and v_entries["9208"]["story_basis"] == "admitted by cycle",
          failures)
    check("V named ids accounted on the face of the run",
          v_info["catch_up"]["named_ids"] == v_named
          and v_info["catch_up"]["already_standing_ids"] == [9208]
          and v_info["catch_up"]["not_admissible"] == [
              {"id": 9210, "reason": "not picked"},
              {"id": 9999, "reason": "not in the pull"}], failures)
    check("V catch-up counts stand apart from the cycle counts",
          v_info["day_catch_up_admissions"] == len(v_admitted)
          and v_info["day_story_admissions"] == 0, failures)
    v_day = B.day_set_from_ledger(v_standing_set, v_ledger, v_today)
    check("V catch-up admissions stand in the admission day's set",
          sorted(a["id"] for a in v_day) == sorted(v_admitted),
          failures)
    v_ledger2 = {"road_start": None, "stories": {}}
    _, _, v_cycle_info = B.run_admissions(v_picked, v_ledger2, NOW)
    check("V an unnamed run over the same bench stays capped",
          len(v_cycle_info["admitted_story_ids"]) <= B.CYCLE_GOVERNOR
          and len(v_cycle_info["admitted_story_ids"]) < len(v_admitted),
          failures)

    # Case W: the publish gate (Will's order, 2026-12-06,
    # GZ-2026-12-06-0038), as the header names it. Each record
    # below misses exactly one leg; the gate refuses each with
    # that leg named, and the complete record passes whole.
    w_kwargs = dict(site_pick=True, picked_date="2026-12-04",
                    image_url=img, image_credit="Wire Photographer",
                    image_alt="A fixture photograph for the gate record")
    w_no_image = record(id=9301, slug="9301-fixture-w-no-image",
                        site_pick=True, picked_date="2026-12-04")
    check("W record missing only the image is refused with the image leg named",
          B.publish_gate_missing(w_no_image) == ["image"]
          and not B.record_complete_for_article(w_no_image), failures)
    w_no_sources = record(id=9302, slug="9302-fixture-w-no-sources",
                          source_url="", **w_kwargs)
    check("W record missing only the sources is refused with the sources leg named",
          B.publish_gate_missing(w_no_sources) == ["sources"]
          and not B.record_complete_for_article(w_no_sources), failures)
    w_no_date = record(id=9303, slug="9303-fixture-w-no-date",
                       published_date="", created_at="", **w_kwargs)
    check("W record missing only the date is refused with the date leg named",
          B.publish_gate_missing(w_no_date) == ["date"]
          and not B.record_complete_for_article(w_no_date), failures)
    w_no_commentary = record(id=9304, slug="9304-fixture-w-no-commentary",
                             commentary="", **w_kwargs)
    check("W record missing only the commentary is refused with the commentary leg named",
          B.publish_gate_missing(w_no_commentary) == ["commentary"]
          and not B.record_complete_for_article(w_no_commentary), failures)
    w_complete = record(id=9305, slug="9305-fixture-w-complete", **w_kwargs)
    check("W complete record passes the publish gate whole",
          B.publish_gate_missing(w_complete) == []
          and B.record_complete_for_article(w_complete), failures)

    # Case X: the resizing step (Will's ruling, 2026-12-06:
    # "The images always need resizing"). Synthetic photographs
    # stand in memory and through a stubbed fetch, so no real
    # story and no network is touched: a wide source and a tall
    # source crop to both slots' exact sizes, a source already
    # at the head slot's aspect takes a straight resize, and a
    # source whose bytes are not an image (an HTML page standing
    # at an image address, story 174's shape) names its story
    # on the fallback road with no derivative standing.
    import io as _io
    import tempfile as _tempfile
    from PIL import Image as _PilImage

    def _png_bytes(w, h, color):
        buf = _io.BytesIO()
        _PilImage.new("RGB", (w, h), color).save(buf, "PNG")
        return buf.getvalue()

    x_wide = _PilImage.new("RGB", (2400, 1000), (30, 90, 160))
    check("X wide source crops to the card slot's exact size",
          B.fit_derivative(x_wide, B.DERIV_CARD_SIZE).size
          == B.DERIV_CARD_SIZE, failures)
    check("X wide source crops to the head slot's exact size",
          B.fit_derivative(x_wide, B.DERIV_HEAD_SIZE).size
          == B.DERIV_HEAD_SIZE, failures)
    x_tall = _PilImage.new("RGB", (800, 2000), (160, 90, 30))
    check("X tall source crops to the card slot's exact size",
          B.fit_derivative(x_tall, B.DERIV_CARD_SIZE).size
          == B.DERIV_CARD_SIZE, failures)
    check("X tall source crops to the head slot's exact size",
          B.fit_derivative(x_tall, B.DERIV_HEAD_SIZE).size
          == B.DERIV_HEAD_SIZE, failures)
    x_match = _PilImage.new("RGB", (1600, 900), (90, 160, 90))
    check("X matching source resizes straight to the head slot",
          B.fit_derivative(x_match, B.DERIV_HEAD_SIZE).size
          == B.DERIV_HEAD_SIZE, failures)
    check("X matching source still fits the card slot exactly",
          B.fit_derivative(x_match, B.DERIV_CARD_SIZE).size
          == B.DERIV_CARD_SIZE, failures)

    x_good = record(id=9401, slug="9401-fixture-x-good", site_pick=True,
                    image_url="https://example.invalid/wide.png",
                    image_credit="Wire Photographer",
                    image_alt="A wide fixture photograph")
    x_bad = record(id=9402, slug="9402-fixture-x-bad", site_pick=True,
                   image_url="https://example.invalid/not-an-image.webp",
                   image_credit="Wire Photographer",
                   image_alt="A fixture photograph that is not one")
    x_bytes = {
        "https://example.invalid/wide.png": _png_bytes(2400, 1000, (30, 90, 160)),
        "https://example.invalid/not-an-image.webp":
            b"<html><head><title>Not an image</title></head></html>",
    }
    saved_fetch = B._fetch_image_bytes
    B._fetch_image_bytes = lambda url: x_bytes[url]
    try:
        with _tempfile.TemporaryDirectory() as td:
            td = Path(td)
            x_produced, x_fallbacks = B.produce_derivatives(
                [x_good, x_bad], site_dir=td,
                manifest_path=td / "img-derivatives.json")
            x_card = td / B.derivative_rel(x_good, "card")
            x_head = td / B.derivative_rel(x_good, "head")
            check("X step produces derivatives for the pictured story",
                  x_produced == 1 and x_good.get("_deriv", {}).get("card")
                  == B.derivative_url(x_good, "card")
                  and x_card.exists() and x_head.exists(), failures)
            with _PilImage.open(x_card) as _im:
                x_card_size = _im.size
            with _PilImage.open(x_head) as _im:
                x_head_size = _im.size
            check("X produced derivatives stand at the slots' exact sizes",
                  x_card_size == B.DERIV_CARD_SIZE
                  and x_head_size == B.DERIV_HEAD_SIZE, failures)
            check("X unfetchable-named: the non-image source names its story on the fallback road",
                  x_fallbacks.get("9402", "").startswith(
                      "source bytes are not an image")
                  and not x_bad.get("_deriv"), failures)
            check("X slot sources read the derivatives in each slot",
                  B.slot_src(x_good, "feed")
                  == B.derivative_url(x_good, "card")
                  and B.slot_src(x_good, "lead")
                  == B.derivative_url(x_good, "head")
                  and B.share_image_url(x_good)
                  == B.derivative_url(x_good, "head"), failures)
            check("X fallback story renders its standing address",
                  B.slot_src(x_bad, "lead")
                  == B.effective_image_url(x_bad), failures)
    finally:
        B._fetch_image_bytes = saved_fetch

    # Case Y: the bench (rule, 2026-12-04), as the header
    # names it. The bench is the picked-and-unpublished set;
    # the counts stand at a run's start; the EMPTY BENCH
    # condition fires on exactly one condition, and the
    # day-complete case stands apart from it.
    y_today = NOW.astimezone(B.CT).strftime("%Y-%m-%d")
    y_pictured = dict(image_url=img, image_credit="Wire Photographer",
                      image_alt="A fixture photograph for the bench record")
    y_pool_pic = record(id=9501, slug="9501-fixture-y-pool-pictured",
                        site_pick=False, headline="Y pool pictured fixture",
                        importance=4, **y_pictured)
    y_pool_bare = record(id=9502, slug="9502-fixture-y-pool-bare",
                         site_pick=False, headline="Y pool bare fixture",
                         importance=3)
    y_standing = record(id=9503, slug="9503-fixture-y-standing",
                        site_pick=True, headline="Y standing fixture",
                        importance=2, picked_date="2026-12-01",
                        **y_pictured)
    y_ledger = {"road_start": None, "stories": {
        "9503": {"story_published": "2026-12-01",
                 "story_basis": "admitted by cycle",
                 "story_stretch": "daytime",
                 "pick_day": "2026-12-01",
                 "pick_day_basis": "record picked_date",
                 "article_published": "2026-12-01",
                 "article_basis": "admitted by cycle, riding with its story"},
    }}
    y_state = B.bench_state([y_pool_pic, y_pool_bare, y_standing],
                            [y_standing], y_ledger, y_today)
    check("Y empty bench fires on the one condition",
          y_state["bench_at_start"] == 0
          and y_state["pool_unpicked"] == 2
          and y_state["pool_unpicked_pictured"] == 1
          and y_state["day_admissions"] == 0
          and y_state["bench_empty"] is True
          and y_state["day_complete"] is False, failures)
    y_bench_rec = record(id=9504, slug="9504-fixture-y-bench",
                         site_pick=True, headline="Y bench fixture",
                         importance=6, picked_date="2026-12-04",
                         **y_pictured)
    y_state2 = B.bench_state(
        [y_pool_pic, y_pool_bare, y_standing, y_bench_rec],
        [y_standing, y_bench_rec], y_ledger, y_today)
    check("Y a picked unpublished record clears the condition",
          y_state2["bench_at_start"] == 1
          and y_state2["bench_at_start_ids"] == [9504]
          and y_state2["bench_empty"] is False, failures)
    y_state3 = B.bench_state([y_pool_bare, y_standing], [y_standing],
                             y_ledger, y_today)
    check("Y a pool with no pictured story never raises it",
          y_state3["bench_at_start"] == 0
          and y_state3["pool_unpicked"] == 1
          and y_state3["pool_unpicked_pictured"] == 0
          and y_state3["bench_empty"] is False, failures)
    # The day-complete case: the same bench and pool standing
    # as the first check (the bench at zero, a pictured story
    # waiting), told apart by the ledger alone -- the render
    # day already stands admitted at the day's allowance, so
    # the bench reads zero because the day is finished, and
    # no headline stands.
    y_done_stories = dict(y_ledger["stories"])
    for i in range(B.DAY_ALLOWANCE):
        y_done_stories[str(9600 + i)] = {
            "story_published": y_today,
            "story_basis": "admitted by cycle",
            "story_stretch": "daytime",
            "pick_day": y_today,
            "pick_day_basis": "record picked_date"}
    y_done_ledger = {"road_start": None, "stories": y_done_stories}
    y_state4 = B.bench_state([y_pool_pic, y_pool_bare, y_standing],
                             [y_standing], y_done_ledger, y_today)
    check("Y a day admitted whole reads day complete, not empty bench",
          y_state4["bench_at_start"] == 0
          and y_state4["pool_unpicked"] == 2
          and y_state4["pool_unpicked_pictured"] == 1
          and y_state4["day_admissions"] == B.DAY_ALLOWANCE
          and y_state4["day_complete"] is True
          and y_state4["bench_empty"] is False, failures)
    y_ledger_run = {"road_start": None, "stories": {}}
    _, _, y_info = B.run_admissions([y_bench_rec], y_ledger_run, NOW,
                                    bench=y_state2)
    check("Y bench counts ride the cycle report",
          y_info["bench"]["bench_at_start"] == 1
          and y_info["bench"]["pool_unpicked"] == 2
          and y_info["admitted_story_ids"] == [9504], failures)

    # Case Z: the fast road (Will's order, 2026-12-06,
    # GZ-2026-12-06-0067), as the header names it. One story,
    # out of cycle: the trigger judged from the record, the
    # publish gate whole before the publish, and every refusal
    # named on the face of the run's fast block.
    z_today = NOW.astimezone(B.CT).strftime("%Y-%m-%d")
    z_img = dict(image_url=img, image_credit="Ground Photographer",
                 image_alt="A fixture photograph for the fast record")
    z_ok = record(id=9701, slug="9701-fixture-z-fast",
                  site_pick=True, headline="Z fast fixture",
                  source_type="local",
                  source_name="Fixture Local Desk",
                  importance=9, picked_date="2026-12-06", **z_img)
    z_gate = record(id=9702, slug="9702-fixture-z-gate",
                    site_pick=True, headline="Z gate fixture",
                    source_type="local",
                    source_name="Fixture Local Desk",
                    importance=9, picked_date="2026-12-06",
                    commentary="", **z_img)
    z_low = record(id=9703, slug="9703-fixture-z-low",
                   site_pick=True, headline="Z low fixture",
                   source_type="local",
                   source_name="Fixture Local Desk",
                   importance=7, picked_date="2026-12-06", **z_img)
    z_outlet = record(id=9704, slug="9704-fixture-z-outlet",
                      site_pick=True, headline="Z outlet fixture",
                      source_type="outlet",
                      source_name="Fixture Wire Roundup",
                      importance=10, picked_date="2026-12-06",
                      **z_img)
    z_picked = [z_ok, z_gate, z_low, z_outlet]
    z_all_ids = {a["id"] for a in z_picked} | {9706}

    z_ledger = {"road_start": None, "stories": {}}
    z_standing, z_article_ids, z_info = B.run_fast(
        z_picked, z_ledger, NOW, 9701, all_ids=z_all_ids)
    z_entries = z_ledger["stories"]
    check("Z qualifying record publishes through the fast road",
          z_info["fast"] == {"named_id": 9701, "admitted": True,
                             "already_standing": False,
                             "refused": None,
                             "template_commentary": False}
          and z_info["admitted_story_ids"] == [9701]
          and z_entries["9701"]["story_published"] == z_today
          and z_entries["9701"]["story_basis"] == B.FAST_BASIS
          and z_entries["9701"]["article_published"] == z_today
          and z_entries["9701"]["article_basis"].startswith(
              B.FAST_BASIS)
          and [a["id"] for a in z_standing] == [9701]
          and z_article_ids == {9701}, failures)
    check("Z fast admissions count apart from the cycle count",
          z_info["day_fast_admissions"] == 1
          and z_info["day_story_admissions"] == 0, failures)
    check("Z nothing else in the run's set moves",
          all(z_entries[str(i)]["story_published"] is None
              for i in (9702, 9703, 9704)), failures)

    z_ledger_g = {"road_start": None, "stories": {}}
    _, _, z_info_g = B.run_fast(
        z_picked, z_ledger_g, NOW, 9702, all_ids=z_all_ids)
    check("Z a record missing a gate leg is refused with the leg named",
          z_info_g["fast"]["admitted"] is False
          and z_info_g["fast"]["refused"]["missing"] == ["commentary"]
          and z_ledger_g["stories"]["9702"]["story_published"] is None
          and z_ledger_g["stories"]["9702"]["article_published"]
          is None, failures)

    z_ledger_l = {"road_start": None, "stories": {}}
    _, _, z_info_l = B.run_fast(
        z_picked, z_ledger_l, NOW, 9703, all_ids=z_all_ids)
    check("Z a record below the importance floor is refused on its standing",
          z_info_l["fast"]["admitted"] is False
          and "importance 7" in z_info_l["fast"]["refused"]["reason"]
          and z_ledger_l["stories"]["9703"]["story_published"]
          is None, failures)

    z_ledger_o = {"road_start": None, "stories": {}}
    _, _, z_info_o = B.run_fast(
        z_picked, z_ledger_o, NOW, 9704, all_ids=z_all_ids)
    check("Z an outlet outside the independent outlets of record is refused on its source",
          z_info_o["fast"]["admitted"] is False
          and "independent" in z_info_o["fast"]["refused"]["reason"]
          and z_ledger_o["stories"]["9704"]["story_published"]
          is None, failures)

    z_listed = record(id=9705, slug="9705-fixture-z-listed",
                      site_pick=True, headline="Z listed fixture",
                      source_type="outlet", source_name="ProPublica",
                      importance=8, picked_date="2026-12-06",
                      **z_img)
    check("Z an outlet among the independent outlets of record qualifies",
          B.fast_qualification(z_listed) == (True, ""), failures)

    z_ledger_n = {"road_start": None, "stories": {}}
    _, _, z_info_n = B.run_fast(
        z_picked, z_ledger_n, NOW, 9706, all_ids=z_all_ids)
    _, _, z_info_x = B.run_fast(
        z_picked, {"road_start": None, "stories": {}}, NOW, 9999,
        all_ids=z_all_ids)
    check("Z named ids outside the picked set are admitted never and named",
          z_info_n["fast"]["refused"]["reason"] == "not picked"
          and z_info_x["fast"]["refused"]["reason"]
          == "not in the pull", failures)

    # Case AA: the record-cure overlay and the served string
    # (order GZ-2026-12-07-0012, 2026-12-06).
    aa_desc = ("A supplied description stands whole on the page, "
               "written at band length for this fixture story.")
    aa_rec = record(id=9710, slug="9710-fixture-cure",
                    site_pick=True, image_url=img,
                    image_credit="Wire Photographer",
                    image_alt="A flooded street in the town center",
                    published_date="2026-11",
                    headline="Record headline stands here",
                    meta_description="A stored text that the "
                    "overlay supersedes.")
    saved_cures = B._CURES
    B._CURES = {"9710": {
        "meta_description": aa_desc,
        "published_date": "2026-11-17",
        "headline": "Cured headline stands here",
        "source": "Fixture entry."}}
    try:
        check("AA overlay description is the served description",
              B.meta_desc(aa_rec) == aa_desc, failures)
        check("AA overlay date completes the bare month",
              B.pub_value(aa_rec) == "2026-11-17", failures)
        check("AA overlay headline is the served headline",
              B.headline_of(aa_rec) == "Cured headline stands here",
              failures)
        aa_page = B.render_story(aa_rec, [aa_rec], SETTINGS, NOW)
        check("AA story page head carries the overlay description whole",
              f'<meta name="description" content="{B.esc(aa_desc)}">'
              in aa_page
              and f'<meta property="og:description" '
              f'content="{B.esc(aa_desc)}">' in aa_page
              and f'<meta name="twitter:description" '
              f'content="{B.esc(aa_desc)}">' in aa_page, failures)
        check("AA story page schema carries the completed date",
              schema_of(aa_page).get("datePublished") == "2026-11-17",
              failures)
        check("AA story page carries the cured headline standing",
              "<h1>Cured headline stands here</h1>" in aa_page
              and "<title>Cured headline stands here \u00b7 "
              "Unhidden News</title>" in aa_page
              and schema_of(aa_page).get("headline")
              == "Cured headline stands here", failures)
        check("AA record headline stands nowhere on the story page",
              "Record headline stands here" not in aa_page, failures)
    finally:
        B._CURES = saved_cures
    check("AA no overlay entry serves the stored fields unchanged",
          B.meta_desc(aa_rec)
          == "A stored text that the overlay supersedes."
          and B.pub_value(aa_rec) == "2026-11"
          and B.headline_of(aa_rec) == "Record headline stands here",
          failures)

    # AA: the hub share image, on all three hub forms.
    aa_h1 = record(id=9711, slug="9711-fixture-hub", site_pick=True)
    aa_hubs = (
        ("hub", B.render_hub("Science & Tech", [aa_h1], [aa_h1],
                             SETTINGS, NOW)),
        ("good-news", B.render_good_news([aa_h1], [aa_h1],
                                         SETTINGS, NOW)),
        ("blindspots", B.render_blindspots([aa_h1], [aa_h1],
                                           SETTINGS, NOW)),
    )
    for aa_name, aa_hub_page in aa_hubs:
        check(f"AA {aa_name} page carries the front card as its "
              "share image",
              f'<meta property="og:image" '
              f'content="{B.FRONT_CARD_URL}">' in aa_hub_page
              and f'<meta name="twitter:image" '
              f'content="{B.FRONT_CARD_URL}">' in aa_hub_page,
              failures)

    # AA: the under-band naming, in its standings.
    aa_span = record(
        id=9712, slug="9712-fixture-span", site_pick=True,
        summary=("word " * 28
                 + "anti-money-laundering-oversight-committee "
                 "and more plain words follow on behind it."))
    aa_span_len = len(B.esc(B.meta_desc(aa_span)))
    check("AA spanning-word summary serves whole and takes no "
          "under-band entry",
          B.meta_desc(aa_span) == B.story_desc(aa_span)
          and aa_span_len > B.META_DESC_MAX
          and B.under_band_entry(aa_span, aa_span_len) is None
          and not B.sentence_end_cut_stands(
              B.story_desc(aa_span)), failures)
    aa_stored = record(id=9713, slug="9713-fixture-stored-short",
                       site_pick=True,
                       meta_description="A short stored text.")
    aa_stored_entry = B.under_band_entry(
        aa_stored, len(B.esc(B.meta_desc(aa_stored))))
    check("AA description of record under the floor is named "
          "and unexcused",
          aa_stored_entry is not None
          and aa_stored_entry["excused"] is False, failures)
    aa_long = record(
        id=9714, slug="9714-fixture-long", site_pick=True,
        summary=("First fixture sentence stands here in full. "
                 "Second fixture sentence also stands in full beside "
                 "the first one here. Third fixture sentence carries "
                 "the summary well past the band with more plain "
                 "words following on behind it in a row."))
    check("AA summary road under the floor with a sentence "
          "end in the window stands unexcused",
          B.under_band_entry(r_sent, 139)["excused"] is False,
          failures)
    check("AA run-short summary road standing is named under "
          "the band and excused",
          B.under_band_entry(
              aa_long, len(B.esc(B.meta_desc(aa_long))))
          == {"id": 9714, "served_length": 114,
              "excused": True}, failures)
    check("AA in-band description takes no under-band entry",
          B.under_band_entry(
              r_sent, len(B.esc(B.meta_desc(r_sent)))) is None,
          failures)

    # AA: the wholeness test's two shapes.
    check("AA a description ending a sentence is whole",
          B.description_is_whole(B.meta_desc(r_sent)) is True,
          failures)
    check("AA a description cut mid-thought is not whole",
          B.description_is_whole(
              "First fixture sentence stands here in full. "
              "Second fixture sentence also stands") is False,
          failures)

    # AA: the self-hosted fonts, in the CSS and on the page.
    check("AA no Google Fonts host stands in the CSS or a "
          "rendered page",
          "fonts.googleapis.com" not in B.CSS
          and "fonts.gstatic.com" not in B.CSS
          and "fonts.googleapis.com" not in aa_page
          and "fonts.gstatic.com" not in aa_page, failures)
    check("AA the CSS declares both families from the site's "
          "own assets",
          "@font-face" in B.CSS
          and "font-family:'Playfair Display'" in B.CSS
          and "font-family:'Inter'" in B.CSS
          and "url(/assets/fonts/inter-latin.woff2)" in B.CSS
          and "url(/assets/fonts/playfair-display-latin.woff2)"
          in B.CSS, failures)

    # Case AB: the trim conform (2026-12-06, under the pool
    # reconciliation, order GZ-2026-12-07-0012): the summary
    # trim cuts at sentence ends only.
    ab_win = record(
        id=9720, slug="9720-fixture-trim-window", site_pick=True,
        summary=("The mayor's office released the audit on "
                 "Monday, and the council's members read the "
                 "findings in silence for a long while. The audit "
                 "names contracts. More reaction followed from "
                 "the unions and the chamber before the day was "
                 "out across the city."))
    check("AB sentence end inside the window as served is the "
          "cut",
          B.meta_desc(ab_win) == (
              "The mayor's office released the audit on Monday, "
              "and the council's members read the findings in "
              "silence for a long while. The audit names "
              "contracts.")
          and len(B.esc(B.meta_desc(ab_win))) == 158
          and len(B.meta_desc(ab_win)) < B.META_DESC_MIN
          and B.description_is_whole(B.meta_desc(ab_win)),
          failures)
    ab_short = record(
        id=9721, slug="9721-fixture-trim-short", site_pick=True,
        summary=("The ferry stopped running in November. Since "
                 "then the island schoolchildren have ridden the "
                 "early bus around the bay road through the marsh "
                 "towns and over the causeway in the dark every "
                 "single school morning without missing a day of "
                 "classes at all this winter"))
    check("AB no sentence end inside the window runs short "
          "from the last one before it",
          B.meta_desc(ab_short)
          == "The ferry stopped running in November."
          and len(B.esc(B.meta_desc(ab_short))) < B.META_DESC_MIN
          and B.description_is_whole(B.meta_desc(ab_short)),
          failures)
    ab_nosent = record(
        id=9722, slug="9722-fixture-trim-nosent", site_pick=True,
        summary=("Crews worked through the night to clear the "
                 "pass while the snow kept falling over the ridge "
                 "and the plows ran in pairs down the valley road "
                 "toward the town and the river beyond the mill"))
    check("AB summary with no sentence end serves whole, "
          "named not cut",
          B.meta_desc(ab_nosent) == B.story_desc(ab_nosent)
          and len(B.esc(B.meta_desc(ab_nosent))) > B.META_DESC_MAX
          and not B.sentence_end_cut_stands(
              B.story_desc(ab_nosent)), failures)
    ab_rec = record(
        id=9723, slug="9723-fixture-trim-record", site_pick=True,
        summary="A short fixture summary.",
        meta_description=("A stored description of record that "
                          "runs well past the band with plain "
                          "words following on behind it in a row "
                          "until it stands far beyond the ceiling "
                          "set for the band today."))
    check("AB description of record serves uncut past the "
          "ceiling",
          B.meta_desc(ab_rec) == (
              "A stored description of record that runs well "
              "past the band with plain words following on "
              "behind it in a row until it stands far beyond "
              "the ceiling set for the band today.")
          and len(B.esc(B.meta_desc(ab_rec))) > B.META_DESC_MAX,
          failures)

    # Case AC: the template commentary (Will's ruling,
    # 2026-12-06): the refresh road's stamp counts as no
    # commentary at the gate. The stamped text below is built
    # from the template's own sentences, as they stand on the
    # pulled records.
    ac_template = (
        "Start with what the story itself shows \u2014 The court "
        "filed the order on Monday. It reached this page through "
        "a local record in the Western group, while Asian "
        "outlets, Russian state outlets, Middle Eastern & "
        "Turkish outlets, African outlets, Latin American "
        "outlets, Global South outlets, Witness / firsthand "
        "sources, Outlet write-ups had not picked it up in our "
        "feed. Funny how that works on the Courts & Filings "
        "beat: a story can be real, documented, and still "
        "invisible to most readers because it lives in one lane. "
        "It carries a Proven mark from the earlier feed \u2014 the "
        "receipt is at the source link, which is more than most "
        "headlines offer. (This take was written from the "
        "story's coverage picture; stories added on refresh "
        "carry a take written from the full check.)")
    ac_kwargs = dict(site_pick=True, picked_date="2026-12-04",
                     image_url=img,
                     image_credit="Wire Photographer",
                     image_alt="A fixture photograph for the "
                               "template record")
    ac_stamped = record(id=9730, slug="9730-fixture-ac-stamped",
                        commentary=ac_template, **ac_kwargs)
    check("AC template commentary is named as template",
          B.template_commentary(ac_stamped)
          and not B.commentary_stands(ac_stamped), failures)
    check("AC template record is refused with the commentary "
          "leg named",
          B.publish_gate_missing(ac_stamped) == ["commentary"]
          and not B.record_complete_for_article(ac_stamped),
          failures)
    ac_note_only = record(
        id=9731, slug="9731-fixture-ac-note-only",
        commentary=("A real take on the filings. (This take was "
                    "written from the story's coverage picture; "
                    "stories added on refresh carry a take written "
                    "from the full check.)"), **ac_kwargs)
    check("AC the closing note alone trips the match",
          B.template_commentary(ac_note_only)
          and B.publish_gate_missing(ac_note_only)
          == ["commentary"], failures)
    ac_real = record(id=9732, slug="9732-fixture-ac-real",
                     commentary=("The receipts line up and the "
                                 "money trail is the story; who "
                                 "answers for it is the open "
                                 "question."), **ac_kwargs)
    check("AC a real Take passes the commentary leg whole",
          not B.template_commentary(ac_real)
          and B.commentary_stands(ac_real)
          and B.publish_gate_missing(ac_real) == [], failures)
    ac_echo = record(
        id=9733, slug="9733-fixture-ac-echo",
        commentary=("The filing matters because the money is "
                    "public. Funny how that works on the Courts "
                    "& Filings beat: a story can be real, "
                    "documented, and still invisible to most "
                    "readers because it lives in one lane."),
        **ac_kwargs)
    check("AC one echoed boilerplate line alone does not trip "
          "the match",
          not B.template_commentary(ac_echo)
          and B.publish_gate_missing(ac_echo) == [], failures)
    ac_empty = record(id=9734, slug="9734-fixture-ac-empty",
                      commentary="", **ac_kwargs)
    check("AC an empty commentary fails the leg as before",
          not B.template_commentary(ac_empty)
          and B.publish_gate_missing(ac_empty) == ["commentary"],
          failures)

    # Case AD: the follow block (order GZ-2026-12-07-0039,
    # 2026-12-07). The block renders from the one standing
    # SOCIAL_PROFILES set through footer_html, carries exactly the
    # verified profiles, and never carries a held or gated host.
    # Reddit and Rumble left the held list on Will's order of
    # 2026-12-10, when both joined SOCIAL_PROFILES on the News
    # Anchor desk's confirmed set of record.
    ad_footer = B.footer_html(False)
    check("AD the footer carries the follow block",
          '<div class="follow">' in ad_footer
          and "Follow Unhidden News" in ad_footer, failures)
    check("AD every verified profile stands linked in the block",
          all('<a href="%s">%s</a>' % (B.esc(url), B.esc(name))
              in ad_footer
              for name, url in B.SOCIAL_PROFILES), failures)
    ad_block = ad_footer.split('<div class="follow">', 1)[1].split(
        '<footer class="site">', 1)[0]
    ad_hrefs = re.findall(r'href="([^"]+)"', ad_block)
    check("AD every link in the block stands in the verified set",
          bool(ad_hrefs)
          and all(h in {url for _n, url in B.SOCIAL_PROFILES}
                  for h in ad_hrefs), failures)
    check("AD no held or gated host stands in the block",
          not any(host in ad_block for host in (
              "threads", "tiktok",
              "linkedin", "tumblr", "pinterest", "discord")),
          failures)

    print(json.dumps({"fixture_failures": failures}))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
