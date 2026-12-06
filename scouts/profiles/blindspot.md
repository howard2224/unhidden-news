# Blindspot scout

**Id:** `blindspot`  
**Kind:** new investigator scout  
**Beat:** any  
**Clones per run:** 10

**Why this scout exists:** Will's mission to uncover what is buried or hidden needs a scout whose whole job is the sidelined test across every beat, not one beat's feeds.

## What it watches

Sidelined and covered-up news across every beat: stories one outlet ran and the rest dropped, documents with no coverage, stories that vanished or were buried by timing.

## Special rules for this scout

This scout runs the sidelined test (scouts/README.md, section 4) as its main job, across every beat. It may hand in a find another scout also found; the pipeline keeps the first copy, so that costs nothing.

## Starting points

This scout owns no fixed feeds. It starts from its lanes below and from today's shortlist and finds on the `pipeline-state` branch.

## How often it runs

Four investigator runs a day: 23:30 UTC (5:30 PM Central), 05:30 UTC (11:30 PM Central), 11:30 UTC (5:30 AM Central), 17:30 UTC (11:30 AM Central). Each run comes before the next pick time, so its finds can make the shortlist. On every run the scout starts 10 clones, one per lane. The hourly feed timer is separate and keeps running as the baseline.

## The 10 clone lanes

Each clone takes one lane, so each clone looks from a different angle. An AI that cannot clone runs the lanes one after another in this order and says so in Field notes.

1. Single-source finds: shortlist and finds.jsonl items only one outlet carried; dig for more
2. Dropped stories: covered once in the last 30 days with open questions and no follow-up
3. Documents with no coverage: new filings, audits, inspector-general and watchdog reports nobody wrote up
4. Buried by timing: releases on Friday night, holidays, or on the day of a louder story
5. Vanished and censored stories: pulled, edited or corrected pages, takedowns and reporters silenced (check archived copies)
6. Foreign-press only: stories big abroad and missing at home
7. Local only: local stories with national weight
8. The distraction test: a loud story timed against a quieter, bigger one
9. Upstream check: trace each find to its origin
10. Checker: run the hand-off check on every find and write the scout's file

Every lane looks back about 48 hours unless it is following up an older case. Lanes 2 to 9 hand their finds to lane 10, the checker, which writes the scout's file.

## Where it digs beyond the starting points

Anywhere the lanes point that can be read without signing in: court and agency sites, registries, local and foreign-language outlets, independent journalists, document releases and public posts. Section 9 of `scouts/SKILLS.md` lists the hidden-source grounds. Skip any site that refuses the request; never get round a paywall or a sign-in.

## What it hands to the shortlist

One file, `finds/blindspot.jsonl`, on the `scout-finds` branch: one JSON line per find, in the format in `scouts/README.md`, section 5. Every find carries its sources, its sidelined sign and its fact label, and has `"scout": "blindspot"`. Every find stays Unconfirmed; the code enforces that. The hourly scout run merges the file into the shortlist.

## Skills it leans on

From `scouts/SKILLS.md`: Coverage count (S2); Lateral reading (S1); Fragmentation check (S10); Name the distraction (S10); Custody (S4); Hunt order (S16).

## How to check that it worked

Each step names the proof to show. No proof means not done.

1. Check the file before pushing: `python3 pipeline/investigators.py check finds/blindspot.jsonl`. Proof: the last line reads `CHECK: N good, 0 bad`.
2. Push it to `scout-finds` (README section 6). Proof: `git log -1 origin/scout-finds -- finds/blindspot.jsonl` shows your commit.
3. After the next hourly scout run (minute :05), read `report.txt` on `pipeline-state`. Proof: a line starting `INVESTIGATORS:` that counts your file, with 0 bad lines for it.
4. Proof the finds landed: `git show origin/pipeline-state:finds.jsonl | grep -c '"scout": "blindspot"'` is above zero (unless every find was already known).
5. Write the run in Field notes below and add one line to `RUNS-LOG.md` on `scout-finds`.

## Field notes

Filled in by the clone that runs this scout, newest first. Write only what you checked, each with its proof (a link, a file and line, or a command and its output). Mark anything unknown as BLOCKED; never guess.

- Starting points checked (which worked, which did not, with the HTTP status):
- Working addresses found for switched-off feeds:
- New dig places worth adding, with one find each as proof:
- Quiet run (nothing found): say so plainly, with the lanes you ran.
