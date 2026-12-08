#!/usr/bin/env python3
"""Build the investigator scout prompt with Bolt's story hunt pulled in whole.

  python3 pipeline/scout_prompt.py            print the prompt: the hunt skill whole, then the scout
                                              take-over guide (scouts/README.md) and the scout skills
                                              (scouts/SKILLS.md)
  python3 pipeline/scout_prompt.py <scout-id> the same, plus that scout's profile (scouts/profiles/<id>.md)

The hunt skill (skills/bolt_story_hunt/SKILL.md, Will's order GZ-2026-12-08-0005) is copied byte for
byte, never rewritten. A missing skill file fails loudly (exit 1).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUNT = ROOT / "skills" / "bolt_story_hunt" / "SKILL.md"


def build(scout_id=None):
    if not HUNT.is_file():
        raise FileNotFoundError("skill file missing: skills/bolt_story_hunt/SKILL.md")
    parts = [
        "<!-- BEGIN bolt_story_hunt: pulled in whole and unchanged from skills/bolt_story_hunt/SKILL.md "
        "by pipeline/scout_prompt.py -->",
        "",
        HUNT.read_text(encoding="utf-8").rstrip("\n"),
        "",
        "<!-- END bolt_story_hunt -->",
        "",
        "Run the hunt above on every scout pass. Hunt finds are written in the find format of "
        "scouts/README.md section 5, to finds/<scout-id>.jsonl on the scout-finds branch, and the hourly "
        "scout run merges them into the same shortlist pool as any other scout find.",
        "",
        "---",
        "",
        (ROOT / "scouts" / "README.md").read_text(encoding="utf-8").rstrip("\n"),
        "",
        "---",
        "",
        (ROOT / "scouts" / "SKILLS.md").read_text(encoding="utf-8").rstrip("\n"),
    ]
    if scout_id:
        prof = ROOT / "scouts" / "profiles" / f"{scout_id}.md"
        if not prof.is_file():
            raise FileNotFoundError(f"no profile scouts/profiles/{scout_id}.md")
        parts += ["", "---", "", prof.read_text(encoding="utf-8").rstrip("\n")]
    return "\n".join(parts) + "\n"


def main(argv):
    try:
        sys.stdout.write(build(argv[1] if len(argv) > 1 else None))
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
