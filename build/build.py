#!/usr/bin/env python3
"""Unhidden News website build (ground-up site for news.followyourwill.com).

Renders a plain HTML/CSS/JS news site from the Unhidden News article
records, in one pass:

  index.html                    the feed: masthead, lead zone with its
                                rail, the Today section, the tier
                                explainer, the Blind Spot and The Fall
                                sections, the Good News band, the
                                measure section, and the footer
  stories/<id>-<slug>/          one page per story, URL stable by registry
  beats/<beat-slug>/            a hub page per beat (four beats)
  good-news/                    the Good News section front (fifth beat)
  feed.xml                      RSS feed of the latest stories
  sitemap.xml                   every page, lastmod from the records
  news-sitemap.xml              stories from the last two days, news format
  robots.txt                    allow all, names both sitemaps
  stories.json                  the dataset this render stands on
  slug-registry.json            id -> URL slug, kept across every run

Both sitemaps generate inside this same render pass from the same
dataset the pages render from, so a sitemap can never disagree with
the story set the site serves.

Presentation conform (2026-12-03): the render carries the Unhidden
News Space's presentation as the Space stands at v14 and after (its
client source is the read of record): the Vulcan palette whole, in
light and dark; Playfair Display and Inter; the ink masthead; the
sticky section nav; the text filter line; the lead zone with its
rail; the StoryItem anatomy; the image_url rendering under items
I1 to I8 of build/CONFORM-2026-12-03.md. See that file for the item
list, the named mappings that stand (M23 to M27), and the comfort
items C1 to C6.

State the build keeps and never resets:
  slug-registry.json (site root)   the first slug an id receives is the
                                   slug the id keeps on every later run
  publish-ledger.json (site root)  the admission record: each picked
                                   story's pick day (the record's own
                                   picked_date), the day its story page
                                   first stood, and the day its article
                                   page first stood. The ledger is the
                                   cadence's memory; a cycle reads it,
                                   admits against it, and writes back
                                   only what the cycle itself admitted.
  build/settings.json              build flags; SIGNUP_OPEN (default
                                   false) gates the email signup form

The expansion (2026-12-03): every admitted story also carries an
article page at /articles/<id>-<slug>/, the fuller telling built from
the same record (the article standard), woven both ways with its
story page, its beat hub, and its related set in the same one-pass
regeneration. Publishing runs on the ruled cadence: twelve story
admissions a day (America/Chicago) counted by story on the ledger,
the article riding with its story as the same publish where the
record is complete for the article standard and holding, named, where
it is not; the weighted rhythm spaces the twelve across the day (two
on the overnight cycle, ten across the daytime cycles, each cycle
admitting its even share of its stretch's remaining allowance), with
five admissions as the outer ceiling on any one cycle. The cap is a
ceiling, not a quota. Correction note: the day's cap stood at ten
(two overnight, eight daytime) under the ruling's earlier form of
2026-12-03; Will's word of the same day (Kali's read: twelve a day is
fine for Google, ten at day and two at night) moved the cap to
twelve, and the ten governs nothing here from that word on.

The image standing (Will's order, 2026-12-03): every story page and
every article page carries an image, and that image is the page's
link thumbnail (og:image, twitter:image, and the schema image field,
one value in all three). The image stands by one of three roads, in
this order: the record's own image where the record carries one with
a credit that can be named (the standing I1 to I8 contract); a real
image recovered from the story's own source in the Road A pass,
carried in build/source-images.json (the overlay: pipeline state,
never a record edit; the Space record stands exactly as it stands);
and, where no real image stands, the site's own branded card,
generated inside the render at assets/cards/card-<id>.png (the ring
mark of record, the wordmark, and the story's own headline, credited
"Image: Unhidden News" so no reader mistakes it for a sourced
photograph). The front page's thumbnail is the standing branded card
at assets/cards/front.png. The census asserts the whole shape: every
standing story and article pictured, the three thumbnail fields
matching the rendered image on every such page, and the front page
carrying its card.

The signup form is a switchable piece, closed by default under the
Email desk's gate (one list, one record: the Space's store is the only
consent record, the site form is a collection tray only). With
SIGNUP_OPEN off, no form, no dead control, and no signup wording
stands on any page. Flip the flag in build/settings.json and re-run
this build to open the form once the gate passes; no redesign, no
hand edit. See build/RUNBOOK.md for the pipeline conditions the
ruling binds (tray addresses, sync, the read-back test, and the
no-API road).

Re-run the whole build any time with:
  python3 build/build.py
from the site folder. See build/RUNBOOK.md for the pull step that
feeds build/input/ and for the state files a fresh build folder must
carry forward.
"""

import hashlib
import html
import json
import math
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

BASE_URL = "https://news.followyourwill.com"
# The publisher standing in the article JSON-LD (traffic plan
# MOVE 4, 2026-12-03): the Organization carries its own url and
# a logo ImageObject naming the site's logo file, written by the
# build beside the favicon it ships. The image the logo file
# carries is the logo of record below (Will's uploaded gold bolt
# on a black field, order GZ-2026-12-06-0070), generated from
# the hash-verified master; MOVE 4's first standing, the ring
# mark scaled to the slot, stands as history.
PUBLISHER_URL = BASE_URL + "/"
PUBLISHER_LOGO_URL = BASE_URL + "/assets/logo.png"
SITE_DIR = Path(__file__).resolve().parent.parent
BUILD_DIR = SITE_DIR / "build"
INPUT_DIR = BUILD_DIR / "input"
SETTINGS_PATH = BUILD_DIR / "settings.json"
REGISTRY_PATH = SITE_DIR / "slug-registry.json"
LEDGER_PATH = SITE_DIR / "publish-ledger.json"
# The favicon (audit item 8, 2026-12-03): the ring mark of record,
# T1-icon-site-transparent-v1.png, verified by its hash before it
# ships; the build copies the verified file to /favicon.ico in the
# site package and the census fails the run where the file of record
# cannot be verified, so no unverified mark ever ships.
# Repo copies of the mark and fonts (2026-12-06) let the build run on
# a machine that is not Muse's, such as the repo's own timer jobs. The
# home-folder file wins where it exists; the repo copy is checked by
# the same hash.
BRAND_DIR = BUILD_DIR / "brand"


def _first_existing(*paths):
    for candidate in paths:
        if Path(candidate).exists():
            return Path(candidate)
    return Path(paths[0])


FAVICON_SOURCE = _first_existing(
    Path("~/workspace/goals/ai-agent-agency/hidden_files/creative-artist/"
         "proof/arm-b/T1-icon-site-transparent-v1.png").expanduser(),
    BRAND_DIR / "T1-icon-site-transparent-v1.png")
FAVICON_SHA256 = (
    "9646d79d55fe3ee1deddd22114581696852fb69752683d9e45074a3c1f096c4d")
# The news favicon: a genuine multi-size ICO (16, 32, 48, 96,
# 144) built from the logo of record below, kept in the repo and
# verified by its hash the same way as every mark the build
# ships; the build copies the verified file to /favicon.ico in
# the site package. The 96 and 144 entries joined the set under
# order GZ-2026-12-07-0024 (Will: "No favicon on Google"), so
# the set carries sizes past the floor of Google's multiple-of-
# 48 rule. The 2026-12-05 standing (Will's gold bolt glyph as a
# PNG shipped under the .ico name) stands as history.
NEWS_FAVICON_SOURCE = BUILD_DIR / "favicon-source.ico"
NEWS_FAVICON_SHA256 = (
    "c2692eaa32010ea2210767701da0b5ca4c1d9539a806296b2c0bcb6ca88fe6df")
# The logo of record (Will's order, 2026-12-06,
# GZ-2026-12-06-0070): the image Will uploaded himself, a gold
# lightning bolt on a black field, filed in the repo at
# assets/logo-master.png with its bytes unchanged. The build
# verifies the master by its hash, then writes the publisher
# logo at /assets/logo.png from it: the square crop below (the
# bolt centered on its black field, a crop and a scale of the
# master only, never a redraw). The crop box is stated against
# the verified master, so it can only ever be applied to this
# image. The ring mark above stays the mark of record for the
# branded cards only.
LOGO_MASTER_PATH = SITE_DIR / "assets" / "logo-master.png"
LOGO_MASTER_SHA256 = (
    "e3eff0e978ad081c143247c9eeb87e6c15945c7bc04db5257d04417dd2e83cb5")
LOGO_CROP_BOX = (4, 33, 194, 223)
# The image standing (Will's order, 2026-12-03). Road A recoveries
# stand in build/source-images.json, an overlay the build consults
# when the record itself carries no renderable image: pipeline
# state in the same class as the settings file, never a record
# edit. Road B branded cards generate into assets/cards/ inside the
# render, drawn with the site's standing type from the local font
# files of record (Playfair Display for the wordmark and headline,
# Inter for the tagline), so a card renders identically on every
# run and every machine that carries the fonts.
OVERLAY_PATH = BUILD_DIR / "source-images.json"
# The source-link standing notes (Kali audit medium item 1,
# 2026-12-03): where a story's source address stands on the record
# but does not open (the host refuses the request), the receipt
# line names that standing in plain words beside the link. The
# notes stand in build/source-link-notes.json, an overlay in the
# same class as the image overlay: pipeline state, read fresh on
# first use, never a record edit, and an entry moves a receipt
# line only where the entry's source_url matches the record's
# source_url exactly. The pass is recorded in
# build/source-link-notes.md.
LINK_NOTES_PATH = BUILD_DIR / "source-link-notes.json"
# The record cures (order GZ-2026-12-07-0012, 2026-12-06): the
# Space record offers no action that writes a supplied text
# field onto a standing story, so a supplied field lands in
# build/source-cures.json instead, an overlay in the same
# family as the two above: pipeline state the build consults,
# never a record edit, and the record itself is never edited
# from this desk. One entry per story, keyed by the story's
# id, carrying the field values it cures (meta_description,
# published_date, headline, summary) with the value's source named on
# the entry. The builder consults the overlay ahead of the
# record's own fields for those fields at serve time and at census
# time, so the served, the stored for census, and the
# measured stay one string. The road and its standing entries
# are recorded in build/source-cures.md.
CURES_PATH = BUILD_DIR / "source-cures.json"
# The page-cure table (2026-12-31, the 19:12 SEO check cure):
# description wordings for standing pages whose records load
# from no input slice, keyed by story id in the record-cure
# overlay's standing shape (meta_description with its source
# named). The overlay road only reaches loaded records, so
# these wordings land on the standing page files themselves
# through the conform step below.
PAGE_CURES_PATH = BUILD_DIR / "page-cures.json"
CARDS_REL = "assets/cards"
# Image resizing (Will's ruling, 2026-12-06: "The images always
# need resizing."): every photograph placed on the site is
# resized to fit its slot as a standing build step. The card
# slot stands at 3:2 and the lead and article head slot at 16:9
# (the standing CSS geometry below); the step produces one
# derivative per slot per photograph under assets/img, and the
# pages reference the derivative in each slot. The manifest is
# build state in the overlay's class: it records the source
# address each derivative was made from, so a later run reuses
# a derivative whose source stands unchanged and remakes only
# what moved.
DERIV_REL = "assets/img"
DERIV_CARD_SIZE = (900, 600)     # the 3:2 card slot
DERIV_HEAD_SIZE = (1280, 720)    # the 16:9 lead and article head slot
DERIV_MANIFEST_PATH = BUILD_DIR / "img-derivatives.json"
CARD_CREDIT = "Unhidden News"
FRONT_CARD_URL = BASE_URL + "/" + CARDS_REL + "/front.png"
CARD_W, CARD_H = 1200, 630
CARD_BG = (18, 18, 18)          # the masthead ink, #121212
CARD_GOLD = (168, 124, 20)      # the standing accent, #a87c14
CARD_WHITE = (255, 255, 255)
CARD_DIM = (247, 247, 244)      # the standing band white, #f7f7f4
FONT_PLAYFAIR = _first_existing(
    Path("~/.fonts/PlayfairDisplay-Variable.ttf").expanduser(),
    BRAND_DIR / "PlayfairDisplay-Variable.ttf")
FONT_PLAYFAIR_BOLD = Path("~/.fonts/PlayfairDisplay-Bold.ttf").expanduser()
FONT_INTER = _first_existing(
    Path("~/.fonts/Inter.ttf").expanduser(), BRAND_DIR / "Inter.ttf")
FOUNDATION_DATASET = (
    SITE_DIR.parent / "unhidden-news-site-2026-11-30" / "stories.json"
)
CT = ZoneInfo("America/Chicago")

BEAT_ORDER = [
    "Courts & Filings",
    "Good News",
    "Money & Power",
    "Science & Tech",
    "World & Underreported",
]
# The Space's section nav order (its BEATS list, Front Page first).
NAV_ORDER = [
    "Money & Power",
    "Courts & Filings",
    "Science & Tech",
    "World & Underreported",
    "Good News",
]
BEAT_SLUGS = {
    "Courts & Filings": "courts-filings",
    "Good News": "good-news",
    "Money & Power": "money-power",
    "Science & Tech": "science-tech",
    "World & Underreported": "world-underreported",
}
GOOD_NEWS = "Good News"
SOURCE_LABEL = {"witness": "Witness", "local": "Local", "outlet": "Outlet"}

# The ruled cadence (Will's ruling, 2026-12-03, in its final steered
# form). Twelve story admissions a day, counted by story on the
# publish ledger; the day splits into two stretches on the standing
# six-hour anchors (00:42, 06:42, 12:42, 18:42 Central): the overnight
# stretch carries the 00:42 cycle with an allowance of two, the
# daytime stretch carries the other three cycles with an allowance of
# ten, and each cycle admits its even share of its stretch's remaining
# allowance over the stretch's remaining cycles, rounded up. Five
# admissions stand as the outer ceiling on any one cycle. On the
# road's first day, which began mid-day after the overnight stretch
# had passed, the day's twelve spread evenly over the day's remaining
# cycles instead, so nothing is stranded for a stretch that passed
# before the road stood. Correction note: the cap stood at ten (two
# overnight, eight daytime) under the ruling's earlier form of the
# same day; Will's word (Kali's read: twelve a day is fine for Google,
# ten at day and two at night) superseded it the same day, and the
# superseded ten stands in this note and the RUNBOOK's history only.
DAY_ALLOWANCE = 12
CYCLE_GOVERNOR = 5
OVERNIGHT_ALLOWANCE = 2
DAYTIME_ALLOWANCE = 10
CYCLE_ANCHORS_MIN = (42, 402, 762, 1122)
OVERNIGHT_END_MIN = 402  # 06:42 Central: the daytime stretch opens
# The Iowa pair stands first in the expansion queue when their pick
# lands, on the fullness of their files (the News desk's steer).
IOWA_PAIR = (178, 179)

# The named catch-up (Will's ruling, 2026-12-05): a second admission
# road beside the cycle. A catch-up runs only on the owner's direct
# order naming the story set, and admits exactly the named set past
# the per-cycle governor and the stretch allowances, which govern
# cycles only. Its admissions carry this basis on the ledger, so the
# record shows the road each admission took, and the cycle's own day
# counts, which read the cycle basis alone, never move for them.
CATCH_UP_BASIS = "admitted by named catch-up"

# The fast road (Will's order, 2026-12-06, GZ-2026-12-06-0067): a
# third admission road beside the cycle and the named catch-up. A
# scout find from an independent source at importance 8 or above
# does not wait for the six-hour cycle or the pick pass: on the
# scout's delivery the chain runs verification, the image under
# the four rulings of 2026-12-05, Bolt's Take at entry, the record
# complete, the publish gate whole, and publish as a single-story
# out-of-cycle build. Will's order is the authorization for the
# fast road's publishes. Speed comes from removing waiting, never
# from skipping checks: the gate and the freshness checks stand
# whole on this road exactly as on the others. Its admissions
# carry this basis on the ledger, so the record shows the road
# each admission took, and the cycle's own day counts, which read
# the cycle basis alone, never move for them.
FAST_BASIS = "admitted by fast road (order GZ-2026-12-06-0067)"
FAST_MIN_IMPORTANCE = 8
# The independent outlets of record: the repo's own scout source
# list (pipeline/sources.json), whose every feed stands at a tier
# of record (investigative, ground, primary, independent). A
# record on the witness or local tier qualifies on its type
# alone; an outlet record qualifies only where its source stands
# on that list, ahead of wire and outlet aggregation.
INDEPENDENT_SOURCES_PATH = SITE_DIR / "pipeline" / "sources.json"

# The voice on the site is a nameless voice (Will, 2026-12-26):
# every line a reader sees below is written in the first person,
# with no name standing on it and no word describing the voice
# as an AI. See VOICE.md.
SITE_TAGLINE = "The news they hoped you'd miss"
ANCHOR_LINE = (
    "I find what the powerful would rather you skipped, and I tell "
    "it straight."
)
# Wording item 1 (2026-12-03) set the title's form; the name ruling
# of 2026-12-26 restated the title whole in the paper's own name,
# which the line carries at its head. The same form stands in the
# share tags, which head_html builds from this one title value.
HOME_TITLE = "Unhidden News digs up what the big feeds leave behind"
HOME_DESC = (
    "I dig up the stories the big feeds skip, from people who "
    "were there, local reporters and outlets. Every one is linked to its "
    "source, with a straight word on what's proven."
)
SIGNUP_WORDING = (
    "My newsletter is coming. Leave your email and I'll confirm your "
    "signup before the first issue goes out. No spam, I promise."
)
SIGNUP_CONFIRMATION = (
    "Got it, thanks. I'll confirm your signup by email before the first "
    "issue goes out."
)


# ---------------------------------------------------------------- data

def load_settings():
    """Build flags. The build reads this file and never writes it, so a
    flag's state survives every run, hourly ones included."""
    if SETTINGS_PATH.exists():
        try:
            doc = json.loads(SETTINGS_PATH.read_text(encoding="utf-8"))
            return {
                "SIGNUP_OPEN": bool(doc.get("SIGNUP_OPEN", False)),
                "EXCLUDED_IDS": {
                    int(i) for i in doc.get("EXCLUDED_IDS", [])},
            }
        except (ValueError, AttributeError, TypeError):
            pass
    return {"SIGNUP_OPEN": False, "EXCLUDED_IDS": set()}


def load_articles():
    """Article records from the pull slices in build/input/ (the road of
    record). Falls back to the data foundation's stories.json when no
    pull slices stand in build/input/ yet."""
    by_id = {}
    slices = sorted(INPUT_DIR.glob("*.json"))
    if slices:
        for path in slices:
            doc = json.loads(path.read_text(encoding="utf-8"))
            data = doc.get("data", doc)
            for art in data.get("articles", []):
                by_id[art["id"]] = art
        source = "build/input pull slices"
    elif FOUNDATION_DATASET.exists():
        for art in json.loads(FOUNDATION_DATASET.read_text(encoding="utf-8")):
            by_id[art["id"]] = art
        source = "data foundation stories.json (no pull slices present)"
    else:
        return [], "no data source"
    articles = list(by_id.values())
    # House order, the Space's own default: importance first, then the
    # newest record, then id. The feed's other sorts re-order in JS.
    articles.sort(
        key=lambda a: (a.get("importance") or 0, a.get("created_at") or "", a["id"]),
        reverse=True,
    )
    return articles, source


# ------------------------------------------------------- picked set

def is_picked(art):
    """The News desk's pick mark: site_pick standing true on the
    record. Absent or false means the desk has not picked the story;
    the pick accumulates, so once the mark stands it stays."""
    return art.get("site_pick") is True


def picked_only(articles):
    """The site's dataset under Will's six-hour ruling (2026-12-03):
    only the desk's picks render. The filter stands at the dataset's
    edge, immediately after the pull assembles the record and before
    any rendering, so every surface downstream (lead, feed, hubs,
    Good News front, story pages, sitemaps, RSS) works on the picked
    set exactly as it worked on the full set before."""
    return [a for a in articles if is_picked(a)]


# ------------------------------------------------------- the fence
# THE FENCE (the pick-step defect cure, 2026-12-25): the Space's
# refresh step re-marks barred records as picked, site_pick standing
# true with a fresh date, and a builder that trusts the mark lets
# the barred set back into build sets and censuses run after run.
# The barred set of record stands in two parts: the fence eight
# (623, 675, 667, 660, 622, 662, 720, 724: the refresh feed's twin
# of a standing story and the Nature CHD3 retraction copies of the
# standing story 747) and the duplicate nine (791, 797, 816, 843,
# 850, the Utz v. Parikh ruling standing live as 786; 767, 746, 924
# and 736, the Nature CHD3 retraction standing live as 747). A fenced record
# never renders a page, never enters a hub, and never counts as an
# admission, whatever its mark says, and its ledger standing is a
# defect artifact by definition, so no census check may fail a run
# on a fenced id's name. Records 623 and 622 have left the Space
# entirely; the fence stands regardless, so a record that returns
# carrying one of these ids is fenced on sight.
FENCED_IDS = {
    623, 675, 667, 660, 622, 662, 720, 724,
    791, 797, 816, 843, 850, 767, 746, 924, 736,
}


# ------------------------------------------------- retired duplicates
# RETIRED DUPLICATES (Bolt's desk ruling, 2026-12-31): a story
# published whole and later ruled the duplicate of a standing
# story of record retires to a forwarding stub at its own
# address, leaves the sitemap and the archive, and carries no
# indexable content of its own. The list stands apart from
# FENCED_IDS on purpose: the fence bars pick-defect records
# that never render and whose ledger standing is a defect
# artifact no census may fail a run on, while a retired
# duplicate was published in good standing, its ledger entry
# and slug stand untouched, and the census must fail by name
# if it ever re-enters a surface or its stub target stops
# standing. The standing case: article 313, a self-sourced
# copy of the Lancet codeine retraction standing live as
# article 89, the story of record; 313's stub points at 89
# and its self-source defect dies with the stub. Second
# retirement (Bolt's desk ruling, 2027-01-01): story 1054,
# a duplicate copy of the Nature gene-editing retraction
# standing as article 747, the story of record, caught by
# the duplicate-title census when the 06:42 cycle would
# have admitted it; 1054 was never admitted, so the
# retirement also bars it from the bench and every
# admission road, and its stub points at 747. Keys are
# retired ids, values the story of record each forwards to.
RETIRED_DUPLICATES = {
    313: 89,
    1054: 747,
}


def apply_fence(articles):
    """Force the fence at the dataset's edge: a fenced record's
    pick mark is struck in the build's own dataset, exactly as if
    the desk had never picked it, before any pick or render logic
    reads the marks. The record itself still loads whole, for
    reference and for the census's naming; only its standing in
    the picked set changes. Returns the ids the fence struck, in
    dataset order, so the run's report can name each forced
    exclusion and the refresh step's firing stays visible."""
    struck = []
    for art in articles:
        if art["id"] in FENCED_IDS and is_picked(art):
            art["site_pick"] = False
            art["picked_date"] = None
            struck.append(art["id"])
    return struck


# ------------------------------------------- ledger standing dataset
# THE LEDGER GOVERNS STANDING (2027-01-01, the 07:12 SEO
# check cure): articles 1110 and 1111 stood ledger-published
# by the fast road on 2026-12-31, pages live and in the main
# sitemap on the registry road, yet stood missing from the
# news sitemap. The root: later pull slices flipped both
# records to site_pick false with picked_date null, and the
# builder applied picked_only() before the ledger standing
# computation, so a published record whose pick mark
# regressed never entered the standing set and no surface
# drawn from that set could carry it. Pick marks regress in
# later pulls; the ledger does not. The ledger is the
# publication record of truth and a pick mark is
# pre-publication state: once the ledger records a story or
# an article published, no later pick-mark regression
# removes it from standing. picked_only() keeps governing
# unadmitted candidates exactly as before; it stops
# governing published records. The fence, the retired
# duplicates, and the settings exclusions still exclude
# whole, whatever the ledger says: a fenced id's ledger
# standing is a defect artifact, a retired duplicate stands
# as its forwarding stub alone, and an excluded id is
# deleted everywhere.


def ledger_published(entry, today):
    """True where the ledger records the story or the article
    published on or before today: publication standing on the
    ledger's word alone, either form's date standing."""
    entry = entry or {}
    return bool(
        (entry.get("story_published")
         and entry["story_published"] <= today)
        or (entry.get("article_published")
            and entry["article_published"] <= today))


def standing_dataset(articles, ledger, today, excluded_ids=()):
    """The dataset every admission road and render works on:
    the desk's picks, plus every record the ledger holds
    published whether or not its current pick mark stands,
    in dataset order. Fenced ids, retired duplicates, and
    settings-excluded ids stand outside it whole. An
    unadmitted record still enters only on its pick mark,
    exactly as picked_only() governed it before."""
    entries = ledger.get("stories", {}) or {}
    excluded = set(excluded_ids or ())
    return [
        a for a in articles
        if a["id"] not in FENCED_IDS
        and a["id"] not in RETIRED_DUPLICATES
        and a["id"] not in excluded
        and (is_picked(a)
             or ledger_published(entries.get(str(a["id"])), today))
    ]


# ------------------------------------------------------- publish ledger

def load_ledger():
    """The publish ledger, the cadence's memory. Created by the
    expansion build's first run (its catalogue entries carry the
    standing sitemap's lastmod as their basis) and carried forward
    ever after, never regenerated: a lost ledger loses the day
    counts and the first-published dates with it."""
    if LEDGER_PATH.exists():
        try:
            doc = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
            if isinstance(doc, dict) and isinstance(doc.get("stories"), dict):
                return doc
        except ValueError:
            pass
    return {"road_start": None, "stories": {}}


def save_ledger(ledger):
    LEDGER_PATH.write_text(
        json.dumps(ledger, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def pick_day_of(art):
    """The story's pick day, on the record's own basis: the desk's
    picked_date field as it stands on the record (the date the desk
    picked the story), or None where the field stands null, as it
    does on the catalogue picks that predate the field."""
    value = art.get("picked_date")
    if not value:
        return None
    return str(value)[:10]


def pick_rank_order(arts):
    """Pick-rank order, the desk's ranking whole: importance first,
    Proven before Unconfirmed at equal standing, a blind spot ahead
    at equal standing, aim_attention ahead at equal standing, then
    the house order (newest first) inside what is left."""
    out = sorted(
        arts,
        key=lambda a: (a.get("created_at") or "", a["id"]),
        reverse=True,
    )
    out.sort(key=lambda a: (
        -(a.get("importance") or 0),
        0 if a.get("mark") == "Proven" else 1,
        0 if a.get("is_blindspot") else 1,
        0 if a.get("aim_attention") else 1,
    ))
    return out


def admission_order(arts):
    """The expansion queue's order: the Iowa pair first when their
    pick has landed (internally in pick-rank order), then every
    other candidate in pick-rank order."""
    ranked = pick_rank_order(arts)
    iowa = [a for a in ranked if a["id"] in IOWA_PAIR]
    rest = [a for a in ranked if a["id"] not in IOWA_PAIR]
    return iowa + rest


# --------------------------------------- template commentary
# THE TEMPLATE COMMENTARY (Will's ruling, 2026-12-06, routed by
# the News Anchor desk): the refresh road stamps a generated
# commentary onto stories it adds, boilerplate wearing a Take's
# clothes. Its sentences are mechanical, and they are the match:
# a commentary is template commentary where it carries the
# closing note that confesses the stamp (the take written from
# the story's coverage picture), or where it carries at least
# two of the four generated sentences (the coverage sentence
# naming the missed outlet groups, the beat sentence, the
# Proven mark sentence, the Unconfirmed mark sentence). The
# match reads on those boilerplate markers only, never on
# length or tone: a hand-written Take carries none of them, and
# one echoed line alone never trips the rule. Template
# commentary counts as NO commentary everywhere commentary is
# judged (see publish_gate_missing), and every run's census
# names each standing record carrying it, so the cleaning
# batches work from names; a story cleaned of the template
# still reads unpickable until a real Take stands, because an
# empty commentary field fails the same leg.

TEMPLATE_COMMENTARY_NOTE = (
    "(This take was written from the story's coverage picture; "
    "stories added on refresh carry a take written from the "
    "full check.)")
TEMPLATE_COVERAGE_RE = re.compile(
    r"It reached this page through an? .* had not picked it up "
    r"in our feed\.", re.S)
TEMPLATE_BEAT_RE = re.compile(
    r"Funny how that works on the .* beat: a story can be real, "
    r"documented, and still invisible to most readers because "
    r"it lives in one lane\.", re.S)
TEMPLATE_MARK_SENTENCES = (
    "It carries a Proven mark from the earlier feed",
    "It is still Unconfirmed, so read it as a lead to check, "
    "not a settled fact",
)


def template_commentary(art):
    """True where the record's commentary is the refresh road's
    stamped template, under the match rule named above."""
    text = str(art.get("commentary") or "")
    if TEMPLATE_COMMENTARY_NOTE in text:
        return True
    hits = 0
    if TEMPLATE_COVERAGE_RE.search(text):
        hits += 1
    if TEMPLATE_BEAT_RE.search(text):
        hits += 1
    for sentence in TEMPLATE_MARK_SENTENCES:
        if sentence in text:
            hits += 1
    return hits >= 2


def commentary_stands(art):
    """Bolt's Take standing on the record: a non-empty commentary
    that is not the refresh road's template. Template commentary
    and an empty field fail alike."""
    text = str(art.get("commentary") or "").strip()
    return bool(text) and not template_commentary(art)


def publish_gate_missing(art):
    """THE PUBLISH GATE (Will's order, 2026-12-06, GZ-2026-12-06-0038):
    no article goes live until four things stand on the record, and
    this returns the named legs the record misses (an empty list
    means the gate passes whole):

      image:      a real credited photograph, the record's image_url,
                  image_credit, and image_alt all standing, or a Road A
                  overlay entry standing for the story in
                  build/source-images.json. The site's branded card
                  never satisfies this leg.
      sources:    source_url standing, the address the article's
                  sources list builds from, original source first.
      date:       a date the face of the post can show, resolvable
                  from the record alone: a published_date placeable
                  in time, or created_at standing (the reader_date
                  cascade's roads, minus the ledger leg, which is the
                  build's own output, not the record's).
      commentary: Bolt's Take standing on the record (see
                  commentary_stands): non-empty, and not the
                  refresh road's stamped template, which counts
                  as no commentary under Will's ruling of
                  2026-12-06. This leg binds every record at
                  article admission, Space records included (it
                  supersedes the pipeline-only scoping first
                  briefed for this order).

    Beside the four legs, the standing article-standard fields (the
    summary, the coverage picture, and the check note) are named in
    the return by their field names where they lack, as before.
    The gate binds new admissions and catalogue completions, exactly
    as the completeness rule did: standing articles are not re-gated,
    because the ledger's standing computation does not re-check
    completeness."""
    missing = []
    for field in ("summary", "covered_by", "missed_groups",
                  "verification_note"):
        if not str(art.get(field) or "").strip():
            missing.append(field)
    record_image_stands = all(
        str(art.get(field) or "").strip()
        for field in ("image_url", "image_credit", "image_alt"))
    if not record_image_stands and overlay_entry(art) is None:
        missing.append("image")
    if not str(art.get("source_url") or "").strip():
        missing.append("sources")
    if parse_dt(pub_value(art)) is None \
            and parse_dt(art.get("created_at")) is None:
        missing.append("date")
    if not commentary_stands(art):
        missing.append("commentary")
    return missing


def record_complete_for_article(art):
    """The article admission condition, in the publish gate's whole
    form (see publish_gate_missing): an article is built only where
    the story's record is complete for the article standard and all
    four publish-gate legs stand (the image, the sources, the date,
    and the commentary). Where anything lacks, the article holds for
    the record, named held for the record in the cycle report, and
    the story page stands regardless."""
    return not publish_gate_missing(art)


def seed_ledger_entries(picked, ledger):
    """One ledger entry per picked story, created where none stands:
    the pick day on the record's own basis, the published fields
    standing null until an admission road lands the story. Every
    admission road (the cycle, the named catch-up) seeds through
    this one form, so an entry's shape never depends on the road
    that first met the story. Returns the ledger's stories dict."""
    entries = ledger.setdefault("stories", {})
    for art in picked:
        key = str(art["id"])
        entry = entries.get(key)
        if entry is None:
            day = pick_day_of(art)
            entries[key] = {
                "story_published": None,
                "story_basis": None,
                "story_stretch": None,
                "pick_day": day,
                "pick_day_basis": (
                    "record picked_date" if day else
                    "first appearance in a pull under the ledger road"
                ),
                "article_published": None,
                "article_basis": None,
            }
        elif entry.get("pick_day") is None and pick_day_of(art):
            entry["pick_day"] = pick_day_of(art)
            entry["pick_day_basis"] = "record picked_date"
    return entries


def bench_state(all_articles, picked, ledger, today):
    """The bench (rule, 2026-12-04): the picked-and-unpublished
    set, counted at the start of a run, before the run's own
    admissions move anything. bench_at_start is the bench's
    size; pool_unpicked counts the pull's records the desk has
    not picked, and pool_unpicked_pictured the ones among them
    carrying a photograph on the record road or the Road A road
    (a pictured story is admissible: the pick can mark it and
    the publish gate's image leg can stand on it, where an
    unpictured record would hold its article for the record).
    The floor rule: the bench never stands at zero while
    pictured admissible stories stand unpicked. Two standings
    can wear that shape, and the day's admissions tell them
    apart (the day-complete case, named 2026-12-06): the count
    is the ledger's, every entry whose story_published stands
    on the render day, the ledger's admission day being the
    basis as it is everywhere in this builder. bench_empty
    carries the pick-missing case only -- the bench at zero
    with pictured admissible stories standing AND the day's
    admissions below the day's allowance, so a pick that
    should have marked the bench has not run. day_complete
    carries the other case: the same bench and pool standing
    with the day's admissions at the allowance, where the
    bench reads zero because the day's pick set stands
    admitted whole, a finished day rather than a missing
    pick. A bench at zero with nothing pictured to pick is
    a quiet pool, neither case. December 5 is the hole this
    closes: no pick pass ran, the bench stood at zero through
    three cycles, and every cycle reported clean, because
    nothing in the builder counted the bench. The counts ride
    every run's report (see main), so a silent pick day reads
    as an empty bench on the face of the report, never as a
    clean day, and a finished day reads as finished."""
    entries = ledger.get("stories", {}) or {}
    # The bench is the unpublished set on the ledger's word
    # (2027-01-01): a record the ledger holds published in
    # either form is no bench candidate whatever its pick
    # mark now says, and the unpicked pool likewise counts
    # only records still waiting on a pick, never a published
    # record whose mark regressed, a fenced id, or a retired
    # duplicate.
    bench = [
        a for a in picked
        if a["id"] not in RETIRED_DUPLICATES
        and not ledger_published(entries.get(str(a["id"])), today)
    ]
    unpicked = [
        a for a in all_articles
        if not is_picked(a)
        and a["id"] not in FENCED_IDS
        and a["id"] not in RETIRED_DUPLICATES
        and not ledger_published(entries.get(str(a["id"])), today)
    ]
    pictured = [
        a for a in unpicked if image_kind(a) in ("record", "overlay")
    ]
    day_admissions = sum(
        1 for e in entries.values()
        if (e or {}).get("story_published") == today)
    return {
        "bench_at_start": len(bench),
        "bench_at_start_ids": [a["id"] for a in bench],
        "pool_unpicked": len(unpicked),
        "pool_unpicked_pictured": len(pictured),
        "day_admissions": day_admissions,
        "day_allowance": DAY_ALLOWANCE,
        "bench_empty": len(bench) == 0 and len(pictured) > 0
        and day_admissions < DAY_ALLOWANCE,
        "day_complete": len(bench) == 0 and len(pictured) > 0
        and day_admissions >= DAY_ALLOWANCE,
    }


def run_admissions(picked, ledger, build_now, bench=None):
    """One cycle's admissions under the ruled cadence. Reads the
    ledger, admits this cycle's share of stories (each admitted
    story's article riding with it where the record is complete),
    then admits catalogue article completions under the per-cycle
    governor, and returns (standing, article_ids, info): the picked
    records whose story page stands in this render, the ids whose
    article page stands, and the cycle's own account of itself for
    the report. The caller saves the ledger after this runs; the
    admissions stand recorded in the same run that first renders
    them."""
    now_ct = build_now.astimezone(CT)
    today = now_ct.strftime("%Y-%m-%d")
    now_min = now_ct.hour * 60 + now_ct.minute
    entries = seed_ledger_entries(picked, ledger)

    road_start = ledger.get("road_start") or ""
    road_day = ""
    if road_start:
        try:
            road_day = datetime.fromisoformat(
                road_start.replace("Z", "+00:00")).astimezone(CT).strftime("%Y-%m-%d")
        except ValueError:
            road_day = ""
    first_day = bool(road_day) and today == road_day

    def admitted_today(stretch=None):
        n = 0
        for e in entries.values():
            if (e.get("story_published") == today
                    and e.get("story_basis") == "admitted by cycle"
                    and (stretch is None
                         or e.get("story_stretch") == stretch)):
                n += 1
        return n

    day_count_before = admitted_today()
    day_remaining = DAY_ALLOWANCE - day_count_before
    remaining_cycles = 1 + sum(1 for m in CYCLE_ANCHORS_MIN if m > now_min)
    stretch = "overnight" if now_min < OVERNIGHT_END_MIN else "daytime"
    if first_day:
        # The first partial day: the overnight stretch passed before
        # the road stood, so the day's twelve spread evenly over the
        # day's remaining cycles, this run among them.
        share = math.ceil(day_remaining / remaining_cycles) if day_remaining > 0 else 0
        share_basis = "first partial day: even share of the day's remaining allowance over the day's remaining cycles"
    else:
        stretch_total = (
            OVERNIGHT_ALLOWANCE if stretch == "overnight" else DAYTIME_ALLOWANCE)
        stretch_left = stretch_total - admitted_today(stretch)
        stretch_anchors = [
            m for m in CYCLE_ANCHORS_MIN
            if (m < OVERNIGHT_END_MIN) == (stretch == "overnight")
        ]
        stretch_cycles = 1 + sum(1 for m in stretch_anchors if m > now_min)
        share = math.ceil(stretch_left / stretch_cycles) if stretch_left > 0 else 0
        share = min(share, day_remaining)
        share_basis = f"{stretch} stretch: even share of the stretch's remaining allowance over the stretch's remaining cycles"
    share = max(0, min(share, CYCLE_GOVERNOR))

    candidates = admission_order([
        a for a in picked
        if a["id"] not in RETIRED_DUPLICATES
        and not ledger_published(entries[str(a["id"])], today)
        and entries[str(a["id"])].get("story_published") is None
        and entries[str(a["id"])].get("article_published") is None
    ])
    admitted_ids = []
    for art in candidates[:share]:
        entry = entries[str(art["id"])]
        entry["story_published"] = today
        entry["story_basis"] = "admitted by cycle"
        entry["story_stretch"] = stretch
        admitted_ids.append(art["id"])
    held_ids = [a["id"] for a in candidates[share:]]

    articles_landed = []
    held_for_record = []
    # Articles riding with this cycle's newly admitted stories: the
    # article is the same publish as its story and counts nothing
    # against the day's twelve, subject to the held-for-record rule.
    for art in candidates[:share]:
        entry = entries[str(art["id"])]
        if record_complete_for_article(art):
            entry["article_published"] = today
            entry["article_basis"] = "admitted by cycle, riding with its story"
            articles_landed.append(art["id"])
        else:
            held_for_record.append(art["id"])
    # Catalogue completions: articles for stories already standing,
    # in queue order, up to the per-cycle governor. A held-for-record
    # article consumes no completion slot; the slot passes on.
    queue = admission_order([
        a for a in picked
        if a["id"] not in RETIRED_DUPLICATES
        and entries[str(a["id"])].get("story_published") is not None
        and entries[str(a["id"])].get("article_published") is None
        and a["id"] not in held_for_record
    ])
    completions = 0
    held_for_cadence = []
    for art in queue:
        if completions >= CYCLE_GOVERNOR:
            held_for_cadence.append(art["id"])
            continue
        if not record_complete_for_article(art):
            held_for_record.append(art["id"])
            continue
        entry = entries[str(art["id"])]
        entry["article_published"] = today
        entry["article_basis"] = "admitted by cycle, catalogue completion"
        articles_landed.append(art["id"])
        completions += 1

    standing = [
        a for a in picked
        if ledger_published(entries[str(a["id"])], today)
    ]
    article_ids = {
        a["id"] for a in picked
        if entries[str(a["id"])].get("article_published")
        and entries[str(a["id"])]["article_published"] <= today
    }
    held_missing = {
        str(a["id"]): publish_gate_missing(a)
        for a in picked if a["id"] in held_for_record
    }
    # The held cause, named where it is the template (Will's
    # ruling, 2026-12-06): a held story whose commentary leg
    # fails on the refresh road's stamp reads as held for
    # template commentary, not as a Take gone missing.
    held_template = sorted(
        a["id"] for a in picked
        if a["id"] in held_for_record and template_commentary(a))
    info = {
        "day": today,
        "stretch": stretch,
        "first_day": first_day,
        "share": share,
        "share_basis": share_basis,
        "admitted_story_ids": admitted_ids,
        "held_story_ids": held_ids,
        "articles_landed_ids": articles_landed,
        "articles_held_for_record": held_for_record,
        "articles_held_missing": held_missing,
        "articles_held_template_commentary": held_template,
        "articles_held_for_cadence": held_for_cadence,
        "day_story_admissions": admitted_today(),
        "day_article_landings": sum(
            1 for e in entries.values()
            if e.get("article_published") == today),
    }
    if bench is not None:
        info["bench"] = bench
    return standing, article_ids, info


def run_catch_up(picked, ledger, build_now, named_ids, all_ids=None,
                 bench=None):
    """A named catch-up run (Will's ruling, 2026-12-05): the owner's
    direct order names the story set, and this road admits exactly
    the named stories that stand picked and unpublished, each with
    its article where the record is complete, past the per-cycle
    governor and the stretch allowances, which govern cycles only
    and stand untouched here. A named story whose story page
    already stands takes its article completion on this road where
    the record allows, so the named set stands whole, story and
    article, when the run closes. Named ids that do not stand
    picked and unpublished (already standing, not picked, or not
    in the pull) are named in the info's catch_up block and
    admitted never. Returns the same triple as run_admissions; the
    caller saves the ledger only after the census passes, exactly
    as for a cycle, so a failed catch-up records nothing it did
    not land."""
    now_ct = build_now.astimezone(CT)
    today = now_ct.strftime("%Y-%m-%d")
    entries = seed_ledger_entries(picked, ledger)
    picked_by_id = {a["id"]: a for a in picked}
    if all_ids is None:
        all_ids = set(picked_by_id)

    named = list(dict.fromkeys(named_ids))
    candidates = admission_order([
        picked_by_id[i] for i in named
        if i in picked_by_id
        and i not in RETIRED_DUPLICATES
        and not ledger_published(entries[str(i)], today)
        and entries[str(i)].get("story_published") is None
        and entries[str(i)].get("article_published") is None
    ])
    admitted_ids = []
    for art in candidates:
        entry = entries[str(art["id"])]
        entry["story_published"] = today
        entry["story_basis"] = CATCH_UP_BASIS
        entry["story_stretch"] = None
        admitted_ids.append(art["id"])

    articles_landed = []
    held_for_record = []
    # Articles riding with this run's newly admitted stories: the
    # article is the same publish as its story, subject to the
    # held-for-record rule, exactly as on the cycle road.
    for art in candidates:
        entry = entries[str(art["id"])]
        if record_complete_for_article(art):
            entry["article_published"] = today
            entry["article_basis"] = (
                f"{CATCH_UP_BASIS}, riding with its story")
            articles_landed.append(art["id"])
        else:
            held_for_record.append(art["id"])
    # Named stories already standing take their article completion
    # on this road, in the order named.
    for i in named:
        art = picked_by_id.get(i)
        if art is None or i in admitted_ids \
                or i in RETIRED_DUPLICATES:
            continue
        entry = entries[str(i)]
        if (entry.get("story_published") is not None
                and entry.get("article_published") is None):
            if record_complete_for_article(art):
                entry["article_published"] = today
                entry["article_basis"] = (
                    f"{CATCH_UP_BASIS}, catalogue completion")
                articles_landed.append(i)
            elif i not in held_for_record:
                held_for_record.append(i)

    already_standing = [
        i for i in named
        if i in picked_by_id
        and ledger_published(entries[str(i)], today)
        and i not in admitted_ids
    ]
    not_admissible = []
    for i in named:
        if i in admitted_ids or i in already_standing:
            continue
        if i in RETIRED_DUPLICATES:
            not_admissible.append({
                "id": i,
                "reason": "retired duplicate; forwards to "
                          f"{RETIRED_DUPLICATES[i]}",
            })
        elif i not in picked_by_id:
            not_admissible.append({
                "id": i,
                "reason": ("not picked" if i in all_ids
                           else "not in the pull"),
            })

    standing = [
        a for a in picked
        if ledger_published(entries[str(a["id"])], today)
    ]
    article_ids = {
        a["id"] for a in picked
        if entries[str(a["id"])].get("article_published")
        and entries[str(a["id"])]["article_published"] <= today
    }
    info = {
        "day": today,
        "stretch": "named catch-up",
        "first_day": False,
        "share": len(admitted_ids),
        "share_basis": (
            "named catch-up (Will's ruling, 2026-12-05): the owner's "
            "direct order names the set; the per-cycle governor and "
            "the stretch allowances govern cycles only and do not "
            "bind this road"
        ),
        "admitted_story_ids": admitted_ids,
        "held_story_ids": [],
        "articles_landed_ids": articles_landed,
        "articles_held_for_record": held_for_record,
        "articles_held_missing": {
            str(a["id"]): publish_gate_missing(a)
            for a in picked if a["id"] in held_for_record
        },
        "articles_held_template_commentary": sorted(
            a["id"] for a in picked
            if a["id"] in held_for_record
            and template_commentary(a)),
        "articles_held_for_cadence": [],
        "day_story_admissions": sum(
            1 for e in entries.values()
            if e.get("story_published") == today
            and e.get("story_basis") == "admitted by cycle"),
        "day_catch_up_admissions": sum(
            1 for e in entries.values()
            if e.get("story_published") == today
            and e.get("story_basis") == CATCH_UP_BASIS),
        "day_article_landings": sum(
            1 for e in entries.values()
            if e.get("article_published") == today),
        "catch_up": {
            "named_ids": named,
            "already_standing_ids": already_standing,
            "not_admissible": not_admissible,
        },
    }
    if bench is not None:
        info["bench"] = bench
    return standing, article_ids, info


def independent_outlets_of_record():
    """The names standing on the repo's scout source list
    (pipeline/sources.json), read fresh on each call: the
    independent outlets of record for the fast road's
    qualification. A list that cannot be read names no outlets,
    and qualification then rests on the record's source_type
    alone."""
    try:
        doc = json.loads(
            INDEPENDENT_SOURCES_PATH.read_text(encoding="utf-8"))
        return {
            str(f.get("name") or "").strip().lower()
            for f in doc.get("feeds", []) if f.get("name")
        }
    except (OSError, ValueError):
        return set()


def fast_qualification(art):
    """The fast road's trigger, judged from the record alone
    (Will's order, 2026-12-06, GZ-2026-12-06-0067): a scout find
    from an independent source at importance 8 or above. Returns
    (True, "") where the record qualifies, else (False, reason)
    with the failing standing named. Independent reads in the
    scout order's own terms: independent sources stand first,
    ahead of outlet pickup -- the witness and local tier, and
    the independent outlets of record, before wire and outlet
    aggregation. So a record on the witness or local tier
    qualifies on its type; an outlet record qualifies only
    where its source stands among the independent outlets of
    record (the repo's scout source list); and a wire or
    aggregation outlet never qualifies on its type."""
    importance = art.get("importance") or 0
    if importance < FAST_MIN_IMPORTANCE:
        return False, (
            f"importance {importance} stands below the fast "
            f"road's floor of {FAST_MIN_IMPORTANCE}")
    source_type = (art.get("source_type") or "").strip().lower()
    if source_type in ("witness", "local"):
        return True, ""
    name = (art.get("source_name") or "").strip().lower()
    if name and name in independent_outlets_of_record():
        return True, ""
    return False, (
        "the source does not stand as an independent source: "
        f"source_type {art.get('source_type')!r} with "
        f"source_name {art.get('source_name')!r}, not among the "
        "independent outlets of record")


def run_fast(picked, ledger, build_now, named_id, all_ids=None,
             bench=None):
    """The fast road (Will's order, 2026-12-06,
    GZ-2026-12-06-0067): a single-story out-of-cycle publish,
    invoked by name with the one story's id. The story must
    stand entered and picked: the chain's entry steps stand
    before this invocation, at the desk (verification, the
    image under the four rulings of 2026-12-05, Bolt's Take at
    entry, the record complete and marked picked on delivery).
    The trigger is judged here from the record (an independent
    source at importance 8 or above, see fast_qualification),
    and the publish gate then runs whole: where any leg misses,
    the story is refused with the leg named and nothing is
    admitted on this road, story or article -- the gate stands
    before the publish here, not beside it, so a refused
    story's page never stands. Where the gate passes, the
    story is admitted with its article riding, past the
    per-cycle governor and the day allowance, which govern the
    cycle's day set only and stand untouched; the six-hour
    cycle keeps carrying the regular day set unchanged. A
    named story already standing takes its article completion
    on this road where the gate passes whole. Every standing
    is named on the face of the run's fast block. Returns the
    same triple as run_admissions; the caller saves the ledger
    only after the census passes, exactly as for a cycle, so a
    failed run records nothing it did not land."""
    now_ct = build_now.astimezone(CT)
    today = now_ct.strftime("%Y-%m-%d")
    entries = seed_ledger_entries(picked, ledger)
    picked_by_id = {a["id"]: a for a in picked}
    if all_ids is None:
        all_ids = set(picked_by_id)

    art = picked_by_id.get(named_id)
    admitted_ids = []
    articles_landed = []
    refused = None
    already_standing = False
    if named_id in RETIRED_DUPLICATES:
        refused = {
            "id": named_id,
            "reason": "retired duplicate; forwards to "
                      f"{RETIRED_DUPLICATES[named_id]}",
            "missing": [],
        }
    elif art is None:
        refused = {
            "id": named_id,
            "reason": ("not picked" if named_id in all_ids
                       else "not in the pull"),
            "missing": [],
        }
    else:
        entry = entries[str(named_id)]
        missing = publish_gate_missing(art)
        if ledger_published(entry, today):
            already_standing = True
            if entry.get("article_published") is None:
                if not missing:
                    entry["article_published"] = today
                    entry["article_basis"] = (
                        f"{FAST_BASIS}, catalogue completion")
                    articles_landed.append(named_id)
                else:
                    refused = {
                        "id": named_id,
                        "reason": (
                            "the story stands already; its "
                            "article completion is refused by "
                            "the publish gate"),
                        "missing": missing,
                    }
        else:
            qualifies, why_not = fast_qualification(art)
            if not qualifies:
                refused = {"id": named_id, "reason": why_not,
                           "missing": []}
            elif missing:
                refused = {
                    "id": named_id,
                    "reason": (
                        "the publish gate refuses the record; "
                        "nothing is admitted on the fast road "
                        "until the record stands complete"),
                    "missing": missing,
                }
            else:
                entry["story_published"] = today
                entry["story_basis"] = FAST_BASIS
                entry["story_stretch"] = None
                admitted_ids.append(named_id)
                entry["article_published"] = today
                entry["article_basis"] = (
                    f"{FAST_BASIS}, riding with its story")
                articles_landed.append(named_id)

    standing = [
        a for a in picked
        if ledger_published(entries[str(a["id"])], today)
    ]
    article_ids = {
        a["id"] for a in picked
        if entries[str(a["id"])].get("article_published")
        and entries[str(a["id"])]["article_published"] <= today
    }
    info = {
        "day": today,
        "stretch": "fast road",
        "first_day": False,
        "share": len(admitted_ids),
        "share_basis": (
            "fast road (Will's order, 2026-12-06, "
            "GZ-2026-12-06-0067): one story from an independent "
            "source at importance 8 or above, published out of "
            "cycle on the scout's delivery; the per-cycle "
            "governor and the day allowance govern the cycle's "
            "day set only and do not bind this road"
        ),
        "admitted_story_ids": admitted_ids,
        "held_story_ids": [],
        "articles_landed_ids": articles_landed,
        "articles_held_for_record": [],
        "articles_held_missing": {},
        "articles_held_for_cadence": [],
        "day_story_admissions": sum(
            1 for e in entries.values()
            if e.get("story_published") == today
            and e.get("story_basis") == "admitted by cycle"),
        "day_fast_admissions": sum(
            1 for e in entries.values()
            if e.get("story_published") == today
            and e.get("story_basis") == FAST_BASIS),
        "day_article_landings": sum(
            1 for e in entries.values()
            if e.get("article_published") == today),
        "fast": {
            "named_id": named_id,
            "admitted": bool(admitted_ids),
            "already_standing": already_standing,
            "refused": refused,
            "template_commentary": bool(
                art is not None and template_commentary(art)),
        },
    }
    if bench is not None:
        info["bench"] = bench
    return standing, article_ids, info


def standing_from_ledger(picked, ledger, build_now, bench=None):
    """Render-only mode (the fix-pass road, 2026-12-03): the standing
    admitted set exactly as the ledger records it, with nothing
    admitted, nothing completed, and the ledger never written. A
    design or audit pass renders the site as it stands so its changes
    land on the standing set alone; the cadence engine and its day
    counts are not this mode's to move. Returns the same triple as
    run_admissions, its info carrying the render-only account: zero
    admissions, the picked-but-unadmitted ids named as held, and the
    day counts read off the ledger as it stands."""
    now_ct = build_now.astimezone(CT)
    today = now_ct.strftime("%Y-%m-%d")
    entries = ledger.get("stories", {})
    standing = [
        a for a in picked
        if ledger_published(entries.get(str(a["id"])), today)
    ]
    article_ids = {
        a["id"] for a in picked
        if (entries.get(str(a["id"])) or {}).get("article_published")
        and entries[str(a["id"])]["article_published"] <= today
    }
    standing_ids = {a["id"] for a in standing}
    info = {
        "day": today,
        "stretch": "render-only",
        "first_day": False,
        "share": 0,
        "share_basis": (
            "render-only: the standing admitted set exactly as the "
            "ledger records it; nothing admitted in this run"
        ),
        "admitted_story_ids": [],
        "held_story_ids": [
            a["id"] for a in picked if a["id"] not in standing_ids],
        "articles_landed_ids": [],
        "articles_held_for_record": [],
        "articles_held_missing": {},
        "articles_held_for_cadence": [],
        "day_story_admissions": sum(
            1 for e in entries.values()
            if e.get("story_published") == today
            and e.get("story_basis") == "admitted by cycle"),
        "day_article_landings": sum(
            1 for e in entries.values()
            if e.get("article_published") == today),
        "render_only": True,
    }
    if bench is not None:
        info["bench"] = bench
    return standing, article_ids, info


def day_set_from_ledger(standing, ledger, today):
    """The front page's day set (the Today-section cure,
    2026-12-05): the stories the publish ledger admitted for
    the day -- story_published standing at the day with an
    admission basis, the cycle's or the named catch-up's (the
    day's stories are the day's admissions, by whichever road
    the ledger records; the cycle's own day count, a different
    figure, reads the cycle basis alone) -- in pick-rank
    order. The basis is the ledger's,
    not the record's picked_date: an admitted story whose
    record carries no picked_date of its admission day (story
    81's shape) stands in the day's set on its ledger standing
    alone, and a picked story the ledger has not admitted
    stands nowhere in it, whatever its record's pick day
    says."""
    entries = ledger.get("stories", {})
    return pick_rank_order([
        a for a in standing
        if (entries.get(str(a["id"])) or {}).get("story_published")
        == today
        and (entries.get(str(a["id"])) or {}).get("story_basis")
        in ("admitted by cycle", CATCH_UP_BASIS)
    ])


# ---------------------------------------------------------------- dates

def pub_value(art):
    """The story's publish value of record: the publish date as
    the build serves it (published_date_of: the record-cure
    overlay's supplied date where one stands, else the record's
    own published_date), else created_at, which stands as the
    record's own date for every story."""
    return published_date_of(art) or art.get("created_at") or ""


def mod_value(art):
    """The story's modified value of record: fetched_at only where the
    record shows a later update than the publish value, else the
    publish value itself."""
    pub = pub_value(art)
    fetched = art.get("fetched_at") or ""
    return fetched if fetched > pub else pub


MONTHS = [
    "January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December",
]
MONTHS_SHORT = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul",
    "Aug", "Sep", "Oct", "Nov", "Dec",
]
WEEKDAYS = [
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
    "Saturday", "Sunday",
]
WEEKDAYS_SHORT = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def human_date(value):
    """A record date in reader form. Full dates read whole; a
    month-only record value reads as its month, never dressed up."""
    if not value:
        return ""
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", value)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return f"{MONTHS[mo - 1]} {d}, {y}"
    m = re.match(r"^(\d{4})-(\d{2})$", value)
    if m:
        return f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}"
    return value


def short_date(value):
    """The MetaLine date form, the Space's formatDate: short month, day,
    year ("Dec 1, 2026"). A month-only value reads as its month."""
    if not value:
        return ""
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", value)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return f"{MONTHS_SHORT[mo - 1]} {d}, {y}"
    m = re.match(r"^(\d{4})-(\d{2})$", value)
    if m:
        return f"{MONTHS_SHORT[int(m.group(2)) - 1]} {m.group(1)}"
    return value


def parse_dt(value):
    """A record date as a datetime, or None when the value cannot be
    placed in time (a month-only value cannot prove two-day freshness
    and stays out of time-windowed surfaces)."""
    if not value:
        return None
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2}):(\d{2})", value)
    if m:
        y, mo, d, h, mi, s = (int(g) for g in m.groups())
        return datetime(y, mo, d, h, mi, s, tzinfo=timezone.utc)
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", value)
    if m:
        y, mo, d = (int(g) for g in m.groups())
        return datetime(y, mo, d, tzinfo=timezone.utc)
    return None


def iso_full(value):
    """The fullest honest ISO form of a record datetime, for surfaces
    that require one (news sitemap, RSS, article meta)."""
    dt = parse_dt(value)
    if dt is None:
        return None
    return dt.strftime("%Y-%m-%dT%H:%M:%S+00:00")


def ct_label(dt):
    """A datetime in the Space's masthead long form, Central time:
    "Wednesday, December 3, 2026"."""
    local = dt.astimezone(CT)
    return (
        f"{WEEKDAYS[local.weekday()]}, {MONTHS[local.month - 1]} "
        f"{local.day}, {local.year}"
    )


def ct_label_short(dt):
    """The masthead's phone form: "Wed, Dec 3, 2026"."""
    local = dt.astimezone(CT)
    return (
        f"{WEEKDAYS_SHORT[local.weekday()]}, {MONTHS_SHORT[local.month - 1]} "
        f"{local.day}, {local.year}"
    )


def fetched_label(value):
    """The footer's last checked line, the Space's formatFetched:
    "Dec 3, 11:16 AM CT"."""
    dt = parse_dt(value)
    if dt is None:
        return ""
    local = dt.astimezone(CT)
    hour = local.hour % 12 or 12
    ampm = "AM" if local.hour < 12 else "PM"
    return (
        f"{MONTHS_SHORT[local.month - 1]} {local.day}, "
        f"{hour}:{local.minute:02d} {ampm} CT"
    )


# ---------------------------------------------------------------- slugs

def slugify_headline(headline):
    text = (headline or "").lower().replace("\u2019", "").replace("'", "")
    slug = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    slug = re.sub(r"-{2,}", "-", slug)[:80].strip("-") or "story"
    return slug


def load_registry():
    if REGISTRY_PATH.exists():
        try:
            doc = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
            return {str(k): str(v) for k, v in doc.items()}
        except (ValueError, AttributeError):
            pass
    return {}


def assign_slugs(articles, registry):
    """A story's URL is /stories/<id>-<headline-slug>/. The first slug
    an id receives, from the registry, is the slug the id keeps on
    every later run, even if the headline is edited afterward."""
    changed = False
    for art in articles:
        key = str(art["id"])
        if key in registry:
            art["slug"] = registry[key]
        else:
            art["slug"] = f'{art["id"]}-{slugify_headline(art.get("headline"))}'
            registry[key] = art["slug"]
            changed = True
    if changed or not REGISTRY_PATH.exists():
        REGISTRY_PATH.write_text(
            json.dumps(registry, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return registry


# ---------------------------------------------------------------- text

def esc(text):
    return html.escape(str(text or ""), quote=True)


def story_desc(art):
    """Wording item 2 (2026-12-03): a story's schema description
    carries the story's own summary whole, and this helper is the
    source text the schema slot reads from. No sentence is
    invented or reworded here. The words are the summary of
    record, whole: the record-cure overlay's cured summary
    where one stands, else the record's own summary, read
    through summary_of so the schema, the summary road under
    the head description, and every served summary stay one
    text. (The head's meta slots read meta_desc below: the
    description of record where one stands, else this summary
    trimmed under traffic plan MOVE 4.)"""
    return summary_of(art)


# Traffic plan MOVE 4 (2026-12-03): a story's meta description
# (the head's meta description, og:description, and
# twitter:description, which share one value in head_html) runs
# about 150 to 160 characters. The band stands named here and
# the census asserts it on every rendered story and article
# page. The contract stands whole in meta_desc's docstring:
# the ceiling binds every description, and the floor binds
# only where a boundary stands inside the window, both
# measured on the served (escaped) form that stands in the
# page's head.
META_DESC_MIN = 150
META_DESC_MAX = 160


def _served_lens(text):
    """The served length of every prefix of a text: lens[k] is
    the length of esc(text[:k]). esc maps character by
    character, so the served form of a prefix is the prefix of
    the served form, and its length is the running sum of the
    served lengths of the single characters."""
    lens = [0]
    for ch in text:
        lens.append(lens[-1] + len(esc(ch)))
    return lens


def stored_meta_desc(art):
    """The story's description of record, where one stands: the
    record-cure overlay's meta_description where an entry
    carries one (cured_meta_description), else the record's own
    stored meta_description, whole either way, whitespace
    normalized as the summary road normalizes. An empty string
    where no description of record stands, and the summary road
    below is the description's source for that story."""
    cured = cured_meta_description(art)
    if cured:
        return cured
    return " ".join(str(art.get("meta_description") or "").split())


def meta_desc(art):
    """The head description for a story or article page (the
    meta description, og:description, and twitter:description,
    which share one value in head_html). The description of
    record serves first and serves whole (stored_meta_desc:
    the record-cure overlay's text where one stands, else the
    record's own stored meta_description); the summary cut at
    render is not the description's source where a text of
    record stands (the cure of 2026-12-06, order
    GZ-2026-12-07-0012: the pages served the summary cut while
    the record's conform pass measured the stored texts, two
    different strings under two measures, and the defect lived
    in the one that served). The census measures the string
    this function serves, for the band in both directions and
    for wholeness, so served, stored, and measured are one
    string.

    Where no description of record stands, the standing trim
    road serves: the story's served summary (story_desc), trimmed
    in the builder to the MOVE 4 band where it runs longer. The
    band is measured on the SERVED form, the escaped text that
    stands in the page's head: esc turns an apostrophe into
    five characters (&#x27;), an ampersand into five (&amp;),
    and a quote into six (&quot;), so a trim that lands inside
    the band in raw characters can stand over the ceiling as
    served. The first trim measured the raw text, and the
    Search desk's full SEO pass of 2026-12-03 read eight
    standing article descriptions over the ceiling on the live
    site (182, 44, 147 at 165; 152, 89 at 163; 148, 98 at 162;
    144 at 164), every one of them carrying apostrophes its raw
    measure never counted. The trim invents no words and
    rewords nothing, and it cuts at sentence ends only (the
    trim conform, 2026-12-06, under the Search desk's pool
    reconciliation, order GZ-2026-12-07-0012: the pool skill's
    section 5 governs, a description is never cut mid-thought,
    and its section 1 as conformed reads the same rule, so the
    trim road and the pool's rule read as one): where a
    sentence ends inside the window the description ends at
    the last such sentence end; where no sentence ends inside
    the window, the description runs short from the last
    sentence end before the window, shorter than the band's
    floor, rather than cutting a thought at a word boundary or
    cutting a word in two (the shape story 140's summary first
    forced, found by the 18:42 cycle on 2026-12-03, where one
    word spans the window: the ceiling binds every
    description, and the floor binds only where a sentence end
    stands inside the window, band_boundary_stands below);
    where no sentence end stands at or under the ceiling at
    all, the summary serves whole, over the ceiling, and the
    run's report names the standing per record
    (meta_descriptions_no_sentence_end_cut), so no thought is
    cut silently and no words are invented to fill the band. A
    summary whose served form already fits the band stands
    whole. The census asserts the rule in that whole form,
    measuring the description attribute as it stands in the
    rendered page. The schema description is a different slot
    and carries the summary whole, as it always has. The record
    stands untouched."""
    stored = stored_meta_desc(art)
    if stored:
        return stored
    text = story_desc(art)
    lens = _served_lens(text)
    if lens[-1] <= META_DESC_MAX:
        return text
    # Sentence ends only (the trim conform, 2026-12-06): the
    # scan keeps the last sentence end whose served length
    # lands inside the window as the cut, and the last sentence
    # end before the window beside it.
    best = None
    short = None
    for i, ch in enumerate(text):
        if ch in ".!?" and (i + 1 == len(text) or text[i + 1] == " "):
            if META_DESC_MIN <= lens[i + 1] <= META_DESC_MAX:
                best = i + 1
            elif lens[i + 1] < META_DESC_MIN:
                short = i + 1
    if best is not None:
        return text[:best]
    # No sentence end inside the window: the cut stands at the
    # last sentence end before the window, so the description
    # runs short rather than cutting a thought at a word
    # boundary or cutting a word in two.
    if short is not None:
        return text[:short]
    # No sentence end at or under the ceiling at all: the
    # summary serves whole, over the ceiling, and the run's
    # report names the standing per record
    # (meta_descriptions_no_sentence_end_cut), so no thought
    # is cut silently.
    return text


def band_boundary_stands(text):
    """Whether a sentence end stands inside the MOVE 4 window
    in a text whose served form runs longer than the band: a
    sentence end whose served prefix length lands inside the
    window. Where none stands, no trim can land inside the
    band without cutting a thought, so the band's floor does
    not bind there (the cure of 2026-12-03, on story 140's
    standing, first read on word boundaries as well; the trim
    conform of 2026-12-06 under the pool reconciliation reads
    the boundary as a sentence end only, the same cut the trim
    itself makes; the served measure is the 2026-12-03 cure on
    the Search desk's full SEO pass)."""
    lens = _served_lens(text)
    if lens[-1] <= META_DESC_MAX:
        return False
    return any(
        ch in ".!?" and text[i + 1:i + 2] == " "
        and META_DESC_MIN <= lens[i + 1] <= META_DESC_MAX
        for i, ch in enumerate(text))


def sentence_end_cut_stands(text):
    """Whether any sentence-end cut stands in a text at or
    under the ceiling: a sentence end whose served prefix
    length stays at or under META_DESC_MAX, inside the window
    or before it. Where none stands, the trim road has no
    conforming cut (the trim conform, 2026-12-06): the summary
    serves whole, and the run's report names the standing per
    record (meta_descriptions_no_sentence_end_cut) rather than
    the builder cutting a thought in silence."""
    lens = _served_lens(text)
    return any(
        ch in ".!?" and (i + 1 == len(text) or text[i + 1] == " ")
        and lens[i + 1] <= META_DESC_MAX
        for i, ch in enumerate(text))


def under_band_entry(art, desc_len):
    """The census's naming entry for one description standing
    under the band's floor at desc_len served characters, or
    None where the description stands at or over the floor
    (order GZ-2026-12-07-0012, 2026-12-06). The entry names the
    story, the served length, and whether the standing stands
    excused, so every run's census report names both directions
    of the band instead of passing the under direction in
    silence. A description of record (stored_meta_desc) stands
    unexcused under the floor: the text is the record's own,
    measured as served, and its cure stands at the record's
    desk. A description on the summary road stands excused
    exactly where the band contract excuses it: the summary
    road could not land inside the band, its served form
    running no longer than the ceiling or no sentence end
    standing inside the window, so the builder invents nothing
    and cuts no thought to fill the band. Where an under-band
    standing stands unexcused, the census fails on it by name,
    as it does on an over-band length."""
    if desc_len >= META_DESC_MIN:
        return None
    if stored_meta_desc(art):
        excused = False
    else:
        excused = not (
            len(esc(story_desc(art))) > META_DESC_MAX
            and band_boundary_stands(story_desc(art)))
    return {"id": art["id"], "served_length": desc_len,
            "excused": excused}


def description_is_whole(text):
    """Whether a description's text ends a sentence: its last
    character, past any closing quote or bracket the text
    carries, is a sentence end (. ! ?). The wholeness test
    (order GZ-2026-12-07-0012, 2026-12-06; the pool skill's
    section 5 governs: a description is never cut mid-thought):
    a description whose served text does not end a sentence
    fails the census by name, the same way an out-of-band
    length does. The record-side cure (whole descriptions
    written at band length, landing as descriptions of record)
    stands at the News desk; this test is the net, not the
    cure, and no standing under it stands excused."""
    t = str(text or "").rstrip()
    closers = ('"', "'", "\u201d", "\u2019", ")")
    while t and t[-1] in closers:
        t = t[:-1].rstrip()
    return t.endswith((".", "!", "?"))


def description_in_band(art):
    """Whether the story's served description stands in the
    band under the band's whole rule, as the census measures
    it: the ceiling binds every description, and the floor
    binds except where under_band_entry excuses the standing."""
    served = len(esc(meta_desc(art)))
    if served > META_DESC_MAX:
        return False
    entry = under_band_entry(art, served)
    return entry is None or entry["excused"]


def lane_label(art):
    return SOURCE_LABEL.get(art.get("source_type") or "", art.get("source_type") or "")


def story_url(art):
    return f"{BASE_URL}/stories/{art['slug']}/"


def article_url(art):
    """The article page's canonical address: /articles/<id>-<slug>/,
    carrying the same registry slug as the story page, so the pair
    shares one name across its two addresses."""
    return f"{BASE_URL}/articles/{art['slug']}/"


def article_href(art):
    return f"/articles/{art['slug']}/"


def headline_href_for(art, article_ids):
    """The headline rule, one form site-wide (the article-link
    cure, 2026-12-03): a story's headline, on every card and in
    every bespoke headline block, links to its article where the
    article stands and to its story page where it does not. The
    rule first stood only on the front page's lead and the day's
    cards; every other card defaulted to the story page, so a
    story whose article stood read as a story with no road
    onward. The census asserts this rule over the rendered set."""
    if article_ids and art["id"] in article_ids:
        return article_href(art)
    return f'/stories/{art["slug"]}/'


def canonical_url_for(art, article_ids):
    """The one URL shape (traffic plan MOVE 2, 2026-12-03): a
    story's canonical address is its article's address where the
    article stands and its story page's address where it does
    not. Every surface that names a story's address in the
    pair's name (canonical tags, both sitemaps, the feed's link
    and guid) reads from this one helper, so the shape stands in
    one place. The story address of an article-standing story
    holds a forwarding stub (render_story_stub) and stands in no
    surface's link."""
    if article_ids and art["id"] in article_ids:
        return article_url(art)
    return story_url(art)


def beat_href(beat):
    if beat == GOOD_NEWS:
        return "/good-news/"
    return f"/beats/{BEAT_SLUGS[beat]}/"


def beat_url(beat):
    return BASE_URL + beat_href(beat)


def standing_beats(articles):
    """The beats holding at least one story in the given (picked)
    dataset. Hub pages render only for these beats, and every
    navigation surface links only to these beats: a beat with no
    picked story has no hub, so no page may link to its address.
    When a later cycle's pick enters a beat, the beat joins this
    set and its hub and nav entries appear in that cycle's render
    by the same rule."""
    return {a.get("beat") for a in articles if a.get("beat")}


def has_image(art):
    """Image item I1: the build renders an image for a story only when
    the record's image_url stands present and non-empty."""
    return bool(str(art.get("image_url") or "").strip())


def image_alt(art):
    """Image item I5, in the Space's own derivation: the record's
    image_alt where it carries one, else "Image accompanying the
    story: " plus the story's headline."""
    alt = str(art.get("image_alt") or "").strip()
    if alt:
        return alt
    return f"Image accompanying the story: {headline_of(art) or ''}"


def image_credit(art):
    """The credit name for a rendered image: the image's own origin
    from the record's image_credit where that field stands, else the
    record's source_name. An empty return means no credit can be
    named, and an image that cannot be credited does not render."""
    credit = str(art.get("image_credit") or "").strip()
    if credit:
        return credit
    return str(art.get("source_name") or "").strip()


def record_image(art):
    """The record's own image, under the standing contract (items I1
    and the credit rule): the record carries a non-empty image_url
    AND a credit can be named. A record image failing the credit
    rule does not render as a sourced photograph on any road."""
    return has_image(art) and bool(image_credit(art))


_OVERLAY = None


def load_overlay():
    """Road A recoveries (build/source-images.json): real images
    recovered from a story's own source where the record itself
    carries none, each entry carrying its image_url and the credit
    that names the image's origin. An entry can also carry a credit
    cure for a story whose record already carries its image: where
    the entry's image_url matches the record's image_url exactly,
    the entry's credit stands as the credit of record for that
    image (see effective_credit). Pipeline state, read fresh on
    first use in a run and never written by the build."""
    global _OVERLAY
    if _OVERLAY is None:
        _OVERLAY = {}
        if OVERLAY_PATH.exists():
            try:
                doc = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
                if isinstance(doc, dict):
                    _OVERLAY = doc
            except ValueError:
                _OVERLAY = {}
    return _OVERLAY


def overlay_entry(art):
    """The story's Road A entry, where one stands usable: a
    non-empty image_url and a credit that can be named (the entry's
    own image_credit where it stands, else the record's credit
    derivation). Returns the entry dict or None."""
    entry = load_overlay().get(str(art.get("id")))
    if not isinstance(entry, dict):
        return None
    if not str(entry.get("image_url") or "").strip():
        return None
    credit = str(entry.get("image_credit") or "").strip() \
        or image_credit(art)
    if not credit:
        return None
    return entry


_LINK_NOTES = None


def load_link_notes():
    """Source-link standing notes (build/source-link-notes.json):
    one entry per story whose source address stands on the record
    but does not open, each entry carrying the record's own
    source_url and the plain-words note the receipt line carries
    beside the link. Pipeline state, read fresh on first use in a
    run and never written by the build."""
    global _LINK_NOTES
    if _LINK_NOTES is None:
        _LINK_NOTES = {}
        if LINK_NOTES_PATH.exists():
            try:
                doc = json.loads(
                    LINK_NOTES_PATH.read_text(encoding="utf-8"))
                if isinstance(doc, dict):
                    _LINK_NOTES = doc
            except ValueError:
                _LINK_NOTES = {}
    return _LINK_NOTES


def link_note_for(art):
    """The standing note for the story's source link, where one
    stands: the entry applies only where the entry's source_url
    matches the record's source_url exactly, so a note recorded
    against one address never lands beside a different link.
    Returns the note text or an empty string."""
    entry = load_link_notes().get(str(art.get("id")))
    if not isinstance(entry, dict):
        return ""
    entry_url = str(entry.get("source_url") or "").strip()
    if not entry_url or entry_url != str(art.get("source_url") or ""):
        return ""
    return str(entry.get("link_note") or "").strip()


_CURES = None


def load_cures():
    """Record cures (build/source-cures.json): supplied field
    values for standing stories, one entry per story, each
    entry carrying the fields it cures (meta_description,
    published_date, headline, and summary in this form) with the
    value's source named on the entry. The Space record
    offers no action that
    writes a supplied field onto a standing story, so the
    supplied field lands here instead: pipeline state in the
    overlay family's class, read fresh on first use in a run,
    never written by the build, and the record itself is
    never edited from this desk."""
    global _CURES
    if _CURES is None:
        _CURES = {}
        if CURES_PATH.exists():
            try:
                doc = json.loads(CURES_PATH.read_text(encoding="utf-8"))
                if isinstance(doc, dict):
                    _CURES = doc
            except ValueError:
                _CURES = {}
    return _CURES


def cure_entry(art):
    """The story's record-cure entry, where one stands: the
    entry dict from build/source-cures.json, or None."""
    entry = load_cures().get(str(art.get("id")))
    return entry if isinstance(entry, dict) else None


def cured_meta_description(art):
    """The overlay's meta_description for the story, where an
    entry stands carrying a non-empty one; else an empty
    string, and the record's own stored text stands."""
    entry = cure_entry(art)
    if entry is None:
        return ""
    return " ".join(str(entry.get("meta_description") or "").split())


def cured_headline(art):
    """The overlay's cured headline for the story, where an
    entry stands carrying a non-empty one; else an empty
    string, and the record's own headline stands."""
    entry = cure_entry(art)
    if entry is None:
        return ""
    return " ".join(str(entry.get("headline") or "").split())


def cured_summary(art):
    """The overlay's cured summary for the story, where an
    entry stands carrying a non-empty one; else an empty
    string, and the record's own summary stands."""
    entry = cure_entry(art)
    if entry is None:
        return ""
    return " ".join(str(entry.get("summary") or "").split())


def headline_of(art):
    """The story's headline as the build serves and measures
    it: the record-cure overlay's cured headline where one
    stands (the Writing gate's ruling and the News desk's
    agreement, landed as entries in build/source-cures.json),
    else the record's own headline. Every surface the record's
    headline serves reads through here (the page titles and
    h1s, the cards and lists, the schema, the share ways, the
    feed and the news sitemap, the card image's drawn headline
    and the headline-derived alt texts), and the census reads
    the served headline through here as it reads the served
    description. The one read that does not: the slug
    derivation, which keeps the record's own headline, because
    a story's address stands from the first slug it receives
    even if the headline is cured afterward."""
    cured = cured_headline(art)
    if cured:
        return cured
    return str(art.get("headline") or "")


def summary_of(art):
    """The story's summary as the build serves and measures
    it: the record-cure overlay's cured summary where one
    stands (cured_summary, landed as entries in
    build/source-cures.json), else the record's own summary,
    whitespace normalized either way. Every surface the
    story's summary serves reads through here (the story and
    article pages' summary paragraphs, the card and lead
    summaries, the schema description and the summary road
    under the head description through story_desc, and the
    feed description), and the census reads the served
    summary through here, so the served text and the
    measured text stay one text."""
    cured = cured_summary(art)
    if cured:
        return cured
    return " ".join(str(art.get("summary") or "").split())


STANDING_LINE_AT_HEAD = "I'm Bolt, the Unhidden News anchor."


def commentary_of(art):
    """The story's commentary as the build serves it: the
    record's own commentary, with the anchor's standing line
    stripped where the line stands as the commentary's exact
    leading sentence (Will's ruling, 2026-12-09: the standing
    line comes out whole; records entered carrying the line
    at the head of the stored commentary serve without it).
    The strip applies to the exact line at the head only;
    any other text stands untouched, and the record itself
    is never edited. Every surface the commentary serves
    reads through here."""
    text = str(art.get("commentary") or "")
    if text.startswith(STANDING_LINE_AT_HEAD):
        text = text[len(STANDING_LINE_AT_HEAD):].lstrip()
    return text


def published_date_of(art):
    """The story's publish date as the build serves and
    measures it: the record-cure overlay's published_date
    where an entry stands carrying a whole date (a full
    year-month-day), else the record's own published_date
    exactly as it stands. A date lands in the overlay only
    where a source of record states the day; no day is ever
    guessed here."""
    entry = cure_entry(art)
    if entry is not None:
        value = str(entry.get("published_date") or "").strip()
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            return value
    return art.get("published_date")


def card_rel(art):
    return f"{CARDS_REL}/card-{art.get('id')}.png"


def card_url(art):
    return BASE_URL + "/" + card_rel(art)


def image_kind(art):
    """Which road carries the story's image, in the order of
    Will's ruling: the record's own image first, a Road A recovery
    second, the site's branded card last. Every story in the
    render carries an image by exactly one road."""
    if record_image(art):
        return "record"
    if overlay_entry(art) is not None:
        return "overlay"
    return "card"


def effective_image_url(art):
    """The address of the image the story's pages render, carry in
    their schema, and name in their share tags: one value in all
    three places, on every page type."""
    kind = image_kind(art)
    if kind == "record":
        return str(art.get("image_url") or "")
    if kind == "overlay":
        return str(overlay_entry(art).get("image_url") or "")
    return card_url(art)


def effective_credit(art):
    """The credit name standing under the story's image: the
    record's derivation on the record road, the entry's credit on
    the Road A road, and the site's own name on the card road, so
    the branded card never reads as a sourced photograph. One
    exception on the record road: where an overlay entry stands
    whose image_url matches the record's image_url exactly, the
    entry's credit cures the record's credit for that same image,
    so a truncated record credit is repaired without editing the
    record. An entry naming a different image never moves a
    record credit."""
    kind = image_kind(art)
    if kind == "record":
        entry = overlay_entry(art)
        if entry is not None:
            entry_url = str(entry.get("image_url") or "").strip()
            entry_credit = str(entry.get("image_credit") or "").strip()
            if entry_url and entry_url == str(art.get("image_url") or "") \
                    and entry_credit:
                return entry_credit
        return image_credit(art)
    if kind == "overlay":
        entry = overlay_entry(art)
        return str(entry.get("image_credit") or "").strip() \
            or image_credit(art)
    return CARD_CREDIT


def effective_alt(art):
    """The alt text for the story's image: the record's alt or its
    headline derivation on the record road, the entry's own plain
    description where the Road A pass recorded one, and on the card
    road a plain statement of what the card is."""
    kind = image_kind(art)
    if kind == "record":
        return image_alt(art)
    if kind == "overlay":
        entry = overlay_entry(art)
        alt = str(entry.get("image_alt") or "").strip()
        return alt or image_alt(art)
    return ("Unhidden News card carrying the headline: "
            f"{headline_of(art) or ''}")


def renders_image(art):
    """Whether the story's pages render an image. Under the image
    standing of 2026-12-03 every story in the render carries one
    (record, Road A recovery, or the branded card), so this stands
    true across the rendered set; the road each image stands by is
    image_kind's to say, and the census reports the split."""
    return image_kind(art) is not None


# ------------------------------------------------- image resizing

def derivative_rel(art, slot):
    return f"{DERIV_REL}/story-{art.get('id')}-{slot}.jpg"


def derivative_url(art, slot):
    return BASE_URL + "/" + derivative_rel(art, slot)


def slot_src(art, variant="feed"):
    """The address a figure's img carries in its slot: the slot's
    derivative where the resizing step produced one for the
    story, else the story's effective image address standing as
    it does today (the card road, and a photograph the step named
    on the fallback road, both render their standing address)."""
    deriv = art.get("_deriv") or {}
    slot = "head" if variant == "lead" else "card"
    return deriv.get(slot) or effective_image_url(art)


def share_image_url(art):
    """The story's link thumbnail (og:image, twitter:image, and
    the schema image field, one value in all three): the head
    derivative where the resizing step produced one, else the
    effective image address."""
    deriv = art.get("_deriv") or {}
    return deriv.get("head") or effective_image_url(art)


def figure_cls(art, variant="feed"):
    """The figure's class: the lead form on the lead variant, and
    the cardfit class standing on the branded card road's figures
    only, so the card's slot takes the card's own ink ground
    under the contain rule (the image fit cure, restored
    2026-12-06)."""
    cls = "story-img lead" if variant == "lead" else "story-img"
    if image_kind(art) == "card":
        cls += " cardfit"
    return cls


def _fetch_image_bytes(url):
    """The source photograph's bytes. The address is quoted
    before the request (story 213's address carries characters
    no request line may carry raw). Raises on any failure; the
    caller names the story on the fallback road."""
    import urllib.parse
    import urllib.request
    safe = urllib.parse.quote(url, safe=":/?&=%#@!$'()*+,;[]~")
    req = urllib.request.Request(
        safe, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def _decode_image(data):
    """A PIL image from fetched bytes, or None where the bytes
    are not an image this build can read. PIL carries no AVIF
    decoder in this environment, so where PIL cannot identify
    the bytes the decode falls to ffmpeg (story 47's overlay
    photograph stands in AVIF), and to heif-convert behind it.
    Bytes that are not image bytes at all (story 174's source
    serves an HTML page at its image address) decode on no road
    and return None."""
    import io
    import subprocess
    import tempfile
    from PIL import Image
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
        return im
    except Exception:
        pass
    suffix = ".bin"
    head = data[:16]
    if b"ftyp" in head:
        suffix = ".avif"
    for tool in ("ffmpeg", "heif-convert"):
        try:
            with tempfile.TemporaryDirectory() as td:
                src = Path(td) / ("src" + suffix)
                dst = Path(td) / "out.png"
                src.write_bytes(data)
                if tool == "ffmpeg":
                    cmd = ["ffmpeg", "-y", "-v", "error", "-i",
                           str(src), str(dst)]
                else:
                    cmd = ["heif-convert", str(src), str(dst)]
                run = subprocess.run(cmd, capture_output=True,
                                     timeout=60)
                if run.returncode == 0 and dst.exists():
                    im = Image.open(dst)
                    im.load()
                    return im.copy()
        except Exception:
            continue
    return None


def _focus_centering(im, crop_w, crop_h):
    """Where the crop window centers, as (x, y) fractions: the
    image's center, weighted toward the busiest band along the
    cropped axis, so the subject the photograph carries stands
    a better chance of standing inside the window than a blind
    center crop gives it. The blend is half center, half the
    busiest band's middle, on the cropped axis only."""
    from PIL import ImageFilter
    w, h = im.size
    small = im.convert("L")
    small.thumbnail((96, 96))
    edges = small.filter(ImageFilter.FIND_EDGES)
    px = edges.load()
    sw, sh = edges.size
    cx, cy = 0.5, 0.5
    try:
        if crop_w < w:  # cropping left and right: busiest column band
            keep = max(1, int(sw * crop_w / w))
            col = [sum(px[x, y] for y in range(sh)) for x in range(sw)]
            best = max(range(sw - keep + 1),
                       key=lambda i: sum(col[i:i + keep]))
            cx = 0.5 * 0.5 + 0.5 * ((best + keep / 2) / sw)
        if crop_h < h:  # cropping top and bottom: busiest row band
            keep = max(1, int(sh * crop_h / h))
            row = [sum(px[x, y] for x in range(sw)) for y in range(sh)]
            best = max(range(sh - keep + 1),
                       key=lambda i: sum(row[i:i + keep]))
            cy = 0.5 * 0.5 + 0.5 * ((best + keep / 2) / sh)
    except Exception:
        return (0.5, 0.5)
    return (cx, cy)


def fit_derivative(im, size):
    """One slot-fit derivative: the photograph cropped to the
    slot's aspect around its focus center and resized straight
    to the slot's size. A source already at the slot's aspect
    takes a straight resize with no crop."""
    from PIL import Image
    tw, th = size
    w, h = im.size
    target = tw / th
    source = w / h
    if abs(source - target) < 0.005:
        out = im.resize((tw, th), Image.LANCZOS)
    else:
        if source > target:
            crop_w, crop_h = int(h * target), h
        else:
            crop_w, crop_h = w, int(w / target)
        cx, cy = _focus_centering(im, crop_w, crop_h)
        left = min(max(int(cx * w - crop_w / 2), 0), w - crop_w)
        top = min(max(int(cy * h - crop_h / 2), 0), h - crop_h)
        out = im.crop((left, top, left + crop_w, top + crop_h))
        out = out.resize((tw, th), Image.LANCZOS)
    if out.mode != "RGB":
        out = out.convert("RGB")
    return out


def load_deriv_manifest(path=None):
    path = path or DERIV_MANIFEST_PATH
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def produce_derivatives(articles, site_dir=None, manifest_path=None):
    """The resizing step (Will's ruling, 2026-12-06), run over
    the standing set before the render: for every story the
    photograph roads carry (the record's own image, or a Road A
    recovery), produce the card and head derivatives from the
    source photograph and stand them on the record as the
    build working _deriv, which the dataset write strips like
    reader_date. A derivative whose manifest entry names the
    story's standing source address, with both files standing
    at the slot sizes, is reused without a fetch. A source the
    step cannot fetch or cannot decode names the story on the
    fallback road instead: the story renders its standing
    address under the contain rule, and the run's report names
    the story and the cause, every run, never silently. The
    branded card road stands outside the step whole: the cards
    keep their own geometry and ground. Returns (produced,
    fallbacks): the count of stories carrying derivatives, and
    a map of story id to the named cause for the rest."""
    from PIL import Image
    site_dir = site_dir or SITE_DIR
    manifest_path = manifest_path or DERIV_MANIFEST_PATH
    manifest = load_deriv_manifest(manifest_path)
    out_dir = site_dir / DERIV_REL
    produced = 0
    fallbacks = {}
    changed = False
    for art in articles:
        if image_kind(art) == "card":
            continue
        sid = str(art.get("id"))
        src_url = effective_image_url(art)
        card_path = site_dir / derivative_rel(art, "card")
        head_path = site_dir / derivative_rel(art, "head")
        entry = manifest.get(sid) or {}
        if entry.get("url") == src_url and card_path.exists() \
                and head_path.exists():
            try:
                with Image.open(card_path) as cim:
                    cok = cim.size == DERIV_CARD_SIZE
                with Image.open(head_path) as him:
                    hok = him.size == DERIV_HEAD_SIZE
            except Exception:
                cok = hok = False
            if cok and hok:
                art["_deriv"] = {
                    "card": derivative_url(art, "card"),
                    "head": derivative_url(art, "head"),
                }
                produced += 1
                continue
        try:
            data = _fetch_image_bytes(src_url)
        except Exception as ex:
            fallbacks[sid] = f"fetch failed: {type(ex).__name__}"
            continue
        im = _decode_image(data)
        if im is None:
            fallbacks[sid] = ("source bytes are not an image this "
                              "build can decode")
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        fit_derivative(im, DERIV_CARD_SIZE).save(
            card_path, "JPEG", quality=82)
        fit_derivative(im, DERIV_HEAD_SIZE).save(
            head_path, "JPEG", quality=82)
        art["_deriv"] = {
            "card": derivative_url(art, "card"),
            "head": derivative_url(art, "head"),
        }
        manifest[sid] = {"url": src_url,
                         "card": list(DERIV_CARD_SIZE),
                         "head": list(DERIV_HEAD_SIZE)}
        changed = True
        produced += 1
    if changed:
        manifest_path.write_text(
            json.dumps(manifest, indent=1, sort_keys=True),
            encoding="utf-8")
    return produced, fallbacks


# ------------------------------------------------------- branded cards

def _font(path, fallback, size, weight=None):
    """A font of record at a size, with its variable weight set
    where the file carries one. Falls back to the static file,
    then to PIL's bundled default, so a card still renders on a
    machine missing the font files (the census's card checks read
    dimensions and format, never the letterforms)."""
    from PIL import ImageFont
    for candidate in (path, fallback):
        if candidate and Path(candidate).exists():
            try:
                font = ImageFont.truetype(str(candidate), size)
                if weight is not None:
                    try:
                        font.set_variation_by_axes([weight])
                    except Exception:
                        pass
                return font
            except Exception:
                continue
    return ImageFont.load_default()


def _card_base():
    from PIL import Image
    return Image.new("RGB", (CARD_W, CARD_H), CARD_BG)


def _paste_mark(canvas, center_x, top, height):
    """The ring mark of record, hash-verified exactly as the
    favicon road verifies it, pasted on its transparency. Where
    the mark cannot be verified the card is not drawn and the
    census fails the run on the missing file."""
    from PIL import Image
    if not FAVICON_SOURCE.exists():
        return False
    raw = FAVICON_SOURCE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != FAVICON_SHA256:
        return False
    mark = Image.open(FAVICON_SOURCE).convert("RGBA")
    width = int(mark.width * height / mark.height)
    mark = mark.resize((width, height), Image.LANCZOS)
    canvas.paste(mark, (int(center_x - width / 2), top), mark)
    return True


def _wrap(draw, text, font, max_width):
    words = str(text or "").split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def _centered(draw, y, text, font, fill):
    w = draw.textlength(text, font=font)
    draw.text(((CARD_W - w) / 2, y), text, font=font, fill=fill)
    return y + font.size + 10


def generate_front_card(dest):
    """The front page's standing thumbnail: the mark, the
    wordmark, and the site's tagline, no story named, so the card
    stands stable while the front page's lead changes."""
    from PIL import ImageDraw
    canvas = _card_base()
    if not _paste_mark(canvas, CARD_W / 2, 64, 240):
        return False
    draw = ImageDraw.Draw(canvas)
    wordmark = _font(FONT_PLAYFAIR, FONT_PLAYFAIR_BOLD, 92, 900)
    _centered(draw, 330, "UNHIDDEN NEWS", wordmark, CARD_WHITE)
    draw.rectangle([CARD_W / 2 - 90, 452, CARD_W / 2 + 90, 458],
                   fill=CARD_GOLD)
    tagline = _font(FONT_INTER, None, 34, 500)
    _centered(draw, 486, SITE_TAGLINE, tagline, CARD_DIM)
    dest.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dest, format="PNG")
    return True


def generate_story_card(art, dest):
    """A story's branded card: the mark, the wordmark, and the
    story's own headline in the site's standing type. The card
    depicts the site's branding and the headline only; it never
    depicts or claims the story's subject."""
    from PIL import ImageDraw
    canvas = _card_base()
    if not _paste_mark(canvas, CARD_W / 2, 40, 150):
        return False
    draw = ImageDraw.Draw(canvas)
    wordmark = _font(FONT_PLAYFAIR, FONT_PLAYFAIR_BOLD, 54, 900)
    _centered(draw, 208, "UNHIDDEN NEWS", wordmark, CARD_WHITE)
    draw.rectangle([CARD_W / 2 - 60, 282, CARD_W / 2 + 60, 287],
                   fill=CARD_GOLD)
    headline = str(headline_of(art) or "")
    size = 58
    while size > 30:
        font = _font(FONT_PLAYFAIR, FONT_PLAYFAIR_BOLD, size, 700)
        lines = _wrap(draw, headline, font, CARD_W - 160)
        if len(lines) <= 3:
            break
        size -= 6
    y = 318
    line_h = int(size * 1.22)
    total_h = line_h * len(lines)
    y = 318 + max(0, (CARD_H - 40 - 318 - total_h) // 2)
    for line in lines[:3]:
        _centered(draw, y, line, font, CARD_WHITE)
        y += line_h
    dest.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dest, format="PNG")
    return True


# ---------------------------------------------------------------- assets

CSS = """/* Self-hosted fonts: Playfair Display and Inter, served from
   the site's own assets (the self-hosting cure, order
   GZ-2026-12-07-0012). The declarations match the standing
   request the page heads carried before the cure, family for
   family, weight for weight, subset for subset, with the
   files standing under assets/fonts in the package. */
/* cyrillic-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/inter-cyrillic-ext.woff2) format('woff2');unicode-range:U+0460-052F, U+1C80-1C8A, U+20B4, U+2DE0-2DFF, U+A640-A69F, U+FE2E-FE2F}
/* cyrillic */
@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/inter-cyrillic.woff2) format('woff2');unicode-range:U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116}
/* greek-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/inter-greek-ext.woff2) format('woff2');unicode-range:U+1F00-1FFF}
/* greek */
@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/inter-greek.woff2) format('woff2');unicode-range:U+0370-0377, U+037A-037F, U+0384-038A, U+038C, U+038E-03A1, U+03A3-03FF}
/* vietnamese */
@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/inter-vietnamese.woff2) format('woff2');unicode-range:U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB}
/* latin-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/inter-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF}
/* latin */
@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/inter-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}
/* cyrillic-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/inter-cyrillic-ext.woff2) format('woff2');unicode-range:U+0460-052F, U+1C80-1C8A, U+20B4, U+2DE0-2DFF, U+A640-A69F, U+FE2E-FE2F}
/* cyrillic */
@font-face{font-family:'Inter';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/inter-cyrillic.woff2) format('woff2');unicode-range:U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116}
/* greek-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/inter-greek-ext.woff2) format('woff2');unicode-range:U+1F00-1FFF}
/* greek */
@font-face{font-family:'Inter';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/inter-greek.woff2) format('woff2');unicode-range:U+0370-0377, U+037A-037F, U+0384-038A, U+038C, U+038E-03A1, U+03A3-03FF}
/* vietnamese */
@font-face{font-family:'Inter';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/inter-vietnamese.woff2) format('woff2');unicode-range:U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB}
/* latin-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/inter-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF}
/* latin */
@font-face{font-family:'Inter';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/inter-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}
/* cyrillic-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:600;font-display:swap;src:url(/assets/fonts/inter-cyrillic-ext.woff2) format('woff2');unicode-range:U+0460-052F, U+1C80-1C8A, U+20B4, U+2DE0-2DFF, U+A640-A69F, U+FE2E-FE2F}
/* cyrillic */
@font-face{font-family:'Inter';font-style:normal;font-weight:600;font-display:swap;src:url(/assets/fonts/inter-cyrillic.woff2) format('woff2');unicode-range:U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116}
/* greek-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:600;font-display:swap;src:url(/assets/fonts/inter-greek-ext.woff2) format('woff2');unicode-range:U+1F00-1FFF}
/* greek */
@font-face{font-family:'Inter';font-style:normal;font-weight:600;font-display:swap;src:url(/assets/fonts/inter-greek.woff2) format('woff2');unicode-range:U+0370-0377, U+037A-037F, U+0384-038A, U+038C, U+038E-03A1, U+03A3-03FF}
/* vietnamese */
@font-face{font-family:'Inter';font-style:normal;font-weight:600;font-display:swap;src:url(/assets/fonts/inter-vietnamese.woff2) format('woff2');unicode-range:U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB}
/* latin-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:600;font-display:swap;src:url(/assets/fonts/inter-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF}
/* latin */
@font-face{font-family:'Inter';font-style:normal;font-weight:600;font-display:swap;src:url(/assets/fonts/inter-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}
/* cyrillic-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/inter-cyrillic-ext.woff2) format('woff2');unicode-range:U+0460-052F, U+1C80-1C8A, U+20B4, U+2DE0-2DFF, U+A640-A69F, U+FE2E-FE2F}
/* cyrillic */
@font-face{font-family:'Inter';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/inter-cyrillic.woff2) format('woff2');unicode-range:U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116}
/* greek-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/inter-greek-ext.woff2) format('woff2');unicode-range:U+1F00-1FFF}
/* greek */
@font-face{font-family:'Inter';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/inter-greek.woff2) format('woff2');unicode-range:U+0370-0377, U+037A-037F, U+0384-038A, U+038C, U+038E-03A1, U+03A3-03FF}
/* vietnamese */
@font-face{font-family:'Inter';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/inter-vietnamese.woff2) format('woff2');unicode-range:U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB}
/* latin-ext */
@font-face{font-family:'Inter';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/inter-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF}
/* latin */
@font-face{font-family:'Inter';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/inter-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}
/* cyrillic */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/playfair-display-cyrillic.woff2) format('woff2');unicode-range:U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116}
/* vietnamese */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/playfair-display-vietnamese.woff2) format('woff2');unicode-range:U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB}
/* latin-ext */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/playfair-display-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF}
/* latin */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/fonts/playfair-display-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}
/* cyrillic */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:800;font-display:swap;src:url(/assets/fonts/playfair-display-cyrillic.woff2) format('woff2');unicode-range:U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116}
/* vietnamese */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:800;font-display:swap;src:url(/assets/fonts/playfair-display-vietnamese.woff2) format('woff2');unicode-range:U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB}
/* latin-ext */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:800;font-display:swap;src:url(/assets/fonts/playfair-display-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF}
/* latin */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:800;font-display:swap;src:url(/assets/fonts/playfair-display-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}
/* cyrillic */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:900;font-display:swap;src:url(/assets/fonts/playfair-display-cyrillic.woff2) format('woff2');unicode-range:U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116}
/* vietnamese */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:900;font-display:swap;src:url(/assets/fonts/playfair-display-vietnamese.woff2) format('woff2');unicode-range:U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB}
/* latin-ext */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:900;font-display:swap;src:url(/assets/fonts/playfair-display-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF}
/* latin */
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:900;font-display:swap;src:url(/assets/fonts/playfair-display-latin.woff2) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD}
:root{
  color-scheme:light dark;
  --bg:#ffffff; --surface:#ffffff; --band:#f7f7f4; --text:#121212;
  --body:#242424; --dim:#6b6b66; --border:#e4e4de; --accent:#a87c14;
  --ink:#121212; --gray-mid:#b9b9b2;
}
@media (prefers-color-scheme:dark){
  :root{
    --bg:#121212; --surface:#121212; --band:#242424; --text:#ffffff;
    --body:#f7f7f4; --dim:#e4e4de; --border:#6b6b66; --accent:#a87c14;
    --ink:#242424; --gray-mid:#6b6b66;
  }
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--body);
  font-family:Inter,-apple-system,"Segoe UI",Roboto,sans-serif;
  font-size:16px;line-height:24px}
a{color:inherit}
img{max-width:100%}
h1,h2,h3,h4,.serif{font-family:"Playfair Display",Georgia,"Times New Roman",serif}
.wrap{max-width:1200px;margin:0 auto;padding:0 16px 80px}
@media (min-width:640px){.wrap{padding:0 24px 80px}}

/* Masthead: the ink band */
.masthead{background:var(--ink);color:#fff}
.masthead .inner{max-width:1200px;margin:0 auto;padding:12px 16px}
@media (min-width:640px){.masthead .inner{padding:24px 24px 20px}}
.masthead .toprow{display:flex;align-items:center;justify-content:space-between;
  gap:12px;overflow:hidden}
.masthead .date,.masthead .stats{font-size:11px;color:rgba(255,255,255,.7);
  white-space:nowrap;margin:0}
@media (min-width:640px){.masthead .date,.masthead .stats{font-size:13px}}
.masthead .date .short{display:inline}
.masthead .date .long{display:none}
@media (min-width:640px){
  .masthead .date .short{display:none}
  .masthead .date .long{display:inline}
}
.masthead .wordmark{display:flex;align-items:center;justify-content:center;
  gap:8px;margin:8px 0 0;text-align:center}
@media (min-width:640px){.masthead .wordmark{gap:12px;margin-top:12px}}
.masthead .wordmark a{font-family:"Playfair Display",Georgia,serif;
  font-weight:900;font-size:32px;line-height:1;letter-spacing:-0.01em;
  color:#fff;text-decoration:none}
@media (min-width:640px){.masthead .wordmark a{font-size:64px}}
.masthead .bolt{width:28px;height:28px;flex:none}
@media (min-width:640px){.masthead .bolt{width:52px;height:52px}}
.masthead .tagline{margin:6px 0 0;text-align:center;font-size:13px;
  color:rgba(255,255,255,.75)}
@media (min-width:640px){.masthead .tagline{margin-top:12px;font-size:14px}}
.masthead .explainer{display:none}
@media (min-width:640px){
  .masthead .explainer{display:block;max-width:576px;margin:10px auto 0;
    text-align:center;font-size:14px;line-height:1.6;color:rgba(255,255,255,.7)}
}
.masthead .explainer .ow{font-weight:600;color:#fff;white-space:nowrap}
.masthead .anchorline{margin:4px 0 0;text-align:center;font-size:11px;
  letter-spacing:.1em;text-transform:uppercase;color:rgba(255,255,255,.55)}
@media (min-width:640px){.masthead .anchorline{margin-top:8px;font-size:12px}}
.masthead .anchorline b{color:rgba(255,255,255,.8)}
.masthead-rule{height:2px;background:var(--accent)}

/* Section navigation: sticky, plain text, wraps at phone width */
.sections{position:sticky;top:0;z-index:20;border-bottom:1px solid var(--border);
  background:var(--bg)}
.sections nav{max-width:1200px;margin:0 auto;padding:0 16px;display:flex;
  flex-wrap:wrap;align-items:center}
@media (min-width:640px){.sections nav{padding:0 24px}}
.sections a{padding:12px;font-size:13.5px;white-space:nowrap;text-decoration:none;
  font-weight:500;color:var(--dim)}
.sections a:hover{color:var(--text)}
.sections a[aria-current="page"]{font-weight:700;color:var(--text);
  text-decoration:underline;text-decoration-color:var(--accent);
  text-decoration-thickness:2px;text-underline-offset:8px}

/* Shared text pieces */
.kicker{font-size:12px;font-weight:700;letter-spacing:.14em;
  text-transform:uppercase;color:var(--accent)}
.chip{display:inline-flex;align-items:center;padding:2px 6px;font-size:11px;
  letter-spacing:.08em;text-transform:uppercase;line-height:1.4}
.chip-proven{background:var(--ink);color:#fff;font-weight:700}
.chip-unconfirmed{border:1px solid var(--border);color:var(--dim);font-weight:600}
.metaline{font-size:13px;color:var(--dim);margin:0}
.imp{font-size:12px;font-weight:600;letter-spacing:.08em;
  text-transform:uppercase;color:var(--dim)}
.kickrow{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.clamp3{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;
  overflow:hidden}

/* Story image: one slot shape per place (items I2, I3) */
figure.story-img{margin:0 0 16px}
figure.story-img .slot{width:100%;overflow:hidden;aspect-ratio:3/2;background:var(--band)}
figure.story-img.lead{margin:0 0 20px}
figure.story-img.lead .slot{aspect-ratio:16/9}
figure.story-img.cardfit .slot{background:#121212}
figure.story-img img{width:100%;height:100%;object-fit:contain;display:block}
figure.story-img figcaption{margin-top:6px;font-size:12px;color:var(--dim)}

/* Coverage */
.coverage p{font-size:13px;line-height:1.65;color:var(--dim);margin:0}
.coverage .bs-lead{font-weight:700;letter-spacing:.08em;
  text-transform:uppercase;color:var(--text)}
.coverage .cov-label{font-size:11px;font-weight:600;letter-spacing:.12em;
  text-transform:uppercase;color:var(--dim)}
.coverage .bar{display:flex;width:100%;margin-top:4px}
.coverage .bar div{height:6px;flex:1}
.coverage .lane-labels{display:flex;width:100%;margin-top:4px;
  font-size:11px;color:var(--dim)}
.coverage .lane-labels span{flex:1;display:flex;align-items:center;gap:4px}
.coverage .lane-labels b{font-weight:600;color:var(--body)}
.coverage .cov-line{margin-top:6px}

/* Commentary: the ink panel (lead form) and the ruled column (feed form) */
.take-lead{background:var(--ink);color:#fff;padding:14px 16px}
.take-lead .tk-kicker,.take-feed .tk-kicker{font-size:12px;font-weight:700;
  letter-spacing:.14em;text-transform:uppercase;color:var(--accent);
  display:flex;align-items:center;gap:6px;margin:0}
.take-lead .tk-kicker .bolt,.take-feed .tk-kicker .bolt{width:13px;height:13px}
.take-lead .tk-body{margin:6px 0 0;font-size:15px;line-height:1.625;
  color:rgba(255,255,255,.92)}
.take-lead .tk-sig{margin:8px 0 0;font-size:11px;font-weight:600;
  letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.55)}
.take-feed{border-top:2px solid var(--text);border-bottom:1px solid var(--border);
  padding:16px 0}
.take-feed .tk-body{margin:8px 0 0;font-size:14px;line-height:1.65;color:var(--body)}
.take-feed .tk-sig{margin:10px 0 0;font-size:11px;font-weight:600;
  letter-spacing:.14em;text-transform:uppercase;color:var(--dim)}

/* Receipt check */
.receipt{font-size:13px;line-height:1.65;color:var(--dim);margin:0}
.receipt .rc-lead{font-weight:700;letter-spacing:.08em;
  text-transform:uppercase;color:var(--body)}
.receipt a{font-weight:500;color:var(--body);text-decoration:underline;
  text-decoration-color:var(--accent);text-underline-offset:2px}
.receipt a:hover{color:var(--accent)}
.pagelink{margin:8px 0 0}
.pagelink a{font-size:12.5px;font-weight:600;color:var(--dim);
  text-decoration:underline;text-decoration-color:var(--accent);
  text-underline-offset:2px}
.pagelink a:hover{color:var(--text)}

/* Filter line */
.filters{display:flex;flex-wrap:wrap;align-items:center;gap:4px 20px;
  border-bottom:1px solid var(--border);padding:8px 0}
@media (min-width:640px){.filters{gap:4px 24px;padding:12px 0}}
.filters .fgroup{display:flex;align-items:center;gap:8px;font-size:12px;
  white-space:nowrap}
@media (min-width:640px){.filters .fgroup{gap:10px;font-size:13px}}
.filters .flabel{font-weight:600;letter-spacing:.08em;
  text-transform:uppercase;color:var(--dim)}
.filters button{background:none;border:none;padding:0;cursor:pointer;
  font:inherit;color:var(--dim)}
.filters button:hover{color:var(--text)}
.filters button[aria-pressed="true"]{font-weight:700;color:var(--text);
  text-decoration:underline;text-underline-offset:4px}
.filters select{border:none;background:transparent;font:inherit;
  font-weight:600;color:var(--body);padding:4px 0}
.filters .clear{font-size:13px;font-weight:600;color:var(--accent);
  text-decoration:underline;text-underline-offset:2px}
.empty-note{color:var(--dim);padding:56px 0;text-align:center}

/* Tier explainer */
.tiers{border-bottom:1px solid var(--border);padding:20px 0}
@media (min-width:640px){.tiers{padding:24px 0}}
.tiers .t-body{margin:6px 0 0;font-size:13px;line-height:1.45;
  color:var(--body)}
@media (min-width:640px){.tiers .t-body{margin-top:8px;font-size:14px;line-height:1.65}}
.tiers .t-note{margin:8px 0 0;max-width:768px;font-size:13px;line-height:1.65;
  color:var(--dim);display:flex;gap:6px;align-items:flex-start}
.tiers .t-note .bolt{width:13px;height:13px;flex:none;margin-top:3px}
.tiers .t-note b{font-weight:600;color:var(--body)}
.tier-pointer{border-bottom:1px solid var(--border);padding:8px 0;
  font-size:12px;line-height:1.45;color:var(--dim);margin:0}
.tier-pointer b{font-weight:600;letter-spacing:.08em;
  text-transform:uppercase;color:var(--body)}
@media (min-width:640px){.tier-pointer{display:none}}
.tiers-desktop{display:none}
@media (min-width:640px){.tiers-desktop{display:block}}
.tiers-phone{display:block}
@media (min-width:640px){.tiers-phone{display:none}}

/* Lead zone */
.leadzone{display:grid;gap:40px;border-bottom:2px solid var(--text);
  padding:40px 0}
@media (min-width:640px){.leadzone{padding:48px 0}}
@media (min-width:1024px){.leadzone{grid-template-columns:minmax(0,1fr) 300px}}
.leadzone h2{font-size:30px;line-height:34px;font-weight:900;color:var(--text);
  margin:10px 0 0}
@media (min-width:640px){.leadzone h2{font-size:40px;line-height:44px}}
.leadzone h2 a,.card h3 a,.card h4 a{text-decoration:none}
.leadzone h2 a:hover,.card h3 a:hover,.card h4 a:hover{text-decoration:underline;
  text-decoration-color:var(--accent);text-underline-offset:4px}
.lead-sum{margin:12px 0 0;font-size:16px;line-height:26px;color:var(--body)}
.leadzone .rail{border-top:1px solid var(--border);padding-top:16px}
@media (min-width:1024px){.leadzone .rail{border-top:none;padding-top:0;
  border-left:1px solid var(--border);padding-left:24px}}
.rail ol{list-style:none;margin:8px 0 0;padding:0}
.rail li{border-bottom:1px solid var(--border);padding:20px 0}
.rail li:last-child{border-bottom:none}
.rail li a{font-family:"Playfair Display",Georgia,serif;font-size:17px;
  line-height:1.4;font-weight:700;color:var(--text);text-decoration:none}
.rail li a:hover{text-decoration:underline;text-decoration-color:var(--accent);
  text-underline-offset:4px}
.rail .r-meta{margin:4px 0 0;display:flex;flex-wrap:wrap;align-items:center;
  gap:8px;font-size:12px;color:var(--dim)}
.glance{margin-top:20px}
.glance .g-intro{margin:8px 0 0;font-size:13px;line-height:1.65;color:var(--dim)}
.glance .g-rows{display:grid;gap:8px;margin-top:12px;font-size:13px;color:var(--body)}
.glance .g-row .g-top{display:flex;justify-content:space-between}
.glance .g-row .g-top .n{color:var(--dim)}
.glance .g-track{margin-top:4px;height:5px;background:var(--border)}
.glance .g-fill{height:100%;background:var(--ink)}
.glance .g-total{margin:12px 0 0;border-top:1px solid var(--border);
  padding-top:10px;font-size:12px;font-weight:600;letter-spacing:.06em;
  text-transform:uppercase;color:var(--dim)}
.stack{display:grid;gap:16px;margin-top:16px}
.stack-sm{display:grid;gap:12px;margin-top:12px}
.stack-xs{display:grid;gap:10px;margin-top:10px}

/* Section heads */
.sectionhead{margin:56px 0 24px}
@media (min-width:640px){.sectionhead{margin-top:64px}}
.sectionhead h2{font-size:24px;line-height:1.25;font-weight:700;
  color:var(--text);margin:6px 0 0}
.sectionhead .rule{margin-top:16px;border-top:1px solid var(--border)}
.section-intro{max-width:768px;font-size:15px;line-height:1.65;
  color:var(--dim);margin:0}

/* Story cards */
.grid{display:grid;column-gap:40px;row-gap:16px}
@media (min-width:768px){.grid{grid-template-columns:repeat(2,1fr)}}
@media (min-width:1280px){.grid.xl3{grid-template-columns:repeat(3,1fr)}}
.card{border-bottom:1px solid var(--border);padding:36px 0;position:relative}
@media (min-width:640px){.card{padding:40px 0}}
.card h3,.card h4{font-size:20px;line-height:24px;font-weight:700;
  color:var(--text);margin:12px 0 0}
.card .sum{margin:10px 0 0;font-size:16px;line-height:26px;color:var(--body)}
.card .metaline{margin-top:12px}
.card .coverage{margin-top:16px}
.card .take-feed{margin-top:16px}
.card .receipt{margin-top:16px}
/* The whole-card link (the card-link cure, 2026-12-19): the
   headline link's hit area stretches over the whole card, so a
   tap anywhere on the card, the photo included, follows the
   headline's road to the story. The card stands positioned so
   the stretch stops at the card's own edge. The one link a
   card carries that is not the headline's road, the receipt
   line's source link, stands raised above the stretch and
   keeps its own road. */
.card h3 a::after,.card h4 a::after{content:"";position:absolute;inset:0}
.card .receipt a{position:relative;z-index:1}
.leadzone .metaline{margin-top:10px}
.leadzone .take-lead{margin-top:16px}
.leadzone .receipt{margin-top:12px}
.gn-lead .metaline{margin-top:10px}
.card .sum.open{margin-top:10px}
.card[hidden]{display:none}

/* Good News band and page */
.gn-band{margin-top:64px;background:var(--band);padding:8px 16px 32px}
@media (min-width:640px){.gn-band{padding:8px 24px 40px}}
.gn-band .sectionhead{margin-top:40px}
.gn-button-row{margin-top:20px;text-align:center}
.btn-ink{display:inline-block;background:var(--ink);color:#fff;
  font-weight:700;font-size:14px;padding:10px 24px;text-decoration:none}
.gn-head{margin-top:24px;background:var(--band);padding:24px 16px}
@media (min-width:640px){.gn-head{padding:32px 24px}}
.gn-head h1{font-size:32px;line-height:36px;font-weight:900;color:var(--text);
  margin:8px 0 0;max-width:768px}
@media (min-width:640px){.gn-head h1{font-size:44px;line-height:48px}}
.gn-head .gn-intro{margin:12px 0 0;max-width:768px;font-size:16px;
  line-height:26px;color:var(--body)}
.gn-head .gn-counts{margin:12px 0 0;font-size:13px;font-weight:600;
  letter-spacing:.06em;text-transform:uppercase;color:var(--dim)}
.gn-lead{border-bottom:2px solid var(--text);padding-bottom:40px;margin-top:40px}
@media (min-width:640px){.gn-lead{padding-bottom:48px}}
.gn-lead h2{font-size:30px;line-height:34px;font-weight:900;color:var(--text);
  margin:10px 0 0}
@media (min-width:640px){.gn-lead h2{font-size:40px;line-height:44px}}
.gn-lead h2 a{text-decoration:none}
.gn-lead h2 a:hover{text-decoration:underline;text-decoration-color:var(--accent);
  text-underline-offset:4px}
.gn-close{margin:32px 0 0;max-width:768px;border-top:1px solid var(--border);
  padding-top:16px;font-size:14px;line-height:1.65;color:var(--dim)}

/* Measure section */
.measure{margin-top:64px}
.measure .m-body{display:grid;gap:12px;max-width:896px;font-size:15px;
  line-height:1.65;color:var(--body)}
.measure .m-body p{margin:0}

/* Story page */
.storypage{padding:24px 0 0}
@media (min-width:640px){.storypage{padding:28px 0 0}}
.backlink{font-size:13px;font-weight:600;color:var(--body);
  text-decoration:none}
.backlink:hover{color:var(--accent);text-decoration:underline;
  text-underline-offset:2px}
.story-article{margin-top:24px;border-bottom:2px solid var(--text);
  padding-bottom:40px}
@media (min-width:640px){.story-article{padding-bottom:48px}}
.story-article h1{font-size:30px;line-height:34px;font-weight:900;
  color:var(--text);margin:10px 0 0;max-width:896px}
@media (min-width:640px){.story-article h1{font-size:40px;line-height:44px}}
.story-article .sum{margin:12px 0 0;font-size:17px;
  line-height:27px;color:var(--body)}
/* Comfort item C2, the measure cure (2026-12-03): the directed
   66-character measure, stood on the story text blocks by class:
   the story page's summary, coverage text, and receipt check, and
   the lead summary. A block carrying this class takes its width
   from here, so no wider max-width stands on those blocks in
   their own rules. The value is calibrated, not nominal: the ch
   unit measures the figure 0, which in Inter runs wider than an
   average character, so 66 average characters stand at 52ch in
   this sheet, verified on the rendered read (the story summary's
   full lines count inside the directed 60 to 70 range). */
.measure66{max-width:52ch}
.addr{margin:16px 0 0;font-size:13px;color:var(--dim)}
.addr a{font-weight:500;color:var(--body);word-break:break-all;
  text-decoration:underline;text-decoration-color:var(--accent);
  text-underline-offset:2px}

/* Article page pieces: subheads, the sources list, the share ways,
   and the weave block */
.story-article h2.sub{font-size:22px;line-height:1.3;font-weight:700;
  color:var(--text);margin:32px 0 0}
.sources{margin-top:32px;border-top:1px solid var(--border);padding-top:8px}
.sources ul{margin:10px 0 0;padding-left:20px;font-size:14px;
  line-height:1.65;color:var(--body)}
.sources li{margin-top:6px}
.sources a{font-weight:500;color:var(--body);text-decoration:underline;
  text-decoration-color:var(--accent);text-underline-offset:2px}
.shareways{margin-top:24px;border-top:1px solid var(--border);
  padding-top:16px;display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px}
.shareways .sw-label{font-size:12px;font-weight:700;letter-spacing:.14em;
  text-transform:uppercase;color:var(--accent)}
.shareways a{font-size:13.5px;font-weight:600;color:var(--body);
  text-decoration:underline;text-decoration-color:var(--accent);
  text-underline-offset:2px}
.shareways a:hover{color:var(--accent)}
.weave{margin-top:40px;border-top:2px solid var(--text);padding-top:8px}
.weave ul{list-style:none;margin:12px 0 0;padding:0}
.weave li{border-bottom:1px solid var(--border);padding:12px 0}
.weave li a{font-family:"Playfair Display",Georgia,serif;font-size:17px;
  line-height:1.4;font-weight:700;color:var(--text);text-decoration:none}
.weave li a:hover{text-decoration:underline;text-decoration-color:var(--accent);
  text-underline-offset:4px}
.weave .w-kind{font-size:11px;font-weight:600;letter-spacing:.1em;
  text-transform:uppercase;color:var(--dim);margin-right:8px}

/* Hub head */
.hub-head{margin-top:40px}
.hub-head .countline{margin-top:16px;font-size:13px;color:var(--dim)}

/* Signup (emitted only when the build flag stands on) */
.signup{border-top:2px solid var(--text);margin-top:48px;padding-top:24px}
.signup h2{font-size:24px;font-weight:700;color:var(--text);margin:6px 0 0}
.signup p{margin:8px 0 0;max-width:640px;font-size:15px;line-height:1.65}
.signup form{margin-top:16px;display:flex;gap:12px;flex-wrap:wrap}
.signup input[type="email"]{font:inherit;padding:9px 12px;
  border:1px solid var(--border);background:var(--bg);color:var(--body);
  flex:1 1 240px}
.signup button{font:inherit;background:var(--ink);color:#fff;border:none;
  padding:9px 20px;cursor:pointer;font-weight:700}

/* Follow block (order GZ-2026-12-07-0039): one standing block
   on every page above the footer, on the masthead ink ground. */
.follow{background:var(--ink);color:#fff;margin-top:48px;
  padding:24px 16px 28px}
.follow .follow-head{font-family:"Playfair Display",Georgia,serif;
  font-size:22px;font-weight:800;margin:0 0 14px;color:#fff}
.follow ul{list-style:none;margin:0;padding:0;display:flex;
  flex-wrap:wrap;gap:10px 24px}
.follow li{margin:0}
.follow a{color:#fff;font-size:16px;font-weight:600;
  text-decoration:none}
.follow a:hover{text-decoration:underline;
  text-decoration-color:var(--accent);text-underline-offset:3px}

/* In-body follow band (Will's order, 2026-12-10): the follow
   block's own ink ground and type, standing in the body of
   the page; the band adds the bottom margin the foot block
   does not need, so the section after it keeps its spacing. */
.follow-band{margin-bottom:8px}

/* Footer */
footer.site{border-top:1px solid var(--border);margin-top:40px;
  padding:16px 0 8px;font-size:12.5px;line-height:1.65;color:var(--dim)}
footer.site p{margin:0;max-width:1200px}
footer.site b{color:var(--body)}
footer.site .marks-line{margin-top:10px}
"""

JS = """/* Unhidden News feed behaviour: the Space's filter line (Mark, Source,
   Sort) over the front page's fall sections and the beat hubs. State
   rides in the URL hash so a filtered view can be linked and read
   back: #mark=Proven&source=outlet&sort=newest. With no script, every
   card stands visible in the build's standing order. */
(function () {
  var scope = document.querySelector('[data-feed-scope]');
  if (!scope) return;
  var cards = Array.prototype.slice.call(scope.querySelectorAll('.card'));
  var empty = document.querySelector('[data-feed-empty]');
  var clearBtn = document.querySelector('[data-clear-filters]');
  var select = document.querySelector('[data-sort-select]');
  var state = { mark: 'All', source: 'All', sort: 'importance' };

  function readHash() {
    var h = window.location.hash.replace(/^#/, '');
    h.split('&').forEach(function (pair) {
      var kv = pair.split('=');
      if (kv.length === 2 && state.hasOwnProperty(kv[0])) {
        state[kv[0]] = decodeURIComponent(kv[1]);
      }
    });
  }
  function writeHash() {
    var parts = [];
    if (state.mark !== 'All') parts.push('mark=' + encodeURIComponent(state.mark));
    if (state.source !== 'All') parts.push('source=' + encodeURIComponent(state.source));
    if (state.sort !== 'importance') parts.push('sort=' + encodeURIComponent(state.sort));
    var url = parts.length ? '#' + parts.join('&') : window.location.pathname;
    window.history.replaceState(null, '', url);
  }
  function press(group, value) {
    document.querySelectorAll('[data-filter="' + group + '"]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-value') === value ? 'true' : 'false');
    });
  }
  function sortKey(c) {
    return {
      imp: Number(c.getAttribute('data-importance') || 0),
      house: Number(c.getAttribute('data-house') || 0),
      created: c.getAttribute('data-created') || '',
      blind: c.getAttribute('data-blindspot') === '1' ? 1 : 0
    };
  }
  function apply() {
    var gridList = [];
    cards.forEach(function (c) {
      if (gridList.indexOf(c.parentNode) === -1) gridList.push(c.parentNode);
    });
    gridList.forEach(function (grid) {
      var mine = cards.filter(function (c) { return c.parentNode === grid; });
      mine.sort(function (a, b) {
        var ka = sortKey(a), kb = sortKey(b);
        if (state.sort === 'newest') return kb.created.localeCompare(ka.created) || kb.house - ka.house;
        if (state.sort === 'house') return ka.house - kb.house;
        if (state.sort === 'blindspot') return (kb.blind - ka.blind) || (kb.imp - ka.imp) || (ka.house - kb.house);
        return (kb.imp - ka.imp) || (ka.house - kb.house);
      });
      mine.forEach(function (c) { grid.appendChild(c); });
    });
    var shown = 0;
    cards.forEach(function (c) {
      var ok = (state.mark === 'All' || c.getAttribute('data-mark') === state.mark) &&
               (state.source === 'All' || c.getAttribute('data-source') === state.source);
      c.hidden = !ok;
      if (ok) shown += 1;
    });
    if (empty) empty.hidden = shown !== 0;
    if (clearBtn) clearBtn.hidden = !(state.mark !== 'All' || state.source !== 'All' || state.sort !== 'importance');
    press('mark', state.mark);
    press('source', state.source);
    if (select) select.value = state.sort;
    writeHash();
  }
  document.querySelectorAll('[data-filter]').forEach(function (b) {
    b.addEventListener('click', function () {
      state[b.getAttribute('data-filter')] = b.getAttribute('data-value');
      apply();
    });
  });
  if (select) {
    select.addEventListener('change', function () {
      state.sort = select.value;
      apply();
    });
  }
  if (clearBtn) {
    clearBtn.addEventListener('click', function () {
      state = { mark: 'All', source: 'All', sort: 'importance' };
      apply();
    });
  }
  readHash();
  apply();
})();

/* The copy-link way on article pages: a plain anchor carrying the
   article's own address; the script adds only the clipboard act,
   and without it the anchor still stands as a working link. No
   platform script, no tracker, no embedded widget stands anywhere
   in this file. */
(function () {
  document.querySelectorAll('[data-copy-link]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (!(navigator.clipboard && navigator.clipboard.writeText)) return;
      e.preventDefault();
      navigator.clipboard.writeText(a.href).then(function () {
        var old = a.textContent;
        a.textContent = 'Link copied';
        setTimeout(function () { a.textContent = old; }, 2000);
      }, function () {});
    });
  });
})();
"""


# ---------------------------------------------------------------- partials

BOLT_SVG = (
    '<svg aria-hidden="true" viewBox="0 0 24 24" class="bolt" '
    'fill="var(--accent)"><path d="M13 2 4.5 13.5H11L9.8 22 19 10h-6.5L13 2z"/></svg>'
)
BOLT_SVG_SMALL = (
    '<svg aria-hidden="true" viewBox="0 0 24 24" class="bolt" '
    'fill="var(--accent)" style="width:13px;height:13px">'
    '<path d="M13 2 4.5 13.5H11L9.8 22 19 10h-6.5L13 2z"/></svg>'
)
OUTLET_SVG = (
    '<svg aria-hidden="true" viewBox="0 0 18 24" '
    'style="width:9px;height:12px;flex:none" fill="none" '
    'stroke="var(--accent)" stroke-width="1.6" stroke-linecap="round">'
    '<rect x="1.2" y="1.2" width="15.6" height="21.6" rx="3"/>'
    '<path d="M6 6.5v3M12 6.5v3M6 14.5v3M12 14.5v3"/></svg>'
)
# The font links stood here until the self-hosting cure (order
# GZ-2026-12-07-0012, 2026-12-06): every head carried a
# preconnect and a stylesheet link to the Google Fonts hosts.
# The heads carry no font references now; the two families
# (Playfair Display 700, 800, 900 and Inter 400, 500, 600, 700,
# the standing request's own weights) are declared at the top
# of the CSS above and served from the site's own assets, and
# the census asserts no rendered page and no byte of the
# stylesheet names a Google Fonts host, and that every font
# file the declarations name stands in the package.

# Wording item 3 (2026-12-03): the marks explanation, passed at the
# Writing desk's gate and placed word for word, no word moved, no
# punctuation changed. Amended 2026-12-26 under Will's 2026-12-13
# plain-words order ("receipts" out, "proof"/"sources" in its place).
FOOTER_MARKS_LINE = (
    "How my marks work: every story comes with its sources, and the "
    "mark is my call on the check. Proven means the sources checked "
    "out. Unconfirmed means I couldn't check them to that standard yet, "
    "so I tell you whose word it rests on."
)


def head_html(title, description, canonical, extra="", image_url="",
              og_type="website"):
    og_image = ""
    if image_url:
        og_image = (
            f'\n<meta property="og:image" content="{esc(image_url)}">'
            f'\n<meta name="twitter:image" content="{esc(image_url)}">'
        )
    # A page carrying a link thumbnail declares the large-image
    # card, so the thumbnail stands at full size in the share
    # surface; a page without one keeps the summary card.
    card_type = "summary_large_image" if image_url else "summary"
    return f"""<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="msvalidate.01" content="5112B044340E26165425C1DA3AAC65D1" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:site_name" content="Unhidden News">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">{og_image}
<meta name="twitter:card" content="{card_type}">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<link rel="alternate" type="application/rss+xml" title="Unhidden News" href="/feed.xml">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="stylesheet" href="/assets/style.css">
{extra}</head>"""


def count_noun(n, singular, plural):
    """A count with its noun in the right number: "1 story",
    "N stories". The masthead and count lines read through this so
    the grammar stands exact at one (audit item 4, 2026-12-03)."""
    return f"{n} {singular if n == 1 else plural}"


def masthead_html(current="", total=0, blindspots=0, build_now=None,
                  standing=None, home=False):
    """The masthead. Its count line is the page's own (audit item 4):
    each caller passes the counts of the page's own scope, the front
    page its standing set's, a beat page its beat's, a story or
    article page its beat's. The outlet explainer stands on the
    homepage only (audit item 2): content opens every other page.
    The anchor line speaks in the first person with no name on
    it (audit item 11, restated by the name ruling of
    2026-12-26): the voice is nameless. On the homepage
    the wordmark line itself is the page's h1, in its standing form
    and styling (Supervisor re-audit, 2026-12-03); every other page
    keeps the wordmark as a plain paragraph, so no other page's
    heading structure moves."""
    now = build_now or datetime.now(timezone.utc)
    nav_beats = [b for b in NAV_ORDER if standing is None or b in standing]
    items = [("Front Page", "/")] + [(b, beat_href(b)) for b in nav_beats]
    items.append(("Blindspots", "/blindspots/"))
    # The Archive road (2026-12-31, the 19:12 SEO check cure):
    # every ledger-standing published page stands linked from
    # the archive, so a restored page whose record no longer
    # loads is never an orphan. The label is the one new nav
    # word the cure carries; it stands named for the Writing
    # gate in the cure's landing report.
    items.append(("Archive", "/archive/"))
    nav = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if label == current else ""}>{esc(label)}</a>'
        for label, href in items
    )
    stats = ""
    if total:
        stats = (
            f"{count_noun(total, 'story', 'stories')} \u00b7 "
            f"{count_noun(blindspots, 'blindspot', 'blindspots')}"
        )
    explainer = ""
    if home:
        explainer = (
            f'\n<p class="explainer">One word before we start: '
            f'<span class="ow">{OUTLET_SVG} Outlet</span> '
            f'<span class="ow">(news outlet)</span> means a news '
            f'company like Reuters, AP or the BBC that ran the story. '
            f'Yes, <em>outlet</em>. The kind that puts out news, not '
            f'the kind that puts out electricity. The current jokes are '
            f'on me.</p>'
        )
    wordmark_tag = "h1" if home else "p"
    return f"""<header class="masthead">
<div class="inner">
<div class="toprow">
<p class="date"><span class="short">{esc(ct_label_short(now))}</span><span class="long">{esc(ct_label(now))}</span></p>
<p class="stats">{esc(stats)}</p>
</div>
<{wordmark_tag} class="wordmark">{BOLT_SVG}<a href="/">UNHIDDEN NEWS</a></{wordmark_tag}>
<p class="tagline">{esc(SITE_TAGLINE)}</p>{explainer}
<p class="anchorline">{esc(ANCHOR_LINE)}</p>
</div>
<div class="masthead-rule" aria-hidden="true"></div>
</header>
<div class="sections"><nav>
{nav}
</nav></div>"""


def signup_form_html():
    """The signup form, emitted only when SIGNUP_OPEN stands on in
    build/settings.json. A Netlify Forms form: at deploy, submissions
    land in Netlify's form handling on the site's own side."""
    return f"""<div class="signup">
<span class="kicker">Unhidden News by email</span>
<h2>Get the stories they buried, in your inbox</h2>
<p>{esc(SIGNUP_WORDING)}</p>
<form name="unhidden-news-signup" method="POST" action="/thanks/" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="unhidden-news-signup">
<p hidden><label>Do not fill this out: <input name="bot-field"></label></p>
<label>Email <input type="email" name="email" required autocomplete="email"></label>
<button type="submit">Sign up</button>
</form>
</div>"""


# The follow block's profile set (order GZ-2026-12-07-0039,
# 2026-12-07): the Unhidden News profiles of record, each address
# confirmed by the News desk from a live account read and verified
# live again in the build run that placed the block (the address
# answers and the page it lands on carries the profile). A profile
# joins this list only when both reads stand; a profile that does
# not verify stays off the page and stands named in the landing
# report, never linked on a guess. Held off the set in the
# placing run, each named in that run's report: Threads (no
# profile stands for the handle yet; its creation is staged
# behind the Instagram sign-in), Reddit and Rumble (the placing
# run's live read met the platforms' bot walls and could not
# carry the profile, so the run's verification test stood
# unmet). Reddit and Rumble joined the set on Will's order of
# 2026-12-10, on the News Anchor desk's confirmed set of record
# (live and verified 2026-12-07); the placing run's fetch limits
# on those two platforms stand named as limits in that run's
# report. The gated set stands off the page whole on the order:
# TikTok, LinkedIn, Tumblr, Pinterest, Discord.
SOCIAL_PROFILES = [
    ("Facebook", "https://www.facebook.com/unhiddennews"),
    ("Instagram", "https://www.instagram.com/unhidden_news"),
    ("X", "https://x.com/unhiddennews"),
    ("YouTube", "https://www.youtube.com/@UnhiddenNews"),
    ("Bluesky", "https://bsky.app/profile/unhiddennews.bsky.social"),
    ("Mastodon", "https://mastodon.social/@unhiddennews"),
    ("Reddit", "https://www.reddit.com/user/UnhiddenNews/"),
    ("Rumble", "https://rumble.com/user/unhiddennews"),
    ("Medium", "https://medium.com/@unhiddennews"),
    ("Substack", "https://unhiddennews.substack.com"),
]


def follow_html():
    """The follow block (order GZ-2026-12-07-0039): one standing
    block rendered from this one place into every page the build
    renders, standing as its own element above the footer. Each
    profile is named in plain words with its working link, and
    the list is the verified set of record (SOCIAL_PROFILES);
    the census asserts the block's standing on every rendered
    page and that every link it carries stands in that set."""
    links = "\n".join(
        f'<li><a href="{esc(url)}">{esc(name)}</a></li>'
        for name, url in SOCIAL_PROFILES
    )
    return f"""<div class="follow">
<p class="follow-head">Follow Unhidden News</p>
<ul>
{links}
</ul>
</div>"""


def follow_band_html():
    """The in-body follow band (Will's order, 2026-12-10): the
    same standing block, rendered from the same SOCIAL_PROFILES
    set, carried into the body of the page where a landing
    reader meets it without going to the foot. The above-footer
    block stands as it stood; the band is a second standing of
    the same block, not a second list. It stands on the front
    page under the lead zone, and at the end of every article
    page and story page body. The band carries the follow class
    with its own band class, so the census, which reads the
    block that stands above the footer, keeps reading that
    block, and the band's links are the same set by construction."""
    links = "\n".join(
        f'<li><a href="{esc(url)}">{esc(name)}</a></li>'
        for name, url in SOCIAL_PROFILES
    )
    return f"""<div class="follow follow-band">
<p class="follow-head">Follow Unhidden News</p>
<ul>
{links}
</ul>
</div>"""


def footer_html(signup_open, last_fetched=""):
    form = signup_form_html() if signup_open else ""
    checked = fetched_label(last_fetched)
    checked_line = f" Last checked {checked}." if checked else ""
    return f"""{form}
{follow_html()}
<footer class="site">
<p><b>Proven</b> means I reached a primary receipt, like a filing, document, ruling or direct record, and you can open it at the source link. <b>Unconfirmed</b> means the claim still rests on someone\u2019s word, and I say whose. The coverage line on each story shows who carried it and who skipped it in the feeds I watch. The biggest stories go first.{checked_line}</p>
<p class="marks-line">{esc(FOOTER_MARKS_LINE)}</p>
</footer>"""


def chip_html(mark):
    cls = "chip-proven" if mark == "Proven" else "chip-unconfirmed"
    title = (
        "Proven \u2013 earned by a check against a primary receipt"
        if mark == "Proven"
        else "Unconfirmed \u2013 not yet checked to a receipt"
    )
    return f'<span class="chip {cls}" title="{esc(title)}">{esc(mark)}</span>'


def kicker_row(left, art, extra=""):
    return (
        f'<div class="kickrow"><span class="kicker">{esc(left)}</span>'
        f"{chip_html(art.get('mark'))}{extra}</div>"
    )


def meta_line(art):
    bits = [
        esc(art.get("source_name")),
        esc(lane_label(art)),
        esc(art.get("region_group")),
    ]
    if art.get("country"):
        bits.append(esc(art.get("country")))
    # The metaline's last bit is the story's reader date
    # (reader_date, the visible-date cure of 2026-12-04): the
    # standing date rule's cascade, not published_date alone, so
    # a story whose record carries no published_date still
    # carries its date here, from its created_at.
    date = reader_date(art)
    if date:
        bits.append(esc(date))
    return f'<p class="metaline">{" \u00b7 ".join(b for b in bits if b)}</p>'


def date_span(art):
    """The story's reader date as a kicker-row span, the Good
    News card's standing form: the date standing beside the mark
    at the headline, so a post carries its date in the sightline
    where the reader first meets it, not only under the summary.
    Empty where no road dates the story; the census fails the
    run there instead of shipping a dateless post."""
    date = reader_date(art)
    return f'<span class="metaline">{esc(date)}</span>' if date else ""


def story_image_html(art, variant="feed", loading="lazy"):
    """Items I1 to I5 with the credit rule, under the image standing
    of 2026-12-03: every story renders an image, by the record road,
    the Road A recovery road, or the branded card road (image_kind
    names the road). The lead variant runs at the lead block's full
    width in a 16:9 slot above the headline (the Space's
    StoryImage); the feed variant shares one 3:2 slot on every
    card. The credit line stands directly under the image:
    "Image: " plus the credit the road carries. No figure-hiding
    handler stands on the img (the erasure cure, 2026-12-03): a
    load that fails in a reader's browser leaves the figure, its
    alt text, and its credit line standing, so the failure reads
    as a failure instead of silently erasing the image. The
    loading road (Kali audit second-wave item 5, 2026-12-03):
    every figure loads lazy by default, except the first card
    below the day count line, whose image loads eager with high
    fetch priority -- that card's slot is a reserved 3:2 space
    standing directly under the line, and lazy left it blank for
    about 300px at phone width until the reader scrolled near
    enough to start the load, so the first card's image starts
    with the page and stands filled before the reader scrolls
    there. The lead stays lazy (fixture Case O)."""
    if not renders_image(art):
        return ""
    cls = figure_cls(art, variant)
    fetch = ' fetchpriority="high"' if loading == "eager" else ""
    return (
        f'<figure class="{cls}"><div class="slot">'
        f'<img src="{esc(slot_src(art, variant))}" '
        f'alt="{esc(effective_alt(art))}" '
        f'loading="{loading}"{fetch}>'
        f"</div>"
        f"<figcaption>Image: {esc(effective_credit(art))}</figcaption></figure>"
    )


def coverage_html(art, measure=False):
    covered = art.get("covered_by") or ""
    missed = art.get("missed_groups") or ""
    lane = lane_label(art)
    mcls = ' class="measure66"' if measure else ""
    if art.get("is_blindspot"):
        return (
            '<div class="coverage" aria-label="Coverage breakdown">'
            f'<p{mcls}><span class="bs-lead">Blind spot \u2013 one lane only. </span>'
            f"Covered by {esc(covered)} ({esc(lane)} only). "
            f"Not in the feeds we monitor from: {esc(missed)}.</p></div>"
        )
    lanes = [("witness", "Witness", "var(--ink)"), ("local", "Local", "var(--dim)"),
             ("outlet", "Outlet", "var(--gray-mid)")]
    segs = ""
    labels = ""
    for key, label, tone in lanes:
        on = (art.get("source_type") or "") == key
        bg = tone if on else "var(--border)"
        op = "1" if on else "0.45"
        segs += f'<div style="background:{bg};opacity:{op}"></div>'
        icon = OUTLET_SVG if key == "outlet" else ""
        labels += (
            f"<span>{icon}{label} <b>{'100%' if on else '0%'}</b></span>"
        )
    return (
        '<div class="coverage" aria-label="Coverage breakdown">'
        '<span class="cov-label">Coverage</span>'
        f'<div class="bar" role="img" aria-label="Covered by {esc(lane)} sources only in our feed">{segs}</div>'
        f'<div class="lane-labels">{labels}</div>'
        f'<p class="cov-line{" measure66" if measure else ""}">Covered by {esc(covered)}. '
        f"Not in the feeds we monitor from: {esc(missed)}.</p></div>"
    )


def take_html(art, variant="feed", article=False):
    if not art.get("commentary"):
        return ""
    # The section heading and the standing line (the settled
    # site form, Writing gate re-settlement and Will's ruling
    # of 2026-12-09 at 14:02 CT): the heading reads "Commentary"
    # on every website surface this function serves, article
    # pages, story pages, cards, and the Good News lead alike,
    # whole and alone, with no label line under the heading,
    # and the anchor's standing line stands retired whole,
    # rendering nowhere at the head of the commentary. The
    # served commentary reads through commentary_of, which
    # strips the standing line where a record carries the line
    # at the head of its stored commentary; the record is never
    # edited. The signature line that stood under the commentary
    # is out whole (Will, 2026-12-26): the voice is nameless, no
    # byline or sign-off names it, and no take label stands over
    # the block; the opinion stands under "Commentary" alone.
    kicker = "Commentary"
    if variant == "lead":
        return (
            '<div class="take-lead">'
            f'<p class="tk-kicker">{BOLT_SVG_SMALL} {kicker}</p>'
            f'<p class="tk-body">{esc(commentary_of(art))}</p></div>'
        )
    return (
        '<div class="take-feed">'
        f'<p class="tk-kicker">{BOLT_SVG_SMALL} {kicker}</p>'
        f'<p class="tk-body">{esc(commentary_of(art))}</p></div>'
    )


def receipt_html(art, measure=False):
    note = str(art.get("verification_note") or "")
    if not note:
        return ""
    checked = art.get("mark") == "Proven" and not note.startswith("Could not")
    lead = "How this was checked: " if checked else "Could not be checked: "
    body = re.sub(
        r"^Could not be checked\s*[\u2014\u2013-]\s*", "", note, flags=re.I)
    body = re.sub(r"^Could not be checked:\s*", "", body, flags=re.I)
    body = re.sub(r"^Could not be checked to a receipt:\s*", "", body, flags=re.I)
    note = link_note_for(art)
    standing = f" {esc(note)}" if note else ""
    return (
        f'<p class="receipt{" measure66" if measure else ""}"><span class="rc-lead">{esc(lead)}</span>'
        f"{esc(body)} "
        f'<a href="{esc(art.get("source_url"))}" rel="noopener">'
        f"Read the coverage at {esc(art.get('source_name'))} \u2192</a>{standing}</p>"
    )


URL_IN_TEXT = re.compile(r"https?://[^\s<>\"')\]]+")


def sources_list_html(art):
    """The article's sources list, standing at the end of every
    article (the article standard): the story's original source,
    linked, first; then every other receipt the record names that
    carries its own address, linked, in the order the record's text
    names them; then the check note itself as a plain item, which
    is where the dockets and documents the record names stand in
    text where no address stands. Nothing stands in the list that
    the record does not carry."""
    src = str(art.get("source_url") or "")
    items = [
        f'<li><a href="{esc(src)}" rel="noopener">'
        f"{esc(art.get('source_name'))}</a> \u2013 the original source</li>"
    ]
    seen = {src}
    for field in ("summary", "verification_note", "commentary"):
        for raw in URL_IN_TEXT.findall(str(art.get(field) or "")):
            url = raw.rstrip(".,;:")
            if url in seen:
                continue
            seen.add(url)
            host = re.sub(r"^https?://", "", url).split("/")[0]
            items.append(
                f'<li><a href="{esc(url)}" rel="noopener">{esc(host)}</a></li>')
    note = str(art.get("verification_note") or "").strip()
    if note:
        items.append(f"<li>{esc(note)}</li>")
    return (
        '<div class="sources"><h2 class="sub">Sources</h2><ul>'
        + "".join(items)
        + "</ul></div>"
    )


def share_html(art):
    """The share ways on the article's face, in its closing stretch
    beside the sources list (Will's order): X, Facebook, WhatsApp,
    and email, each a plain share-intent link carrying the article's
    own canonical address and its headline, plus the copy-link way
    beside them as a reader's tool, named as the extra it is. Plain
    links only: no platform scripts, no trackers, no widgets."""
    url = article_url(art)
    headline = str(headline_of(art) or "")
    enc_url = quote(url, safe="")
    enc_text = quote(headline, safe="")
    x = f"https://twitter.com/intent/tweet?url={enc_url}&text={enc_text}"
    fb = f"https://www.facebook.com/sharer/sharer.php?u={enc_url}"
    wa = f"https://wa.me/?text={quote(headline + ' ' + url, safe='')}"
    mail = (
        f"mailto:?subject={enc_text}"
        f"&body={quote(headline + chr(10) + url, safe='')}"
    )
    return (
        '<div class="shareways">'
        '<span class="sw-label">Share this article</span>'
        f'<a href="{esc(x)}" rel="noopener">Share on X</a>'
        f'<a href="{esc(fb)}" rel="noopener">Share on Facebook</a>'
        f'<a href="{esc(wa)}" rel="noopener">Share on WhatsApp</a>'
        f'<a href="{esc(mail)}">Share by email</a>'
        f'<a href="{article_href(art)}" data-copy-link>Copy link</a>'
        "</div>"
    )


def related_set(art, standing):
    """The weave's related set for a page (W4): the same beat first,
    then pages sharing the story's subject (its country, then its
    region group), then the rest of the standing set, every step in
    pick-rank order. Never a random rotation and never the newest
    pages by default."""
    ranked = pick_rank_order(
        [a for a in standing if a["id"] != art["id"]])
    same_beat = [a for a in ranked if a.get("beat") == art.get("beat")]
    shared = [
        a for a in ranked
        if a not in same_beat
        and ((art.get("country") and a.get("country") == art.get("country"))
             or (art.get("region_group")
                 and a.get("region_group") == art.get("region_group")))
    ]
    rest = [a for a in ranked if a not in same_beat and a not in shared]
    return (same_beat + shared + rest)[:4]


def card_html(art, house_idx, good_news=False, headline_href=None,
              image_loading="lazy", light=False):
    """A story's card. The full form carries the coverage
    breakdown, the take, and the check note under the summary.
    The light form (the front page's cards, the reader-friendly
    cure of 2026-12-05) carries the image with its credit, the
    headline, the summary, and the metaline only -- the full
    take and the full check note stand on the story's own
    pages -- and a blindspot card carries the one-line blind
    spot statement in place of the repeating lane list. The
    whole card is the headline's link (the card-link cure,
    2026-12-19): the CSS stretches the headline link's hit area
    over the whole card, the photo included, so a tap anywhere
    on the card follows the headline's road; the receipt line's
    source link stands raised above the stretch and keeps its
    own road. The census asserts the stretch stands."""
    href = headline_href or f'/stories/{art["slug"]}/'
    if good_news:
        extra = date_span(art)
        head = kicker_row(art.get("country") or "World", art, extra)
        tag = "h4"
        blocks = [
            story_image_html(art, loading=image_loading),
            head,
            f'<{tag}><a href="{href}">{esc(headline_of(art))}</a></{tag}>',
            f'<p class="sum open">{esc(summary_of(art))}</p>',
            meta_line(art),
        ]
        if not light:
            blocks += [take_html(art, "feed"), receipt_html(art)]
    else:
        blocks = [
            story_image_html(art, loading=image_loading),
            kicker_row(art.get("beat"), art),
            f'<h3><a href="{href}">{esc(headline_of(art))}</a></h3>',
            f'<p class="sum clamp3">{esc(summary_of(art))}</p>',
            meta_line(art),
        ]
        if light:
            if art.get("is_blindspot"):
                # The one-line blind spot statement, the
                # standing single-lane form, in place of the
                # lane list (the reader-friendly cure,
                # 2026-12-05).
                blocks.append(coverage_html(art))
        else:
            blocks += [
                coverage_html(art),
                take_html(art, "feed"),
                receipt_html(art),
            ]
    body = "".join(b for b in blocks if b)
    return (
        f'<article class="card" data-mark="{esc(art.get("mark"))}" '
        f'data-source="{esc(art.get("source_type"))}" '
        f'data-importance="{esc(art.get("importance") or 0)}" '
        f'data-blindspot="{1 if art.get("is_blindspot") else 0}" '
        f'data-created="{esc(art.get("created_at"))}" data-house="{house_idx}">'
        f"{body}</article>"
    )


def section_head(kicker, title):
    return (
        f'<div class="sectionhead"><span class="kicker">{esc(kicker)}</span>'
        f"<h2>{esc(title)}</h2>"
        f'<div class="rule" aria-hidden="true"></div></div>'
    )


def section_head_h1(kicker, title):
    """The section head in its page-heading form: the same standing
    shape with the title as the page's one h1, for the beat pages
    (audit item 5, 2026-12-03: every beat page carries exactly one
    h1 main heading naming the beat)."""
    return (
        f'<div class="sectionhead"><span class="kicker">{esc(kicker)}</span>'
        f"<h1>{esc(title)}</h1>"
        f'<div class="rule" aria-hidden="true"></div></div>'
    )


def filter_line_html():
    mark_btns = "".join(
        f'<button data-filter="mark" data-value="{v}" aria-pressed="{"true" if v == "All" else "false"}">{v}</button>'
        for v in ["All", "Proven", "Unconfirmed"]
    )
    src_btns = "".join(
        f'<button data-filter="source" data-value="{v}" aria-pressed="{"true" if v == "All" else "false"}">{label}</button>'
        for v, label in [("All", "All"), ("witness", "Witness"),
                         ("local", "Local"), ("outlet", "Outlet")]
    )
    return f"""<section class="filters" aria-label="Filter the feed">
<span class="fgroup"><span class="flabel">Mark</span>{mark_btns}</span>
<span class="fgroup"><span class="flabel">Source</span>{src_btns}</span>
<label class="fgroup"><span class="flabel">Sort</span>
<select data-sort-select aria-label="Sort order">
<option value="importance" selected>Most important first</option>
<option value="blindspot">Blindspots by importance</option>
<option value="house">House order</option>
<option value="newest">Newest first</option>
</select></label>
<button class="clear" data-clear-filters hidden>Clear filters</button>
</section>"""


def tier_explainer_html():
    body = (
        "Every story I bring you comes from one of three kinds of sources. "
        "<strong>Witness</strong> means a person who was there and saw it. "
        "<strong>Local</strong> means reporters near where it happened. "
        f"<strong>{OUTLET_SVG} Outlet</strong> <strong>(news outlet)</strong> "
        "means a news company that ran the story. The bar under each story "
        "splits 100 percent across the three, so you can see who actually "
        "covered it. <strong>"
        f"{OUTLET_SVG} Outlet 100%</strong> means every source I found was "
        "an Outlet, and nobody on the ground or nearby turned up. Those "
        "numbers only tell you who carried the story. They are <strong>not "
        "a truth score and not a confidence score</strong>. "
        "<strong>Proven</strong> and <strong>Unconfirmed</strong> are a "
        "separate mark: they say whether I checked the story against a "
        "receipt, and each story tells you on its own line."
    )
    # The Bolt aside that stood under this block is out whole
    # (Creative Artist placement read, 2026-12-03, item S1): the
    # aside repeated the masthead's own telling of the Outlet
    # definition nearly word for word, and one telling stands. No
    # wording is rewritten; a duplicate telling is removed.
    return (
        '<section class="tiers" aria-label="How to read the coverage tiers">'
        '<span class="kicker">How to read the coverage bar</span>'
        f'<p class="t-body">{body}</p></section>'
    )


# ---------------------------------------------------------------- renderers

def render_index(articles, settings, build_now, day_arts=None,
                 day_total=0, article_ids=None):
    """The front page. Its lead and its Today section carry the
    day's stories (day_arts: the stories the publish ledger
    admitted for the render day, in pick-rank order, on the
    ledger's basis -- the Today-section cure, 2026-12-05), each
    headline the hyperlink to its article where the article
    stands and to its story page where it does not yet. The
    Today section stands directly under the lead, above the
    Blind Spot stream, with the three-tiers explainer below it;
    the day's stories stand in the lead and the Today section
    and are not duplicated in the streams below. The lead and
    every card on this page stand light (the reader-friendly
    cure, 2026-12-05): image with its credit, headline,
    summary, and the metaline; the full take, the full check
    note, and the coverage bar stand on the story's own pages,
    and a blindspot card carries the one-line blind spot
    statement instead of the lane list. The sections below
    (the rail, the Blind Spot, the Fall, the Good News band)
    keep their standing forms over the rest of the catalogue.
    The day section never backfills from earlier days: where
    the day stands short, the count line says what the day
    holds."""
    article_ids = article_ids or set()
    day_arts = day_arts or []
    total = len(articles)
    blindspots = sum(1 for a in articles if a.get("is_blindspot"))
    last_fetched = max((a.get("fetched_at") or "" for a in articles), default="")
    main_arts = [a for a in articles if a.get("beat") != GOOD_NEWS]
    lead = day_arts[0] if day_arts else main_arts[0]
    lead_href = headline_href_for(lead, article_ids)
    day_ids = {a["id"] for a in day_arts}
    after = [a for a in main_arts if a["id"] != lead["id"]]
    rail = after[:4]
    fall = after[4:]
    # The day's stories stand once, high (the Today-section
    # cure, 2026-12-05): the streams below the Today section
    # carry the rest of the catalogue, never a second standing
    # of a story the lead and the Today section already carry.
    blind_picks = [a for a in fall
                   if a.get("is_blindspot") and a["id"] not in day_ids]
    regular = [a for a in fall
               if not a.get("is_blindspot") and a["id"] not in day_ids]
    gn_all = [a for a in articles if a.get("beat") == GOOD_NEWS]
    gn = [a for a in gn_all if published_date_of(a) and a.get("country")
          and a.get("country") != "World"]
    house_idx = {a["id"]: i for i, a in enumerate(articles)}

    rail_items = "\n".join(
        f'<li><a href="{headline_href_for(a, article_ids)}">{esc(headline_of(a))}</a>'
        f'<p class="r-meta">{chip_html(a.get("mark"))}'
        f'<span>Importance {esc(a.get("importance"))}/10 \u00b7 {esc(lane_label(a))}</span></p></li>'
        for a in rail
    )
    lane_counts = {
        k: sum(1 for a in articles if a.get("source_type") == k)
        for k in ("witness", "local", "outlet")
    }
    glance_rows = ""
    for key, label in (("witness", "Witness"), ("local", "Local"), ("outlet", "Outlet")):
        n = lane_counts[key]
        pct = round(n * 100 / total) if total else 0
        icon = OUTLET_SVG if key == "outlet" else ""
        glance_rows += (
            f'<div class="g-row"><div class="g-top">'
            f"<span>{icon}{label}</span>"
            f'<span class="n">{n} \u00b7 {pct}%</span></div>'
            f'<div class="g-track"><div class="g-fill" style="width:{pct}%"></div></div></div>'
        )
    proven = sum(1 for a in articles if a.get("mark") == "Proven")
    unconfirmed = total - proven
    gn_count = len(gn_all)

    # The lead stands light (the reader-friendly cure,
    # 2026-12-05): image with its credit, headline, summary,
    # and the metaline. The coverage bar, the full take, and
    # the full check note stand on the story's own pages.
    lead_blocks = "".join([
        story_image_html(lead, "lead"),
        kicker_row(f"{lead.get('beat')} \u00b7 Lead story", lead,
                   f'<span class="imp">Importance {esc(lead.get("importance"))}/10</span>' + date_span(lead)),
        f'<h2><a href="{lead_href}">{esc(headline_of(lead))}</a></h2>',
        f'<p class="lead-sum clamp3 measure66">{esc(summary_of(lead))}</p>',
        meta_line(lead),
    ])
    blind_cards = "\n".join(
        card_html(a, house_idx[a["id"]], light=True,
                  headline_href=headline_href_for(a, article_ids))
        for a in blind_picks)
    fall_cards = "\n".join(
        card_html(a, house_idx[a["id"]], light=True,
                  headline_href=headline_href_for(a, article_ids))
        for a in regular)
    gn_cards = "\n".join(
        card_html(a, house_idx[a["id"]], good_news=True, light=True,
                  headline_href=headline_href_for(a, article_ids))
        for a in gn[:4])
    gn_button = "See all the good news"
    if len(gn) > 4:
        gn_button += f": {len(gn)} stories"
    signup_block = ""
    if settings["SIGNUP_OPEN"]:
        signup_block = f'<div class="wrap">{signup_form_html()}</div>'
    org_schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Unhidden News",
        "url": BASE_URL + "/",
        "parentOrganization": {"@type": "Organization", "name": "Gate Zero"},
    }
    extra = (
        '<script type="application/ld+json">'
        + json.dumps(org_schema, ensure_ascii=False)
        + "</script>"
    )
    day_section = ""
    if day_total > 0:
        day_cards = "\n".join(
            card_html(
                a, house_idx[a["id"]], light=True,
                headline_href=headline_href_for(a, article_ids),
                image_loading="eager" if i == 0 else "lazy")
            for i, a in enumerate(day_arts[1:]))
        if len(day_arts) >= day_total:
            day_line = f"All {day_total} of today\u2019s picks stand here."
        else:
            day_line = (
                f"{len(day_arts)} of {day_total} of today\u2019s picks "
                "stand here so far.")
        day_section = f"""<section aria-label="Today's stories">
{section_head("Today", "The day\u2019s stories")}
<p class="metaline">{day_line}</p>
<div class="grid xl3">
{day_cards}
</div>
</section>"""
    # The lead's pair pagelink stood here until the one URL shape
    # (MOVE 2, 2026-12-03): where the lead's article stands, the
    # headline already links to the article, and the story address
    # holds a forwarding stub, so a "Read the story page" link
    # beside the lead would road the reader to a stub. It never
    # stood where no article stands.
    blind_section = ""
    if blind_picks:
        blind_section = f"""<section aria-label="Blindspot picks" id="blind-spot">
{section_head("The Blind Spot", "What the world covered that others missed")}
<p class="section-intro">These stories got loud in one corner of the world and almost nowhere else. I rank them by how much they matter to you, and I show the gap with proof instead of yelling about it.</p>
<div class="grid xl3">
{blind_cards}
</div>
</section>"""
    fall_section = ""
    if regular:
        fall_section = f"""<section aria-label="More stories">
{section_head("The Fall", "More of the most important")}
<div class="grid xl3">
{fall_cards}
</div>
</section>"""
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(HOME_TITLE, HOME_DESC, BASE_URL + "/", extra, FRONT_CARD_URL)}
<body>
{masthead_html("Front Page", total, blindspots, build_now, standing_beats(articles), home=True)}
<main class="wrap">
{filter_line_html()}
<div data-feed-scope>
<section class="leadzone" aria-label="Lead story and top stories">
<article>
{lead_blocks}
</article>
<aside class="rail" aria-label="Top stories">
<span class="kicker">Top stories</span>
<ol>
{rail_items}
</ol>
<div class="glance">
<span class="kicker">Coverage at a glance</span>
<p class="g-intro">Where today\u2019s {total} stories came from. Outlets carry most of them, and people on the ground and local reporters are the minority. That imbalance is part of the story too.</p>
<div class="g-rows">
{glance_rows}
</div>
<p class="g-total">{proven} Proven \u00b7 {unconfirmed} Unconfirmed \u00b7 {blindspots} Blindspots \u00b7 {gn_count} Good news</p>
</div>
</aside>
</section>
{follow_band_html()}
{day_section}
<div class="tiers-desktop">{tier_explainer_html()}</div>
<p class="tier-pointer"><b>The three kinds of sources:</b> Witness \u00b7 Local \u00b7 Outlet. I explain the coverage bar just below.</p>
<div class="tiers-phone">{tier_explainer_html()}</div>
{blind_section}
{fall_section}
<p class="empty-note" data-feed-empty hidden>Nothing matches that filter. Widen it, or clear the filters and I\u2019ll show you the whole front page.</p>
</div>
<section class="gn-band" aria-label="Good news from around the world">
{section_head("Global Good News \u00b7 From around the world", "Good things are happening, too")}
<p class="section-intro">Good things happen too, and the big feeds bury them because hope doesn\u2019t sell like fear. Breakthroughs, wins for nature, neighbors helping neighbors. Every one has its country, date and source, and I check it just as hard as the bad news.</p>
<div class="grid">
{gn_cards}
</div>
<p class="gn-button-row"><a class="btn-ink" href="/good-news/">{esc(gn_button)}</a></p>
</section>
<section class="measure" aria-label="How we measure a blind spot">
{section_head("Our standard", "How we measure a blind spot")}
<div class="m-body">
<p>Here\u2019s how I call a blind spot. In the feeds I watch, the story shows up in only one lane (witness, local or Outlet) and nobody in the other lanes picks it up. I name the group that did cover it on every story. The regions I track are Western, Asian, Russian state, Middle Eastern &amp; Turkish, African, Latin American, Global South, and Independent / Alt.</p>
<p><strong>What matters goes first.</strong> A blind spot only leads this page when real people, money, power, health, safety or rights are at stake. A lopsided story about very little stays low, however lopsided it is.</p>
<p><strong>I check before I mark.</strong> I treat every source as untrustworthy until it holds up against the sources, and I write every summary myself from that check. The summary stays straight. Commentary is where my opinion and my sarcasm live.</p>
<p><strong>My limits:</strong> I read the feeds my searches reach. A story missing from them may still have run on TV, in another language, or on a page the feed doesn\u2019t list. A coverage gap is a fact I show you, not a verdict on any outlet.</p>
</div>
</section>
</main>
{signup_block}
<div class="wrap">
{footer_html(settings["SIGNUP_OPEN"], last_fetched)}
</div>
<script src="/assets/site.js"></script>
</body>
</html>
"""


def render_story(art, articles, settings, build_now, article_ids=None):
    total = len(articles)
    blindspots = sum(1 for a in articles if a.get("is_blindspot"))
    last_fetched = max((a.get("fetched_at") or "" for a in articles), default="")
    img = share_image_url(art)
    article_link = ""
    if article_ids and art["id"] in article_ids:
        # The pair road (W2): where the story's article stands, the
        # story page links to it in words that say what it is.
        article_link = (
            f'<p class="pagelink"><a href="{article_href(art)}">'
            f"Read the full article: {esc(headline_of(art))}</a></p>"
        )
    schema = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": headline_of(art) or "",
        "description": story_desc(art),
        "datePublished": pub_value(art),
        "dateModified": mod_value(art),
        "author": {
            "@type": "Organization",
            "name": "Unhidden News",
            "url": PUBLISHER_URL,
        },
        "publisher": {
            "@type": "Organization",
            "name": "Unhidden News",
            "url": PUBLISHER_URL,
            "logo": {"@type": "ImageObject", "url": PUBLISHER_LOGO_URL},
            "parentOrganization": {"@type": "Organization", "name": "Gate Zero"},
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": story_url(art)},
    }
    if img:
        schema["image"] = img
    extra = (
        '<script type="application/ld+json">'
        + json.dumps(schema, ensure_ascii=False)
        + "</script>"
    )
    pub_dt = iso_full(pub_value(art))
    if pub_dt:
        extra += f'\n<meta property="article:published_time" content="{pub_dt}">'
    others = [a for a in articles
              if a.get("beat") == art.get("beat") and a["id"] != art["id"]][:4]
    house_idx = {a["id"]: i for i, a in enumerate(articles)}
    related = ""
    if others:
        cards = "\n".join(
            card_html(a, house_idx[a["id"]],
                      headline_href=headline_href_for(a, article_ids))
            for a in others)
        related = (
            f"<section aria-label=\"More stories in {esc(art.get('beat'))}\">"
            + section_head(art.get("beat"), "More in this beat")
            + f'<div class="grid">{cards}</div></section>'
        )
    title = f"{headline_of(art)} \u00b7 Unhidden News"
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(title, meta_desc(art), story_url(art), extra, img, og_type="article")}
<body>
{masthead_html(art.get('beat'), sum(1 for a in articles if a.get('beat') == art.get('beat')), sum(1 for a in articles if a.get('beat') == art.get('beat') and a.get('is_blindspot')), build_now, standing_beats(articles))}
<main class="wrap">
<div class="storypage">
<a class="backlink" href="/">&larr; Back to the front page</a>
<article class="story-article">
{story_image_html(art, "lead")}
{kicker_row(f"{art.get('beat')} \u00b7 Story page", art, f'<span class="imp">Importance {esc(art.get("importance"))}/10</span>' + date_span(art))}
<h1>{esc(headline_of(art))}</h1>
<p class="sum measure66">{esc(summary_of(art))}</p>
<div class="stack-xs">{meta_line(art)}</div>
<div class="stack" style="max-width:576px">{coverage_html(art, True)}</div>
<div class="stack" style="max-width:672px">{take_html(art, "lead")}</div>
<div class="stack" style="max-width:768px">{receipt_html(art, True)}</div>
{sources_list_html(art)}
<p class="addr">This story\u2019s address: <a href="/stories/{art['slug']}/">{esc(story_url(art))}</a></p>
{article_link}
</article>
{follow_band_html()}
{related}
</div>
{footer_html(settings["SIGNUP_OPEN"], last_fetched)}
</main>
<script src="/assets/site.js"></script>
</body>
</html>
"""


def render_story_stub(art):
    """The forwarding stub at a retired story address (traffic
    plan MOVE 2, 2026-12-03). Where a story's article stands,
    the article page is the pair's one canonical page and the
    story address holds this stub: a canonical link to the
    article address, an instant meta refresh to it, and one
    visible line naming the story and linking its headline to
    the article, for a reader whose browser does not follow the
    refresh. GitHub Pages serves static files only and offers
    no redirect mechanism, so no server 301 stands on this
    host; the stub is the strongest forwarding the host
    carries, and search engines treat an instant refresh paired
    with a canonical as a permanent redirect. No schema and no
    masthead stand here: nothing indexable remains at the old
    address."""
    return render_forwarding_stub(
        headline_of(art), article_url(art), article_href(art))


def render_forwarding_stub(headline, canonical, href):
    """The forwarding stub's standing shape (MOVE 2,
    2026-12-03), shared by the retired story address and the
    retired duplicate (Bolt's desk ruling, 2026-12-31): a
    canonical link and an instant meta refresh to the page
    that stands, one visible line naming the story, no
    schema and no masthead, nothing indexable remaining."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(headline)} \u00b7 Unhidden News</title>
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="canonical" href="{canonical}">
<meta http-equiv="refresh" content="0; url={href}">
</head>
<body>
<p>This story moved. Here\u2019s where it lives now: <a href="{href}">{esc(headline)}</a></p>
</body>
</html>
"""


def render_article(art, articles, article_ids, settings, build_now):
    """The article page: the fuller telling of the picked story,
    built from the record the story already carries (the article
    standard). The record's facts at full length, its coverage
    picture with who covered the story and who missed it, the check
    standing in plain words, Bolt's Take under its own name, and
    the sources list at the end. Marks stand exactly as earned; no
    field stands on the page that the record does not hold. The
    weave (W2, W5) stands in the same page: up to its beat hub
    and onward to its related set, each related headline linking
    to its article where that article stands and to its story
    page where it does not. Under the one URL shape (MOVE 2,
    2026-12-03) the article page is the pair's one canonical
    page: the top backlink roads to the front page and the weave
    carries no story-page item, since the story address holds a
    forwarding stub to this page and a link back would loop the
    reader onto the same page."""
    total = len(articles)
    blindspots = sum(1 for a in articles if a.get("is_blindspot"))
    last_fetched = max((a.get("fetched_at") or "" for a in articles), default="")
    img = share_image_url(art)
    schema = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": headline_of(art) or "",
        "description": story_desc(art),
        "datePublished": pub_value(art),
        "dateModified": mod_value(art),
        "author": {
            "@type": "Organization",
            "name": "Unhidden News",
            "url": PUBLISHER_URL,
        },
        "publisher": {
            "@type": "Organization",
            "name": "Unhidden News",
            "url": PUBLISHER_URL,
            "logo": {"@type": "ImageObject", "url": PUBLISHER_LOGO_URL},
            "parentOrganization": {"@type": "Organization", "name": "Gate Zero"},
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": article_url(art)},
    }
    if img:
        schema["image"] = img
    extra = (
        '<script type="application/ld+json">'
        + json.dumps(schema, ensure_ascii=False)
        + "</script>"
    )
    pub_dt = iso_full(pub_value(art))
    if pub_dt:
        extra += f'\n<meta property="article:published_time" content="{pub_dt}">'
    related = related_set(art, articles)
    weave_items = [
        f'<li><span class="w-kind">The beat</span>'
        f'<a href="{beat_href(art.get("beat"))}">More in {esc(art.get("beat"))}</a></li>',
    ]
    for rel in related:
        href = article_href(rel) if rel["id"] in article_ids else f'/stories/{rel["slug"]}/'
        kind = "Related article" if rel["id"] in article_ids else "Related story"
        weave_items.append(
            f'<li><span class="w-kind">{kind}</span>'
            f'<a href="{href}">{esc(headline_of(rel))}</a></li>'
        )
    weave = (
        '<section class="weave" aria-label="More to read">'
        '<span class="kicker">More to read</span><ul>'
        + "".join(weave_items)
        + "</ul></section>"
    )
    title = f"{headline_of(art)} \u00b7 Unhidden News"
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(title, meta_desc(art), article_url(art), extra, img, og_type="article")}
<body>
{masthead_html(art.get('beat'), sum(1 for a in articles if a.get('beat') == art.get('beat')), sum(1 for a in articles if a.get('beat') == art.get('beat') and a.get('is_blindspot')), build_now, standing_beats(articles))}
<main class="wrap">
<div class="storypage">
<a class="backlink" href="/">&larr; Back to the front page</a>
<article class="story-article">
{story_image_html(art, "lead")}
{kicker_row(f"{art.get('beat')} \u00b7 Article", art, f'<span class="imp">Importance {esc(art.get("importance"))}/10</span>' + date_span(art))}
<h1>{esc(headline_of(art))}</h1>
<h2 class="sub">The story</h2>
<p class="sum measure66">{esc(summary_of(art))}</p>
<div class="stack-xs">{meta_line(art)}</div>
<h2 class="sub">Who covered it, and who missed it</h2>
<div class="stack" style="max-width:576px">{coverage_html(art, True)}</div>
<h2 class="sub">How this was checked</h2>
<div class="stack" style="max-width:768px">{receipt_html(art, True)}</div>
<div class="stack" style="max-width:672px">{take_html(art, "lead", article=True)}</div>
<p class="addr">This article\u2019s address: <a href="{article_href(art)}">{esc(article_url(art))}</a></p>
{sources_list_html(art)}
{share_html(art)}
</article>
{follow_band_html()}
{weave}
</div>
{footer_html(settings["SIGNUP_OPEN"], last_fetched)}
</main>
<script src="/assets/site.js"></script>
</body>
</html>
"""


def hub_articles_html(beat, articles, article_ids):
    """The hub's road down to its articles (W3): every article the
    beat holds, linked by its headline, standing as its own list
    under the beat's story cards. Empty where no article in the
    beat stands yet."""
    held = [a for a in articles if a["id"] in article_ids]
    if not held:
        return ""
    items = "\n".join(
        f'<li><span class="w-kind">Article</span>'
        f'<a href="{article_href(a)}">{esc(headline_of(a))}</a></li>'
        for a in held
    )
    return (
        f'<section class="weave" aria-label="Articles in {esc(beat)}">'
        '<span class="kicker">Full articles in this beat</span><ul>'
        + items
        + "</ul></section>"
    )


def render_hub(beat, articles, all_articles, settings, build_now,
               article_ids=None):
    article_ids = article_ids or set()
    # The hub's masthead carries the beat's own counts (audit item 4).
    total = len(articles)
    blindspots = sum(1 for a in articles if a.get("is_blindspot"))
    last_fetched = max((a.get("fetched_at") or "" for a in all_articles), default="")
    house_idx = {a["id"]: i for i, a in enumerate(all_articles)}
    cards = "\n".join(
        card_html(a, house_idx[a["id"]],
                  headline_href=headline_href_for(a, article_ids))
        for a in articles)
    title = f"{beat} \u00b7 Unhidden News"
    desc = (
        f"{beat} stories dug up for Unhidden News, each one linked "
        "to its source, with who covered it and a straight word on "
        "what's proven."
    )
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(title, desc, beat_url(beat), "", FRONT_CARD_URL)}
<body>
{masthead_html(beat, total, blindspots, build_now, standing_beats(all_articles))}
<main class="wrap">
<div class="hub-head">
{section_head_h1(beat, beat)}
<p class="countline">{count_noun(len(articles), 'story', 'stories')}</p>
</div>
{filter_line_html()}
<div data-feed-scope>
<div class="grid xl3">
{cards}
</div>
<p class="empty-note" data-feed-empty hidden>Nothing matches that filter. Clear the filters to see the whole section.</p>
</div>
{hub_articles_html(beat, articles, article_ids)}
{footer_html(settings["SIGNUP_OPEN"], last_fetched)}
</main>
<script src="/assets/site.js"></script>
</body>
</html>
"""


def render_good_news(gn_all, all_articles, settings, build_now,
                     article_ids=None):
    article_ids = article_ids or set()
    # The Good News front's masthead carries its own beat's counts
    # (audit item 4), read over the beat's whole standing set.
    total = len(gn_all)
    blindspots = sum(1 for a in gn_all if a.get("is_blindspot"))
    last_fetched = max((a.get("fetched_at") or "" for a in all_articles), default="")
    gn = [a for a in gn_all if published_date_of(a) and a.get("country")
          and a.get("country") != "World"]
    house_idx = {a["id"]: i for i, a in enumerate(all_articles)}
    countries = sorted({a.get("country") for a in gn if a.get("country")})
    proven = sum(1 for a in gn if a.get("mark") == "Proven")
    lead = gn[0] if gn else None
    rest = gn[1:] if gn else []
    lead_html = ""
    if lead:
        extra = (
            f'<span class="imp">Importance {esc(lead.get("importance"))}/10</span>'
            + date_span(lead)
        )
        lead_html = f"""<article class="gn-lead">
{story_image_html(lead, "lead")}
{kicker_row(f"{lead.get('country') or 'World'} \u00b7 Top good news", lead, extra)}
<h2><a href="{headline_href_for(lead, article_ids)}">{esc(headline_of(lead))}</a></h2>
<p class="sum" style="margin:12px 0 0;max-width:768px;font-size:17px;line-height:27px;color:var(--body)">{esc(summary_of(lead))}</p>
<div class="stack-xs">{meta_line(lead)}</div>
<div class="stack" style="max-width:672px">{take_html(lead, "lead")}</div>
<div class="stack" style="max-width:768px">{receipt_html(lead)}</div>
</article>"""
    rest_cards = "\n".join(
        card_html(a, house_idx[a["id"]], good_news=True,
                  headline_href=headline_href_for(a, article_ids))
        for a in rest)
    title = "Good News \u00b7 Unhidden News"
    desc = (
        "Good things are happening too. Unhidden News rounds up the hopeful "
        "stories the big feeds bury, from all over the world, checked "
        "as hard as the bad news."
    )
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(title, desc, beat_url(GOOD_NEWS), "", FRONT_CARD_URL)}
<body>
{masthead_html(GOOD_NEWS, total, blindspots, build_now, standing_beats(all_articles))}
<main class="wrap">
<section aria-label="Good News \u2013 good things happening around the world">
<div class="gn-head">
<span class="kicker">Global Good News \u00b7 Unhidden News</span>
<h1>Good things are happening, too.</h1>
<p class="gn-intro">The world isn\u2019t only on fire. People are solving problems, healing, building, protecting nature and looking out for each other, all over the map. The big feeds bury this because hope doesn\u2019t shout as loud as fear. So I gave it its own front page.</p>
<p class="gn-counts">{count_noun(len(gn), 'story', 'stories')} \u00b7 {len(countries)} countries \u00b7 {proven} Proven</p>
</div>
{lead_html}
<div class="grid">
{rest_cards}
</div>
<p class="gn-close">I check every story here the same way as the rest: a summary written from the check, my word on why it matters, and a receipt line that says what I reached or plainly says what I couldn\u2019t. Hopeful doesn\u2019t mean unchecked.</p>
{hub_articles_html(GOOD_NEWS, gn_all, article_ids)}
</section>
{footer_html(settings["SIGNUP_OPEN"], last_fetched)}
</main>
</body>
</html>
"""


def render_blindspots(blind_arts, all_articles, settings, build_now,
                      article_ids=None):
    """The Blindspots page (audit item 3, 2026-12-03): the picked
    catalogue's blind-spot stories on a standing page of their own
    at /blindspots/, in the beat-hub form, so the nav's Blindspots
    link lands on a page from every page instead of jumping to the
    front page's blind-spot section. The front page's own section
    stands as it stands; this page is the road, not a replacement.
    Its masthead carries the page's own counts (every story on it is
    a blind spot by the page's own rule), and its one h1 names the
    page (audit items 4 and 5)."""
    article_ids = article_ids or set()
    total = len(blind_arts)
    last_fetched = max(
        (a.get("fetched_at") or "" for a in all_articles), default="")
    house_idx = {a["id"]: i for i, a in enumerate(all_articles)}
    cards = "\n".join(
        card_html(a, house_idx[a["id"]],
                  headline_href=headline_href_for(a, article_ids))
        for a in blind_arts)
    title = "Blindspots \u00b7 Unhidden News"
    desc = (
        "Blind spots: stories that got loud in one corner of the "
        "world and almost nowhere else, each one linked to its source, "
        "with who covered it and a straight word on what's proven."
    )
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(title, desc, BASE_URL + "/blindspots/", "", FRONT_CARD_URL)}
<body>
{masthead_html("Blindspots", total, total, build_now, standing_beats(all_articles))}
<main class="wrap">
<div class="hub-head">
{section_head_h1("The Blind Spot", "Blindspots")}
<p class="countline">{count_noun(len(blind_arts), 'story', 'stories')}</p>
</div>
{filter_line_html()}
<div data-feed-scope>
<div class="grid xl3">
{cards}
</div>
<p class="empty-note" data-feed-empty hidden>Nothing matches that filter. Clear the filters to see the whole section.</p>
</div>
{hub_articles_html("Blindspots", blind_arts, article_ids)}
{footer_html(settings["SIGNUP_OPEN"], last_fetched)}
</main>
<script src="/assets/site.js"></script>
</body>
</html>
"""


def render_thanks(settings, build_now, standing=None):
    title = "Signup received \u00b7 Unhidden News"
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(title, SIGNUP_CONFIRMATION, BASE_URL + "/thanks/")}
<body>
{masthead_html("", 0, 0, build_now, standing)}
<main class="wrap">
<div class="storypage">
<h1 class="serif" style="font-size:30px;font-weight:900;color:var(--text)">You\u2019re in line</h1>
<p>{esc(SIGNUP_CONFIRMATION)}</p>
<p><a class="backlink" href="/">&larr; Back to the stories they buried</a></p>
</div>
{footer_html(settings["SIGNUP_OPEN"])}
</main>
</body>
</html>
"""


def render_404(build_now, standing=None):
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html("Page not found \u00b7 Unhidden News", "That page isn\u2019t on Unhidden News. Maybe someone buried it.", BASE_URL + "/404.html")}
<body>
{masthead_html("", 0, 0, build_now, standing)}
<main class="wrap">
<div class="storypage">
<h1 class="serif" style="font-size:30px;font-weight:900;color:var(--text)">Page not found</h1>
<p>That page isn\u2019t here. Somebody buried it, and for once it wasn\u2019t a government. The real stories are on the front page.</p>
<p><a class="backlink" href="/">&larr; Back to the front page</a></p>
</div>
{footer_html(False)}
</main>
</body>
</html>
"""


# ---------------------------------------------------------------- feeds

def feed_pub_dt(art, ledger_dates=None):
    """The feed item's publish moment (traffic plan MOVE 4,
    2026-12-03). The standing date rule, in order: the story's
    publish value (published_date where the record carries one,
    else created_at) where that value can be placed in time;
    else the record's created_at, which covers a published_date
    that stands month-only and so cannot be placed (story 83:
    published_date "2026-11", created_at the full moment, and
    the ledger's admission date agreeing on the same day); else,
    as the last resort, the publish ledger's admission standing
    for the story. None where no road lands, and the census
    asserts every feed item carries its pubDate, so a story no
    road can date fails the run loudly instead of shipping
    dateless."""
    dt = parse_dt(pub_value(art))
    if dt is not None:
        return dt
    dt = parse_dt(art.get("created_at"))
    if dt is not None:
        return dt
    if ledger_dates:
        return parse_dt(
            ledger_dates.get(art["id"])
            or ledger_dates.get(str(art["id"])) or "")
    return None


def news_pub_dt(art, ledger_dates=None):
    """The story's news-sitemap moment (the GAP 9 cure,
    2026-12-26): when the story's publication on this site
    was completed. The record's publish value can predate
    this site by days -- a story the ledger admitted today
    may carry a record date from the day its source ran it
    (story 917: record date 2026-12-24, admitted 2026-12-26;
    story 736: record date 2026-12-19, admitted 2026-12-26)
    -- so a two-day window keyed on the record date alone
    drops every late-admitted story, and once the last
    same-day batch ages past the window the build writes an
    empty news sitemap while the site itself stands full.
    The moment is the latest of the three standings the
    record gives for the story standing published: its
    publish value, its created_at, and the publish ledger's
    admission day. Each standing is fixed, so the moment
    never rolls forward on a later build: a story leaves
    the window two days after the last of them, exactly as
    a same-day story does. None where no road lands, and
    such a story stands outside the window."""
    candidates = []
    for value in (pub_value(art), art.get("created_at")):
        dt = parse_dt(value)
        if dt is not None:
            candidates.append(dt)
    if ledger_dates:
        dt = parse_dt(
            ledger_dates.get(art["id"])
            or ledger_dates.get(str(art["id"])) or "")
        if dt is not None:
            candidates.append(dt)
    return max(candidates) if candidates else None


# The news sitemap 48-hour roll-out (2026-12-31, SEO check
# cure): the 2026-12-31 07:12 CT check read the live
# news-sitemap.xml at 22 entries with 19 past the 48-hour
# window, oldest stories/1001 at 2026-12-28T06:14:16Z.
# Entries past two days roll out of the news sitemap. The
# one window rule, read by the writer and the census alike
# so the two can never drift: a story stands in the news
# sitemap only where its news moment (news_pub_dt, the
# same moment the entry itself carries as its publication
# date) stands inside the 48 hours ending at build time.
# The boundary is inclusive at both ends: a moment exactly
# 48 hours old still stands, and a moment at build time
# stands; a moment older than 48 hours, or still in the
# future at build time, stands outside. A build with zero
# in-window stories writes a valid empty news sitemap (the
# urlset with no url rows), never a failure.
NEWS_SITEMAP_WINDOW = timedelta(hours=48)


def news_sitemap_in_window(dt, build_now):
    return dt is not None \
        and build_now - NEWS_SITEMAP_WINDOW <= dt <= build_now


def reader_date(art, ledger_dates=None):
    """The story's date as a reader meets it, in the MetaLine's
    short form ("Nov 25, 2026"): the visible date (cure,
    2026-12-04). The basis is the standing date rule in the
    feed cure's cascade (feed_pub_dt): the publish value where
    it can be placed in time, else the record's created_at,
    else the publish ledger's admission standing. A month-only
    or unplaceable publish value falls through to created_at;
    no day is ever guessed. main() resolves the date once
    against the ledger and stores the result on the record as
    reader_date, and this returns the stored form where it
    stands, so every surface reads the one resolved value.
    Empty where no road dates the story, and the census fails
    the run there, as the feed census does, instead of
    shipping a dateless post."""
    stored = art.get("reader_date")
    if stored is not None:
        return stored
    dt = feed_pub_dt(art, ledger_dates)
    if dt is None:
        return ""
    return f"{MONTHS_SHORT[dt.month - 1]} {dt.day}, {dt.year}"


def render_feed(articles, article_ids=None, ledger_dates=None):
    article_ids = article_ids or set()
    newest = sorted(
        articles,
        key=lambda a: (a.get("created_at") or "", a["id"]),
        reverse=True,
    )[:30]
    items = []
    for art in newest:
        dt = feed_pub_dt(art, ledger_dates)
        pub = format_datetime(dt) if dt else ""
        # The feed names each story by its canonical address (the
        # one URL shape, MOVE 2, 2026-12-03): the article's
        # address where the article stands, the story page's
        # where it does not.
        canon = canonical_url_for(art, article_ids)
        items.append(
            "<item>"
            f"<title>{esc(headline_of(art))}</title>"
            f"<link>{canon}</link>"
            f'<guid isPermaLink="true">{canon}</guid>'
            + (f"<pubDate>{pub}</pubDate>" if pub else "")
            + f"<description>{esc(summary_of(art))}</description>"
            "</item>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "<channel>\n"
        "<title>Unhidden News</title>\n"
        f"<link>{BASE_URL}/</link>\n"
        f"<description>{esc(HOME_DESC)}</description>\n"
        "<language>en</language>\n"
        f'<atom:link href="{BASE_URL}/feed.xml" rel="self" type="application/rss+xml"/>\n'
        + "\n".join(items)
        + "\n</channel>\n</rss>\n"
    )


_PAGE_CURES = None


def load_page_cures():
    """The page-cure table (build/page-cures.json): description
    wordings for standing pages whose records load from no
    input slice, one entry per story in the record-cure
    overlay's standing shape. Pipeline state in the overlay
    family's class, read fresh on first use in a run, never
    written by the build."""
    global _PAGE_CURES
    if _PAGE_CURES is None:
        _PAGE_CURES = {}
        if PAGE_CURES_PATH.exists():
            try:
                doc = json.loads(
                    PAGE_CURES_PATH.read_text(encoding="utf-8"))
                if isinstance(doc, dict):
                    _PAGE_CURES = doc
            except ValueError:
                _PAGE_CURES = {}
    return _PAGE_CURES


# The schema author of record, in the exact form the render
# writes it (json.dumps of the author dict in render_story and
# render_article), and the retired named form the conform step
# cures on standing pages.
AUTHOR_OF_RECORD = (
    '"author": {"@type": "Organization", "name": "Unhidden News", '
    f'"url": "{PUBLISHER_URL}"}}')
AUTHOR_RETIRED_RE = re.compile(
    r'"author": \{"@type": "Person", "name": "Bolt"[^}]*\}')


def conform_restored_page(text, iid, stub_slugs):
    """The page-level conform (2026-12-31, the 19:12 SEO check
    cure): a ledger-standing published page whose record no
    longer loads never re-renders, so furniture cures that
    landed in the builder never reached its standing file.
    The 19:12 check read the result whole: 107 restored
    article pages carrying the retired named schema author,
    the retired byline and commentary signature beside it,
    and the old masthead anchor line naming the anchor. This
    step brings a preserved page's furniture to the standing
    forms on every run, idempotently, and rewrites the three
    description slots (meta, og, twitter) where the page-cure
    table names the story, the road for under-band
    descriptions on pages no slice can reach. A link to a
    standing article's retired story address is conformed to
    the article's canonical address, the one URL shape read
    at the link. Nothing else on the page moves: the story's
    own text stands exactly as published."""
    text = AUTHOR_RETIRED_RE.sub(AUTHOR_OF_RECORD, text)
    text = text.replace(
        '<p class="tk-sig">Bolt \u00b7 Gate Zero Agent</p>', "")
    text = re.sub(
        r'<p class="anchorline">[^<]*Gate Zero[^<]*</p>',
        f'<p class="anchorline">{esc(ANCHOR_LINE)}</p>', text)
    entry = load_page_cures().get(str(iid))
    if isinstance(entry, dict):
        wording = " ".join(
            str(entry.get("meta_description") or "").split())
        if wording:
            served = esc(wording)
            for pat in (
                    r'(<meta name="description" content=").*?(">)',
                    r'(<meta property="og:description" content=").*?(">)',
                    r'(<meta name="twitter:description" content=").*?(">)'):
                text = re.sub(
                    pat, lambda m: m.group(1) + served + m.group(2),
                    text, count=1, flags=re.S)
    for slug in stub_slugs:
        text = text.replace(
            f'href="/stories/{slug}/"', f'href="/articles/{slug}/"')
        text = text.replace(
            f'href="{BASE_URL}/stories/{slug}/"',
            f'href="{BASE_URL}/articles/{slug}/"')
    return text


def harvest_restored_pages(ledger, registry, today, standing_ids,
                           excluded_ids):
    """Preserve the ledger-standing published pages the loaded
    standing set does not carry, read off the tree before the
    render cleans the page trees (2026-12-31, the 19:12 SEO
    check cure). The root the cure answers: the render cleans
    stories/ and articles/ whole and re-renders only the
    loaded set, so a published page whose record aged out of
    the pull stood only in the repo, unreachable by every
    builder cure, while the systemic sitemap cure listed it.
    A page is preserved where the ledger records it published
    in the form its file stands in, its slug is the registry
    slug, and its id stands outside the standing set, the
    fence, and the settings exclusions. A ledger entry whose
    page file does not stand in the tree preserves nothing:
    story 247, ledger-standing and slug-registered with no
    page in the tree or the repo and no record in the pull,
    is the standing case, and the sitemap union below skips
    it on this harvest's word, so the sitemap never points
    at a page that does not stand. Returns id -> row with the
    page's form, slug, tree-relative path, and text as found;
    the conform step runs when the page is written back."""
    restored = {}
    for form in ("articles", "stories"):
        base = SITE_DIR / form
        if not base.exists():
            continue
        for page in sorted(base.glob("*/index.html")):
            slug = page.parent.name
            m = re.match(r"^(\d+)-", slug)
            if not m:
                continue
            iid = int(m.group(1))
            if iid in standing_ids or iid in FENCED_IDS \
                    or iid in RETIRED_DUPLICATES \
                    or iid in excluded_ids:
                continue
            if registry.get(str(iid)) != slug:
                continue
            entry = (ledger.get("stories") or {}).get(str(iid))
            if ledger_published_form(entry, today) != form:
                continue
            restored[iid] = {
                "form": form,
                "slug": slug,
                "rel": f"{form}/{slug}/index.html",
                "text": page.read_text(encoding="utf-8"),
            }
    return restored


def page_date_modified(text):
    """A standing page's own dateModified, read off its schema,
    or an empty string where none stands."""
    m = re.search(r'"dateModified": "([^"]+)"', text)
    return m.group(1) if m else ""


def page_headline(text):
    """A standing page's headline as its h1 carries it, for the
    archive listing; the title without its site suffix where
    no h1 stands."""
    m = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S)
    if m:
        return html.unescape(
            re.sub(r"<[^>]+>", "", m.group(1))).strip()
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    if m:
        return html.unescape(m.group(1)).rsplit(
            " \u00b7 Unhidden News", 1)[0].strip()
    return ""


def render_archive(entries, all_articles, settings, build_now):
    """The Archive page (2026-12-31, the 19:12 SEO check cure):
    every ledger-standing published page that stands, the
    loaded standing set and the preserved restored pages
    alike, linked by its headline in one list, so no published
    page stands an orphan whatever its record's standing in
    the pull. Entries arrive as (href, headline, date) rows in
    listing order. The page's own wording stands in the hub
    form; the new words it carries stand named for the
    Writing gate in the cure's landing report."""
    last_fetched = max(
        (a.get("fetched_at") or "" for a in all_articles),
        default="")
    items = "\n".join(
        f'<li><a href="{esc(href)}">{esc(headline)}</a>'
        + (f' <span class="metaline">{esc(date)}</span>'
           if date else "")
        + "</li>"
        for href, headline, date in entries)
    # The wording as the Writing gate conformed it
    # (2026-12-31): the pipe title separator of record and
    # the description naming the full story and the source.
    title = "Archive | Unhidden News"
    desc = (
        "Every story Unhidden News has published, each one "
        "linked to its full story, with the source named, "
        "who covered it, and a straight word on what's "
        "proven."
    )
    return f"""<!DOCTYPE html>
<html lang="en">
{head_html(title, desc, BASE_URL + "/archive/", "", FRONT_CARD_URL)}
<body>
{masthead_html("Archive", 0, 0, build_now, standing_beats(all_articles))}
<main class="wrap">
<div class="hub-head">
{section_head_h1("Archive", "Archive")}
<p class="countline">{count_noun(len(entries), 'story', 'stories')}</p>
</div>
<section class="weave" aria-label="Every published story"><ul>
{items}
</ul></section>
{footer_html(settings["SIGNUP_OPEN"], last_fetched)}
</main>
<script src="/assets/site.js"></script>
</body>
</html>
"""


def ledger_published_form(entry, today):
    """The canonical form the ledger records for a story as of
    today: "articles" where the article stands published on or
    before today, "stories" where only the story stands
    published, None where the ledger records no publication
    standing yet. The one URL shape (MOVE 2, 2026-12-03) read
    off the ledger alone, for a page whose record no longer
    loads in the pull."""
    entry = entry or {}
    if entry.get("article_published") \
            and entry["article_published"] <= today:
        return "articles"
    if entry.get("story_published") \
            and entry["story_published"] <= today:
        return "stories"
    return None


def expected_published_pages(ledger, registry, today,
                             excluded_ids):
    """The census's independent expectation of the published
    set (2027-01-01, the 07:12 SEO check cure): every story
    the ledger records published on or before today, at its
    canonical form and registered slug, drawn from the
    ledger and the registry alone. The census checks below
    read the rendered sitemap, archive, feed, and news
    sitemap back against this set, never against the
    standing set the writers consumed, so a selection defect
    that drops a published record from standing fails the
    census by name instead of passing against itself (the
    1110 and 1111 omission: the old news census derived its
    expected set from the same standing set the writer
    read, and passed clean over two missing articles).
    Fenced ids, retired duplicates, and settings-excluded
    ids stand outside the expectation whole, by their own
    rules. Returns id -> (form, slug, loc, href)."""
    pages = {}
    excluded = set(excluded_ids or ())
    for sid, entry in (ledger.get("stories") or {}).items():
        try:
            iid = int(sid)
        except (TypeError, ValueError):
            continue
        if iid in FENCED_IDS or iid in RETIRED_DUPLICATES \
                or iid in excluded:
            continue
        form = ledger_published_form(entry, today)
        if form is None:
            continue
        slug = registry.get(str(iid))
        if not slug:
            continue
        pages[iid] = (
            form, slug,
            f"{BASE_URL}/{form}/{slug}/",
            f"/{form}/{slug}/")
    return pages


def ledger_sitemap_entries(ledger, registry, today, standing_ids,
                           excluded_ids, standing_pages=None):
    """The systemic sitemap cure (Bolt's desk decision,
    2026-12-31): the sitemap writer draws ledger-standing
    published pages from the slug registry and the ledger, so
    a page the paper published stands in the sitemap whether
    or not its record still loads in the pull. The root it
    cures: render_sitemaps drew only from the loaded standing
    set, so every ledger-standing story whose record aged or
    pruned out of the pull (article 276, found 2026-12-31,
    and about 110 ids beside it in the MISSING RECORDS
    naming) dropped out of sitemap.xml while its page stood
    live. Reconstructing each record from its live page was
    the duct-tape road at scale; the registry road states
    the truth directly: published and slug-registered means
    in the sitemap. Entries stand only where the ledger says
    published on or before today AND the slug stands
    registered; nothing is invented, and no address is
    constructed for an id the registry does not carry. The
    canonical form and the lastmod both read off the ledger:
    the article's address and its article_published date
    where the article stands, the story page's address and
    its story_published date where it does not. A story in
    the loaded standing set is skipped here, because the
    writer already writes it from its record, lastmod and
    all, exactly as before. Fenced ids are skipped whole:
    a fenced record never renders a page and its ledger
    standing is a defect artifact by definition (the fence,
    2026-12-25; 843's ledger admission is the standing
    case), so the union never resurrects a fenced page into
    the sitemap against the fence. The settings file's
    EXCLUDED_IDS are skipped on the same ground: an id
    deleted everywhere (story 263, Will's order
    GZ-2026-12-08-0003) is never re-listed by any road.
    Returns (id, loc, lastmod) rows in id order.

    The 19:12 cure of the same day (2026-12-31) adds the
    standing_pages road: where the caller passes the preserved
    pages harvest (id -> the page's own dateModified), an
    entry stands only where its page file stands in the tree,
    so the sitemap never points at a page that does not stand
    (story 247: ledger-standing, slug-registered, no page in
    the tree or the repo, no record in the pull; its address
    answered 404 live), and its lastmod reads the standing
    page's own dateModified, so the sitemap and the page state
    one fact (51 restored pages disagreed by day at the 19:12
    check, the ledger's admission date against the page's own
    modified moment). Where no page date stands, the ledger
    date stands as before."""
    restored = []
    for sid, entry in (ledger.get("stories") or {}).items():
        try:
            iid = int(sid)
        except (TypeError, ValueError):
            continue
        if iid in standing_ids or iid in FENCED_IDS \
                or iid in RETIRED_DUPLICATES \
                or iid in excluded_ids:
            continue
        slug = registry.get(str(iid))
        if not slug:
            continue
        form = ledger_published_form(entry, today)
        if form is None:
            continue
        if standing_pages is not None and iid not in standing_pages:
            continue
        lastmod = entry.get(
            "article_published" if form == "articles"
            else "story_published")
        if standing_pages is not None and standing_pages.get(iid):
            lastmod = standing_pages[iid]
        restored.append(
            (iid, f"{BASE_URL}/{form}/{slug}/", lastmod))
    restored.sort(key=lambda row: row[0])
    return restored


def render_sitemaps(articles, beats_with_counts, build_now,
                    article_ids=None, ledger_dates=None,
                    restored_entries=None, archive_lastmod=None):
    article_ids = article_ids or set()
    entries = [(f"{BASE_URL}/", mod_value(articles[0]))]
    for beat in BEAT_ORDER:
        in_beat = [a for a in articles if a.get("beat") == beat]
        if in_beat:
            entries.append((beat_url(beat), mod_value(in_beat[0])))
    blind = [a for a in articles if a.get("is_blindspot")]
    if blind:
        # The Blindspots page stands in the sitemap beside the hubs
        # it stands among (audit item 3).
        entries.append((f"{BASE_URL}/blindspots/", mod_value(blind[0])))
    for art in articles:
        # The one URL shape (MOVE 2, 2026-12-03): each story
        # stands in the sitemap once, at its canonical address,
        # the article's where the article stands and the story
        # page's where it does not. No story stands twice.
        entries.append((canonical_url_for(art, article_ids),
                        mod_value(art)))
    # The systemic sitemap cure (2026-12-31): the union with
    # the ledger-standing published pages the loaded set
    # missed, drawn from the registry and the ledger by
    # ledger_sitemap_entries. The news sitemap below stands
    # untouched: it is a two-day window over loaded records,
    # and a restored page carries no record to title it.
    for _iid, loc, lastmod in restored_entries or []:
        entries.append((loc, lastmod))
    if archive_lastmod:
        # The Archive page (2026-12-31, the 19:12 SEO check
        # cure) stands in the sitemap beside the hubs, its
        # lastmod the newest listing it carries.
        entries.append((f"{BASE_URL}/archive/", archive_lastmod))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod in entries:
        lm = f"<lastmod>{esc(lastmod)}</lastmod>" if lastmod else ""
        lines.append(f"<url><loc>{loc}</loc>{lm}</url>")
    lines.append("</urlset>")
    sitemap = "\n".join(lines) + "\n"

    news_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">',
    ]
    news_count = 0
    for art in articles:
        dt = news_pub_dt(art, ledger_dates)
        # The 48-hour roll-out (2026-12-31): only a news
        # moment inside the window at build time writes an
        # entry; older entries roll out on this render.
        if not news_sitemap_in_window(dt, build_now):
            continue
        # One entry per story inside the window, at its canonical
        # address (the one URL shape, MOVE 2, 2026-12-03),
        # carrying the publication date of its news moment
        # (news_pub_dt: the moment its publication on this
        # site was completed, the GAP 9 cure, 2026-12-26).
        news_lines.append(
            "<url>"
            f"<loc>{canonical_url_for(art, article_ids)}</loc>"
            "<news:news><news:publication>"
            "<news:name>Unhidden News</news:name>"
            "<news:language>en</news:language>"
            "</news:publication>"
            f"<news:publication_date>{dt.strftime('%Y-%m-%dT%H:%M:%S+00:00')}</news:publication_date>"
            f"<news:title>{esc(headline_of(art))}</news:title>"
            "</news:news></url>"
        )
        news_count += 1
    news_lines.append("</urlset>")
    return sitemap, "\n".join(news_lines) + "\n", len(entries), news_count


def render_robots():
    return (
        "User-agent: *\nAllow: /\n\n"
        f"Sitemap: {BASE_URL}/sitemap.xml\n"
        f"Sitemap: {BASE_URL}/news-sitemap.xml\n"
    )


# ---------------------------------------------------------------- main

BARRED_SIGNUP_WORDS = ["you are subscribed", "you are on the list"]


def clean_dir(path):
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True)
    return path


def main():
    # Render-only mode (--render-only): render the standing admitted
    # set exactly as the ledger records it, admitting nothing and
    # writing the ledger never. The fix-pass road for design and
    # audit passes that must land on the standing set alone.
    render_only = "--render-only" in sys.argv
    # A named catch-up (--catch-up ID,ID,...): the owner's direct
    # order names the story set, and the run admits exactly that
    # set on the catch-up road (run_catch_up). A catch-up is
    # always named, never inferred: a --catch-up flag carrying no
    # readable ids fails the run before anything is admitted.
    catch_up_ids = None
    if "--catch-up" in sys.argv:
        idx = sys.argv.index("--catch-up")
        raw = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else ""
        try:
            catch_up_ids = [
                int(tok) for tok in raw.split(",") if tok.strip()]
        except ValueError:
            catch_up_ids = []
        if not catch_up_ids:
            print("FAIL: --catch-up names no story ids; a catch-up "
                  "is always named, and an unnamed run admits "
                  "nothing on this road")
            return 1
    # The fast road (--fast ID): Will's order GZ-2026-12-06-0067
    # names the road and the invocation names the one story, a
    # scout find from an independent source at importance 8 or
    # above, published out of cycle on its delivery (run_fast).
    # A --fast flag carrying no readable id fails the run before
    # anything is admitted, exactly as on the catch-up road.
    fast_id = None
    if "--fast" in sys.argv:
        idx = sys.argv.index("--fast")
        raw = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else ""
        try:
            fast_id = int(raw)
        except (TypeError, ValueError):
            fast_id = None
        if fast_id is None:
            print("FAIL: --fast names no story id; the fast road "
                  "publishes one named story, and an unnamed run "
                  "admits nothing on this road")
            return 1
    if sum([render_only, catch_up_ids is not None,
            fast_id is not None]) > 1:
        print("FAIL: --render-only, --catch-up and --fast name "
              "different runs; pass one")
        return 1
    settings = load_settings()
    articles_all, source = load_articles()
    if not articles_all:
        print(f"FAIL: no articles loaded ({source})")
        return 1
    # The fence (the pick-step defect cure, 2026-12-25): the
    # refresh step's re-marks are struck at the dataset's edge,
    # before slugs, the bench, the pick filter, and every
    # admission road read the marks, so a barred record the
    # refresh marked picked this morning enters no build set.
    # Each struck id is named on the run's face, so the firing
    # stays visible instead of passing in silence.
    fenced_struck = apply_fence(articles_all)
    if fenced_struck:
        print(
            "FENCE: the refresh step's marks on barred records "
            "stood struck at the dataset's edge, by id: "
            + ", ".join(str(i) for i in fenced_struck)
            + "; no fenced record renders, enters a hub, or "
            "counts as an admission in this run")
    # The standing exclusion (Will's order GZ-2026-12-08-0003, story
    # 263 deleted permanently, scope "everywhere"): an id named in
    # the settings file's EXCLUDED_IDS leaves the dataset at its
    # edge, before slugs, the bench, the pick filter, and every
    # admission road, so no render, cycle, catch-up, or fast run
    # ever serves or re-lists the story again. The pull slices and
    # the ledger keep their history untouched; only the site's
    # dataset narrows.
    if settings["EXCLUDED_IDS"]:
        articles_all = [
            a for a in articles_all
            if a["id"] not in settings["EXCLUDED_IDS"]]
    # Slugs stand assigned over the whole record first, so the
    # registry keeps every id's slug whole and an unpicked story
    # keeps its URL for the cycle that picks it. The picked-set
    # filter then narrows the dataset before any rendering.
    registry = assign_slugs(articles_all, load_registry())
    picked_all = picked_only(articles_all)
    if not picked_all:
        print("FAIL: the pick stands empty; no picked stories to render")
        return 1
    build_now = datetime.now(timezone.utc)
    # The ledger governs standing: this cycle's admissions run
    # against it, and the render below works on the standing set,
    # the stories the ledger records as published on or before
    # today plus the ones this cycle admits. The ledger is
    # written back only after the census passes, so a failed cycle
    # records nothing it did not land.
    ledger = load_ledger()
    # The standing dataset (2027-01-01, the 07:12 SEO check
    # cure): the picks plus every record the ledger holds
    # published, so a published record whose pick mark
    # regressed in a later pull still stands on every surface
    # the standing set feeds. The regressed ids are named on
    # the run's face and in its report, so the mark's
    # regression stays visible instead of passing in silence.
    # picked_all keeps its own meaning for the report's pick
    # counts; the roads below work on the dataset.
    dataset_all = standing_dataset(
        articles_all, ledger,
        build_now.astimezone(CT).strftime("%Y-%m-%d"),
        settings["EXCLUDED_IDS"])
    regressed_published_ids = sorted(
        a["id"] for a in dataset_all if not is_picked(a))
    if regressed_published_ids:
        print(
            "LEDGER STANDING: published records whose pick mark "
            "does not stand in this pull, carried in the standing "
            "set on the ledger's word, by id: "
            + ", ".join(str(i) for i in regressed_published_ids))
    # The bench (rule, 2026-12-04): counted once, at the start
    # of the run, against the ledger as it stands before any
    # road admits, and carried on every road's report alike,
    # so the bench's standing reads the same on a cycle, a
    # catch-up, and a render-only pass.
    bench = bench_state(articles_all, dataset_all, ledger,
                        build_now.astimezone(CT).strftime("%Y-%m-%d"))
    # The missing-record naming (the website fix, 2026-12-25):
    # the Space's pull carries only its newest records, so a
    # ledger-standing story whose record has aged out of the
    # pull leaves the dataset in silence, and its pages drop
    # out of the render and the sitemaps while the pages
    # themselves still stand live (stories 626, 629 and 630,
    # found by the Search desk's check of 2026-12-25). The run
    # names every such id on its face, so the drop is never
    # silent again and the carry-in cure has its list. Fenced
    # ids stand outside the naming: their ledger entries are
    # defect artifacts by definition, not standing stories.
    _today = build_now.astimezone(CT).strftime("%Y-%m-%d")
    _dataset_ids = {a["id"] for a in articles_all}
    missing_records = sorted(
        int(sid) for sid, entry in ledger.get("stories", {}).items()
        if ledger_published(entry, _today)
        and int(sid) not in _dataset_ids
        and int(sid) not in FENCED_IDS
        and int(sid) not in RETIRED_DUPLICATES)
    if missing_records:
        print(
            "MISSING RECORDS: ledger-standing stories whose "
            "records stand outside this run's pull, by id: "
            + ", ".join(str(i) for i in missing_records)
            + "; their pages render nowhere in this run, and "
            "stand in the sitemap it writes on the ledger and "
            "registry road alone (the systemic sitemap cure, "
            "2026-12-31)")
    if render_only:
        articles, article_ids, cycle = standing_from_ledger(
            dataset_all, ledger, build_now, bench=bench)
    elif catch_up_ids is not None:
        articles, article_ids, cycle = run_catch_up(
            dataset_all, ledger, build_now, catch_up_ids,
            all_ids={a["id"] for a in articles_all}, bench=bench)
    elif fast_id is not None:
        articles, article_ids, cycle = run_fast(
            dataset_all, ledger, build_now, fast_id,
            all_ids={a["id"] for a in articles_all}, bench=bench)
    else:
        articles, article_ids, cycle = run_admissions(
            dataset_all, ledger, build_now, bench=bench)
    # Retired duplicates struck from the standing set (Bolt's
    # desk ruling, 2026-12-31): a retired duplicate renders no
    # page of its own whatever its record's standing in the
    # pull, so the front page, hubs, feed, archive, and
    # sitemap all pass it by on the one rule, and its address
    # holds the forwarding stub written below. Its headline is
    # read off the standing page before the render cleans the
    # page trees, for the stub's one visible line; on later
    # runs the stub itself carries the headline in its title.
    retired_headlines = {}
    for _rid in RETIRED_DUPLICATES:
        _rslug = registry.get(str(_rid))
        _rform = ledger_published_form(
            (ledger.get("stories") or {}).get(str(_rid)),
            build_now.astimezone(CT).strftime("%Y-%m-%d"))
        if _rslug and _rform:
            _rpage = SITE_DIR / _rform / _rslug / "index.html"
            if _rpage.exists():
                retired_headlines[_rid] = page_headline(
                    _rpage.read_text(encoding="utf-8"))
    _retired_struck = [a["id"] for a in articles
                       if a["id"] in RETIRED_DUPLICATES]
    if _retired_struck:
        articles = [a for a in articles
                    if a["id"] not in RETIRED_DUPLICATES]
        article_ids = {i for i in article_ids
                       if i not in RETIRED_DUPLICATES}
        print(
            "RETIRED DUPLICATES: "
            + ", ".join(
                f"{i} forwards to {RETIRED_DUPLICATES[i]}"
                for i in _retired_struck)
            + " (Bolt's desk ruling, 2026-12-31)")
    if not articles:
        print("FAIL: no picked story stands admitted; nothing to render")
        return 1
    today_ct = build_now.astimezone(CT).strftime("%Y-%m-%d")
    # The front page's day set stands on the ledger's basis (the
    # Today-section cure, 2026-12-05): the stories the ledger
    # admitted for the render day, in pick-rank order. The
    # record's own picked_date no longer gates the section --
    # admitted stories have repeatedly carried no picked_date of
    # their admission day (story 121's pick day moved by the
    # owner's swap; story 81 admitted on the ledger with no
    # record picked_date of its day), so the section stood
    # absent on days the site did publish and the day's stories
    # rode scattered in the streams below.
    day_arts = day_set_from_ledger(articles, ledger, today_ct)
    day_total = len(day_arts)
    standing_ids = {a["id"] for a in articles}
    # The preserved restored pages (2026-12-31, the 19:12 SEO
    # check cure): the ledger-standing published pages the
    # loaded set does not carry, read off the tree before the
    # render cleans the page trees, written back conformed
    # after the standing render, and listed on the Archive
    # page. The harvest is the sitemap union's standing proof:
    # an entry whose page does not stand in the tree (story
    # 247) enters neither the sitemap nor the archive.
    restored_pages = harvest_restored_pages(
        ledger, registry, today_ct, standing_ids,
        settings["EXCLUDED_IDS"])
    if restored_pages:
        print(
            "RESTORED PAGES: "
            f"{len(restored_pages)} ledger-standing published "
            "page(s) preserved from the tree and conformed on "
            "write-back, by id: "
            + ", ".join(str(i) for i in sorted(restored_pages)))

    # The ledger's admission standing per story, keyed by id as
    # the ledger carries it: the last-resort date road for the
    # feed (MOVE 4) and for the reader date (the visible-date
    # cure, 2026-12-04), which main() resolves once here against
    # the ledger and stores on each standing record, so every
    # surface reads the one resolved value and the census can
    # assert it page by page. The same dict feeds the feed
    # below.
    ledger_dates = {
        sid: (entry or {}).get("story_published")
        for sid, entry in (ledger.get("stories") or {}).items()
    }
    for art in articles:
        art["reader_date"] = reader_date(art, ledger_dates)

    # The resizing step (Will's ruling, 2026-12-06): every
    # photograph on the standing set is resized to fit its slot
    # before the render, and the pages below reference the
    # derivatives. A story the step names on the fallback road
    # renders its standing address under the contain rule, and
    # the run's report names the story and the cause.
    images_resized, resize_fallbacks = produce_derivatives(articles)

    # Assets
    assets = SITE_DIR / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "style.css").write_text(CSS, encoding="utf-8")
    (assets / "site.js").write_text(JS, encoding="utf-8")
    # The favicon: the genuine ICO built from the logo of record
    # (order GZ-2026-12-06-0070), copied byte for byte where its
    # hash verifies; where it does not, no file stands and the
    # census below fails the run on the missing file.
    favicon_path = SITE_DIR / "favicon.ico"
    if favicon_path.exists():
        favicon_path.unlink()
    if NEWS_FAVICON_SOURCE.exists():
        favicon_bytes = NEWS_FAVICON_SOURCE.read_bytes()
        if hashlib.sha256(favicon_bytes).hexdigest() == NEWS_FAVICON_SHA256:
            favicon_path.write_bytes(favicon_bytes)

    # The publisher logo (traffic plan MOVE 4, 2026-12-03),
    # standing at /assets/logo.png where the article JSON-LD's
    # publisher block names it. The image it carries is the logo
    # of record (Will's order, 2026-12-06, GZ-2026-12-06-0070):
    # the square crop of the hash-verified master (the bolt
    # centered on its black field), scaled straight to 512 by
    # 512, a crop and a scale of the master only, never a
    # redraw. Written only where the master's hash verifies, so
    # an unverified image ships in neither place; the census
    # asserts the file stands.
    logo_path = assets / "logo.png"
    if logo_path.exists():
        logo_path.unlink()
    if LOGO_MASTER_PATH.exists():
        master_bytes = LOGO_MASTER_PATH.read_bytes()
        if hashlib.sha256(master_bytes).hexdigest() == LOGO_MASTER_SHA256:
            from PIL import Image
            import io
            mark = Image.open(io.BytesIO(master_bytes)).convert("RGB")
            mark = mark.crop(LOGO_CROP_BOX).resize((512, 512),
                                                   Image.LANCZOS)
            mark.save(logo_path)

    # The branded cards (the image standing, 2026-12-03): generated
    # inside the render, deterministically, one per story the card
    # road carries, plus the front page's standing card. The folder
    # is cleaned first so a story that gains a real image never
    # leaves a stale card standing. Where a card cannot be drawn
    # (the mark unverified), no file stands and the census fails
    # the run on the missing card.
    cards_dir = SITE_DIR / CARDS_REL
    if cards_dir.exists():
        shutil.rmtree(cards_dir)
    cards_dir.mkdir(parents=True, exist_ok=True)
    for art in articles:
        if image_kind(art) == "card":
            generate_story_card(art, cards_dir / f"card-{art['id']}.png")
    generate_front_card(cards_dir / "front.png")

    # Pages: clean the generated trees so a re-run never leaves a
    # stale story, hub, or thanks page standing.
    stories_dir = clean_dir(SITE_DIR / "stories")
    articles_dir = clean_dir(SITE_DIR / "articles")
    clean_dir(SITE_DIR / "beats")
    clean_dir(SITE_DIR / "good-news")
    if (SITE_DIR / "thanks").exists():
        shutil.rmtree(SITE_DIR / "thanks")

    (SITE_DIR / "index.html").write_text(
        render_index(articles, settings, build_now, day_arts, day_total,
                     article_ids), encoding="utf-8")
    for art in articles:
        d = stories_dir / art["slug"]
        d.mkdir(parents=True, exist_ok=True)
        # The story render splits by article standing (the one URL
        # shape, MOVE 2, 2026-12-03): where the story's article
        # stands, the story address holds the forwarding stub and
        # the article page is the pair's canonical page; where no
        # article stands, the full story page stands as built.
        (d / "index.html").write_text(
            render_story_stub(art) if art["id"] in article_ids else
            render_story(art, articles, settings, build_now, article_ids),
            encoding="utf-8")
        if art["id"] in article_ids:
            ad = articles_dir / art["slug"]
            ad.mkdir(parents=True, exist_ok=True)
            (ad / "index.html").write_text(
                render_article(art, articles, article_ids, settings,
                               build_now), encoding="utf-8")
    beats_with_counts = {}
    for beat in BEAT_ORDER:
        in_beat = [a for a in articles if a.get("beat") == beat]
        beats_with_counts[beat] = len(in_beat)
        if not in_beat:
            continue
        if beat == GOOD_NEWS:
            out = SITE_DIR / "good-news" / "index.html"
            out.write_text(
                render_good_news(in_beat, articles, settings, build_now,
                                 article_ids),
                encoding="utf-8")
        else:
            out = SITE_DIR / "beats" / BEAT_SLUGS[beat] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(
                render_hub(beat, in_beat, articles, settings, build_now,
                           article_ids),
                encoding="utf-8")
    # The Blindspots page (audit item 3): the standing set's
    # blind-spot stories on their own page, in the front page's fall
    # order (the catalogue's standing order).
    blind_arts = [a for a in articles if a.get("is_blindspot")]
    blind_dir = SITE_DIR / "blindspots"
    if blind_dir.exists():
        shutil.rmtree(blind_dir)
    if blind_arts:
        blind_dir.mkdir(parents=True)
        (blind_dir / "index.html").write_text(
            render_blindspots(blind_arts, articles, settings, build_now,
                              article_ids), encoding="utf-8")
    # The restored pages written back (2026-12-31, the 19:12
    # SEO check cure): each preserved page stands again at its
    # canonical address with its furniture conformed, and the
    # Archive page lists every ledger-standing published page
    # that stands, the standing set's canonical pages and the
    # restored pages alike, newest first on the ledger's
    # dates, so every published page stands linked at shallow
    # depth from the front page through the masthead nav.
    stub_slugs = {a["slug"] for a in articles
                  if a["id"] in article_ids}
    for iid in sorted(restored_pages):
        row = restored_pages[iid]
        row["text"] = conform_restored_page(
            row["text"], iid, stub_slugs)
        out = SITE_DIR / row["rel"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(row["text"], encoding="utf-8")
    # The retired duplicates' forwarding stubs (Bolt's desk
    # ruling, 2026-12-31): each retired address holds the
    # standing stub shape pointing at the story of record,
    # written on every run so the stub stands whatever the
    # record's standing in the pull. Both addresses hold the
    # same stub, article and story alike, so no address
    # roads a reader through a second hop.
    retired_stub_rels = set()
    for _rid, _tid in sorted(RETIRED_DUPLICATES.items()):
        _rslug = registry.get(str(_rid))
        _tslug = registry.get(str(_tid))
        if not _rslug or not _tslug:
            continue
        _rform = ledger_published_form(
            (ledger.get("stories") or {}).get(str(_rid)),
            today_ct) or "articles"
        _tform = ledger_published_form(
            (ledger.get("stories") or {}).get(str(_tid)),
            today_ct) or "articles"
        _thref = f"/{_tform}/{_tslug}/"
        _headline = retired_headlines.get(_rid) or page_headline(
            (SITE_DIR / _tform / _tslug / "index.html").read_text(
                encoding="utf-8")
            if (SITE_DIR / _tform / _tslug
                / "index.html").exists() else "")
        _stub = render_forwarding_stub(
            _headline, BASE_URL + _thref, _thref)
        for _form in {"articles", "stories"}:
            _out = SITE_DIR / _form / _rslug / "index.html"
            _out.parent.mkdir(parents=True, exist_ok=True)
            _out.write_text(_stub, encoding="utf-8")
            retired_stub_rels.add(f"{_form}/{_rslug}/index.html")
    archive_rows = []
    for art in articles:
        entry = (ledger.get("stories") or {}).get(str(art["id"])) or {}
        when = entry.get("article_published") \
            if art["id"] in article_ids else None
        when = when or entry.get("story_published") or ""
        archive_rows.append((
            when, art["id"],
            f"/{'articles' if art['id'] in article_ids else 'stories'}"
            f"/{art['slug']}/",
            headline_of(art), short_date(when)))
    for iid, row in restored_pages.items():
        if iid in RETIRED_DUPLICATES:
            continue
        entry = (ledger.get("stories") or {}).get(str(iid)) or {}
        when = entry.get(
            "article_published" if row["form"] == "articles"
            else "story_published") or ""
        archive_rows.append((
            when, iid, f"/{row['form']}/{row['slug']}/",
            page_headline(row["text"]), short_date(when)))
    archive_rows.sort(key=lambda r: (r[0], r[1]), reverse=True)
    archive_dir = SITE_DIR / "archive"
    if archive_dir.exists():
        shutil.rmtree(archive_dir)
    archive_dir.mkdir(parents=True)
    (archive_dir / "index.html").write_text(
        render_archive(
            [(href, headline, date)
             for _when, _iid, href, headline, date in archive_rows],
            articles, settings, build_now), encoding="utf-8")
    archive_lastmod = archive_rows[0][0] if archive_rows else None
    if settings["SIGNUP_OPEN"]:
        thanks = SITE_DIR / "thanks"
        thanks.mkdir(parents=True, exist_ok=True)
        (thanks / "index.html").write_text(
            render_thanks(settings, build_now, standing_beats(articles)),
            encoding="utf-8")
    (SITE_DIR / "404.html").write_text(
        render_404(build_now, standing_beats(articles)), encoding="utf-8")

    # Feeds and sitemaps, from the same dataset in the same pass.
    # ledger_dates stands built above, beside the standing set,
    # where the reader dates were resolved against it.
    (SITE_DIR / "feed.xml").write_text(
        render_feed(articles, article_ids, ledger_dates),
        encoding="utf-8")
    # The systemic sitemap cure (2026-12-31): the ledger-
    # standing published pages the loaded standing set
    # missed, drawn from the registry and the ledger, so the
    # sitemap the writer writes is the union and a published
    # page stands in it whether or not its record still
    # loads in the pull.
    restored_sitemap = ledger_sitemap_entries(
        ledger, registry, today_ct, standing_ids,
        settings["EXCLUDED_IDS"],
        standing_pages={
            iid: page_date_modified(row["text"])
            for iid, row in restored_pages.items()})
    if restored_sitemap:
        print(
            "SITEMAP: "
            f"{len(restored_sitemap)} ledger-standing published "
            "page(s) stand in sitemap.xml on the registry road, "
            "their records outside this run's standing set, by "
            "id: "
            + ", ".join(str(i) for i, _loc, _lm in restored_sitemap))
    sitemap, news_sitemap, sitemap_entries, news_count = render_sitemaps(
        articles, beats_with_counts, build_now, article_ids,
        ledger_dates, restored_entries=restored_sitemap,
        archive_lastmod=archive_lastmod)
    (SITE_DIR / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (SITE_DIR / "news-sitemap.xml").write_text(news_sitemap, encoding="utf-8")
    (SITE_DIR / "robots.txt").write_text(render_robots(), encoding="utf-8")

    # The dataset this render stands on, records as carried:
    # the slug and the resolved reader date are the build's own
    # workings, not the record's fields, and stand stripped.
    dataset_out = [
        {k: v for k, v in a.items()
         if k not in ("slug", "reader_date", "_deriv")}
        for a in articles
    ]
    (SITE_DIR / "stories.json").write_text(
        json.dumps(dataset_out, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # ------------------------------------------------------------ census
    failures = []
    # The description namings (order GZ-2026-12-07-0012): every
    # under-band standing the census meets, named for the run's
    # report whether excused or not, and every story whose
    # served description does not end a sentence, named by its
    # failures above and counted in the report.
    under_band_named = {}
    descriptions_not_whole = set()
    index_text = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    # The index's own census scope, matching the Space's front page:
    # the lead, the fall, and the Good News band's first four carry
    # their source links on the index; the rail carries story links
    # (M23), and Good News stories past the band's four stand on the
    # Good News page, where the hub check below covers them.
    _main = [a for a in articles if a.get("beat") != GOOD_NEWS]
    _gn_band = [a for a in articles if a.get("beat") == GOOD_NEWS
                and published_date_of(a) and a.get("country")
                and a.get("country") != "World"][:4]
    # The index's card scope, mirroring render_index's own
    # partition: the lead, the Today section's cards, the Blind
    # Spot and Fall cards, and the Good News band's first four
    # carry their metalines on the index; the rail carries
    # headline links only. (The reader-friendly cure of
    # 2026-12-05 retired the index's per-card source-link
    # assertion with the check note's move to the story's own
    # pages: the source link stands on the story page and the
    # article page, asserted there, and the index links every
    # story by its headline, asserted below.)
    _day_ids = {a["id"] for a in day_arts}
    _lead_id = day_arts[0]["id"] if day_arts else _main[0]["id"]
    _after = [a for a in _main if a["id"] != _lead_id]
    _stream_ids = {a["id"] for a in _after[4:]} - _day_ids
    index_card_ids = (
        {_lead_id} | _day_ids | _stream_ids
        | {a["id"] for a in _gn_band})
    index_link_ids = {a["id"] for a in _main} | {a["id"] for a in _gn_band}
    page_texts = {}
    img_with = 0
    img_suppressed = []
    desc_truncated_before = 0
    for art in articles:
        page = stories_dir / art["slug"] / "index.html"
        if not page.exists():
            failures.append(f'{art["id"]}:page-missing')
            continue
        text = page.read_text(encoding="utf-8")
        page_texts[art["id"]] = text
        stubbed = art["id"] in article_ids
        if stubbed:
            # The stub census, per story (the one URL shape,
            # MOVE 2, 2026-12-03): where the story's article
            # stands, the story address holds the forwarding
            # stub, and the stub names its article as canonical,
            # refreshes to it at once, and carries one visible
            # line linking the headline to it. No schema and no
            # masthead stand on a stub: nothing indexable remains
            # at the retired address. The story's image stands on
            # its article page, whose census below carries the
            # pair's content checks (description, schema, figure,
            # credit) for a stubbed story, so the full-page
            # checks further down run only where the story page
            # stands whole.
            if (f'<link rel="canonical" href="{article_url(art)}">'
                    not in text):
                failures.append(f'{art["id"]}:stub-canonical')
            if (f'<meta http-equiv="refresh" '
                    f'content="0; url={article_href(art)}">') not in text:
                failures.append(f'{art["id"]}:stub-refresh')
            if (f'<a href="{article_href(art)}">'
                    f'{esc(headline_of(art))}</a>') not in text:
                failures.append(f'{art["id"]}:stub-line-link')
            if "NewsArticle" in text:
                failures.append(f'{art["id"]}:stub-schema-present')
            if '<header class="masthead">' in text:
                failures.append(f'{art["id"]}:stub-masthead-present')
            img_with += 1
            if has_image(art) and not record_image(art):
                img_suppressed.append(art["id"])
        elif esc(art["source_url"]) not in text:
            failures.append(f'{art["id"]}:source-not-in-story-page')
        # No source-link-on-index assertion stands (the
        # reader-friendly cure, 2026-12-05): the check note and
        # its source link stand on the story's own pages; the
        # story-page assertion above and the article census
        # carry the link, and the index links every story by
        # its headline (asserted just below).
        # Linked-from-index and linked-from-hub, in the cured
        # form (the article-link cure, 2026-12-03): a story counts
        # as linked from the index and from its hub by its
        # headline road, the article's address where its article
        # stands and the story page's address where it does not.
        # The pre-cure form named the story page's address alone,
        # which the cured headline rule cannot carry for an
        # article-standing story; the guarantee's substance, that
        # no standing story is stranded from the index or its
        # hub, stands whole, and the story page's own inbound
        # road is asserted by the article census's pair checks
        # and the weave census below.
        if art["id"] in index_link_ids and headline_href_for(art, article_ids) not in index_text:
            failures.append(f'{art["id"]}:not-linked-from-index')
        hub_path = (
            SITE_DIR / "good-news" / "index.html"
            if art.get("beat") == GOOD_NEWS
            else SITE_DIR / "beats" / BEAT_SLUGS.get(art.get("beat"), "") / "index.html"
        )
        if not hub_path.exists() or headline_href_for(art, article_ids) not in hub_path.read_text(encoding="utf-8"):
            failures.append(f'{art["id"]}:not-linked-from-hub')
        # The visible date on the card surfaces (cure,
        # 2026-12-04): where a story's card stands -- on the
        # index (the lead, the Today section's cards, the Blind
        # Spot and Fall cards, and the Good News band: the
        # index_card_ids scope) and on its hub -- the
        # metaline's date bit stands in the page, in the house's
        # presence idiom, as the source-link checks above. A
        # Good News story the Good News page's own filter sets
        # aside (no published_date or no country standing)
        # carries no card on that page, so its hub assertion
        # stands down; its date is asserted on its own pages.
        rdate_bit = f' \u00b7 {esc(reader_date(art))}</p>'
        if art["id"] in index_card_ids:
            if rdate_bit not in index_text:
                failures.append(f'{art["id"]}:reader-date-not-on-index')
        gn_card_stands = (
            art.get("beat") != GOOD_NEWS
            or (published_date_of(art) and art.get("country")
                and art.get("country") != "World"))
        if gn_card_stands and hub_path.exists() \
                and rdate_bit not in hub_path.read_text(encoding="utf-8"):
            failures.append(f'{art["id"]}:reader-date-not-on-hub')
        if stubbed:
            # The stub carries no description, schema, or figure
            # of its own; the article census below asserts the
            # pair's whole shape on the canonical page.
            continue
        # MOVE 4 (2026-12-03): the head's meta description stands
        # at the builder's trimmed form, and the band is measured
        # on the description as it stands in this page, the
        # served (escaped) attribute itself. The census scope is
        # the whole standing set: this loop runs over every
        # standing story in every run, cycles included, so an
        # out-of-band description surfaces in the first run that
        # renders it, not only in the run that published it. (The
        # first form measured the raw text and let eight
        # standing descriptions over the ceiling stand unseen,
        # their apostrophes expanding as served; the Search
        # desk's full SEO pass of 2026-12-03 read them on the
        # live site.) The band's whole rule: the ceiling
        # (META_DESC_MAX) binds every description, and the floor
        # (META_DESC_MIN) binds only where the story's summary
        # runs longer than the band AND a sentence end stands
        # inside the window; where none stands the cut runs
        # short from the last sentence end before the window,
        # shorter than the floor (the cure of 2026-12-03,
        # conformed to sentence ends only by the trim conform of
        # 2026-12-06). The schema description below still
        # carries the summary whole. (The cure of 2026-12-06,
        # order GZ-2026-12-07-0012, widened the measure: the
        # string measured here is the string the page serves,
        # which is the description of record where one stands,
        # not the summary cut; the floor's excuse now stands as
        # under_band_entry states it, and the wholeness test
        # stands beside the band below.)
        whole = esc(meta_desc(art))
        if f'<meta name="description" content="{whole}">' not in text:
            failures.append(f'{art["id"]}:meta-description')
        desc_m = re.search(
            r'<meta name="description" content="(.*?)">', text, re.S)
        desc_len = len(desc_m.group(1)) if desc_m else 0
        # The band in both directions on the served string (the
        # cure of 2026-12-06, order GZ-2026-12-07-0012): the
        # ceiling binds every served description; an under-band
        # standing is named in the run's report either way
        # (under_band_entry), and fails here where it stands
        # unexcused. The wholeness test stands beside it: a
        # served description that does not end a sentence fails
        # by name, with no standing excused.
        band_entry = under_band_entry(art, desc_len)
        if band_entry is not None:
            under_band_named[art["id"]] = band_entry
        if desc_m is None or desc_len > META_DESC_MAX or (
                band_entry is not None and not band_entry["excused"]):
            failures.append(f'{art["id"]}:meta-description-band')
        if desc_m is not None and not description_is_whole(
                html.unescape(desc_m.group(1))):
            failures.append(f'{art["id"]}:meta-description-not-whole')
            descriptions_not_whole.add(art["id"])
        # The visible date on the story page (cure,
        # 2026-12-04): the story's date stands on its face
        # twice over -- in the kicker row at the headline and
        # as the metaline's last bit under the summary -- on
        # the reader_date basis (the feed cascade), so a story
        # whose record carries no published_date still carries
        # its date from created_at, and a story no road can
        # date fails here instead of shipping dateless. (For a
        # stubbed story the article census below asserts the
        # pair's date on the canonical page.)
        if not reader_date(art):
            failures.append(f'{art["id"]}:reader-date-missing')
        else:
            if f'<span class="metaline">{esc(reader_date(art))}</span>' not in text:
                failures.append(f'{art["id"]}:reader-date-not-at-headline')
            if rdate_bit not in text:
                failures.append(f'{art["id"]}:reader-date-not-in-metaline')
        if '<meta property="og:type" content="article">' not in text:
            failures.append(f'{art["id"]}:og-type-not-article')
        # The Sources standard on story pages (the website fix,
        # 2026-12-25): a standing full story page carries the
        # sources list its record builds, the same list the
        # article page carries. Story pages rendered without the
        # list until this cure, so the Search desk's check found
        # every standing story page bare of Sources while every
        # article carried one. The census asserts the list here
        # so a render that drops it fails by name.
        if '<div class="sources">' not in text:
            failures.append(f'{art["id"]}:story-sources-missing')
        if len(summary_of(art)) > 300:
            desc_truncated_before += 1
        m = re.search(
            r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
        if not m:
            failures.append(f'{art["id"]}:schema-missing')
        else:
            try:
                schema = json.loads(m.group(1))
                if schema.get("headline") != headline_of(art):
                    failures.append(f'{art["id"]}:schema-headline')
                # MOVE 4 (2026-12-03): the publisher block
                # carries its url and its logo, superseding the
                # earlier no-logo fence on this slot.
                pub_block = schema.get("publisher") or {}
                if pub_block.get("url") != PUBLISHER_URL:
                    failures.append(f'{art["id"]}:schema-publisher-url')
                if (pub_block.get("logo") or {}).get("url") != PUBLISHER_LOGO_URL:
                    failures.append(f'{art["id"]}:schema-publisher-logo')
                if schema.get("datePublished") != pub_value(art):
                    failures.append(f'{art["id"]}:schema-date')
                if schema.get("description") != story_desc(art):
                    failures.append(f'{art["id"]}:schema-description-not-whole')
                # Image items I6, I7, I8 under the image standing
                # of 2026-12-03: every story carries an image, and
                # the schema image, the two share tags, and the
                # rendered figure all carry the one effective image
                # the story's road stands (record, Road A overlay,
                # or the branded card). A record image_url that
                # fails the credit rule renders nowhere as a sourced
                # photograph; its id is counted as suppressed and
                # the card road carries the story instead.
                eff_url = effective_image_url(art)
                if has_image(art) and not record_image(art):
                    img_suppressed.append(art["id"])
                img_with += 1
                # The share and schema value is the share image:
                # the head derivative where the resizing step
                # produced one, else the effective address (the
                # resizing step, 2026-12-06).
                share_url = share_image_url(art)
                if schema.get("image") != share_url:
                    failures.append(f'{art["id"]}:schema-image-url')
                og_img = f'<meta property="og:image" content="{esc(share_url)}">'
                tw_img = f'<meta name="twitter:image" content="{esc(share_url)}">'
                if og_img not in text or tw_img not in text:
                    failures.append(f'{art["id"]}:share-image-condition')
                # Markup condition (I8), scoped to the story's own
                # figure: the lead-variant figure in the article head
                # carrying this story's slot image (its head
                # derivative where one stands). Figures in
                # the page's bands belong to other stories' cards
                # and never count for or against this story.
                own_fig = (
                    f'<figure class="{figure_cls(art, "lead")}"><div class="slot">'
                    f'<img src="{esc(slot_src(art, "lead"))}"'
                )
                if text.count(own_fig) != 1:
                    failures.append(f'{art["id"]}:markup-image-condition')
                credit_line = f"<figcaption>Image: {esc(effective_credit(art))}</figcaption>"
                if credit_line not in text:
                    failures.append(f'{art["id"]}:credit-line')
                if f'alt="{esc(effective_alt(art))}"' not in text:
                    failures.append(f'{art["id"]}:alt-text')
                if image_kind(art) == "card":
                    card_path = SITE_DIR / card_rel(art)
                    if not card_path.exists():
                        failures.append(f'{art["id"]}:card-file-missing')
                    elif card_path.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
                        failures.append(f'{art["id"]}:card-file-not-png')
            except ValueError:
                failures.append(f'{art["id"]}:schema-unparseable')
    slugs = [a["slug"] for a in articles]
    if len(set(slugs)) != len(slugs):
        failures.append("slug-collision")
    if len(registry) < len(articles):
        failures.append("registry-short")
    story_pages = len(list(stories_dir.glob("*/index.html")))
    _restored_story_pages = sum(
        1 for row in restored_pages.values()
        if row["form"] == "stories")
    _retired_story_stubs = sum(
        1 for rel in retired_stub_rels
        if rel.startswith("stories/"))
    if story_pages != len(articles) + _restored_story_pages \
            + _retired_story_stubs:
        failures.append(f"story-pages-{story_pages}-of-{len(articles)}")

    # The image fit census (the fit cure of 2026-12-05, restored
    # with the resizing step, 2026-12-06): the contain rule
    # stands in the CSS and no cover rule stands; the photograph
    # slot's ground is the page's band and the cardfit ground
    # stands exactly on the branded card road's figures across
    # the rendered pages, in both directions (a card figure
    # without the class, or the class on a photograph, both
    # fail); and every photograph the resizing step carries
    # stands with both derivatives at the slots' exact sizes,
    # while a story the step named on the fallback road carries
    # none and stands named in the report instead.
    css_now = (assets / "style.css").read_text(encoding="utf-8")
    if "object-fit:contain" not in css_now:
        failures.append("fit-contain-rule-missing")
    if "object-fit:cover" in css_now:
        failures.append("fit-cover-rule-standing")
    if "figure.story-img.cardfit .slot{background:#121212}" not in css_now:
        failures.append("fit-cardfit-ground-missing")
    if "aspect-ratio:3/2;background:var(--band)" not in css_now:
        failures.append("fit-slot-band-ground-missing")
    # The whole-card link census (the card-link cure,
    # 2026-12-19): the headline link's hit area stretches over
    # the whole card, the photo included, and the receipt
    # line's source link stands raised above the stretch, so
    # every card a reader meets is one tap road to its story
    # and no card's own source link is swallowed by it.
    if ".card h3 a::after,.card h4 a::after" not in css_now:
        failures.append("card-link-stretch-missing")
    if ".card .receipt a{position:relative;z-index:1}" not in css_now:
        failures.append("card-link-receipt-raise-missing")
    from PIL import Image as _PilImage
    for art in articles:
        if image_kind(art) == "card":
            if art.get("_deriv"):
                failures.append(f'{art["id"]}:deriv-on-card-road')
            continue
        if str(art["id"]) in resize_fallbacks:
            if art.get("_deriv"):
                failures.append(f'{art["id"]}:deriv-on-fallback-road')
            continue
        deriv = art.get("_deriv") or {}
        if not deriv:
            failures.append(f'{art["id"]}:deriv-missing')
            continue
        for slot, size in (("card", DERIV_CARD_SIZE),
                           ("head", DERIV_HEAD_SIZE)):
            dpath = SITE_DIR / derivative_rel(art, slot)
            if not dpath.exists():
                failures.append(f'{art["id"]}:deriv-{slot}-file-missing')
                continue
            try:
                with _PilImage.open(dpath) as dim:
                    if dim.size != size:
                        failures.append(
                            f'{art["id"]}:deriv-{slot}-size-{dim.size}')
            except Exception:
                failures.append(f'{art["id"]}:deriv-{slot}-unreadable')
    fig_re = re.compile(
        r'<figure class="(story-img[^"]*)"><div class="slot">'
        r'<img src="([^"]*)"')
    scan_paths = [SITE_DIR / "index.html",
                  SITE_DIR / "good-news" / "index.html",
                  SITE_DIR / "blindspots" / "index.html"]
    for pat in ("stories/*/index.html", "articles/*/index.html",
                "beats/*/index.html"):
        scan_paths.extend(sorted(SITE_DIR.glob(pat)))
    for spath in scan_paths:
        if not spath.exists():
            continue
        stext = spath.read_text(encoding="utf-8")
        for m in fig_re.finditer(stext):
            cls, src = m.group(1), m.group(2)
            is_card = "/assets/cards/" in src
            has_fit = "cardfit" in cls.split()
            if is_card != has_fit:
                failures.append(
                    f"fit-cardfit-scan:{spath.relative_to(SITE_DIR)}:{src}")
    # Sitemap counts assert by canonical shape (MOVE 2,
    # 2026-12-03), replacing the flat story count: the /stories/
    # entries are exactly the stories holding no article, and the
    # /articles/ entries (asserted in the article census below)
    # are exactly the stories whose article stands, so each story
    # stands in the sitemap once, at its canonical address.
    _restored_story = sum(
        1 for _i, loc, _lm in restored_sitemap
        if "/stories/" in loc)
    _restored_article = sum(
        1 for _i, loc, _lm in restored_sitemap
        if "/articles/" in loc)
    if sitemap.count("/stories/") != len(articles) \
            - len(article_ids) + _restored_story:
        failures.append("sitemap-story-count")
    # The sitemap-to-ledger check (the systemic sitemap cure,
    # 2026-12-31): every sitemap entry maps to a ledger-
    # standing slug, or to a standing non-story page the
    # sitemap legitimately carries. The exempt set is named
    # here whole: the front page, every beat hub address
    # (the Good News front among them), and the Blindspots
    # page. Any other entry must read /stories/<slug>/ or
    # /articles/<slug>/ with the slug registered to an id
    # the ledger holds published in that same form on or
    # before today, and not an id the settings file excludes
    # everywhere; an entry mapping to neither fails the run
    # by name. A fenced id's entry, should one ever stand,
    # is passed over here: no census check may fail a run on
    # a fenced id's name (the fence, 2026-12-25), and the
    # writer excludes fenced ids whole, so the count checks
    # above are the guard that catches such an entry.
    _sitemap_exempt = {f"{BASE_URL}/", f"{BASE_URL}/blindspots/",
                       f"{BASE_URL}/archive/"}
    _sitemap_exempt.update(beat_url(b) for b in BEAT_ORDER)
    _slug_to_id = {slug: int(sid) for sid, slug in registry.items()}
    _sitemap_locs = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    if len(_sitemap_locs) != len(set(_sitemap_locs)):
        failures.append("sitemap-duplicate-loc")
    for _loc in _sitemap_locs:
        if _loc in _sitemap_exempt:
            continue
        _m = re.match(
            re.escape(BASE_URL) + r"/(stories|articles)/([^/]+)/$",
            _loc)
        _iid = _slug_to_id.get(_m.group(2)) if _m else None
        if _iid is not None and _iid in FENCED_IDS:
            continue
        if _m is None or _iid is None \
                or _iid in settings["EXCLUDED_IDS"] \
                or ledger_published_form(
                    (ledger.get("stories") or {}).get(str(_iid)),
                    today_ct) != _m.group(1):
            failures.append(f"sitemap-entry-unmapped:{_loc}")
    # The sitemap standing checks (2026-12-31, the 19:12 SEO
    # check cure): every sitemap entry's page stands in the
    # tree, so the sitemap never points at a page that does
    # not stand (story 247 answered 404 live from the union),
    # and every entry whose page carries a dateModified
    # agrees with that page by day, so the sitemap and the
    # page state one fact (51 restored pages disagreed at the
    # check). Both fail by name.
    for _loc, _lastmod in re.findall(
            r"<url><loc>([^<]+)</loc>"
            r"(?:<lastmod>([^<]*)</lastmod>)?</url>", sitemap):
        if not _loc.startswith(BASE_URL + "/"):
            continue
        _rel = _loc[len(BASE_URL) + 1:]
        _rel = (_rel + "index.html") if _rel.endswith("/") \
            or not _rel else _rel
        if _rel == "index.html":
            _page = SITE_DIR / "index.html"
        else:
            _page = SITE_DIR / _rel
        if not _page.exists():
            failures.append(f"sitemap-entry-page-missing:{_loc}")
            continue
        _dmod = page_date_modified(
            _page.read_text(encoding="utf-8"))
        if _dmod and _lastmod and _dmod[:10] != _lastmod[:10]:
            failures.append(
                f"sitemap-lastmod-dateModified-disagree:{_loc}")
    # The retired-duplicate census (Bolt's desk ruling,
    # 2026-12-31): a retired duplicate stands in neither the
    # sitemap nor the archive, its address holds the
    # forwarding stub to the story of record with nothing
    # indexable of its own, and the stub target stands. Each
    # failure names the retired id.
    _archive_text = ""
    _archive_path = SITE_DIR / "archive" / "index.html"
    if _archive_path.exists():
        _archive_text = _archive_path.read_text(encoding="utf-8")
    for _rid, _tid in sorted(RETIRED_DUPLICATES.items()):
        _rslug = registry.get(str(_rid))
        _tslug = registry.get(str(_tid))
        if not _rslug or not _tslug:
            failures.append(f"{_rid}:retired-slug-missing")
            continue
        if any(f"/{_rslug}/" in loc for loc in _sitemap_locs):
            failures.append(f"{_rid}:retired-in-sitemap")
        if f'href="/articles/{_rslug}/"' in _archive_text \
                or f'href="/stories/{_rslug}/"' in _archive_text:
            failures.append(f"{_rid}:retired-in-archive")
        _tform = ledger_published_form(
            (ledger.get("stories") or {}).get(str(_tid)),
            today_ct) or "articles"
        _thref = f"/{_tform}/{_tslug}/"
        if not (SITE_DIR / _tform / _tslug
                / "index.html").exists():
            failures.append(f"{_rid}:retired-target-not-standing")
        for _rel in sorted(retired_stub_rels):
            if f"/{_rslug}/" not in _rel:
                continue
            _stext = (SITE_DIR / _rel).read_text(
                encoding="utf-8")
            if f'<link rel="canonical" href="{BASE_URL}{_thref}">' \
                    not in _stext:
                failures.append(f"{_rid}:retired-stub-canonical")
            if f'content="0; url={_thref}"' not in _stext:
                failures.append(f"{_rid}:retired-stub-refresh")
            if "application/ld+json" in _stext \
                    or 'name="description"' in _stext:
                failures.append(f"{_rid}:retired-stub-indexable")
    # The published-set completeness census (2027-01-01, the
    # 07:12 SEO check cure): the expectation derives from the
    # ledger and the registry alone (expected_published_pages),
    # never from the standing set the writers consumed, so a
    # selection defect cannot pass against itself. Every
    # ledger-published page that stands in the tree at its
    # canonical address stands in sitemap.xml and linked from
    # the Archive, each failure naming the address. A
    # ledger-standing page whose file does not stand (story
    # 247) is passed over on the standing ground the sitemap
    # union already keeps: the sitemap never points at a page
    # that does not stand, and the archive lists pages that
    # stand.
    _expected_pages = expected_published_pages(
        ledger, registry, today_ct, settings["EXCLUDED_IDS"])
    _sitemap_loc_set = set(_sitemap_locs)
    for _iid in sorted(_expected_pages):
        _form, _slug, _loc, _href = _expected_pages[_iid]
        if not (SITE_DIR / _form / _slug / "index.html").exists():
            continue
        if _loc not in _sitemap_loc_set:
            failures.append(f"sitemap-entry-missing:{_loc}")
        if f'href="{_href}"' not in _archive_text:
            failures.append(f"archive-entry-missing:{_href}")

    # The page-cure table census (2026-12-31, the 19:12 SEO
    # check cure, Addition A): every table entry names a page
    # that stands, and that page carries the table wording in
    # its meta, og, and twitter description slots, in band at
    # 150 to 160 served characters. Fails by name.
    for _sid, _entry in sorted(load_page_cures().items()):
        _wording = " ".join(str(
            (_entry or {}).get("meta_description") or "").split()) \
            if isinstance(_entry, dict) else ""
        _slug = registry.get(_sid)
        _form = ledger_published_form(
            (ledger.get("stories") or {}).get(_sid), today_ct)
        _page = (SITE_DIR / _form / _slug / "index.html") \
            if _slug and _form else None
        if _page is None or not _page.exists():
            failures.append(f"page-cure-page-missing:{_sid}")
            continue
        if not 150 <= len(esc(_wording)) <= 160:
            failures.append(f"page-cure-out-of-band:{_sid}")
        _ptext = _page.read_text(encoding="utf-8")
        for _pat in (
                r'<meta name="description" content="(.*?)">',
                r'<meta property="og:description" content="(.*?)">',
                r'<meta name="twitter:description" content="(.*?)">'):
            _sm = re.search(_pat, _ptext, re.S)
            if _sm is None or _sm.group(1) != esc(_wording):
                failures.append(f"page-cure-slot-mismatch:{_sid}")
                break

    # Picked-set filter census: an unpicked story renders nowhere (no
    # story page, no card or link on the index or a hub, no feed item,
    # no sitemap entry). Every picked story's own standing is proven
    # by the per-story loop above, which runs over the picked set.
    feed_text = (SITE_DIR / "feed.xml").read_text(encoding="utf-8")
    hub_texts = []
    for beat in BEAT_ORDER:
        hub_path = (
            SITE_DIR / "good-news" / "index.html"
            if beat == GOOD_NEWS
            else SITE_DIR / "beats" / BEAT_SLUGS[beat] / "index.html"
        )
        if hub_path.exists():
            hub_texts.append(hub_path.read_text(encoding="utf-8"))
    for art in articles_all:
        if is_picked(art):
            continue
        # The fence (2026-12-25): a fenced id never fails the
        # run. Its absence from the render is the fence's own
        # doing, and a standing page's source link to its
        # address (a self-sourced copy's receipt line, the
        # standing case of 879 pointing at 843) is the defect's
        # artifact, not this run's fault; the link-integrity
        # census below skips the same addresses by name.
        if art["id"] in FENCED_IDS:
            continue
        link = f'/stories/{art["slug"]}/'
        # A ledger-standing published page stands by the
        # ledger's right whether or not its record loads
        # picked (the preserved restored pages, 2026-12-31);
        # only the page-presence line is exempt, and only
        # where the ledger records the publication.
        if (stories_dir / art["slug"]).exists() \
                and ledger_published_form(
                    (ledger.get("stories") or {}).get(
                        str(art["id"])), today_ct) is None:
            failures.append(f'{art["id"]}:unpicked-page-present')
        if link in index_text:
            failures.append(f'{art["id"]}:unpicked-on-index')
        if any(link in t for t in hub_texts):
            failures.append(f'{art["id"]}:unpicked-on-hub')
        if link in feed_text:
            failures.append(f'{art["id"]}:unpicked-in-feed')
        # A ledger-standing published page stands in the
        # sitemap on the registry road whether or not its
        # record loads picked (the systemic sitemap cure,
        # 2026-12-31); only the sitemap line is exempt, and
        # only where the ledger itself records the
        # publication. The page, hub, and feed lines above
        # keep the check at full strength.
        if (link in sitemap or link in news_sitemap) \
                and ledger_published_form(
                    (ledger.get("stories") or {}).get(
                        str(art["id"])), today_ct) is None:
            failures.append(f'{art["id"]}:unpicked-in-sitemap')

    # Link integrity census: no internal address linked from any
    # rendered page is absent from the rendered set. Every href in
    # every rendered HTML page is checked against the files this
    # render wrote: a site-relative address maps to its file (a
    # directory address to its index.html), and an absolute address
    # on the site's own base maps the same way. External addresses,
    # pure fragments, and non-HTTP schemes are not the render's to
    # prove and are skipped. This is the assertion that proves the
    # navigation cure: a beat with no picked story renders no hub,
    # and no page may link to its address.
    rendered_files = {
        p.relative_to(SITE_DIR).as_posix()
        for p in SITE_DIR.rglob("*") if p.is_file()
    }
    # The fence (2026-12-25): a link whose target is a fenced
    # story's own address is the pick-step defect's artifact (the
    # standing case: the self-sourced copy 879 carries 843's story
    # address as its source, so its pages, its hub, and its weave
    # neighbours all link to a page the fence rightly keeps
    # unrendered). Such a link never fails the run; each one the
    # census passes over is counted and named after the loop, so
    # the defect stays visible. Every other address keeps the
    # check at full strength.
    fenced_targets = set()
    for art in articles_all:
        if art["id"] in FENCED_IDS:
            fenced_targets.add(f'stories/{art["slug"]}/index.html')
            fenced_targets.add(f'articles/{art["slug"]}/index.html')
    # The exemption stands on the registry, not on the pull
    # (the 736 cure, 2026-12-29): the set above is built from
    # the records this run's pull happened to carry, and a
    # fenced record ages out of the pull like any other, so
    # the exemption for its address silently vanished on the
    # first run whose pull no longer carried it, and the
    # first self-sourced copy admitted after that (974,
    # carrying fenced 736's address as its source) failed
    # link-integrity on a fenced name, the one name the
    # fence's own rule says no census may fail a run on.
    # The registry carries every id's slug standing, pull
    # or no pull, so every fenced id's address stands
    # exempt on the registry's word as well; wherever both
    # stand, the two sets name the same addresses.
    for fid in FENCED_IDS:
        fslug = registry.get(str(fid))
        if fslug:
            fenced_targets.add(f'stories/{fslug}/index.html')
            fenced_targets.add(f'articles/{fslug}/index.html')
    fenced_link_skips = []

    def _linked_file(raw):
        href = raw.strip()
        if href.startswith(BASE_URL):
            href = href[len(BASE_URL):]
        if not href.startswith("/"):
            return None
        path = href.split("#", 1)[0].split("?", 1)[0]
        if not path:
            return None
        rel = path.lstrip("/")
        if path.endswith("/"):
            rel += "index.html"
        elif not rel:
            rel = "index.html"
        return rel

    link_integrity_checked = 0
    for page_path in sorted(SITE_DIR.rglob("*.html")):
        page_rel = page_path.relative_to(SITE_DIR).as_posix()
        page_text = page_path.read_text(encoding="utf-8")
        # The erasure cure (2026-12-03): no rendered page carries
        # the figure-hiding onerror handler on any img; a failed
        # load must leave the figure standing, never erase it.
        if "onerror" in page_text:
            failures.append(f"image-handler-present:{page_rel}")
        for raw in re.findall(r'href="([^"]+)"', page_text):
            target = _linked_file(raw)
            if target is None:
                continue
            if target in fenced_targets:
                fenced_link_skips.append(f"{page_rel}:{raw}")
                continue
            link_integrity_checked += 1
            if target not in rendered_files:
                failures.append(f"link-integrity:{page_rel}:{raw}")
    if fenced_link_skips:
        print(
            "FENCE: link-integrity passed over "
            f"{len(fenced_link_skips)} link(s) to fenced "
            "addresses, the defect's artifacts, named here so "
            "they stay visible: "
            + "; ".join(fenced_link_skips))

    # Admission census: a picked story the ledger has not admitted
    # renders nowhere, the same bar the picked-set census sets for
    # unpicked stories, applied to the held half of the pick. A
    # fenced id stands outside the check by name (the fence,
    # 2026-12-25): the fence already keeps it out of the picked
    # set whole, and its ledger standing is a defect artifact,
    # never a ground to fail the run. A retired duplicate's
    # forwarding stub stands at its address by ruling even where
    # the duplicate was never admitted (1054, 2027-01-01), so the
    # page-present check passes over retired ids; the index, hub,
    # feed, and sitemap checks below still bind them whole.
    for art in {a["id"]: a
                for a in picked_all + dataset_all}.values():
        if art["id"] in FENCED_IDS:
            continue
        if art["id"] in standing_ids:
            continue
        link = f'/stories/{art["slug"]}/'
        alink = article_href(art)
        if art["id"] not in RETIRED_DUPLICATES \
                and ((stories_dir / art["slug"]).exists()
                or (articles_dir / art["slug"]).exists()) \
                and ledger_published_form(
                    (ledger.get("stories") or {}).get(
                        str(art["id"])), today_ct) is None:
            failures.append(f'{art["id"]}:unadmitted-page-present')
        if link in index_text or alink in index_text:
            failures.append(f'{art["id"]}:unadmitted-on-index')
        if any(link in t or alink in t for t in hub_texts):
            failures.append(f'{art["id"]}:unadmitted-on-hub')
        if link in feed_text or alink in feed_text:
            failures.append(f'{art["id"]}:unadmitted-in-feed')
        # The same ledger exemption as the unpicked census
        # above (the systemic sitemap cure, 2026-12-31): a
        # page the ledger records published stands in the
        # sitemap on the registry road; an unadmitted story
        # the ledger has not published keeps the check whole.
        if (link in sitemap or alink in sitemap
                or link in news_sitemap or alink in news_sitemap) \
                and ledger_published_form(
                    (ledger.get("stories") or {}).get(
                        str(art["id"])), today_ct) is None:
            failures.append(f'{art["id"]}:unadmitted-in-sitemap')

    # Article census: an article stands exactly where the ledger
    # admits it, and where it stands it carries the article
    # standard's whole shape: the record's full text, the sources
    # list with the original source first, all four share ways plus
    # the copy-link way each holding the article's own canonical
    # address, the schema in the standard's shape, and the hub
    # linking down to it. The pair road runs one way under the
    # one URL shape (MOVE 2, 2026-12-03): the story address
    # forwards here, and this page links back nowhere to it.
    article_pages = len(list(articles_dir.glob("*/index.html")))
    _restored_article_pages = sum(
        1 for row in restored_pages.values()
        if row["form"] == "articles")
    _retired_article_stubs = sum(
        1 for rel in retired_stub_rels
        if rel.startswith("articles/"))
    if article_pages != len(article_ids) \
            + _restored_article_pages + _retired_article_stubs:
        failures.append(f"article-pages-{article_pages}-of-{len(article_ids)}")
    if sitemap.count("/articles/") != len(article_ids) \
            + _restored_article:
        failures.append("sitemap-article-count")
    for art in articles:
        apath = articles_dir / art["slug"] / "index.html"
        if art["id"] not in article_ids:
            if apath.exists():
                failures.append(f'{art["id"]}:article-present-unadmitted')
            continue
        if not apath.exists():
            failures.append(f'{art["id"]}:article-missing')
            continue
        atext = apath.read_text(encoding="utf-8")
        canon = article_url(art)
        if esc(summary_of(art)) not in atext:
            failures.append(f'{art["id"]}:article-summary-not-whole')
        if esc(art.get("verification_note")) not in atext:
            failures.append(f'{art["id"]}:article-check-note-missing')
        whole = esc(meta_desc(art))
        if f'<meta name="description" content="{whole}">' not in atext:
            failures.append(f'{art["id"]}:article-meta-description')
        # The band's whole rule, as on the story census above,
        # in its cured form (2026-12-06): the ceiling binds
        # every served description; an under-band standing is
        # named in the run's report either way and fails where
        # it stands unexcused; and the wholeness test stands
        # beside the band, a served description that does not
        # end a sentence failing by name. Both measured on the
        # description attribute as it stands in this page, the
        # served (escaped) form, over the whole standing set in
        # every run.
        desc_m = re.search(
            r'<meta name="description" content="(.*?)">', atext, re.S)
        desc_len = len(desc_m.group(1)) if desc_m else 0
        band_entry = under_band_entry(art, desc_len)
        if band_entry is not None:
            under_band_named[art["id"]] = band_entry
        if desc_m is None or desc_len > META_DESC_MAX or (
                band_entry is not None and not band_entry["excused"]):
            failures.append(f'{art["id"]}:article-meta-description-band')
        if desc_m is not None and not description_is_whole(
                html.unescape(desc_m.group(1))):
            failures.append(f'{art["id"]}:article-meta-description-not-whole')
            descriptions_not_whole.add(art["id"])
        # The visible date on the article page (cure,
        # 2026-12-04): as on the story census, the date stands
        # in the kicker row at the headline and as the
        # metaline's last bit, on the reader_date basis. For a
        # stubbed story this page is the pair's one reading
        # surface, and this is the pair's date check.
        ardate = reader_date(art)
        if not ardate:
            failures.append(f'{art["id"]}:article-reader-date-missing')
        else:
            if f'<span class="metaline">{esc(ardate)}</span>' not in atext:
                failures.append(f'{art["id"]}:article-reader-date-not-at-headline')
            if f' \u00b7 {esc(ardate)}</p>' not in atext:
                failures.append(f'{art["id"]}:article-reader-date-not-in-metaline')
        if '<meta property="og:type" content="article">' not in atext:
            failures.append(f'{art["id"]}:article-og-type-not-article')
        si = atext.find('<div class="sources">')
        if si < 0:
            failures.append(f'{art["id"]}:article-sources-missing')
        else:
            msrc = re.search(r'<a href="([^"]+)"', atext[si:])
            if not msrc or msrc.group(1) != esc(art.get("source_url")):
                failures.append(f'{art["id"]}:article-source-not-first')
        enc_url = quote(canon, safe="")
        enc_head = quote(str(headline_of(art) or ""), safe="")
        # The share addresses stand in the served bytes in their
        # attribute-escaped form (the & of a second parameter reads
        # &amp; in the markup and resolves to & when followed), so
        # the census reads them as served.
        share_frags = {
            "x": f"https://twitter.com/intent/tweet?url={enc_url}&amp;text={enc_head}",
            "facebook": f"https://www.facebook.com/sharer/sharer.php?u={enc_url}",
            "whatsapp": f"https://wa.me/?text={quote(str(headline_of(art) or '') + ' ' + canon, safe='')}",
            "email": f"mailto:?subject={enc_head}&amp;body={quote(str(headline_of(art) or '') + chr(10) + canon, safe='')}",
        }
        for sname, frag in share_frags.items():
            if frag not in atext:
                failures.append(f'{art["id"]}:article-share-{sname}')
        if "data-copy-link" not in atext or f'href="{article_href(art)}"' not in atext:
            failures.append(f'{art["id"]}:article-copy-link')
        m = re.search(
            r'<script type="application/ld\+json">(.*?)</script>', atext, re.S)
        if not m:
            failures.append(f'{art["id"]}:article-schema-missing')
        else:
            try:
                aschema = json.loads(m.group(1))
                if aschema.get("headline") != headline_of(art):
                    failures.append(f'{art["id"]}:article-schema-headline')
                if (aschema.get("mainEntityOfPage") or {}).get("@id") != canon:
                    failures.append(f'{art["id"]}:article-schema-main-entity')
                if aschema.get("description") != story_desc(art):
                    failures.append(f'{art["id"]}:article-schema-description')
                apub = aschema.get("publisher") or {}
                if apub.get("url") != PUBLISHER_URL:
                    failures.append(f'{art["id"]}:article-schema-publisher-url')
                if (apub.get("logo") or {}).get("url") != PUBLISHER_LOGO_URL:
                    failures.append(f'{art["id"]}:article-schema-publisher-logo')
                if aschema.get("image") != share_image_url(art):
                    failures.append(f'{art["id"]}:article-schema-image-condition')
                aeff = esc(share_image_url(art))
                if (f'<meta property="og:image" content="{aeff}">'
                        not in atext
                        or f'<meta name="twitter:image" content="{aeff}">'
                        not in atext):
                    failures.append(f'{art["id"]}:article-share-image-condition')
            except ValueError:
                failures.append(f'{art["id"]}:article-schema-unparseable')
        own_fig = (
            f'<figure class="{figure_cls(art, "lead")}"><div class="slot">'
            f'<img src="{esc(slot_src(art, "lead"))}"'
        )
        if atext.count(own_fig) != 1:
            failures.append(f'{art["id"]}:article-markup-image-condition')
        credit_line = f"<figcaption>Image: {esc(effective_credit(art))}</figcaption>"
        if credit_line not in atext:
            failures.append(f'{art["id"]}:article-credit-line')
        # The pair check, inverted under the one URL shape
        # (MOVE 2, 2026-12-03): the article page must NOT link to
        # its own story address, which now holds the forwarding
        # stub; a link there would loop the reader back to this
        # same page. (The pre-move form asserted the link stood.)
        if f'/stories/{art["slug"]}/' in atext:
            failures.append(f'{art["id"]}:article-links-to-stub')
        if f'href="{article_href(art)}"' not in page_texts.get(art["id"], ""):
            failures.append(f'{art["id"]}:story-article-link-missing')
        hub_path = (
            SITE_DIR / "good-news" / "index.html"
            if art.get("beat") == GOOD_NEWS
            else SITE_DIR / "beats" / BEAT_SLUGS.get(art.get("beat"), "") / "index.html"
        )
        if not hub_path.exists() or article_href(art) not in hub_path.read_text(encoding="utf-8"):
            failures.append(f'{art["id"]}:article-not-linked-from-hub')

    # Article-link census (the article-link cure, 2026-12-03):
    # the headline rule (headline_href_for) stands asserted over
    # the whole rendered set. Every rendered card of a story
    # carries the article's address as its headline href where
    # the story's article stands, and the story page's address
    # where it does not; the front page's rail items and the
    # Good News page's lead, bespoke headline blocks carrying
    # the same rule, are read in their own forms; the story
    # address's road to the article is asserted by the stub
    # census since MOVE 2 (the full-article pagelink stood there
    # until the one URL shape retired the full story page);
    # and no page anywhere links to the article address of a
    # story whose article does not stand (the held-article
    # guard: a held article's address answers nothing, so a
    # link to it would be a dead end).
    card_block_re = re.compile(
        r'<article class="card"[^>]*data-house="(\d+)"[^>]*>(.*?)</article>',
        re.S)
    card_head_re = re.compile(r'<h[34]><a href="([^"]+)">')
    house_by_idx = {i: a for i, a in enumerate(articles)}
    all_page_texts = {}
    for page_path in sorted(SITE_DIR.rglob("*.html")):
        rel = page_path.relative_to(SITE_DIR).as_posix()
        all_page_texts[rel] = page_path.read_text(encoding="utf-8")
    for rel, text in all_page_texts.items():
        for m in card_block_re.finditer(text):
            cart = house_by_idx.get(int(m.group(1)))
            if cart is None:
                failures.append(f"card-house-unknown:{rel}:{m.group(1)}")
                continue
            hm = card_head_re.search(m.group(2))
            if not hm:
                failures.append(f'{cart["id"]}:card-headline-link-missing:{rel}')
            elif hm.group(1) != headline_href_for(cart, article_ids):
                failures.append(
                    f'{cart["id"]}:card-headline-href:{rel}:{hm.group(1)}')
    by_headline = {esc(headline_of(a)): a for a in articles}
    for m in re.finditer(
            r'<li><a href="([^"]+)">([^<]+)</a><p class="r-meta">',
            index_text):
        rart = by_headline.get(m.group(2))
        if rart is not None and m.group(1) != headline_href_for(
                rart, article_ids):
            failures.append(
                f'{rart["id"]}:rail-headline-href:{m.group(1)}')
    gn_page_text = all_page_texts.get("good-news/index.html", "")
    gn_lead_m = re.search(
        r'<article class="gn-lead">(.*?)</article>', gn_page_text, re.S)
    if gn_lead_m:
        gn_candidates = [
            a for a in articles
            if a.get("beat") == GOOD_NEWS and published_date_of(a)
            and a.get("country") and a.get("country") != "World"]
        if gn_candidates:
            gn_lead = gn_candidates[0]
            hm = re.search(r'<h2><a href="([^"]+)">', gn_lead_m.group(1))
            if not hm:
                failures.append(f'{gn_lead["id"]}:gn-lead-link-missing')
            elif hm.group(1) != headline_href_for(gn_lead, article_ids):
                failures.append(
                    f'{gn_lead["id"]}:gn-lead-headline-href:{hm.group(1)}')
    for art in articles:
        if art["id"] in article_ids:
            # Under the one URL shape (MOVE 2, 2026-12-03) the
            # story address of an article-standing story holds
            # the forwarding stub, so the story page's
            # full-article pagelink stands nowhere; the stub
            # census above asserts the road in its cured form
            # (the stub itself roads the reader to the article,
            # and its line link is asserted per story there).
            continue
        alink = article_href(art)
        for rel, text in all_page_texts.items():
            if alink in text:
                failures.append(
                    f'{art["id"]}:article-linked-not-standing:{rel}')

    # One-shape census (traffic plan MOVE 2, 2026-12-03): the
    # cross-page half of the shape's assertions. No rendered page
    # links to a stub address (a link there roads the reader to a
    # forwarding page, never a telling); every feed item's link
    # and guid are its story's canonical address; and the news
    # sitemap lists each story in its window once, at its
    # canonical address, its shape counts matching the standard
    # sitemap's.
    for art in articles:
        if art["id"] not in article_ids:
            continue
        rel_link = f'/stories/{art["slug"]}/'
        for rel, text in all_page_texts.items():
            if (f'href="{rel_link}"' in text
                    or f'href="{story_url(art)}"' in text):
                failures.append(f'{art["id"]}:stub-address-linked:{rel}')
    # The feed expectation derives from the ledger and the
    # full record set (2027-01-01), not from the standing set
    # the feed writer consumed: the thirty newest
    # ledger-published records in the pull, canonical form
    # from the ledger, so a selection defect that drops a
    # published record from standing fails here by name.
    _records_by_id = {a["id"]: a for a in articles_all}
    feed_set = sorted(
        (_records_by_id[i] for i in _expected_pages
         if i in _records_by_id),
        key=lambda a: (a.get("created_at") or "", a["id"]),
        reverse=True,
    )[:30]
    for art in feed_set:
        canon = _expected_pages[art["id"]][2]
        if f"<link>{canon}</link>" not in feed_text:
            failures.append(f'{art["id"]}:feed-link-not-canonical')
        if f'<guid isPermaLink="true">{canon}</guid>' not in feed_text:
            failures.append(f'{art["id"]}:feed-guid-not-canonical')
    # MOVE 4 (2026-12-03): every feed item carries its pubDate,
    # resolved by the feed date rule (feed_pub_dt); an item the
    # rule cannot date fails here instead of shipping dateless.
    feed_items_by_guid = {}
    for item_text in re.findall(r"<item>(.*?)</item>", feed_text, re.S):
        gm = re.search(
            r'<guid isPermaLink="true">([^<]+)</guid>', item_text)
        if gm:
            feed_items_by_guid[gm.group(1)] = item_text
    for art in feed_set:
        canon = _expected_pages[art["id"]][2]
        item_text = feed_items_by_guid.get(canon)
        if item_text is None or "<pubDate>" not in item_text:
            failures.append(f'{art["id"]}:feed-pubdate-missing')
    # The 48-hour roll-out census (2026-12-31, SEO check
    # cure; expectation made independent 2027-01-01): the
    # expected set derives from the ledger and the window
    # directly, over the full record set, never from the
    # standing set the writer consumed. The old form derived
    # expectation from the writer's own selection and passed
    # clean over articles 1110 and 1111 standing missing
    # after their pick marks regressed; the ledger-derived
    # form fails such an omission by name. A ledger-published
    # story whose record stands outside the pull carries no
    # record to compute its news moment or title from and
    # stands outside the expectation on the same ground the
    # writer keeps (the news sitemap is a window over loaded
    # records); the MISSING RECORDS naming keeps that set
    # visible on the run's face. The checks below read the
    # rendered file back against the expectation: shape
    # counts by canonical form, every entry's own
    # publication date inside the window and equal to its
    # expected moment, and the entry addresses exactly the
    # expected set. No fixed count is asserted: zero
    # in-window stories is a valid empty news sitemap.
    _expected_news = {}
    for _iid, (_form, _slug, _loc, _href) in \
            _expected_pages.items():
        _art = _records_by_id.get(_iid)
        if _art is None:
            continue
        _dt = news_pub_dt(_art, ledger_dates)
        if news_sitemap_in_window(_dt, build_now):
            _expected_news[_loc] = (_iid, _form, _dt)
    if news_sitemap.count("/stories/") != sum(
            1 for _iid, _form, _dt in _expected_news.values()
            if _form == "stories"):
        failures.append("news-sitemap-story-shape")
    if news_sitemap.count("/articles/") != sum(
            1 for _iid, _form, _dt in _expected_news.values()
            if _form == "articles"):
        failures.append("news-sitemap-article-shape")
    # MOVE 4 (2026-12-03): each story stands in the news sitemap
    # once. The shape counts above fix the totals by kind; this
    # asserts the addresses themselves, so no story can stand
    # twice while another stands missing inside the same totals.
    news_locs = re.findall(r"<loc>([^<]+)</loc>", news_sitemap)
    if len(news_locs) != len(set(news_locs)):
        failures.append("news-sitemap-duplicate-loc")
    if news_count != len(news_locs):
        failures.append("news-sitemap-count")
    for _entry in re.findall(r"<url>(.*?)</url>", news_sitemap, re.S):
        _loc_m = re.search(r"<loc>([^<]+)</loc>", _entry)
        _date_m = re.search(
            r"<news:publication_date>([^<]+)</news:publication_date>",
            _entry)
        if _loc_m is None or _date_m is None:
            failures.append("news-sitemap-entry-malformed")
            continue
        if not news_sitemap_in_window(
                parse_dt(_date_m.group(1)), build_now):
            failures.append(
                f"news-sitemap-entry-outside-window:{_loc_m.group(1)}")
        _exp = _expected_news.get(_loc_m.group(1))
        if _exp is not None and parse_dt(_date_m.group(1)) != _exp[2]:
            failures.append(
                f"news-sitemap-entry-date:{_loc_m.group(1)}")
    _expected_news_locs = set(_expected_news)
    for _loc in sorted(_expected_news_locs - set(news_locs)):
        failures.append(f"news-sitemap-entry-missing:{_loc}")
    for _loc in sorted(set(news_locs) - _expected_news_locs):
        failures.append(f"news-sitemap-entry-unexpected:{_loc}")

    # Weave census (W9): over the rendered set, no page stands alone
    # (every page but the homepage carries an inbound link), no page
    # is a dead end (every page links onward), and no page stands
    # deeper than three steps from the homepage. Utility pages (the
    # 404 and the signup thanks page) stand outside the weave.
    def _page_key(rel):
        if rel == "index.html":
            return "/"
        if rel.endswith("/index.html"):
            return "/" + rel[: -len("index.html")]
        return None

    # The weave runs over canonical pages (MOVE 2, 2026-12-03):
    # a stub address stands outside the link graph, never a
    # destination and never counted an orphan; each stub's
    # target is asserted standing in its place.
    stub_keys = {
        f'/stories/{a["slug"]}/' for a in articles
        if a["id"] in article_ids
    }
    # The retired duplicates' stubs stand outside the link
    # graph on the same ground (Bolt's desk ruling,
    # 2026-12-31); their target's standing is asserted by
    # the retired census above.
    stub_keys.update(
        "/" + rel[: -len("index.html")]
        for rel in retired_stub_rels)
    page_files = {}
    for p in SITE_DIR.rglob("*.html"):
        rel = p.relative_to(SITE_DIR).as_posix()
        if rel == "404.html" or rel.startswith("thanks/"):
            continue
        key = _page_key(rel)
        if key and key not in stub_keys:
            page_files[key] = p
    for art in articles:
        if (art["id"] in article_ids
                and article_href(art) not in page_files):
            failures.append(f'{art["id"]}:stub-target-not-standing')
    edges = {k: set() for k in page_files}
    _titles = {}
    for key, p in page_files.items():
        _ptext = p.read_text(encoding="utf-8")
        _tm = re.search(r"<title>(.*?)</title>", _ptext, re.S)
        if _tm:
            _titles.setdefault(_tm.group(1), []).append(key)
        for raw in re.findall(r'href="([^"]+)"', _ptext):
            target = _linked_file(raw)
            if target is None:
                continue
            tkey = _page_key(target)
            if tkey and tkey in page_files and tkey != key:
                edges[key].add(tkey)
    weave_orphans = [
        k for k in page_files
        if k != "/" and not any(k in v for v in edges.values())
    ]
    weave_dead_ends = [k for k, v in edges.items() if not v]
    depth = {"/": 0}
    frontier = ["/"]
    while frontier:
        nxt = []
        for node in frontier:
            for tgt in edges.get(node, ()):
                if tgt not in depth:
                    depth[tgt] = depth[node] + 1
                    nxt.append(tgt)
        frontier = nxt
    weave_unreachable = [k for k in page_files if k not in depth]
    weave_max_depth = max(depth.values()) if depth else 0
    # Title uniqueness across canonical pages (the
    # duplicate-title cure, 2026-12-31): two canonical pages
    # under one title is the duplicate shape the 313 ruling
    # retired; stubs stand outside page_files and carry the
    # story's title by design. Fails by title, naming the
    # pages that share it.
    for _title, _keys in sorted(_titles.items()):
        if len(_keys) > 1:
            failures.append(
                f"duplicate-title:{_title}:"
                + ",".join(sorted(_keys)))
    if weave_orphans:
        failures.append(f"weave-orphans-{len(weave_orphans)}")
    if weave_dead_ends:
        failures.append(f"weave-dead-ends-{len(weave_dead_ends)}")
    if weave_unreachable:
        failures.append(f"weave-unreachable-{len(weave_unreachable)}")
    if weave_max_depth > 3:
        failures.append(f"weave-depth-{weave_max_depth}")
    weave_counts = {
        "pages": len(page_files),
        "orphans": len(weave_orphans),
        "dead_ends": len(weave_dead_ends),
        "unreachable": len(weave_unreachable),
        "max_depth": weave_max_depth,
    }

    # Index image condition (the image standing, 2026-12-03): every
    # standing story renders an image, so the index carries figures;
    # and the front page carries its standing branded card as its
    # link thumbnail, in both share tags, with the card file itself
    # standing in the package as a PNG.
    index_figs = index_text.count('<figure class="story-img')
    if index_figs == 0:
        failures.append("index-figures-missing")
    if f'<meta property="og:image" content="{FRONT_CARD_URL}">' not in index_text:
        failures.append("front-thumbnail-og-missing")
    if f'<meta name="twitter:image" content="{FRONT_CARD_URL}">' not in index_text:
        failures.append("front-thumbnail-twitter-missing")
    front_card_path = SITE_DIR / CARDS_REL / "front.png"
    if not front_card_path.exists():
        failures.append("front-card-file-missing")
    elif front_card_path.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        failures.append("front-card-file-not-png")

    # The Today section and the light front page (cures,
    # 2026-12-05): where the ledger admitted stories for the
    # render day, the Today section stands directly under the
    # lead and above the Blind Spot stream, carrying the day's
    # stories in the day's order (the lead is the day's first
    # story; the section's cards carry the rest, in order),
    # with the three-tiers explainer below it; the day's
    # stories stand nowhere in the streams below; and no lead
    # or card on the page carries the full take, the full
    # check note, or the coverage lane list -- the one-line
    # blind spot statement stands in the lane list's place on
    # blindspot cards.
    if day_arts:
        _today_pos = index_text.find(
            '<section aria-label="Today\'s stories">')
        _lead_pos = index_text.find('<section class="leadzone"')
        _tiers_pos = index_text.find('class="tiers"')
        _blind_pos = index_text.find('id="blind-spot"')
        if _today_pos < 0:
            failures.append("today-section-missing")
        else:
            if not (_lead_pos < _today_pos):
                failures.append("today-section-not-under-lead")
            if not (_today_pos < _tiers_pos):
                failures.append("explainer-not-below-today")
            if _blind_pos >= 0 and not (_tiers_pos < _blind_pos):
                failures.append("explainer-not-above-blind-spot")
            _today_text = index_text[_today_pos:]
            _today_text = _today_text[:_today_text.find("</section>")]
            if len(day_arts) >= day_total:
                _want_line = (
                    f"All {day_total} of today\u2019s picks stand here.")
            else:
                _want_line = (
                    f"{len(day_arts)} of {day_total} of today\u2019s "
                    "picks stand here so far.")
            if _want_line not in _today_text:
                failures.append("today-count-line")
            _day_hrefs = re.findall(r'<h3><a href="([^"]+)"', _today_text)
            _want_hrefs = [
                headline_href_for(a, article_ids) for a in day_arts[1:]]
            if _day_hrefs != _want_hrefs:
                failures.append("today-section-set-or-order")
            _lead_href = headline_href_for(day_arts[0], article_ids)
            if f'<h2><a href="{_lead_href}">' not in index_text:
                failures.append("today-lead-not-day-first")
        for _marker, _name in (
                ('id="blind-spot"', "blind-spot"),
                ('<section aria-label="More stories">', "fall")):
            _p = index_text.find(_marker)
            if _p < 0:
                continue
            _stream = index_text[_p:]
            _stream = _stream[:_stream.find("</section>")]
            for a in day_arts:
                if headline_href_for(a, article_ids) in _stream:
                    failures.append(
                        f'{a["id"]}:day-story-duplicated-in-{_name}')
    if 'class="take-feed"' in index_text \
            or 'class="take-lead"' in index_text:
        failures.append("index-carries-full-take")
    if 'class="receipt"' in index_text:
        failures.append("index-carries-full-check-note")
    if 'class="lane-labels"' in index_text or 'class="bar"' in index_text:
        failures.append("index-carries-lane-list")

    # Conform census: palette and fonts of record stand in the CSS,
    # and the retired cream palette stands nowhere.
    css_text = (assets / "style.css").read_text(encoding="utf-8")
    for token in ("#f7f7f4", "#121212", "#242424", "#6b6b66", "#e4e4de",
                  "#a87c14", "#b9b9b2", "Playfair Display", "Inter"):
        if token not in css_text:
            failures.append(f"css-missing:{token}")
    for token in ("#fdfcf9", "#f5f1e6", "#c9a227", "#7a5d00", "Georgia,'Times"):
        if token in css_text:
            failures.append(f"css-retired-present:{token}")
    # Wording item 1: no em dash in the homepage title or its shares.
    if "\u2014" in HOME_TITLE:
        failures.append("home-title-em-dash")
    if f"<title>{esc(HOME_TITLE)}</title>" not in index_text:
        failures.append("home-title-form")
    # Wording item 3: the passed marks line stands in the footer whole.
    if esc(FOOTER_MARKS_LINE) not in index_text:
        failures.append("footer-marks-line-missing-on-index")

    # Audit census (2026-12-03, Kali's audit fix pass), one assertion
    # per item over the rendered set whole.
    all_pages = {}
    for p in sorted(SITE_DIR.rglob("*.html")):
        all_pages[p.relative_to(SITE_DIR).as_posix()] = p.read_text(
            encoding="utf-8")

    def _masthead_block(text):
        i = text.find('<header class="masthead">')
        j = text.find("</header>", i)
        return text[i:j] if i >= 0 and j > i else ""

    # Forwarding stubs (MOVE 2, 2026-12-03) carry no masthead and
    # no nav by design, so the masthead and nav assertions below
    # run over the site's pages and pass the stubs by; the stub
    # census asserts the stubs' own shape.
    stub_rels = {
        f'stories/{a["slug"]}/index.html' for a in articles
        if a["id"] in article_ids
    } | retired_stub_rels

    # Item 2: the explainers stand on the homepage only; content
    # opens every other page.
    if 'class="explainer"' not in index_text or 'class="tiers"' not in index_text:
        failures.append("explainer-missing-on-index")
    for rel, text in all_pages.items():
        if rel == "index.html":
            continue
        if 'class="explainer"' in text:
            failures.append(f"explainer-on-page:{rel}")
        if 'class="tiers"' in text:
            failures.append(f"tiers-on-page:{rel}")
    # Item 11: the masthead's anchor line stands in its standing
    # form on every page, and the second naming stands nowhere in
    # any masthead block.
    for rel, text in all_pages.items():
        if rel in stub_rels:
            continue
        block = _masthead_block(text)
        if esc(ANCHOR_LINE) not in block:
            failures.append(f"masthead-anchorline:{rel}")
        if "Gate Zero Agent" in block:
            failures.append(f"masthead-second-naming:{rel}")
    # The nameless voice (Will, 2026-12-26): the retired byline,
    # the named schema author, and the commentary signature line
    # stand nowhere on any page. These three strings are furniture
    # forms only; the name inside record text is the News desk's
    # to cure and stands outside this assertion.
    for rel, text in all_pages.items():
        if "Bolt \u00b7 Gate Zero Agent" in text:
            failures.append(f"nameless-byline:{rel}")
        if '"name": "Bolt"' in text:
            failures.append(f"nameless-schema-author:{rel}")
        if 'class="tk-sig"' in text:
            failures.append(f"nameless-signature:{rel}")
    # Item 3: the Blindspots page stands in the rendered set and
    # every page's nav links to it.
    if blind_arts and "blindspots/index.html" not in all_pages:
        failures.append("blindspots-page-missing")
    for rel, text in all_pages.items():
        if rel in stub_rels:
            continue
        if 'href="/blindspots/"' not in text:
            failures.append(f"blindspots-nav-missing:{rel}")
    # Items 4 and 5: each beat page's masthead count matches its own
    # rendered story count (grammar checked on the singular case by
    # the exact-string compare), and each beat page carries exactly
    # one h1 naming the beat.
    def _stats_of(text):
        m = re.search(r'<p class="stats">([^<]*)</p>', text)
        return m.group(1) if m else None

    def _want_stats(n, b):
        return (
            f"{count_noun(n, 'story', 'stories')} \u00b7 "
            f"{count_noun(b, 'blindspot', 'blindspots')}")

    for beat in BEAT_ORDER:
        in_beat = [a for a in articles if a.get("beat") == beat]
        if not in_beat:
            continue
        rel = (
            "good-news/index.html" if beat == GOOD_NEWS
            else f"beats/{BEAT_SLUGS[beat]}/index.html")
        text = all_pages.get(rel)
        if text is None:
            failures.append(f"hub-missing:{beat}")
            continue
        n_bs = sum(1 for a in in_beat if a.get("is_blindspot"))
        if _stats_of(text) != _want_stats(len(in_beat), n_bs):
            failures.append(f"masthead-count:{beat}")
        if text.count("<h1") != 1:
            failures.append(f"hub-h1-count:{beat}")
        if beat != GOOD_NEWS and f"<h1>{esc(beat)}</h1>" not in text:
            failures.append(f"hub-h1-name:{beat}")
        # The hub share image (order GZ-2026-12-07-0012): every
        # hub page carries a share image, the front card serving
        # until a hub carries its own, in the same two tags the
        # article pages carry; the front card file itself stands
        # asserted with the front page's checks above.
        if f'<meta property="og:image" content="{FRONT_CARD_URL}">' not in text:
            failures.append(f"hub-og-image:{beat}")
        if f'<meta name="twitter:image" content="{FRONT_CARD_URL}">' not in text:
            failures.append(f"hub-twitter-image:{beat}")
    if blind_arts:
        btext = all_pages.get("blindspots/index.html", "")
        if _stats_of(btext) != _want_stats(len(blind_arts), len(blind_arts)):
            failures.append("masthead-count:Blindspots")
        if btext.count("<h1") != 1 or "<h1>Blindspots</h1>" not in btext:
            failures.append("hub-h1:Blindspots")
        if f'<meta property="og:image" content="{FRONT_CARD_URL}">' not in btext:
            failures.append("hub-og-image:Blindspots")
        if f'<meta name="twitter:image" content="{FRONT_CARD_URL}">' not in btext:
            failures.append("hub-twitter-image:Blindspots")
    # Homepage h1 (Supervisor re-audit, 2026-12-03): the homepage
    # carries exactly one h1, the masthead's wordmark in its
    # standing form.
    if index_text.count("<h1") != 1:
        failures.append("home-h1-count")
    _wm = re.search(r'<h1 class="wordmark">(.*?)</h1>', index_text, re.S)
    if not _wm or "UNHIDDEN NEWS" not in _wm.group(1):
        failures.append("home-h1-wordmark")
    # Item 8: the favicon stands in the package with the news
    # favicon's hash (the genuine ICO built from the logo of
    # record, order GZ-2026-12-06-0070), and the icon link
    # stands in every head.
    if not favicon_path.exists():
        failures.append("favicon-missing")
    elif hashlib.sha256(favicon_path.read_bytes()).hexdigest() != NEWS_FAVICON_SHA256:
        failures.append("favicon-hash")
    # MOVE 4: the publisher logo the article JSON-LD names
    # stands in the package, a real PNG.
    if not logo_path.exists():
        failures.append("publisher-logo-missing")
    elif logo_path.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        failures.append("publisher-logo-not-png")
    for rel, text in all_pages.items():
        if '<link rel="icon" type="image/x-icon" href="/favicon.ico">' not in text:
            failures.append(f"favicon-link-missing:{rel}")

    # The follow block (order GZ-2026-12-07-0039): the block
    # stands on every rendered page the footer stands on (the
    # forwarding stubs carry no footer and pass by), and it
    # carries exactly the verified profile set of record: every
    # profile in SOCIAL_PROFILES linked in its standing form,
    # and no link outside the set standing anywhere in the block.
    follow_urls = {url for _name, url in SOCIAL_PROFILES}
    for rel, text in all_pages.items():
        if rel in stub_rels:
            continue
        i = text.find('<div class="follow">')
        j = text.find('<footer class="site">', i)
        if i < 0 or j < 0:
            failures.append(f"follow-block-missing:{rel}")
            continue
        block = text[i:j]
        for name, url in SOCIAL_PROFILES:
            if f'<a href="{esc(url)}">{esc(name)}</a>' not in block:
                failures.append(f"follow-link-missing:{rel}:{name}")
        for href in re.findall(r'href="([^"]+)"', block):
            if href not in follow_urls:
                failures.append(f"follow-link-outside-set:{rel}:{href}")

    # Self-hosted fonts (order GZ-2026-12-07-0012): no rendered
    # page and no byte of the stylesheet names a Google Fonts
    # host, and every font file the stylesheet's declarations
    # name stands in the package as a real woff2.
    for rel, text in all_pages.items():
        if "fonts.googleapis.com" in text or "fonts.gstatic.com" in text:
            failures.append(f"google-fonts-reference:{rel}")
    if "fonts.googleapis.com" in css_text or "fonts.gstatic.com" in css_text:
        failures.append("google-fonts-reference:style.css")
    for fname in sorted(set(re.findall(
            r"url\(/assets/fonts/([A-Za-z0-9._-]+)\)", css_text))):
        fpath = SITE_DIR / "assets" / "fonts" / fname
        if not fpath.exists():
            failures.append(f"font-file-missing:{fname}")
        elif fpath.read_bytes()[:4] != b"wOF2":
            failures.append(f"font-file-not-woff2:{fname}")

    # Signup gate census, scoped to the form's own markup and its
    # confirmation page, where the interim copy ceiling binds.
    all_html = [index_text] + list(page_texts.values())
    if settings["SIGNUP_OPEN"]:
        if 'name="unhidden-news-signup"' not in index_text or 'data-netlify="true"' not in index_text:
            failures.append("signup-form-missing-on-index")
        thanks_path = SITE_DIR / "thanks" / "index.html"
        if not thanks_path.exists():
            failures.append("signup-thanks-missing")
        else:
            thanks_text = thanks_path.read_text(encoding="utf-8")
            if esc(SIGNUP_CONFIRMATION) not in thanks_text:
                failures.append("signup-confirmation-copy")
            for word in BARRED_SIGNUP_WORDS:
                if word in thanks_text.lower():
                    failures.append(f"signup-barred-word-in-confirmation:{word}")
        for word in BARRED_SIGNUP_WORDS:
            if word in SIGNUP_WORDING.lower():
                failures.append(f"signup-barred-word-in-form-copy:{word}")
    else:
        for text in all_html:
            if "unhidden-news-signup" in text or "<form" in text:
                failures.append("signup-closed-but-form-present")
                break
            if esc(SIGNUP_WORDING) in text:
                failures.append("signup-closed-but-wording-present")
                break
        if (SITE_DIR / "thanks").exists():
            failures.append("signup-closed-but-thanks-present")

    if not failures and not render_only:
        # The admissions stand recorded in the same run that first
        # renders them, and only in a run whose census passed: a
        # failed cycle records nothing it did not land. Render-only
        # mode never writes the ledger at all.
        save_ledger(ledger)
    report = {
        "data_source": source,
        "render_only": render_only,
        "record_total": len(articles_all),
        "picked": len(articles),
        "picked_in_pull": len(picked_all),
        "standing_dataset": len(dataset_all),
        "ledger_published_without_pick_mark":
            regressed_published_ids,
        "articles": len(article_ids),
        "bench": bench,
        "cycle": cycle,
        "front_page_day": {
            "standing": len(day_arts),
            "picked_today": day_total,
        },
        "weave": weave_counts,
        "unpicked": len(articles_all) - len(picked_all),
        "stories": len(articles),
        "proven": sum(1 for a in articles if a.get("mark") == "Proven"),
        "unconfirmed": sum(1 for a in articles if a.get("mark") == "Unconfirmed"),
        "story_pages": story_pages,
        "hubs": {b: c for b, c in beats_with_counts.items() if c},
        "sitemap_entries": sitemap_entries,
        "sitemap_restored_from_ledger": [
            i for i, _loc, _lm in restored_sitemap],
        "restored_pages_preserved": sorted(restored_pages),
        "page_cures_applied": sorted(
            int(s) for s in load_page_cures()
            if s.isdigit() and int(s) in restored_pages),
        "archive_entries": len(archive_rows),
        "retired_duplicates": {
            str(k): v
            for k, v in sorted(RETIRED_DUPLICATES.items())},
        "news_sitemap_entries": news_count,
        "feed_items": min(30, len(articles)),
        "registry_size": len(registry),
        "signup_open": settings["SIGNUP_OPEN"],
        "images_rendering": img_with,
        "images_without": len(articles) - img_with,
        "images_by_road": {
            road: sum(1 for a in articles if image_kind(a) == road)
            for road in ("record", "overlay", "card")
        },
        "images_suppressed_no_credit": img_suppressed,
        # The resizing step (Will's ruling, 2026-12-06): the
        # stories carrying slot-fit derivatives, and the stories
        # named on the fallback road with the cause for each,
        # named every run, never silently.
        "images_resized": images_resized,
        "resize_fallbacks": resize_fallbacks,
        "link_integrity_checked": link_integrity_checked,
        "descriptions_whole": len(articles),
        "descriptions_truncated_under_old_cut": desc_truncated_before,
        # MOVE 4 as cured (2026-12-06, order GZ-2026-12-07-0012):
        # the head meta descriptions, measured on the string the
        # pages serve, which is the description of record where
        # one stands. The counts name the roads: how many served
        # descriptions stand equal to a text of record, how many
        # of those came through the record-cure overlay, and the
        # stories carrying no description of record, named by id
        # (the summary road serves those, and the report names
        # the standing per record rather than inventing a text).
        "meta_descriptions_from_record": sum(
            1 for a in articles
            if stored_meta_desc(a) and meta_desc(a) == stored_meta_desc(a)),
        "meta_descriptions_from_overlay": sum(
            1 for a in articles if cured_meta_description(a)),
        "meta_descriptions_without_record": sorted(
            a["id"] for a in articles if not stored_meta_desc(a)),
        "meta_descriptions_trimmed": sum(
            1 for a in articles
            if not stored_meta_desc(a) and meta_desc(a) != story_desc(a)),
        # The band in both directions on the served string: in
        # band under the band's whole rule, and every under-band
        # standing named with its served length and its excuse
        # or lack of one, excused or not.
        "meta_descriptions_in_band": sum(
            1 for a in articles if description_in_band(a)),
        "meta_descriptions_under_band": [
            under_band_named[k] for k in sorted(under_band_named)],
        # The trim conform's naming (2026-12-06): the stories
        # standing on the summary road whose summaries carry no
        # sentence end at or under the ceiling, so no
        # sentence-end cut stands and the summary serves whole,
        # over the ceiling, named per record rather than cut
        # mid-thought in silence.
        "meta_descriptions_no_sentence_end_cut": sorted(
            a["id"] for a in articles
            if not stored_meta_desc(a)
            and len(esc(story_desc(a))) > META_DESC_MAX
            and not sentence_end_cut_stands(story_desc(a))),
        # The wholeness test: the standing stories whose served
        # description does not end a sentence, named by id; no
        # standing under the test stands excused.
        "descriptions_not_whole": sorted(descriptions_not_whole),
        "descriptions_not_whole_count": len(descriptions_not_whole),
        # The template commentary census (Will's ruling,
        # 2026-12-06): every record in the pull carrying the
        # refresh road's stamped commentary, named by id, so
        # the cleaning batches work from names. The naming
        # covers the whole pull, picked or not, because the
        # stamp stands on the record wherever the record
        # stands; the gate treatment above is what keeps a
        # named story unpickable until a real Take stands.
        "template_commentary_ids": sorted(
            a["id"] for a in articles_all if template_commentary(a)),
        "template_commentary_count": sum(
            1 for a in articles_all if template_commentary(a)),
        # The visible date (cure, 2026-12-04): the standing
        # stories carrying their reader date on the resolved
        # basis, as the census asserts it page by page.
        "reader_dates_standing": sum(
            1 for a in articles if reader_date(a)),
        "census_failures": failures,
    }
    if bench["bench_empty"]:
        # The EMPTY BENCH headline (the bench rule, 2026-12-04):
        # it fires on exactly one condition, the bench at zero
        # while pictured admissible stories stand unpicked and
        # the day's admissions stand below the day's allowance,
        # and it stands on the face of the report ahead of the
        # run's account of itself, so the day the pick silently
        # does not run reads as an empty bench, never as a
        # clean day.
        print(
            "EMPTY BENCH: the bench stands at zero while "
            f"{bench['pool_unpicked_pictured']} pictured admissible "
            f"stories stand unpicked (pool_unpicked "
            f"{bench['pool_unpicked']}); the pick has not marked "
            "the bench, and this run admits nothing new until "
            "the pick runs")
    elif bench["day_complete"]:
        # The DAY COMPLETE line (the bench rule's second case,
        # named apart 2026-12-06): the same bench and pool
        # standing as the headline's, told apart by the ledger:
        # the day's admissions stand at the day's allowance, so
        # the bench reads zero because the day's pick set stands
        # admitted whole. The line stands where the headline
        # would have stood, so a finished day is never answered
        # as a missing pick, and the waiting pictured stories
        # are named as the next day's ground.
        print(
            "DAY COMPLETE: the bench stands at zero because "
            f"the day stands admitted whole, {bench['day_admissions']} "
            f"stories admitted today against the day's allowance "
            f"of {bench['day_allowance']}; no pick stands missing, "
            f"and the {bench['pool_unpicked_pictured']} pictured "
            "stories waiting in the pool stand as the next "
            "day's ground")
    print(json.dumps(report, indent=2))
    if failures:
        print("FAIL: census mismatch")
        return 1
    print("OK: build complete, census clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
