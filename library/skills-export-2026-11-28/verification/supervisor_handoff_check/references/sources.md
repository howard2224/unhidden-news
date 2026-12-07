# Sources for the Supervisor: The Hand-off Check at the Haiku Bar skill

Coded 2026-12-04 by a coding lane from the owner's rule of that day: every plan, note and hand-off must be easy enough for a Haiku-level model to do alone without mistakes, with the exact repo and file paths, numbered one-action steps, what done looks like, what to do if a step fails, and who takes it next; every step names its proof; a missing value is written BLOCKED, never invented; and these are checks in the Verification program, not only a document.

- The format check is the code in `gatezero/handoff_check.py`; its tests are `gatezero/tests/test_handoff_check.py`.
- The cold run, the proof-per-step rule and the BLOCKED rule are the plan's checks V12, V13 and V14, carried here as the Verification program's own instructions.
