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
  C. image_url + neither image_credit nor source_name: no image
     renders anywhere (no figure, no schema image, no share tags);
     the story keeps its typographic treatment.
  D. no image_url: no image renders anywhere.
  E. the picked-set filter: a record with site_pick standing true is
     kept; records with the mark false or absent are dropped by
     picked_only, and the dropped records render nowhere on the
     index built from the kept set.
  F. the navigation cure: a beat holding no picked story stands
     outside the standing set, so neither its hub address nor its
     nav entry renders on the index or on a story page, while a
     standing beat's hub address does render.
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
    check("C no figure on story page", "<figure" not in page, failures)
    check("C no figure on card", "<figure" not in card, failures)
    check("C schema has no image", "image" not in schema_of(page), failures)
    check("C no og:image", "og:image" not in page, failures)
    check("C no twitter:image", "twitter:image" not in page, failures)
    check("C suppressed counted by rule", B.renders_image(c) is False and B.has_image(c) is True, failures)

    d = record()
    page = B.render_story(d, [d], SETTINGS, NOW)
    check("D no figure", "<figure" not in page, failures)
    check("D schema has no image", "image" not in schema_of(page), failures)
    check("D no og:image", "og:image" not in page, failures)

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

    print(json.dumps({"fixture_failures": failures}))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
