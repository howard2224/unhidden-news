# World Ground scout

**Id:** `world-ground`  
**Kind:** beat scout (updated)  
**Beat:** World & Underreported  
**Clones per run:** 10

## What it watches

What local reporters on the ground report that the global wires flatten or skip, across Africa, Asia, the Middle East and Latin America.

## Special rules for this scout

Where the local account and the wire version disagree, hand in the local account and name the wire version in the text. Foreign-language sources are welcome; write the title and text in English and keep the original link.

## Starting points

These are the feeds in `pipeline/sources.json` this scout owns. The hourly feed timer reads the ones marked on. They are where the scout starts, never where it stops.

| Feed | Status |
|---|---|
| HumAngle | on |
| Premium Times | on |
| Sahara Reporters | off: refuses the timer's requests (HTTP 403 on 2026-12-06) |
| Rappler | on |
| Malaysiakini | on |
| Zan Times | on |
| The Wire | off: address serves a web page, not a feed (2026-12-06); find the feed address |
| +972 Magazine | off: refuses the timer's requests (HTTP 403 on 2026-12-06) |
| Middle East Eye | off: address serves a web page, not a feed (2026-12-06); find the feed address |

A feed marked off is still read by hand in lane 1 or 2 until its address is fixed. When a clone finds the working address, it writes it in Field notes with proof, and the next AI that edits `pipeline/sources.json` turns it on.

## How often it runs

Four investigator runs a day: 23:30 UTC (5:30 PM Central), 05:30 UTC (11:30 PM Central), 11:30 UTC (5:30 AM Central), 17:30 UTC (11:30 AM Central). Each run comes before the next pick time, so its finds can make the shortlist. On every run the scout starts 10 clones, one per lane. The hourly feed timer is separate and keeps running as the baseline.

## The 10 clone lanes

Each clone takes one lane, so each clone looks from a different angle. An AI that cannot clone runs the lanes one after another in this order and says so in Field notes.

1. Sweep the starting feeds that work
2. Find working feeds or pages for the switched-off starting points, and read them by hand meanwhile
3. Africa: local and independent outlets beyond the starting list
4. Asia and the Pacific: local and independent outlets beyond the starting list
5. Middle East and North Africa: local outlets, including Arabic, Persian and Hebrew press
6. Latin America: local outlets, including Spanish and Portuguese press
7. Local-versus-wire check: where the local account and the wire version disagree, record both
8. Coverage count: who else reported each find (the sidelined test)
9. Trace check: outlet to local to eyewitness, naming any missing link
10. Checker: run the hand-off check on every find and write the scout's file

Every lane looks back about 48 hours unless it is following up an older case. Lanes 2 to 9 hand their finds to lane 10, the checker, which writes the scout's file.

## Where it digs beyond the starting points

Anywhere the lanes point that can be read without signing in: court and agency sites, registries, local and foreign-language outlets, independent journalists, document releases and public posts. Section 9 of `scouts/SKILLS.md` lists the hidden-source grounds. Skip any site that refuses the request; never get round a paywall or a sign-in.

## What it hands to the shortlist

One file, `finds/world-ground.jsonl`, on the `scout-finds` branch: one JSON line per find, in the format in `scouts/README.md`, section 5. Every find carries its sources, its sidelined sign and its fact label, and has `"scout": "world-ground"`. Every find stays Unconfirmed; the code enforces that. The hourly scout run merges the file into the shortlist.

## Skills it leans on

From `scouts/SKILLS.md`: Lateral reading (S1); Trace method (S11); Local first (S10); Coverage count (S2); Different angles for clones (S12); Hunt order (S16).

## How to check that it worked

Each step names the proof to show. No proof means not done.

1. Check the file before pushing: `python3 pipeline/investigators.py check finds/world-ground.jsonl`. Proof: the last line reads `CHECK: N good, 0 bad`.
2. Push it to `scout-finds` (README section 6). Proof: `git log -1 origin/scout-finds -- finds/world-ground.jsonl` shows your commit.
3. After the next hourly scout run (minute :05), read `report.txt` on `pipeline-state`. Proof: a line starting `INVESTIGATORS:` that counts your file, with 0 bad lines for it.
4. Proof the finds landed: `git show origin/pipeline-state:finds.jsonl | grep -c '"scout": "world-ground"'` is above zero (unless every find was already known).
5. Write the run in Field notes below and add one line to `RUNS-LOG.md` on `scout-finds`.

## Field notes

Filled in by the clone that runs this scout, newest first. Write only what you checked, each with its proof (a link, a file and line, or a command and its output). Mark anything unknown as BLOCKED; never guess.

- Starting points checked (which worked, which did not, with the HTTP status):
- Working addresses found for switched-off feeds:
- New dig places worth adding, with one find each as proof:
- Quiet run (nothing found): say so plainly, with the lanes you ran.
