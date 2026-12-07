# Unhidden News plan

Kept current after every step, per the Multi-Agent Workflow (agent-chat repo). Any AI can pick up
from here. No proof, not done. Unknowns are marked BLOCKED, never guessed.

## Goal

Hand this repo to any AI with "run Unhidden News" and it runs the whole company: the site, the
stories, search (SEO), social media that posts as the site updates, and later videos (Will, voice,
2026-12-06).

## Why

Muse's scheduled jobs skipped steps without anyone seeing it (no pick step, no live check, Gate Zero
skipped). The repo's timer jobs run every step in order and fail loudly (Will, 2026-12-05).

## Gate Zero orders

- GZ-2026-12-06-0018: move the pipeline into the repo (ROUTED).
- GZ-2026-12-06-0002 (local gate on gate-zero-core c5d3330): story picks without an AI key, rules
  shortlist plus any AI picking (ROUTED to Coder).
- GZ-2026-12-06-0019: social media plan through the content planning program. Misrouted: the
  order was cut at the colon in "7:20" and went to the catch-all and the news desk, so its brief
  held no plan. Fix: gate-zero-core PR 33. The social plan stays on safe defaults until the order
  is re-sent and its brief is applied (job S2).

## Jobs

| Job | What | Owner | Status | Proof |
|---|---|---|---|---|
| P1 | Pipeline on GitHub's timer: scouts, rules + AI pick, publish, live check | Claude | Done | PR 1 merged (0e881cc); first run report on `pipeline-state` |
| P2 | ~~Set `ANTHROPIC_API_KEY` repo secret~~ | | Dropped: Will said no to an API key (2026-12-06) | Replaced by P4 |
| P4 | Picks without an AI key: rules shortlist (top 30) hourly, any AI picks 12 every six hours into the `news-picks` branch, the pipeline publishes it | Claude | Done | PR 3 merged (2786cb1); first batches entered and published 2026-12-06 (stories 100001 to 100007); `pipeline/pick.py` (`shortlist`, `apply`), [PICKS.md](PICKS.md), 13 tests pass, local end-to-end publish of a test batch |
| P5 | The six-hour pick itself (00:50, 06:50, 12:50, 18:50 UTC) | The repo's own clock (order GZ-2026-12-07-0001); the writing by the AI executing the cycle | The pick step stands timed in the repo: `pipeline/cycle.py pick` runs at 6:50 PM, 12:50 AM, 6:50 AM, 12:50 PM Central inside the workflow and fails loudly, named, when the writing stands open. The hand routine that stood off since 06:51 UTC 2026-12-06 is replaced by the timed step; the first live cycle's read stands owed to the News Anchor desk | `pipeline/cycle.py`, the `pick` mode in `pipeline/run.sh` and `.github/workflows/news-pipeline.yml`; PICKS.md, "The pick on the repo's own clock" |
| A1 | Make it automatic (order GZ-2026-12-07-0001): the repo calls the Gate Zero programs it needs, copied whole and permanent into the repo, on its own clock | Karma (Planning & Builds) | Built: the timed cycle driver, the post shape in the social lane, the cycle report in the shape of record, and the permanent program copies under `programs/` and `library/`; the first live cycle stands owed to the News Anchor desk's read | `pipeline/cycle.py`, `pipeline/social.py`, `programs/README.md` with the copy manifest; tests in `pipeline/tests` (43 pass) |
| P3 | Fix or replace the 9 switched-off feeds | Claude | Open | `pipeline/sources.json` `off_because` lines |
| R1 | Run guide for a cold AI | Claude | Done | `RUNBOOK.md` |
| R2 | Hidden and controversial first: shortlist ranking, VOICE.md (Robin Hood, news sniper, sarcasm kept), bolts_take field, scout hunt order S16, failure-alert issue | Claude | Built, waiting on merge | PR 5 |
| S1 | Social posting framework: queue, schedule, five platform adapters, off until secrets | Claude | Done | `pipeline/social.py`, `pipeline/social.json`, tests in `pipeline/tests` |
| S2 | Social plan contents from the Gate Zero content planning program | Claude | BLOCKED on core PR 33 deploy | GZ-2026-12-06-0019 misrouted |
| S3 | Pick platforms and create the accounts | Will | Open decision D1 | |
| S4 | Set the chosen platforms' secrets and switch them on in `social.json` | Will or Kali, then Claude | Waiting on S3 | |
| SEO1 | Live check fails if a new story lacks canonical, NewsArticle data, meta description or news sitemap entry | Claude | Done | `pipeline/check_live.py` |
| V1 | Videos: a short video per top story | Unassigned | Placeholder | Needs Will's pick of platform and style |
| SC1 | Investigator scouts: 10 scout profiles (6 beat, 4 new), 10 clones each, take-over guide, search skills from Sophia, Bolt and Mimir, finds merged hourly from `scout-finds` | Claude | Done | PR 4 merged (7e4f6ef); `scouts/README.md`, `scouts/roster.json`, `pipeline/investigators.py`, tests in `pipeline/tests/test_investigators.py`; order GZ-2026-12-06-0001 (local gate on gate-zero-core) |
| SC2 | Routine that starts an investigator run at 23:30, 05:30, 11:30 and 17:30 UTC | Main chat | Open | The routine's first run line in `RUNS-LOG.md` on `scout-finds` |

## Open decisions for Will

- D1: Which social platforms first, and the accounts to post from. Built and ready: Bluesky, X,
  Facebook Page, Telegram, Mastodon. X needs a paid API plan.
- D2: Muse's schedules that overlap the repo (hourly scouts, Bolt's bot, the six-hour site cycle,
  the hourly refresh, the 12:12 pick step). Muse's site cycle builds from its own copy and could
  push over the repo's stories. Keep, change, or switch off once the repo runs clean.
- D3: Videos (job V1): which platform and what style.
