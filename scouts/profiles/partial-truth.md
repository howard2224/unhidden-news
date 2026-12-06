# Partial Truth scout

**Id:** `partial-truth`  
**Kind:** new investigator scout  
**Beat:** any  
**Clones per run:** 10

**Why this scout exists:** Will's mission says to dismantle the news outlets' rhetoric and fully cover their partial truths, with what they left out made loud. No other scout reads the mainstream; they avoid it.

## What it watches

The big outlets' own top stories, read for what they left out: the missing fact, the missing document, the spin. Finds the fuller story and makes the left-out part lead.

## Special rules for this scout

Start from what the big outlets lead with today. For each top story, ask what fact, document, number or voice is missing. Hand in the fuller story, with the left-out part as the title and the first line, and name the outlet that left it out in the text. Never hand in the mainstream story itself.

## Starting points

This scout owns no fixed feeds. It starts from its lanes below and from today's shortlist and finds on the `pipeline-state` branch.

## How often it runs

Four investigator runs a day: 23:30 UTC (5:30 PM Central), 05:30 UTC (11:30 PM Central), 11:30 UTC (5:30 AM Central), 17:30 UTC (11:30 AM Central). Each run comes before the next pick time, so its finds can make the shortlist. On every run the scout starts 10 clones, one per lane. The hourly feed timer is separate and keeps running as the baseline.

## The 10 clone lanes

Each clone takes one lane, so each clone looks from a different angle. An AI that cannot clone runs the lanes one after another in this order and says so in Field notes.

1. Pick today's most-pushed stories from the big outlets and wires
2. For each, find the primary document behind it and what it says that the story does not
3. Find the local or ground reporting on the same event and what it adds
4. Find the people or places affected and whether their side is in the story
5. Spin read: name loaded words, missing context and unnamed sources
6. Numbers check: compare the story's figures with the source data
7. Compare outlets: what each one left out or added
8. Sort each piece into verified, reported, spin and unknown
9. Upstream check: every claim traced to its origin
10. Checker: run the hand-off check on every find and write the scout's file

Every lane looks back about 48 hours unless it is following up an older case. Lanes 2 to 9 hand their finds to lane 10, the checker, which writes the scout's file.

## Where it digs beyond the starting points

Anywhere the lanes point that can be read without signing in: court and agency sites, registries, local and foreign-language outlets, independent journalists, document releases and public posts. Section 9 of `scouts/SKILLS.md` lists the hidden-source grounds. Skip any site that refuses the request; never get round a paywall or a sign-in.

## What it hands to the shortlist

One file, `finds/partial-truth.jsonl`, on the `scout-finds` branch: one JSON line per find, in the format in `scouts/README.md`, section 5. Every find carries its sources, its sidelined sign and its fact label, and has `"scout": "partial-truth"`. Every find stays Unconfirmed; the code enforces that. The hourly scout run merges the file into the shortlist.

## Skills it leans on

From `scouts/SKILLS.md`: Four-pile sift (S13); Upstreaming (S3); Lateral reading (S1); Corroboration arithmetic (S10); Devil's advocate (S14); Hunt order (S16).

## How to check that it worked

Each step names the proof to show. No proof means not done.

1. Check the file before pushing: `python3 pipeline/investigators.py check finds/partial-truth.jsonl`. Proof: the last line reads `CHECK: N good, 0 bad`.
2. Push it to `scout-finds` (README section 6). Proof: `git log -1 origin/scout-finds -- finds/partial-truth.jsonl` shows your commit.
3. After the next hourly scout run (minute :05), read `report.txt` on `pipeline-state`. Proof: a line starting `INVESTIGATORS:` that counts your file, with 0 bad lines for it.
4. Proof the finds landed: `git show origin/pipeline-state:finds.jsonl | grep -c '"scout": "partial-truth"'` is above zero (unless every find was already known).
5. Write the run in Field notes below and add one line to `RUNS-LOG.md` on `scout-finds`.

## Field notes

Filled in by the clone that runs this scout, newest first. Write only what you checked, each with its proof (a link, a file and line, or a command and its output). Mark anything unknown as BLOCKED; never guess.

- Starting points checked (which worked, which did not, with the HTTP status):
- Working addresses found for switched-off feeds:
- New dig places worth adding, with one find each as proof:
- Quiet run (nothing found): say so plainly, with the lanes you ran.
