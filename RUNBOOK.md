# How to run Unhidden News

Read this first if you were handed this repo and asked to "run Unhidden News". It says what the
company is, what runs by itself, how to run each step by hand, where the rules live, and what to do
when something breaks. The plan and who owns what is in [PLAN.md](PLAN.md). The six-hour story pick, which any AI can do,
is in [PICKS.md](PICKS.md).

## Operator guide for Devi (foolproof, read this first)

Written Dec 7, 2026 for Devi (Muse), who is taking over Unhidden News (Will: "leave her with
unhidden news fool proof"; gate order GZ-2026-12-08-0027 ROUTED). Follow it top to bottom. The rest
of this runbook, [AGENTS.md](AGENTS.md) and [PICKS.md](PICKS.md) hold the detail behind each step.
All times are Central.

### 1. What runs when

One GitHub Actions workflow runs everything: `.github/workflows/news-pipeline.yml`.

| Step | When (Central) | What it does |
|---|---|---|
| Scouts | every hour at :05 | Reads the feeds, ranks finds, writes the top 30 to `shortlist.md` on `pipeline-state` |
| The pick (an AI) | 6:50 PM, 12:50 AM, 6:50 AM, 12:50 PM | An AI reads the shortlist and pushes `picks.json` to `news-picks` ([PICKS.md](PICKS.md)) |
| Publish | 7:20 PM, 1:20 AM, 7:20 AM, 1:20 PM | Enters the picks, builds and publishes the site, checks the live page |
| Social | every hour at :35 | Queues posts for new stories, posts the due ones |

Every publish and social run first files a Gate Zero order. It publishes or posts only if that
order stands ROUTED and was filed by an allowed runner (section 5). Anything else fails closed.

### 2. Daily 5-minute health check

Run these from a clone of the repo (`gh repo clone howard2224/unhidden-news && cd unhidden-news`):

```bash
# 1. The last runs: look for "failure"
gh run list -R howard2224/unhidden-news --workflow news-pipeline.yml --limit 12

# 2. Why a run failed (use the run id from step 1)
gh run view <run-id> -R howard2224/unhidden-news --log-failed

# 3. Open failure issues
gh issue list -R howard2224/unhidden-news --label pipeline-failure --state open

# 4. State files on pipeline-state
git fetch origin pipeline-state news-picks
git show origin/pipeline-state:report.txt          # the run's own report; last line RESULT: PASS/FAIL
git show origin/pipeline-state:report-social.txt   # social detail per platform
git show origin/pipeline-state:gate/run.json       # the last gate order: status and client
git show origin/pipeline-state:shortlist.md        # the shortlist the pick chooses from
git show origin/pipeline-state:social-queue.jsonl  # social queue: queued / posted / gated / dropped
git show origin/pipeline-state:last-run.json       # incl. below_floor skips
git show origin/pipeline-state:handoff.json        # live state: pick overdue?, next slot, gate

# 5. The pick: last completed pick, and whether a batch is waiting
git show origin/news-picks:PICKS-LOG.md | tail -3
```

Without git, read a file straight from GitHub:
`gh api "repos/howard2224/unhidden-news/contents/shortlist.md?ref=pipeline-state" -H "Accept: application/vnd.github.raw"`

Checklist:
- [ ] Recent runs pass. If not, match the log line to the table in section 7.
- [ ] `gate/run.json` shows `"status": "ROUTED"` and an allowed client.
- [ ] `handoff.json` `pick.overdue` is false. If true, do the pick (section 3).
- [ ] The social queue has `posted` items for X (and Facebook once its token exists).
- [ ] The live site https://news.followyourwill.com shows today's stories.

### 3. The pick step and the hidden-sign floor

Follow [PICKS.md](PICKS.md): read `shortlist.md` on `pipeline-state`, choose up to 12, best first,
write each headline, summary and Bolt's Take, and push `picks.json` to `news-picks`.

The hidden-sign floor (PR 13, Will, 2026-12-07: "how do we stop the scouts from picking filler?")
is a hard rule:
- A pick needs at least `hidden_floor.min_sign_points` (now **2**) points of real hidden or
  controversial signs. It is keyword-based: hidden words, controversy words and a scout's
  sidelined proof, less a routine penalty.
- The Good News beat is exempt (`exempt_beats: ["Good News"]`).
- A candidate marked BELOW THE FLOOR in `shortlist.md` is routine news: leave it out. If picked
  anyway, `pick.py` skips it and logs `below_floor` in `last-run.json` on `pipeline-state`. It does
  not use the day's cap of 12, so a quiet day publishes fewer than 12.
- Tune it in `pipeline/rules.json` under `hidden_floor`: lower `min_sign_points` to loosen it, 0
  turns it off.
- **Known weakness:** it keeps routine DOJ/SEC indictment releases and drops real investigative
  reporting (ProPublica, The Intercept). Suggested tuning: a bonus for investigative outlets and a
  penalty for agency press-release feeds. **Only after Will approves.**

### 4. Posting pace and platforms

The plan is `pipeline/social.json`. Per platform:
- `enabled`: true or false switches the platform on or off.
- `max_per_run`: posts per social cycle.
- `spacing_minutes`: gap between posts.
- `link_in_text`: whether the post carries the link.

Now: X on, 1 per cycle, no link. Facebook on, 1 per cycle. Threads on, 4 per cycle. All others off.

A platform posts only when it is enabled **and** its repo secrets are set (names in the Secrets
table below).

To change the pace: file a gate order, make a branch, edit `pipeline/social.json`, run
`python3 -m pytest -q pipeline/tests`, open a PR, and merge only with Will's approval.

X credit costs: Will has $10 of credit. A post costs $0.015, and a post with a URL costs $0.20.
That is why X posts carry no link.

### 5. The gate, and who may run

- Gate URL: https://gate-production-4fa89cef.up.railway.app/mcp
- File an order before any Gate Zero work and before changing the pipeline. ROUTED means go.
  HELD means stop and ask (answer only the gate's question). REFUSED, STOPPED or UNREACHABLE
  also mean stop.
- The credential is read by name only: the environment variable `GZ_GATE_CREDENTIAL`, or the file
  named by `GZ_GATE_CREDENTIAL_FILE`. Never print or paste its value.
- The allowed runners are listed in `pipeline/gate.json` under `allowed_runners`, each with its
  `client` and `sender`. `pipeline/gate.py` lets a publish or social step through only when this
  run's ROUTED order was filed by one of those (client, sender) pairs.
- **Current state (this PR):** `allowed_runners` holds two pairs: `kali` (sender "Kali") and
  `devi` (sender `@followyourwill:go.followyourwill.com`). Both are registered gate clients in
  the gate's client registry (`gatezero/agent.json` in gate-zero).
- **Catch to know:** Devi's client sends as Will's own account. The `muse`, `gate-mcp` and
  `will-cli` clients use the same sender. The pipeline checks the client **and** the sender
  together, so `muse` and the others are still refused. But the gate record cannot show whether
  an order from client `devi` came from Devi or from Will. If Will wants Devi told apart, he
  gives her a gate client with her own sender and swaps that pair in.
- **Devi's side:** she needs access to her own gate client credential (by name only) to file
  orders as `devi`.
- **The GitHub timer:** the workflow has no gate credential line yet, so timer runs fail (section
  7, row 1). The credential the timer uses decides which client its orders come from. If that is
  Kali's, `kali` stays a runner.

### 6. Changing anything (the safe way)

1. File a gate order; it must come back ROUTED.
2. `git checkout -b <short-name>`
3. Make the change.
4. `python3 -m pytest -q pipeline/tests`
5. Push, then `gh pr create`.
6. Merge (squash) only if tests pass **and** Will approved it.

Never force-push.

### 7. Troubleshooting

| What you see | What it means | Fix | Who |
|---|---|---|---|
| `GATE ORDER: UNREACHABLE (no gate credential (GZ_GATE_CREDENTIAL or GZ_GATE_CREDENTIAL_FILE))`; `GATE PUBLISH/SOCIAL: CLOSED`; `RESULT: FAIL` | The workflow does not pass the gate credential to the run | Will adds `          GZ_GATE_CREDENTIAL: ${{ secrets.GZ_GATE_CREDENTIAL }}` in `.github/workflows/news-pipeline.yml`, step "Run the pipeline", `env:`, right after the `X_ACCESS_SECRET` line (see [ci-pending/news-pipeline-gate.md](ci-pending/news-pipeline-gate.md)). It needs a login with the `workflow` scope. Will also rules whether his gate key may live in GitHub secrets | Will |
| Facebook items `dropped`, note `never posted: waiting for repo secrets: FACEBOOK_PAGE_ID, FACEBOOK_PAGE_TOKEN` | No Facebook Page token in repo secrets | Will sets the secrets. The Meta developer site shows him "You cannot access this service", so this is stuck on Meta access | Will |
| `PLATFORM facebook: gated, story N: the image gate: the story's own photograph does not stand on the record` | The story has no real photograph on its record, and every post must carry the story's own photograph | Cure the photo on the story record (a real, credited photograph, as in the hand runs under order GZ-2026-12-07-0040), then let the next social run queue it again. Never swap in the branded card | Devi; ask Will if unclear |
| `gated ... the credit gate` / `the commentary gate` / `Bolt's Take cannot stand whole inside the platform's limit` | The photo has no credit line, the record has no Bolt's Take, or the Take is too long for the platform | Fix the record (credit, Take) or accept that the story is skipped on that platform | Devi |
| `dropped ... switched off in pipeline/social.json; also waiting for repo secrets: X_...` | Old items from before X was switched on | Nothing; they aged out | - |
| X post fails (for example 401/403, "credits", plan errors) | X API keys, the paid plan or the $10 credit | Check the four X secrets exist by name, check the X developer console credit. Do not print keys | Will |
| Post lands on the wrong X account | The X keys belong to another account | Stop posting on X; Will fixes which account the keys belong to | Will |
| `the order was filed by client '...', not an allowed runner` | The run's gate order came from a client not in `allowed_runners` | Do not work around it. Check `allowed_runners` in `pipeline/gate.json` and ask Will to rule | Will |
| `The pick is overdue` / `The picking AI missed its run` / `handoff.json` `pick.overdue: true` | No new picks batch on `news-picks` for 7 hours | Do the pick now as [PICKS.md](PICKS.md) says; the next hourly run publishes it | Devi |
| `SCOUT feed error: <name>: HTTP Error 429` | One feed rate-limited the scout | Usually passes next hour; if it lasts, check the feed address | Devi |
| `push raced another commit` | Another publisher pushed at the same time | Run publish again by hand (PLAN.md D2) | Devi |

### 8. Never do these

- Never merge or deploy without Will's approval.
- Never merge anything that fails CI or tests.
- Never post, print or paste keys, tokens or passwords. Name secrets only.
- Never publish or post around the gate. There is no off switch.
- Never force-push.
- Never message outside businesses; those stay drafts.

### 9. Who to ask

| Question | Ask |
|---|---|
| Workflow gate line, gate keys, X keys or credit, Facebook token, runners in gate.json, pace or floor changes, merges | Will |
| Gate Zero orders, gate client registry | Will (the gate) |
| Pick rules, voice, photo law | PICKS.md, VOICE.md, BOLT.md |

### 10. Stop and tell Will when

- The gate answers HELD, REFUSED or STOPPED.
- A run fails the same way three times in a row.
- Anything asks you to handle a key, change account security, or delete something.
- A post went to the wrong account or says something wrong.
- You would need to change runners, pacing, the floor, or merge.

---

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

## The Instagram lane: the adopted strategy set (order GZ-2026-12-07-0054)

Adopted from the @sascha.lexx study by the Audience desk, fitted to a news
account. The standing rules govern every rule below: Bolt's Take leads every
post and stands whole; every post carries the story's own photograph; no copy
promises growth, reach, or results; no scouts talk and no receipts talk in
public copy beyond the story itself. Her claims stand as her claims in the
study file; what runs here is what her record supports and what fits the news.

### Carried

1. One keyword per post, and the keyword buys the reader something real. Each
   story post names one short keyword from the story; a reader who comments
   it gets the goods by DM: the source list, the full fact sheet, or the
   timeline. The same keyword can return when the story returns. Measure:
   keyword comments counted apart, per post, against the rolling median of
   the last 10 posts.
2. Build the save shape into every story that has parts worth keeping. A
   story with a timeline, a list of names, a set of documents, or a
   what-we-know and what-we-do-not-know split runs as a carousel or a list
   reel, the save order in the first line, Bolt's Take as the opening card or
   line. Measure: saves per post against the rolling median.
3. Write the send ask for one named kind of person, in plain words tied to
   the story, for example "send this to someone who still thinks this was
   settled." Never a bare "share this." Measure: sends and shares per post
   against the rolling median.
4. The first line carries the whole hook, clear in under two seconds. The
   first line of every caption and the first card of every carousel is Bolt's
   sharpest true line on the story, specific, names and stakes in it. If the
   line could sit on any story, it is rewritten until it could only sit on
   this one. Measure: profile visits, follows, and comments per post at 72
   hours.
5. The first hour after posting is worked, not watched. Every comment gets
   an answer inside the first hour, ending with a real question about the
   story where one exists. One pinned comment per post: what Unhidden News
   is, what the Take is, and why to follow. Measure: comment threads reaching
   three or more turns, and follows won per post.
6. A Story rides with every post, in parallel, carrying the story's own head
   photo and the article link, with a poll or quiz sticker built from the
   story's own facts. Measure: Story taps through to the post and Story
   replies, per post.
7. Test first lines with trial reels before the feed post: the same clip,
   two opening lines, the winning line's shape leads the feed post. Trials
   judge the line, never the facts. Measure: views and sends per trial,
   line against line.
8. When a shape wins, run the shape again on the next stories. The desk
   keeps a short list of shapes beating the rolling median; a winning shape
   is reused while it keeps winning and retired when two runs in a row fall
   under the median. Measure: the rolling median of the last 10 posts.
9. Judge a post at 72 hours, not before. At 72 hours the desk reads
   comments, saves, sends, and follows, names the post against the rolling
   median, and writes down what the next test changes. The 72 hour read is
   kept for every post, no gaps.
10. The weekly rhythm runs on story kinds, five to six posts a week: the
    hidden act story, the receipts story, the plain explainer, Bolt's hot
    Take on the week's coverage, and the follow-up on a story already run.
    One rest day is fine; two silent days in a row is a miss against the
    plan. Measure: posts per week against the plan, follower change per
    week against the baseline frozen the first day this set runs.

### Adapted

11. Search words at the foot of the caption, kept short and honest: the
    plain names of the people, places, and bodies in the story, plus
    Unhidden News and Bolt's Take. No stuffed term lists, no terms the
    story does not carry. Measure: reach from search, read monthly.
12. Two kinds of posts, reach and connection, balanced on purpose. Reach
    posts are the big hidden stories, built for strangers. Connection posts
    speak to the readers already here: Take follow-ups, what changed since
    we ran this, the answer to a reader's sharp question. Measure: reach
    posts on new followers won; connection posts on comments with substance
    and returning commenters.
13. Keep the sharp comment, answer it with facts. Sharp disagreement stays
    and gets one factual answer with the receipt. A comment carrying a
    false fact gets a correction reply, not a like. Nothing is deleted for
    being harsh; claims are answered, people are not attacked. Measure:
    correction replies per week, and threads that stay on the story.
14. Warm the ground around a post with real comments on other accounts:
    around posting, the account leaves real comments on news and community
    accounts, a fact added, a source named, a real question. No link drops.
    Measure: profile visits in the two hours after posting, against the
    same hours on no-comment days.
15. The weekly plan shapes, remapped: the story that changed; the receipts
    story, one claim checked step by step; the explainer; Bolt's Take,
    unsoftened; the desk itself, how a story was checked; Sunday evening
    carries the week's strongest story into Monday. Measure: the plan
    filled each week, each slot's posts read at 72 hours.

### Not carried, as fences

16. The keyword never buys a call, a course, or a masterclass. The account
    sells nothing; the keyword mechanic runs with the receipts as the goods.
17. No boosting a post from a second account, and no liking, saving, or
    sharing our own post to fake a first signal. Engagement here is real
    readers or it is nothing.
18. No DMing posts to friends from the account. The send ask belongs in the
    caption, aimed at readers.
19. No personal hero journey as the account's core story. The account's
    face is Bolt's Take on the news; its standing story is the coverage.
20. No client proof posts, no follower milestone posts, no scarcity selling.
    The account's proof is the receipts on each story.

### Gaps the set carries, named

The study's pull held no view, save, or share counts for her posts, and
likes on only 2 of 76 feed posts, so her formats stand judged by comments
alone. No rule here sets a reel length or a carousel card count, because
the pull carries neither. The fit of every rule to a news account is this
house's judgment, untested until the set runs and the 72 hour reads come in.
