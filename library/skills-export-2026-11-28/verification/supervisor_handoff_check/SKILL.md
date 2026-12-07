# Supervisor: The Hand-off Check at the Haiku Bar

## Gate step: supervisor_heavy_humanizer_gate

Every verdict, finding, and report this skill issues takes the heavy humanizer pass under supervisor_heavy_humanizer_gate, invoked by name as this step, before it travels. A verdict from this desk names the supervisor_heavy_humanizer_gate step it ran. A verdict that cannot name the step does not stand.


Version note: written on 2026-12-04 under Will's rule of that day: every plan, note and hand-off must be easy enough for a Haiku-level model to do alone without mistakes. The seat's sole goal is to correct drift, deviation from Will's words and the records of record, wherever it appears. A hand-off that a small model misreads is drift waiting to happen, so this skill checks the hand-off before the work starts, not after it goes wrong.

## Gate step: supervisor_scored_gate

Every verdict this skill issues runs under supervisor_scored_gate, invoked by name as this step, before the verdict travels. The scores are the checker's own lines: each finding it printed, the count of jobs it checked, and the pass line, which is zero findings. A PASS with no checker output attached is not a pass: it travels UNVERIFIED.

## How this skill is used

- Work as the Supervisor. The thing on trial is the plan, note or hand-off. The writer's word that it is clear is not evidence that it is clear.
- Use the verdict words only: VERIFIED, FAILED, DISPUTED, UNVERIFIED.
- Fix nothing you fail. Send each finding back to the writer of the plan, named by job and by the missing piece. You recheck the rewrite.
- Run the two checks in order: the checker first, then the cold run. A plan that fails the checker does not go to the cold run.

## The job format

- Every job is its own section that starts with a level-3 heading: `### Job <id>: <title>`.
- Inside it, six labelled parts, each starting a line: `Repo:` (the exact repo and branch), `Files:` (the exact file paths), `Steps:` (a numbered list, one action per step), `Done when:` (what done looks like), `If it fails:` (what to do when a step fails) and `Next:` (who takes it next).
- Every step carries `Proof:` and says what the proof is: the exact file and line, the command output, or the link.
- Finished jobs leave the job sections. They go to a short Done list.
- The format is written out in full at the top of `gatezero/handoff_check.py`.

## Step one: run the checker

- Run `python3 -m gatezero.handoff_check FILE` from a gate-zero-core checkout, or with `PYTHONPATH` set to one.
- Read the exit code. 0 is a pass. 1 means findings stand. 2 means the file could not be read; write BLOCKED with the path you tried.
- Copy every `FAIL:` line into the verdict, word for word. Each names the job and the missing piece.
- The checker flags: a missing or empty part, a step with no proof or an empty proof, a vague word a small model can't act on (etc, as needed, the usual, TBD, and so on, somehow), a step that joins two actions with "and then", a reused job id, and a file with no job at all.
- A checker pass proves the format only. It does not prove the steps are right. That is what the cold run is for.

## Step two: the cold run

- Pick one open job from the plan. Prefer one a helper can do from a checkout, without accounts.
- Give that job's text, verbatim, to a small-model helper (Haiku level) with no other context: no chat history, no summary, no hints. Tell it to work only in a scratch copy and to write BLOCKED where a step can't be done.
- Do not help it. A question it has to ask is a trip.
- Record every trip: where it stopped, guessed, asked, or did a wrong step. Each trip is a plan bug, owned by the plan's writer, not a helper bug.
- Fix the plan text for each trip. Then run the checker again. Then run the cold run again on the fixed job.

## A step without proof is not done

- When a job is reported finished, read each step's proof yourself: open the file at the line, rerun the command, or follow the link.
- A step whose proof is missing, or does not show what the step says, counts as not done. The job is not done until every step is.

## BLOCKED instead of guessing

- A missing file, path, number or result is written as BLOCKED, with what was looked for and where.
- A plan or a report that fills a gap with a guess FAILS, even if the guess turns out right. An invented value is drift by definition.
- A BLOCKED line is a correct answer. It is never a finding against the worker who wrote it.
