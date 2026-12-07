# How to run Unhidden News

Read this first if you were handed this repo and asked to "run Unhidden News". It says what the
company is, what runs by itself, how to run each step by hand, where the rules live, and what to do
when something breaks. The plan and who owns what is in [PLAN.md](PLAN.md). The six-hour story pick, which any AI can do,
is in [PICKS.md](PICKS.md).

## What the company is

Unhidden News (https://news.followyourwill.com) publishes hidden and underreported news with the
receipts behind it: up to 12 stories a day, each a headline, a short summary, a Proven or
Unconfirmed mark, the source link, and a real credited photo. The branded card never stands in for
a story's photograph (BOLT.md's image law). The site is
plain files served by GitHub Pages from this repo's `main` branch. Owner: Will.

## What runs by itself

Everything runs from one GitHub Actions workflow, `.github/workflows/news-pipeline.yml`, which calls
`pipeline/run.sh` with a mode. Times are Central.

| Step | Mode | When | What it does |
|---|---|---|---|
| Scouts and shortlist | `scout` | every hour at :05 | Reads the feed list in `pipeline/sources.json`, saves new finds, ranks them by rules and writes the top 30 to `shortlist.json` and `shortlist.md` on `pipeline-state`. If an AI pushed a new picks batch since the last run, it publishes it (as below) |
| The pick | `pick` | 6:50 PM, 12:50 AM, 6:50 AM, 12:50 PM | A timed step of the repo's own clock (order GZ-2026-12-07-0001): `pipeline/cycle.py pick` assembles the pick packet from the shortlist and names the programs the writing applies (the News program in `programs/news`, `skills/take.md`, the Analyst's writing with `skills/seo.md`). The writing lands as `picks.json` on the `news-picks` branch; a turn with the writing still open fails loudly in its report, named, never skipped in silence. Steps and format: [PICKS.md](PICKS.md) |
| Publish | `publish` | 7:20 PM, 1:20 AM, 7:20 AM, 1:20 PM | Scouts and shortlist once more, enters this run's share of the newest picks batch in `build/input/repo-picks.json`, builds the site with `build/build.py --catch-up <ids>`, pushes to `main`, checks the live page, then queues social posts. Fails loudly if no picks batch came in for 7 hours |
| Social | `social` | every hour at :35 | Queues posts for newly published stories and posts the ones that are due, on platforms that are switched on and have their secrets |
| SEO | part of `publish` | with every build | The build writes `sitemap.xml`, `news-sitemap.xml`, `feed.xml`, canonical addresses, meta descriptions and NewsArticle structured data; the live check fails the run if a new story lacks any of them |
| Videos | not built yet | | Placeholder: see PLAN.md job V1 |

The daily cap is 12 stories, shared 2 overnight, then 4, 3 and 3. Stories published by any road
count against it (read from `publish-ledger.json`).

## Where the rules and preferences live

- `pipeline/rules.json`: what "best" means, writing rules, what to avoid, photo rules, the cap and
  the shares. Will's own words, dated. Change these when Will corrects them. It also holds the
  shortlist ranking: hidden and controversial stories first (`hidden_words`, `routine_words`,
  `hidden_weights`), and each shortlist candidate shows why it ranked.
- `VOICE.md`: how headlines, summaries and Bolt's Take are written. Warm and plain for a regular
  reader; Bolt is the Robin Hood of the news and a news sniper, with his sarcasm kept.
- `.github/workflows/news-pipeline.yml`: a failed run opens or comments on one GitHub issue
  labelled `pipeline-failure`, so no failure is silent. Close it once runs pass again.
- `pipeline/sources.json`: the feed list with each source's tier (ground, investigative, primary,
  independent). A feed with `"enabled": false` is skipped, and `off_because` says why.
- `pipeline/social.json`: the social plan: which platforms, how often, what a post holds, how
  Unconfirmed stories are labeled. It comes from the Gate Zero content planning program.
- `build/RUNBOOK.md`: the site build in depth (marks, ledger, slugs, census). Read it before
  touching `build/build.py`.
- `skills/`: the shared skill pool for the Unhidden News desk (see `skills/README.md`), holding the
  desk's standing methods in skill form, including the SEO skill the Analyst carries when writing.

## Secrets (names only; Will or Kali sets them in the repo's Settings, Secrets, Actions)

| Secret | Needed for |
|---|---|
| `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD` | Posting to Bluesky |
| `X_API_KEY`, `X_API_SECRET`, `X_ACCESS_TOKEN`, `X_ACCESS_SECRET` | Posting to X (needs a paid X API plan) |
| `FACEBOOK_PAGE_ID`, `FACEBOOK_PAGE_TOKEN` | Posting to a Facebook Page |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | Posting to a Telegram channel |
| `MASTODON_URL`, `MASTODON_TOKEN` | Posting to Mastodon |

No AI key is used anywhere: the pick is done by an AI from outside, through the `news-picks`
branch (Will, 2026-12-06). If an `ANTHROPIC_API_KEY` secret was ever added, it is no longer read.

A platform posts only when both are true: its secrets are set, and `"enabled": true` for it in
`pipeline/social.json`.

## How to run a step by hand

- From GitHub: Actions, "News pipeline", Run workflow, pick `publish`, `scout` or `social`.
- Without the Actions page: change any text in `pipeline/run-now` and push it to `main`; that
  starts a publish run.
- On a machine: `pip install pillow`, then `bash pipeline/run.sh publish` from the repo
  root (it pushes, so only with write access). Offline tests: `python3 -m unittest discover -s pipeline/tests`.

## How to check that it worked

- Every run writes `report.txt` (and `report-<mode>.txt`) on the `pipeline-state` branch, pass or
  fail. Its last line is `RESULT: PASS` or `RESULT: FAIL`, with the reason above it.
- The publish run's own live check reads https://news.followyourwill.com and fails unless each new
  story is on the front page, its page at `/articles/<slug>/` loads with its search tags, its image
  is a real picture, and it is in the news sitemap.
- The pick schedule's state: the last line of `PICKS-LOG.md` on `news-picks` (last pick made) and
  `last_applied_batch` in `state.json` on `pipeline-state` (last pick used).
- The run state (finds, picked ids, the social queue) is also on `pipeline-state`, so `main` only
  changes when something is published.

## When a step fails

| Report says | What it means | What to do |
|---|---|---|
| `The picking AI missed its run` | No picks batch on `news-picks` for 7 hours | Do the pick now as [PICKS.md](PICKS.md) says; the next hourly run publishes it. Then check whoever runs the six-hour pick |
| `PICKS note: pick N ...` | One pick in the batch was skipped (wrong key, already picked, unknown beat) | Fix it in the next batch; the rest were used |
| `picks batch <id> had no usable picks` | Every pick in the batch was refused | Read the notes above it and write a new batch with a new `batch_id` |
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
- The news operation runs from this repo alone (Will's ruling, 2026-12-06, order GZ-2026-12-07-0001): the Gate Zero programs the cycle calls stand copied into this repo under `programs/` and `library/`, whole and permanent, and the cycle calls them here. Jobs outside the news operation still go through Gate Zero first, with the order id cited in PLAN.md.
- Keep PLAN.md current after every step, with proof (file, line, or report) for anything marked done.

## The investigator scouts

The hourly feed timer is the baseline. The investigator scouts are AIs that hunt for sidelined and covered-up news, ten clones per scout, four runs a day. Any AI runs them by [scouts/README.md](scouts/README.md): the scouts are listed in `scouts/roster.json`, each has a profile in `scouts/profiles/`, and their search skills are in `scouts/SKILLS.md`. They push their finds to the `scout-finds` branch, and the hourly scout run brings them into the shortlist as Unconfirmed. Check a run by the `INVESTIGATORS:` line in `report.txt` on `pipeline-state`.
