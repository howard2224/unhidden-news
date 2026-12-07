# The Gate Zero programs, copied into this repo

Order GZ-2026-12-07-0001 (Will, 2026-12-06): Unhidden News runs by itself from
this repo alone. The Gate Zero programs the news operation runs on stand
copied here, whole and permanent, as a second home. The house keeps every
original; when the house improves a program, the improvement is carried to
the copy here by name, and the copy is read back after the carry.

## What stands here

- `programs/<program>/`: the program's definition from the house: its
  program file, its own skill folders where the house keeps them in that
  form, and its tests.
- `library/skills-export-2026-11-28/<program>/`: the program's skill texts,
  the working methods the cycle applies by path.
- `library/skills/shared/`: the shared gate and method texts every program
  definition loads by relative path (the humanizer gate, the scored gate,
  the prompt master gate, and the rest of the shared pool).

The programs copied: News (Bolt's program; BOLT.md at the repo root stands
first and is the profile of record), Publishing, Audience, Community and
Carousels (the Social Media Division), Front-End (the finish gate rides in
its copy), Automation (whole), Search (the SEO program), Research (Sophia's
program, the research ground), and Verification (the skills the checks run
on).

## How the cycle uses them

The timed code in `pipeline/` calls the skill texts by path, the same shape
`PICKS.md` already uses for `skills/seo.md`: the pick step applies the News
program and the Analyst's writing with the SEO skill; the publish gate and
the finish pass read the Front-End copy; the checks read the Verification
copy; the scout and research steps read the Research copy.

One plain note for a cold reader: the program definitions' Python imports
(`from gatezero.program_kit import ...`) belong to the house's runnable gate
package, which stays house-side. What stands copied here is each program's
complete text: its definition, its skills, and its tests, everything the
news cycle needs to run from this repo. The runnable pipeline is `pipeline/`
and `build/`, and they call these texts by path.
