#!/usr/bin/env python3
"""Hourly scout run: read every feed in pipeline/sources.json and save the new finds.

It also brings in the investigator scouts' finds from the scout-finds branch (pipeline/investigators.py).

No AI here. A find is new when its address and its headline are not already in
finds.jsonl on the pipeline-state branch or in the story record. Finds older than the rules'
max age are not saved, and finds older than seven days are dropped from the file.
Exit code 1 when no feed could be read at all, so a broken scout run shows red.
"""

import sys
import xml.etree.ElementTree as ET
from datetime import timedelta
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import common as C  # noqa: E402
import investigators  # noqa: E402

NS = {"atom": "http://www.w3.org/2005/Atom", "media": "http://search.yahoo.com/mrss/",
      "content": "http://purl.org/rss/1.0/modules/content/", "dc": "http://purl.org/dc/elements/1.1/"}


def _date(text):
    if not text:
        return None
    text = text.strip()
    try:
        dt = parsedate_to_datetime(text)
    except (TypeError, ValueError):
        dt = None
    if dt is None:
        try:
            dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def _image(item):
    for tag in ("media:content", "media:thumbnail"):
        for el in item.findall(tag, NS):
            url = el.get("url")
            if url and (el.get("medium") in (None, "image") or "image" in (el.get("type") or "")):
                return url
    enc = item.find("enclosure")
    if enc is not None and "image" in (enc.get("type") or ""):
        return enc.get("url")
    return None


def parse_feed(raw, feed):
    """Items of one RSS or Atom document, as find dicts."""
    root = ET.fromstring(raw)
    items = root.findall(".//item") or root.findall(".//atom:entry", NS)
    out = []
    for it in items:
        title = C.plain(it.findtext("title") or it.findtext("atom:title", namespaces=NS))
        link = (it.findtext("link") or "").strip()
        if not link:
            el = it.find("atom:link[@rel='alternate']", NS) or it.find("atom:link", NS)
            link = el.get("href") if el is not None else ""
        if not title or not link.startswith("http"):
            continue
        body = (it.findtext("description") or it.findtext("content:encoded", namespaces=NS)
                or it.findtext("atom:summary", namespaces=NS) or it.findtext("atom:content", namespaces=NS) or "")
        published = _date(it.findtext("pubDate") or it.findtext("dc:date", namespaces=NS)
                          or it.findtext("atom:published", namespaces=NS) or it.findtext("atom:updated", namespaces=NS))
        out.append({
            "key": C.key_for(link), "url": link.strip(),
            "title": title[:300], "text": C.plain(body, 900),
            "source_name": feed["name"], "tier": feed["tier"], "source_type": feed["source_type"],
            "beat": feed["beat"], "published": C.iso(published) if published else None,
            "image_url": _image(it), "status": "new",
        })
    return out


def run(fetcher=C.fetch, now=None, investigator_reader=None):
    now = now or C.now()
    rules = C.load_json(C.PIPE / "rules.json", {})
    feeds = [f for f in C.load_json(C.PIPE / "sources.json", {}).get("feeds", []) if f.get("enabled", True)]
    max_age = timedelta(hours=rules.get("max_age_hours", 48))
    avoid = [w.lower() for w in rules.get("avoid", [])]
    finds = C.load_finds()
    keep_after = now - timedelta(days=7)
    finds = [f for f in finds if (f.get("found_at") or "") >= C.iso(keep_after)]
    known_keys = {f["key"] for f in finds}
    known_titles = [f["title"] for f in finds] + C.record_headlines()
    read_ok, added, errors = 0, [], []
    for feed in feeds:
        try:
            raw, _ = fetcher(feed["url"])
            items = parse_feed(raw, feed)
            read_ok += 1
        except Exception as exc:  # one bad feed never stops the others
            errors.append(f"{feed['name']}: {type(exc).__name__}: {str(exc)[:120]}")
            continue
        for f in items:
            if f["key"] in known_keys:
                continue
            if f["published"] and f["published"] < C.iso(now - max_age):
                continue
            low = (f["title"] + " " + f["text"]).lower()
            if any(w in low for w in avoid):
                continue
            if any(C.similar(f["title"], t) for t in known_titles):
                continue
            f["found_at"] = C.iso(now)
            known_keys.add(f["key"])
            known_titles.append(f["title"])
            added.append(f)
    # The investigator scouts' finds (scouts/README.md), from the scout-finds branch, pass the
    # same age, avoid-word and same-story checks as the feed finds.
    inv, inv_report = investigators.load_from_branch(now, investigator_reader)
    inv_added = 0
    for f in inv:
        if f["key"] in known_keys or f["found_at"] < C.iso(keep_after):
            continue
        if f["published"] and f["published"] < C.iso(now - max_age):
            continue
        low = (f["title"] + " " + f["text"]).lower()
        if any(w in low for w in avoid) or any(C.similar(f["title"], t) for t in known_titles):
            continue
        known_keys.add(f["key"])
        known_titles.append(f["title"])
        added.append(f)
        inv_added += 1
    C.save_finds(finds + added)
    report = {"ran_at": C.iso(now), "feeds": len(feeds), "feeds_read": read_ok, "new_finds": len(added),
              "errors": errors, "investigators": dict(inv_report, added=inv_added)}
    print(f"SCOUT: read {read_ok} of {len(feeds)} feeds, saved {len(added) - inv_added} new finds")
    print(f"INVESTIGATORS: {inv_report.get('note') or str(inv_report['files']) + ' scout files'}, "
          f"{inv_report['good']} good finds, {len(inv_report['bad'])} bad lines, {inv_added} new")
    for b in inv_report["bad"][:20]:
        print(f"INVESTIGATOR bad line: {b}")
    for e in errors:
        print(f"SCOUT feed error: {e}")
    if feeds and read_ok == 0:
        print("FAIL: no feed could be read; the scouts found nothing this run")
        return 1, report
    return 0, report


if __name__ == "__main__":
    code, _ = run()
    sys.exit(code)
