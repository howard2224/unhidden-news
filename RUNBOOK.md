# How to run Unhidden News

Read this first if you were handed this repo and asked to "run Unhidden News". It says what the
company is, what runs by itself, how to run each step by hand, where the rules live, and what to do
when something breaks. The plan and who owns what is in [PLAN.md](PLAN.md).

## What the company is

Unhidden News (https://news.followyourwill.com) publishes hidden and underreported news with the
receipts behind it: up to 12 stories a day, each a headline, a short summary, a Proven or
Unconfirmed mark, the source link, and a real credited photo or the site's branded card. The site is
plain files served by GitHub Pages from this repo's `main` branch. Owner: Will.

## What runs by itself

Everything runs from one GitHub Actions workflow, `.github/workflows/news-pipeline.yml`, which calls
`pipeline/run.sh` with a mode. Times are Central.

| Step | Mode | When | What it does |
|---|---|---|---|
| Scouts | `scout` | every hour at :05 | Reads the feed list in `pipeline/sources.json`, saves new finds |
| Pick and publish | `publish` | 7:20 PM, 1:20 AM, 7:20 AM, 1:20 PM | Scouts once more, ranks finds by rules, asks the AI to judge only (pick, summarize, judge photo fit), enters the picks in `build/input/repo-picks.json`, builds the site with `build/build.py --catch-up <ids>`, pushes to `main`, checks the live page, then queues social posts |
| Social | `social` | every hour at :35 | Queues posts for newly published stories and posts the ones that are due, on platforms that are switched on and have their secrets |
| SEO | part of `publish` | with every build | The build writes `sitemap.xml`, `news-sitemap.xml`, `feed.xml`, canonical addresses, meta descriptions and NewsArticle structured data; the live check fails the run if a new story lacks any of them |
| Videos | not built yet | | Placeholder: see PLAN.md job V1 |

The daily cap is 12 stories, shared 2 overnight, then 4, 3 and 3. Stories published by any road
count against it (read from `publish-ledger.json`).

## Where the rules and preferences live

- `pipeline/rules.json`: what "best" means, writing rules, what to avoid, photo rules, the cap and
  the shares. Will's own words, dated. Change these when Will corrects them.
- `pipeline/sources.json`: the feed list with each source's tier (ground, investigative, primary,
  independent). A feed with `"enabled": false` is skipped, and `off_because` says why.
- `pipeline/social.json`: the social plan: which platforms, how often, what a post holds, how
  Unconfirmed stories are labeled. It comes from the Gate Zero content planning program.
- `build/RUNBOOK.md`: the site build in depth (marks, ledger, slugs, census). Read it before
  touching `build/build.py`.

## Secrets (names only; Will or Kali sets them in the repo's Settings, Secrets, Actions)

| Secret | Needed for |
|---|---|
| `ANTHROPIC_API_KEY` | The AI judgment step. Without it every publish run fails at the pick step on purpose. |
| `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD` | Posting to Bluesky |
| `X_API_KEY`, `X_API_SECRET`, `X_ACCESS_TOKEN`, `X_ACCESS_SECRET` | Posting to X (needs a paid X API plan) |
| `FACEBOOK_PAGE_ID`, `FACEBOOK_PAGE_TOKEN` | Posting to a Facebook Page |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | Posting to a Telegram channel |
| `MASTODON_URL`, `MASTODON_TOKEN` | Posting to Mastodon |

A platform posts only when both are true: its secrets are set, and `"enabled": true` for it in
`pipeline/social.json`.

## How to run a step by hand

- From GitHub: Actions, "News pipeline", Run workflow, pick `publish`, `scout` or `social`.
- Without the Actions page: change any text in `pipeline/run-now` and push it to `main`; that
  starts a publish run.
- On a machine: `pip install anthropic pillow`, then `bash pipeline/run.sh publish` from the repo
  root (it pushes, so only with write access). Offline tests: `python3 -m unittest discover -s pipeline/tests`.

## How to check that it worked

- Every run writes `report.txt` (and `report-<mode>.txt`) on the `pipeline-state` branch, pass or
  fail. Its last line is `RESULT: PASS` or `RESULT: FAIL`, with the reason above it.
- The publish run's own live check reads https://news.followyourwill.com and fails unless each new
  story is on the front page, its page at `/articles/<slug>/` loads with its search tags, its image
  is a real picture, and it is in the news sitemap.
- The run state (finds, picked ids, the social queue) is also on `pipeline-state`, so `main` only
  changes when something is published.

## When a step fails

| Report says | What it means | What to do |
|---|---|---|
| `the ANTHROPIC_API_KEY repo secret is not set` | The AI step could not run | Ask Will or Kali to set the secret. Never paste a key anywhere else. |
| `SCOUT feed error: <name>` | One feed did not answer or is not a feed | Find its current feed address; if it refuses robots, set `"enabled": false` with `off_because` |
| `no new scout finds to pick from` | Scouts found nothing new in 48 hours | Check the scout reports; add or fix feeds |
| `push raced another commit` then FAIL | Another publisher (Muse's site cycle) pushed at the same time three times | Run publish again by hand; see PLAN.md decision D2 |
| `story N is not on the live front page` | Pages did not serve the build within 15 minutes, or a later push overwrote it | Look at the latest commit on `main`; if Muse's cycle pushed over it, see D2 |
| `SOCIAL <platform>: OFF (waiting for repo secrets: ...)` | Not an error | Posting starts once those secrets are set and the platform is switched on |
| `FAIL: <platform>-<id> did not post` | A live platform refused a post | Check the account and its secret; it retries twice, then marks the post failed |

## Rules every AI working here follows

- Plain words, no em dashes, never invent a link, date or detail.
- Proven only when the body that acted published it; everything else is Unconfirmed and says so.
- Never handle keys or passwords. Secrets are set by Will or Kali.
- Send each job through Gate Zero first (the owner's standing order), and cite its order id in PLAN.md.
- Keep PLAN.md current after every step, with proof (file, line, or report) for anything marked done.

## The investigator scouts

The hourly feed timer is the baseline. The investigator scouts are AIs that hunt for sidelined and covered-up news, ten clones per scout, four runs a day. Any AI runs them by [scouts/README.md](scouts/README.md): the scouts are listed in `scouts/roster.json`, each has a profile in `scouts/profiles/`, and their search skills are in `scouts/SKILLS.md`. They push their finds to the `scout-finds` branch, and the hourly scout run brings them into the shortlist as Unconfirmed. Check a run by the `INVESTIGATORS:` line in `report.txt` on `pipeline-state`.
