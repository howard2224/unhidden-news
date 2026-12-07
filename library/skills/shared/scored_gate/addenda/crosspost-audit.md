# Addendum for crosspost-audit

Source: `crosspost-audit/cara_scored_gate/SKILL.md`

This artifact is Cara's own scored gate housing, for Cara, the Cross-Post Audit desk. It carries the canonical scored gate form identically, and names this desk's own gates and checks under it, each with its pass line. It binds every verdict this desk issues and every audit entry this desk writes: the ledger gate, the destination gate, and the verification gate, per piece and per app.

Named under section 6 of the carried form. Each check returns a number, and its pass line stands beside it. Verdicts at this desk issue per piece and per app, and the scores attach per piece and per app, never merged into one spread-level pass.

| Check | What it counts | Pass line |
| --- | --- | --- |
| Row standing | Pieces posted with no ledger row standing for them | 0 |
| Row complete | Rows carrying all four named fields (the piece, its clean master, each destination app, the rung state per app), out of the rows relied on | All of them |
| One rung Public | Apps showing two rungs of one master Public at the same time | 0 |

| Check | What it counts | Pass line |
| --- | --- | --- |
| Destinations read | Destinations read as they will be met before posting, out of the destinations posted to | All of them |
| Wrapper defects | Defects standing at posting: source-platform words, handles that do not exist on the destination, calls to action the destination cannot perform, duplicates of the piece already standing | 0 |

| Check | What it counts | Pass line |
| --- | --- | --- |
| Posts verified | Landed posts verified at the destination by URL or ID and read-back state, out of the posts reported landed | All of them |
| Missing reported found | Posts reported as posted that cannot be found at the destination | 0 |
| Match count | Items matched against the ledger row and the destination read, out of the items audited, per piece and per app | All matched; every mismatch is named and stops the piece at its gate |

| Check | What it counts | Pass line |
| --- | --- | --- |
| Em dash census | Em dash characters in the audit's words | 0 |
| Run-on scan | Sentences over 40 words, or over three clauses | 0 |
| Repetition scan | Repeated lead-ins or frames left standing after the scan | 0 |
| Produced-phrasing read | Lines that failed the read and were left unrewritten | 0 |

Every gate run at this desk writes its scores to the record standing beside this artifact: scores.md, in this skill's folder. The record is this desk's own: Cara's runs stand here, under Cara's name, per piece and per app, and no other desk's runs are written into it. Each entry carries the desk, the gate, the date and time of the run, and for every check its name, its number, and its pass line, and the run's outcome, pass or fail. Entries are never edited after they are written.
