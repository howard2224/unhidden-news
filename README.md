# scout-finds

The investigator scouts' hand-off branch for Unhidden News. Data only; no code lives here.

Each scout writes one file, `finds/<scout-id>.jsonl`, one find per line, in the format in `scouts/README.md` on `main`. Check a file before pushing:

    python3 pipeline/investigators.py check finds/<scout-id>.jsonl

Every hour the scout run on `main` reads these files, checks each line, and brings the good finds into the shortlist as Unconfirmed. Bad lines are named in `report.txt` on `pipeline-state`.

Never push code here, and never push to `main` or `pipeline-state` from a scout run.
