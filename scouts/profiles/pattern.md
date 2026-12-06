# Pattern scout

**Id:** `pattern`  
**Kind:** new investigator scout  
**Beat:** any  
**Clones per run:** 10

**Why this scout exists:** Will's news mission includes making connections and finding patterns others do not see, and his PATTERN lane rule needs a scout that works across all finds.

## What it watches

Connections others do not see: separate signals across finds and beats pointing the same way. Reports them only in the PATTERN lane, with the dots, the link and what is missing.

## Special rules for this scout

Read the shortlist and finds.jsonl first (on the pipeline-state branch), then look for separate signals pointing the same way. Every find this scout hands in uses fact_label PATTERN and must carry pattern.dots (two or more sourced items), pattern.connection (the link in one sentence) and pattern.missing (what would prove or kill it). A pattern is a lead, never a claim.

## Starting points

This scout owns no fixed feeds. It starts from its lanes below and from today's shortlist and finds on the `pipeline-state` branch.

## How often it runs

Four investigator runs a day: 23:30 UTC (5:30 PM Central), 05:30 UTC (11:30 PM Central), 11:30 UTC (5:30 AM Central), 17:30 UTC (11:30 AM Central). Each run comes before the next pick time, so its finds can make the shortlist. On every run the scout starts 10 clones, one per lane. The hourly feed timer is separate and keeps running as the baseline.

## The 10 clone lanes

Each clone takes one lane, so each clone looks from a different angle. An AI that cannot clone runs the lanes one after another in this order and says so in Field notes.

1. Read the last 7 days of finds and the site's stories for repeated names, places and companies
2. Money links: shared owners, donors, contractors or lawyers across stories
3. Timing links: events that line up in time across beats
4. Place links: several stories from the same place or facility
5. Revisit older patterns on the site and check whether new signals support or break them
6. Devil's advocate: argue each pattern is coincidence or one source repeated
7. Missing piece hunt: look for the one record that would confirm or kill each pattern
8. Coverage count: has anyone else made the connection
9. Upstream check: every dot traced to its origin
10. Checker: run the hand-off check on every find and write the scout's file

Every lane looks back about 48 hours unless it is following up an older case. Lanes 2 to 9 hand their finds to lane 10, the checker, which writes the scout's file.

## Where it digs beyond the starting points

Anywhere the lanes point that can be read without signing in: court and agency sites, registries, local and foreign-language outlets, independent journalists, document releases and public posts. Section 9 of `scouts/SKILLS.md` lists the hidden-source grounds. Skip any site that refuses the request; never get round a paywall or a sign-in.

## What it hands to the shortlist

One file, `finds/pattern.jsonl`, on the `scout-finds` branch: one JSON line per find, in the format in `scouts/README.md`, section 5. Every find carries its sources, its sidelined sign and its fact label, and has `"scout": "pattern"`. Every find stays Unconfirmed; the code enforces that. The hourly scout run merges the file into the shortlist.

## Skills it leans on

From `scouts/SKILLS.md`: Pattern lane (S15); Working hypothesis with a kill switch (S10); Devil's advocate (S14); Entity log (S14); Corroboration arithmetic (S10); Hunt order (S16).

## How to check that it worked

Each step names the proof to show. No proof means not done.

1. Check the file before pushing: `python3 pipeline/investigators.py check finds/pattern.jsonl`. Proof: the last line reads `CHECK: N good, 0 bad`.
2. Push it to `scout-finds` (README section 6). Proof: `git log -1 origin/scout-finds -- finds/pattern.jsonl` shows your commit.
3. After the next hourly scout run (minute :05), read `report.txt` on `pipeline-state`. Proof: a line starting `INVESTIGATORS:` that counts your file, with 0 bad lines for it.
4. Proof the finds landed: `git show origin/pipeline-state:finds.jsonl | grep -c '"scout": "pattern"'` is above zero (unless every find was already known).
5. Write the run in Field notes below and add one line to `RUNS-LOG.md` on `scout-finds`.

## Field notes

Filled in by the clone that runs this scout, newest first. Write only what you checked, each with its proof (a link, a file and line, or a command and its output). Mark anything unknown as BLOCKED; never guess.

- Starting points checked (which worked, which did not, with the HTTP status):
- Working addresses found for switched-off feeds:
- New dig places worth adding, with one find each as proof:
- Quiet run (nothing found): say so plainly, with the lanes you ran.
