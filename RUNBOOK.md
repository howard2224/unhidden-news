# How to run Unhidden News

Read this first if you were handed this repo and asked to "run Unhidden News". It says what the
company is, what runs by itself, how to run each step by hand, where the rules live, and what to do
when something breaks. The plan and who owns what is in [PLAN.md](PLAN.md). The six-hour story pick, which any AI can do,
is in [PICKS.md](PICKS.md).

## Operator guide for Devi (foolproof, read this first)

Rewritten Dec 7, 2026 as a numbered checklist of exact commands (Will: "pure crutches and guard rails
like a baby"; gate order GZ-2026-12-08-0029 ROUTED). There are no judgment steps. Do the steps in
order. **Any error means: stop, paste the error line to Will, and do nothing else.**

### The rules that stand in front of every turn

- Bolt's selection criteria: `skills/bolt_selection_criteria/SKILL.md` (Will's order GZ-2026-12-08-0004).
  `pipeline/pick.py` pulls it whole, with Will's quotes at its head, into the head of `shortlist.md`
  on every run. Selection first, scoring after. The point test: true is the floor, not the bar.
- Bolt's story hunt: `skills/bolt_story_hunt/SKILL.md` (Will's order GZ-2026-12-08-0005).
  `python3 pipeline/scout_prompt.py <scout-id>` pulls it whole into the head of the scout prompt.
  Hunt finds go to the `scout-finds` branch in the normal find format and reach the same shortlist.
- Devi's operating rules: `skills/devi_operating_rules/SKILL.md`. `pipeline/pick.py` pulls it whole
  into `shortlist.md` right after the selection criteria, every run.

### The checklist

1. Get the repo and check the setup:
   ```bash
   gh repo clone howard2224/unhidden-news && cd unhidden-news
   ```
2. Step 1 of the cycle, the pre-flight:
   ```bash
   python3 pipeline/devi.py preflight
   ```
   It prints one `BLOCKER: <leg> — <action for Will>` line per blocked leg. Paste every BLOCKER line
   to Will. Then go on: healthy legs continue.
3. Step 2, the pick:
   ```bash
   python3 pipeline/devi.py pick
   ```
   Read the shortlist it names (`shortlist.md` on `pipeline-state`), starting at the top with
   Bolt's selection criteria. Write `picks.json` and one line in `PICKS-LOG.md` on the `news-picks`
   branch exactly as [PICKS.md](PICKS.md) says. Every pick needs a one-sentence `so_what`. Every
   rejected strong candidate goes in `selection` with a reason.
4. Step 3, publish:
   ```bash
   python3 pipeline/devi.py publish
   ```
5. Read the status:
   ```bash
   python3 pipeline/devi.py status
   ```
   It shows the last run, posts per platform, MISSED POSTs, blockers with the one action for Will,
   and the next command. Run the next command it names.

### What the commands refuse

- `OUT OF ORDER: ...` means you ran a step before its turn. Run the command on the `NEXT:` line.
- `REFUSED: picks.json ... fails the strict schema` means fix `picks.json` exactly as the ERROR
  lines say, push it to `news-picks`, and run the step again.
- `REFUSED: never post by hand` / `REFUSED: never delete by hand`: posting happens only through
  `pipeline/social.py` inside `python3 pipeline/devi.py publish`, within the pace caps in
  `pipeline/social.json`. A delete needs Will's own order.
- **Never post or delete by hand; run devi.py.**

### Alarms

- `!!! MISSED POST ALARM !!!` at the top of `report.txt` on `pipeline-state`: an enabled leg posted
  0 in that run. Paste the MISSED POST lines to Will at once.
- `BLOCKER: ...`: paste the line to Will at once. It already names the one action he must take.

### Facts you may need (do not act on them without the checklist)

- Schedule (Central): scouts hourly at :05; the pick 6:50 PM, 12:50 AM, 6:50 AM, 12:50 PM; publish
  7:20 PM, 1:20 AM, 7:20 AM, 1:20 PM; social hourly at :35.
- Pace now: X, Facebook, Instagram and Threads 1 per publish run, 4 a day each (PRs 11, 12, 15).
- The hidden-sign floor (PR 13) is a backstop behind Bolt's selection criteria, not a replacement.
- The workflow has no gate credential line yet, so timer runs fail on the gate (see [ci-pending/news-pipeline-gate.md](ci-pending/news-pipeline-gate.md)).
  That line is Will's to add.
- Never merge or deploy without Will's approval. Never force-push. Never print keys.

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
