"""Shared pieces of the repo news pipeline (Will's order, 2026-12-05).

The pipeline runs on GitHub's timer from .github/workflows/news-pipeline.yml:
  scout.py      hourly: reads the fixed feed list, saves new finds
  pick.py       hourly: ranks finds by rules and writes the shortlist (top 30);
                then, when an AI has pushed a new picks batch to the news-picks
                branch, enters those picks in build/input/repo-picks.json
  check_live.py after the publish: reads the live page and fails loudly
                when the new stories or their images are missing
"""

import hashlib
import html
import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
PIPE = ROOT / "pipeline"
# The run state (finds, ids, reports) lives on its own branch, pipeline-state, checked
# out by run.sh into NEWS_STATE_DIR, so the hourly scout runs never add commits to main.
STATE = Path(os.environ.get("NEWS_STATE_DIR") or (PIPE / "state"))
FINDS = STATE / "finds.jsonl"
STATE_FILE = STATE / "state.json"
LAST_RUN = STATE / "last-run.json"
PICKS = ROOT / "build" / "input" / "repo-picks.json"
SHORTLIST = STATE / "shortlist.json"
SHORTLIST_MD = STATE / "shortlist.md"
# The picks an AI writes (any AI, see PICKS.md) live on their own branch, news-picks,
# checked out read-only by run.sh into NEWS_PICKS_DIR. The pipeline never writes there.
PICKS_DIR = Path(os.environ.get("NEWS_PICKS_DIR") or (PIPE / "news-picks"))
PICKS_FILE = PICKS_DIR / "picks.json"
INPUT_DIR = ROOT / "build" / "input"
LEDGER = ROOT / "publish-ledger.json"
CT = ZoneInfo("America/Chicago")
UA = "UnhiddenNewsScout/1.0 (+https://news.followyourwill.com)"
FIRST_REPO_ID = 100001


def now():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_json(path, default):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save_json(path, doc):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_finds():
    out = []
    if FINDS.exists():
        for line in FINDS.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    continue
    return out


def save_finds(finds):
    FINDS.parent.mkdir(parents=True, exist_ok=True)
    FINDS.write_text("".join(json.dumps(f, ensure_ascii=False) + "\n" for f in finds), encoding="utf-8")


def fetch(url, timeout=20, limit=3_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read(limit), resp.headers.get("Content-Type", "")


_TRACKING = ("utm_", "fbclid", "gclid", "mc_", "ref", "cmpid")


def clean_url(url):
    """Strip tracking parameters and fragments so one story keeps one key."""
    parts = urlsplit((url or "").strip())
    query = [(k, v) for k, v in parse_qsl(parts.query) if not k.lower().startswith(_TRACKING)]
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/") or "/", urlencode(query), ""))


def key_for(url):
    return hashlib.sha1(clean_url(url).encode("utf-8")).hexdigest()[:16]


_TAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")


def plain(text, limit=None):
    text = html.unescape(_TAG.sub(" ", text or ""))
    text = _WS.sub(" ", text).strip()
    if limit and len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0] + "..."
    return text


_WORD = re.compile(r"[a-z0-9]+")
_STOP = {"the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "at", "by", "with", "as", "is", "are", "was",
         "were", "be", "from", "its", "it", "that", "this", "after", "over", "new", "says", "say", "said"}


def words(text):
    return {w for w in _WORD.findall((text or "").lower()) if w not in _STOP and len(w) > 2}


def similar(a, b, threshold=0.6):
    wa, wb = words(a), words(b)
    if not wa or not wb:
        return False
    return len(wa & wb) / max(1, min(len(wa), len(wb))) >= threshold


def record_headlines():
    """Every headline already in the story record (Muse's pull and the repo's picks)."""
    heads = []
    for path in sorted(INPUT_DIR.glob("*.json")):
        doc = load_json(path, {})
        data = doc.get("data", doc) if isinstance(doc, dict) else {}
        for art in data.get("articles", []) if isinstance(data, dict) else []:
            heads.append(art.get("headline") or "")
    return heads
