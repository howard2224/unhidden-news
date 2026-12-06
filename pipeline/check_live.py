#!/usr/bin/env python3
"""The live-page check: proof at the destination, not in a log.

After the publish, read https://news.followyourwill.com itself and fail loudly unless
every story this run picked stands there: its headline on the front page, its own
page answering at /articles/<slug>/ with its search tags (canonical address, NewsArticle
data, meta description), its image loading as a real picture, and its place in the news sitemap. Waits for GitHub Pages to
serve the new build (up to about 15 minutes) before calling a miss a miss.

Exit 0 when the check passes or the run picked nothing because the day's cap was met.
Exit 1 when the pick step failed or left no picks, or anything is missing on the page.
"""

import html
import json
import re
import sys
import time
from io import BytesIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

BASE = "https://news.followyourwill.com"
_OG = re.compile(r'<meta[^>]+property=["\']og:image["\'][^>]*content=["\']([^"\']+)', re.I)


def norm(text):
    return re.sub(r"\s+", " ", html.unescape(text or "")).strip().lower()


def image_ok(url, fetcher=C.fetch):
    """A real picture: answers, says it is an image, and decodes to at least 200 px wide."""
    try:
        raw, ctype = fetcher(url, timeout=20, limit=8_000_000)
    except Exception as exc:
        return False, f"image did not load ({type(exc).__name__})"
    if "image" not in (ctype or ""):
        return False, f"image address answered {ctype or 'no type'}, not a picture"
    try:
        from PIL import Image
        with Image.open(BytesIO(raw)) as im:
            w, h = im.size
    except Exception:
        return False, "image could not be decoded"
    if w < 200:
        return False, f"image is only {w}x{h} px"
    return True, f"{w}x{h}"


def check(report, fetcher=C.fetch, wait_s=900, step_s=30, sleep=time.sleep):
    problems = []
    ids = report.get("picked_ids") or []
    if report.get("error"):
        return [f"the pick step failed: {report['error']}"]
    if not ids:
        if report.get("allowed") == 0:
            return []
        return ["the pick step left no picked stories"]
    picks = {a["id"]: a for a in C.load_json(C.PICKS, {}).get("articles", []) if a["id"] in ids}
    registry = C.load_json(C.ROOT / "slug-registry.json", {})
    missing_front = set(ids)
    deadline = time.time() + wait_s
    front = ""
    while True:
        try:
            raw, _ = fetcher(f"{BASE}/?check={int(time.time())}", timeout=20)
            front = norm(raw.decode("utf-8", "replace"))
        except Exception as exc:
            front = ""
            problems_front = f"front page did not load ({type(exc).__name__})"
        missing_front = {i for i in ids if norm(picks.get(i, {}).get("headline")) not in front}
        if not missing_front or time.time() >= deadline:
            break
        sleep(step_s)
    if not front:
        return [problems_front]
    for i in sorted(missing_front):
        problems.append(f"story {i} is not on the live front page: {picks.get(i, {}).get('headline', '?')}")
    for i in ids:
        slug = registry.get(str(i))
        if not slug:
            problems.append(f"story {i} has no page address in the slug registry")
            continue
        # /stories/<slug>/ is a redirect stub; the story itself stands at /articles/<slug>/.
        url = f"{BASE}/articles/{slug}/"
        try:
            raw, _ = fetcher(url, timeout=20)
        except Exception as exc:
            problems.append(f"story {i}'s page did not load at {url} ({type(exc).__name__})")
            continue
        page = raw.decode("utf-8", "replace")
        for need, label in (('rel="canonical"', "a canonical address"), ('"NewsArticle"', "NewsArticle structured data"),
                            ('name="description"', "a meta description")):
            if need not in page:
                problems.append(f"story {i}'s page is missing {label} (search engines need it)")
        m = _OG.search(page)
        if not m:
            problems.append(f"story {i}'s page carries no image")
            continue
        img = m.group(1)
        if img.startswith("/"):
            img = BASE + img
        ok, note = image_ok(img, fetcher)
        if not ok:
            problems.append(f"story {i}'s image fails: {note} ({img})")
    try:
        raw, _ = fetcher(f"{BASE}/news-sitemap.xml?check={int(time.time())}", timeout=20)
        sitemap = raw.decode("utf-8", "replace")
        for i in ids:
            slug = registry.get(str(i))
            if slug and f"/articles/{slug}/" not in sitemap:
                problems.append(f"story {i} is not in the news sitemap search engines read")
    except Exception as exc:
        problems.append(f"the news sitemap did not load ({type(exc).__name__})")
    return problems


def main():
    report = C.load_json(C.LAST_RUN, {})
    problems = check(report)
    if problems:
        print("FAIL: the live-page check found problems:")
        for p in problems:
            print(f"  - {p}")
        return 1
    ids = report.get("picked_ids") or []
    if ids:
        print(f"CHECK: all {len(ids)} new stories stand on {BASE} with working images: "
              + ", ".join(str(i) for i in ids))
    else:
        print(f"CHECK: nothing to check: {report.get('note', 'no picks this run')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
