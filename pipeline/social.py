#!/usr/bin/env python3
"""Social posting for Unhidden News: after each site update, build posts for the newly published
stories and post them on a schedule (Will's order, 2026-12-06: "we will be posting to social media
as these site updates").

Run hourly by .github/workflows/news-pipeline.yml (mode "social"), and once right after each publish.
  1. QUEUE: every story newly admitted in publish-ledger.json gets one post per platform in
     pipeline/social.json, built from the story record by that platform's rules, spaced by the
     plan's timing. The queue lives in social-queue.jsonl on the pipeline-state branch.
  2. POST: every queued post that is due goes out through that platform's adapter, but only when
     the platform is switched on in social.json AND its account secrets are set in the repo.
     A platform that is off, or has no secrets, is reported as OFF with the secret names it needs;
     that is not a failure. A platform that is on, has secrets, and fails to post IS a failure.

Secrets are read from the environment by name only (set as repo secrets by Will or Kali).
Exit 0 when every due post on a live platform went out (or none were due); 1 on any failed post.
"""

import base64
import hashlib
import hmac
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import uuid
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

PLAN = C.PIPE / "social.json"
BASE = "https://news.followyourwill.com"


def queue_path():
    return C.STATE / "social-queue.jsonl"


def seen_path():
    return C.STATE / "social-seen.json"


# ------------------------------------------------------------------ posts

def story_url(art, registry):
    slug = registry.get(str(art["id"]))
    return f"{BASE}/articles/{slug}/" if slug else BASE + "/"


def story_image(art):
    """The story's own photograph, and nothing else. The site's branded card
    never stands in for it (BOLT.md's image law; Will's rulings of 2026-12-05
    and 2026-12-06). A record with no photograph of its own carries no image
    here, and queue_new gates the post and names the miss in the report."""
    return art.get("image_url") or None


def story_credit(art):
    """The photograph's credit line, standing in the post's typed text on
    every platform, the preview road and the uploading adapters alike
    (Bolt's ruling on the independence build's named differences,
    2026-12-06): the credit stands with the photograph the way the post
    shape rule sets it. The credit of record is the record's image_credit;
    where that field does not stand, the line is derived the way the pick
    derives it at entry (pick.py: "Photo: " plus the source name). An
    empty return means no credit can be named, and a post whose photograph
    carries no credit line stands gated and named in queue_new."""
    credit = C.plain(art.get("image_credit", "")).strip()
    if credit:
        return credit
    name = C.plain(art.get("source_name", "")).strip()
    return f"Photo: {name}" if name else ""


def fit(text, limit):
    text = " ".join((text or "").split())
    if len(text) <= limit:
        return text
    cut = text[: max(0, limit - 3)].rsplit(" ", 1)[0]
    return cut + "..."


def build_text(art, url, rules):
    """One post's words, in the post shape of record (Will, 2026-12-06): Bolt's
    Take leads the post and stands whole, never trimmed. The story's
    description (its summary, in plain words) rides in the room the platform's
    limit leaves and takes any forced cut, tightened around the Take. The
    photograph's credit line rides in the text on every platform that
    carries the photograph, so the credit stands with the photograph. The
    article link stands alongside, never a bare link, and the platform's
    hashtags close the post. Nothing is invented: every word comes from the
    record's commentary and summary, plus the plan's fixed labels.

    Returns None when the post cannot be built to the shape: the record
    carries no Take (the commentary gate refuses it), or the Take cannot
    stand whole inside the platform's limit even with the description cut
    away entirely. The caller gates those posts and names them in the run's
    report; the Take is never trimmed to force a fit."""
    limit = int(rules.get("max_chars", 280))
    link_cost = int(rules.get("link_counts_as", len(url))) if rules.get("link_in_text", True) else 0
    tags = " ".join(rules.get("hashtags", []))
    label = ""
    if art.get("mark") == "Unconfirmed":
        label = rules.get("unconfirmed_label", "Unconfirmed: ")
    elif art.get("mark") == "Proven":
        label = rules.get("proven_label", "")
    take = C.plain(art.get("commentary", "")).replace("—", ", ")
    if not take:
        return None
    head = label + take
    credit = story_credit(art) if rules.get("image", True) else ""
    fixed = len(head) + link_cost + len(tags) + len(credit)
    fixed += 2 * ((1 if rules.get("link_in_text", True) else 0) + (1 if tags else 0)
                  + (1 if credit else 0))
    if fixed > limit:
        return None
    lines = [head]
    summary = ""
    if rules.get("include_summary", True):
        summary = fit(C.plain(art.get("summary", "")).replace("—", ", "), max(0, limit - fixed - 2))
    if summary:
        lines.append(summary)
    if credit:
        lines.append(credit)
    if rules.get("link_in_text", True):
        lines.append(url)
    if tags:
        lines.append(tags)
    return "\n\n".join(lines)


def eligible(art, rules):
    if art.get("mark") == "Unconfirmed" and not rules.get("post_unconfirmed", True):
        return False
    if int(art.get("importance") or 0) < int(rules.get("min_importance", 0)):
        return False
    return True


def all_records():
    out = {}
    for path in sorted(C.INPUT_DIR.glob("*.json")):
        doc = C.load_json(path, {})
        data = doc.get("data", doc) if isinstance(doc, dict) else {}
        for art in data.get("articles", []) if isinstance(data, dict) else []:
            out[str(art.get("id"))] = art
    return out


def queue_new(now, plan=None):
    """Adds posts for stories published since the last social run. The first run only marks what
    is already published as seen, so turning posting on never floods the accounts with old news."""
    plan = plan if plan is not None else C.load_json(PLAN, {})
    ledger = (C.load_json(C.LEDGER, {}).get("stories") or {})
    seen = C.load_json(seen_path(), None)
    if seen is None:
        C.save_json(seen_path(), {"ids": sorted(ledger.keys()), "started": C.iso(now)})
        return []
    seen_ids = set(seen.get("ids", []))
    new_ids = [i for i in ledger if i not in seen_ids]
    if not new_ids:
        return []
    records = all_records()
    registry = C.load_json(C.ROOT / "slug-registry.json", {})
    queue = load_queue()
    added = []
    for name, rules in (plan.get("platforms") or {}).items():
        stories = [records[i] for i in new_ids if i in records and eligible(records[i], rules)]
        stories.sort(key=lambda a: -int(a.get("importance") or 0))
        stories = stories[: int(rules.get("max_per_run", len(stories)))]
        start = now + timedelta(minutes=int(rules.get("first_post_delay_minutes", 0)))
        gap = timedelta(minutes=int(rules.get("spacing_minutes", 30)))
        for n, art in enumerate(stories):
            url = story_url(art, registry)
            text = build_text(art, url, rules)
            image = story_image(art) if rules.get("image", True) else None
            gate = None
            if text is None:
                gate = ("the commentary gate: the record carries no Bolt's Take"
                        if not C.plain(art.get("commentary", ""))
                        else "Bolt's Take cannot stand whole inside the platform's limit")
            elif rules.get("image", True) and not image:
                gate = "the image gate: the story's own photograph does not stand on the record"
            elif rules.get("image", True) and not story_credit(art):
                gate = "the credit gate: the photograph carries no credit line to stand in the post's text"
            item = {"id": f"{name}-{art['id']}", "platform": name, "story_id": art["id"],
                    "text": text or "", "url": url, "image": image,
                    "due": C.iso(start + gap * n),
                    "status": "gated" if gate else "queued",
                    "queued_at": C.iso(now)}
            if gate:
                item["note"] = gate
            if not any(q["id"] == item["id"] for q in queue):
                queue.append(item)
                if gate:
                    print(f"SOCIAL GATED {name} story {art['id']}: {gate}")
                else:
                    added.append(item)
    save_queue(queue)
    seen_ids.update(new_ids)
    C.save_json(seen_path(), {"ids": sorted(seen_ids), "started": seen.get("started")})
    return added


def load_queue():
    p = queue_path()
    if not p.exists():
        return []
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def save_queue(queue):
    p = queue_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in queue), encoding="utf-8")


# --------------------------------------------------------------- adapters

def _http(url, data=None, headers=None, method=None):
    body = data
    if isinstance(data, (dict, list)):
        body = json.dumps(data).encode("utf-8")
        headers = dict(headers or {}, **{"Content-Type": "application/json"})
    req = urllib.request.Request(url, data=body, headers=dict(headers or {}, **{"User-Agent": C.UA}),
                                 method=method or ("POST" if body is not None else "GET"))
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
        ctype = resp.headers.get("Content-Type", "")
    return json.loads(raw) if "json" in ctype and raw else raw


def _image_bytes(url):
    raw, ctype = C.fetch(url, timeout=30, limit=5_000_000)
    return raw, (ctype or "image/jpeg").split(";")[0]


def post_bluesky(item, env):
    host = env.get("BLUESKY_SERVICE") or "https://bsky.social"
    s = _http(f"{host}/xrpc/com.atproto.server.createSession",
              {"identifier": env["BLUESKY_HANDLE"], "password": env["BLUESKY_APP_PASSWORD"]})
    auth = {"Authorization": f"Bearer {s['accessJwt']}"}
    text = item["text"]
    record = {"$type": "app.bsky.feed.post", "text": text, "createdAt": C.iso(C.now()), "langs": ["en"]}
    start = text.encode("utf-8").find(item["url"].encode("utf-8"))
    if start >= 0:
        record["facets"] = [{"index": {"byteStart": start, "byteEnd": start + len(item["url"].encode("utf-8"))},
                             "features": [{"$type": "app.bsky.richtext.facet#link", "uri": item["url"]}]}]
    if item.get("image"):
        raw, ctype = _image_bytes(item["image"])
        blob = _http(f"{host}/xrpc/com.atproto.repo.uploadBlob", raw, dict(auth, **{"Content-Type": ctype}))
        record["embed"] = {"$type": "app.bsky.embed.images",
                           "images": [{"image": blob["blob"], "alt": text.split("\n")[0][:300]}]}
    out = _http(f"{host}/xrpc/com.atproto.repo.createRecord",
                {"repo": s["did"], "collection": "app.bsky.feed.post", "record": record}, auth)
    return out.get("uri", "")


def post_mastodon(item, env):
    base = env["MASTODON_URL"].rstrip("/")
    auth = {"Authorization": f"Bearer {env['MASTODON_TOKEN']}"}
    media_ids = []
    if item.get("image"):
        raw, ctype = _image_bytes(item["image"])
        boundary = uuid.uuid4().hex
        body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"photo\"\r\n"
                f"Content-Type: {ctype}\r\n\r\n").encode() + raw + f"\r\n--{boundary}--\r\n".encode()
        m = _http(f"{base}/api/v2/media", body, dict(auth, **{"Content-Type": f"multipart/form-data; boundary={boundary}"}))
        media_ids.append(m["id"])
    out = _http(f"{base}/api/v1/statuses", {"status": item["text"], "media_ids": media_ids},
                dict(auth, **{"Idempotency-Key": item["id"]}))
    return out.get("url", "")


def post_telegram(item, env):
    api = f"https://api.telegram.org/bot{env['TELEGRAM_BOT_TOKEN']}"
    if item.get("image"):
        out = _http(f"{api}/sendPhoto", {"chat_id": env["TELEGRAM_CHAT_ID"], "photo": item["image"],
                                         "caption": item["text"][:1024]})
    else:
        out = _http(f"{api}/sendMessage", {"chat_id": env["TELEGRAM_CHAT_ID"], "text": item["text"]})
    return str((out.get("result") or {}).get("message_id", ""))


def post_facebook(item, env):
    page = env["FACEBOOK_PAGE_ID"]
    data = urllib.parse.urlencode({"message": item["text"], "link": item["url"],
                                   "access_token": env["FACEBOOK_PAGE_TOKEN"]}).encode()
    out = _http(f"https://graph.facebook.com/v21.0/{page}/feed", data,
                {"Content-Type": "application/x-www-form-urlencoded"})
    return out.get("id", "")


def post_instagram(item, env):
    """Instagram feed post through the Graph API: needs a photo; the account is found from the Facebook Page."""
    if not item.get("image"):
        raise ValueError("instagram needs a photo")
    tok = env["FACEBOOK_PAGE_TOKEN"]
    page = _http(f"https://graph.facebook.com/v21.0/{env['FACEBOOK_PAGE_ID']}?" + urllib.parse.urlencode(
        {"fields": "instagram_business_account", "access_token": tok}))
    ig = (page.get("instagram_business_account") or {}).get("id")
    if not ig:
        raise ValueError("no Instagram account linked to the Facebook Page")
    form = {"Content-Type": "application/x-www-form-urlencoded"}
    made = _http(f"https://graph.facebook.com/v21.0/{ig}/media", urllib.parse.urlencode(
        {"image_url": item["image"], "caption": item["text"], "access_token": tok}).encode(), form)
    out = _http(f"https://graph.facebook.com/v21.0/{ig}/media_publish", urllib.parse.urlencode(
        {"creation_id": made["id"], "access_token": tok}).encode(), form)
    return out.get("id", "")


def _oauth1_header(method, url, env):
    params = {"oauth_consumer_key": env["X_API_KEY"], "oauth_nonce": uuid.uuid4().hex,
              "oauth_signature_method": "HMAC-SHA1", "oauth_timestamp": str(int(time.time())),
              "oauth_token": env["X_ACCESS_TOKEN"], "oauth_version": "1.0"}
    enc = lambda s: urllib.parse.quote(str(s), safe="~")  # noqa: E731
    base = "&".join([method, enc(url), enc("&".join(f"{enc(k)}={enc(v)}" for k, v in sorted(params.items())))])
    key = f"{enc(env['X_API_SECRET'])}&{enc(env['X_ACCESS_SECRET'])}"
    params["oauth_signature"] = base64.b64encode(hmac.new(key.encode(), base.encode(), hashlib.sha1).digest()).decode()
    return "OAuth " + ", ".join(f'{enc(k)}="{enc(v)}"' for k, v in sorted(params.items()))


def post_x(item, env):
    url = "https://api.x.com/2/tweets"
    out = _http(url, {"text": item["text"]}, {"Authorization": _oauth1_header("POST", url, env)})
    return str((out.get("data") or {}).get("id", ""))


ADAPTERS = {
    "bluesky": (post_bluesky, ["BLUESKY_HANDLE", "BLUESKY_APP_PASSWORD"]),
    "mastodon": (post_mastodon, ["MASTODON_URL", "MASTODON_TOKEN"]),
    "telegram": (post_telegram, ["TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"]),
    "facebook": (post_facebook, ["FACEBOOK_PAGE_ID", "FACEBOOK_PAGE_TOKEN"]),
    "instagram": (post_instagram, ["FACEBOOK_PAGE_ID", "FACEBOOK_PAGE_TOKEN"]),
    "x": (post_x, ["X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET"]),
}


def platform_state(name, rules, env):
    if name not in ADAPTERS:
        return "OFF", f"no adapter built for {name} yet"
    need = [k for k in ADAPTERS[name][1] if not env.get(k)]
    if not rules.get("enabled"):
        return "OFF", "switched off in pipeline/social.json" + (
            "; also waiting for repo secrets: " + ", ".join(need) if need else "")
    if need:
        return "OFF", "waiting for repo secrets: " + ", ".join(need)
    return "ON", ""


def post_due(now, plan=None, env=None, adapters=None):
    plan = plan if plan is not None else C.load_json(PLAN, {})
    env = env if env is not None else os.environ
    adapters = adapters or {k: v[0] for k, v in ADAPTERS.items()}
    queue = load_queue()
    problems, posted, waiting = [], [], {}
    platforms = plan.get("platforms") or {}
    max_age = timedelta(hours=int(plan.get("drop_after_hours", 24)))
    for item in queue:
        if item["status"] != "queued" or item["due"] > C.iso(now):
            continue
        rules = platforms.get(item["platform"], {})
        state, why = platform_state(item["platform"], rules, env)
        if state != "ON":
            waiting[item["platform"]] = why
            if item["due"] < C.iso(now - max_age):
                item["status"] = "dropped"
                item["note"] = f"never posted: {why}"
            continue
        try:
            item["posted_ref"] = adapters[item["platform"]](item, env)
            item["status"] = "posted"
            item["posted_at"] = C.iso(now)
            posted.append(item["id"])
        except Exception as exc:
            item["tries"] = int(item.get("tries", 0)) + 1
            item["last_error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
            if item["tries"] >= 3:
                item["status"] = "failed"
            problems.append(f"{item['id']} did not post: {item['last_error']}")
    keep_after = C.iso(now - timedelta(days=7))
    save_queue([q for q in queue if q["status"] == "queued" or (q.get("posted_at") or q["due"]) >= keep_after])
    return posted, waiting, problems


def run(now=None):
    now = now or C.now()
    plan = C.load_json(PLAN, {})
    added = queue_new(now, plan)
    posted, waiting, problems = post_due(now, plan)
    print(f"SOCIAL: queued {len(added)} new posts, posted {len(posted)}")
    for name, rules in (plan.get("platforms") or {}).items():
        state, why = platform_state(name, rules, os.environ)
        print(f"SOCIAL {name}: {state}" + (f" ({why})" if why else ""))
    for p in problems:
        print(f"FAIL: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(run())
