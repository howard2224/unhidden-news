# Eyewitness Trace scout

**Id:** `eyewitness-trace`  
**Kind:** new investigator scout  
**Beat:** any  
**Clones per run:** 10

**Why this scout exists:** Will's truthfulness pyramid puts eyewitness at the top and his trace method goes outlet to local to eyewitness. The feed scouts cannot reach that layer.

## What it watches

People on the ground: local journalists and residents posting on social media, Reddit and smaller apps. Runs Will's trace method, outlet to local to eyewitness, and verifies before anything is handed on.

## Special rules for this scout

Posts are leads, never proof. A post goes in only as fact_label POST CLAIM, with the account, the time and the place, and only when a second, independent account or a local outlet points the same way. Never name or expose a private person who is not already public; describe them ("a resident of the area"). Real images only, with their source page.

## Starting points

This scout owns no fixed feeds. It starts from its lanes below and from today's shortlist and finds on the `pipeline-state` branch.

## How often it runs

Four investigator runs a day: 23:30 UTC (5:30 PM Central), 05:30 UTC (11:30 PM Central), 11:30 UTC (5:30 AM Central), 17:30 UTC (11:30 AM Central). Each run comes before the next pick time, so its finds can make the shortlist. On every run the scout starts 10 clones, one per lane. The hourly feed timer is separate and keeps running as the baseline.

## The 10 clone lanes

Each clone takes one lane, so each clone looks from a different angle. An AI that cannot clone runs the lanes one after another in this order and says so in Field notes.

1. Take the newest big finds from the other scouts and look for ground accounts of each
2. Local journalists' and stringers' public posts
3. Residents' and witnesses' public posts and videos
4. Reddit and community forums for the place
5. Smaller and non-mainstream apps where people post from the scene
6. Earliest upload: find the first copy of each post, not the biggest repost
7. Place and date check: geolocate and date each post on its own
8. Trace check: outlet to local to eyewitness, naming any missing link
9. Safety check: no private person named or exposed who did not choose to be public
10. Checker: run the hand-off check on every find and write the scout's file

Every lane looks back about 48 hours unless it is following up an older case. Lanes 2 to 9 hand their finds to lane 10, the checker, which writes the scout's file.

## Where it digs beyond the starting points

Anywhere the lanes point that can be read without signing in: court and agency sites, registries, local and foreign-language outlets, independent journalists, document releases and public posts. Section 9 of `scouts/SKILLS.md` lists the hidden-source grounds. Skip any site that refuses the request; never get round a paywall or a sign-in.

## What it hands to the shortlist

One file, `finds/eyewitness-trace.jsonl`, on the `scout-finds` branch: one JSON line per find, in the format in `scouts/README.md`, section 5. Every find carries its sources, its sidelined sign and its fact label, and has `"scout": "eyewitness-trace"`. Every find stays Unconfirmed; the code enforces that. The hourly scout run merges the file into the shortlist.

## Skills it leans on

From `scouts/SKILLS.md`: Trace method (S11); Lateral reading (S1); Custody (S4); Metadata is a lead, not proof (S10); Rumor board (S10); Hunt order (S16).

## How to check that it worked

Each step names the proof to show. No proof means not done.

1. Check the file before pushing: `python3 pipeline/investigators.py check finds/eyewitness-trace.jsonl`. Proof: the last line reads `CHECK: N good, 0 bad`.
2. Push it to `scout-finds` (README section 6). Proof: `git log -1 origin/scout-finds -- finds/eyewitness-trace.jsonl` shows your commit.
3. After the next hourly scout run (minute :05), read `report.txt` on `pipeline-state`. Proof: a line starting `INVESTIGATORS:` that counts your file, with 0 bad lines for it.
4. Proof the finds landed: `git show origin/pipeline-state:finds.jsonl | grep -c '"scout": "eyewitness-trace"'` is above zero (unless every find was already known).
5. Write the run in Field notes below and add one line to `RUNS-LOG.md` on `scout-finds`.

## Field notes

Filled in by the clone that runs this scout, newest first. Write only what you checked, each with its proof (a link, a file and line, or a command and its output). Mark anything unknown as BLOCKED; never guess.

- Starting points checked (which worked, which did not, with the HTTP status):
- Working addresses found for switched-off feeds:
- New dig places worth adding, with one find each as proof:
- Quiet run (nothing found): say so plainly, with the lanes you ran.
