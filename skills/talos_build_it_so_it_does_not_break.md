---
name: talos_build_it_so_it_does_not_break
description: This skill carries Talos's 34 coded build methods, M1 to M34, from his formation harvest sift: one sentence builds, helper steps, cost by action steps, templates as first drafts, run history, paper first design, one job per workflow, naming for the debugger, canvas notes, lean data, built in steps first, router tests, one job per branch, early guards, stable field filters, branches that cannot overlap with a catch all, shallow layered routers, input checks at the door, failure paths chosen in advance, handlers matched to the failure, the never skip fence, error route notices, forced error tests, three layer error handling, error plans tuned per system, zero count checks, writes safe to run twice, set against append audits, find or create guards, n8n dedupe, credential fences, real shape tests, on purpose logging, and batched calls. Internal house skill for the Automation and Business Systems desk.
include_in_prompt: true
---

# Build It So It Does Not Break

This skill is Talos's coded form of Skill 4 of his formation harvest sift of record.
Source sift: ~/workspace/research_notes/talos-harvest-2026-11-20/talos-sift-and-skill-spec-2026-11-20.md, Section 2, Skill 4; sources from Section 1, Clone 3.
Return: ~/workspace/research_notes/talos-harvest-2026-11-20/clone-3-nocode-build.md.
It codes 34 methods from Clone 3, M1 to M34, each once, in sift order, each with its test on its face.
Desk served: Build.

What it adds over the build of record: the build of record already holds the blueprint spine (trigger, steps, logic, data flow, expected output), a workflow design member with a per step failure table and a monitoring set, and two build guide members written for a non-engineer. The spine, the per step failure table, and the build guide members are overlap, and they are not restated here. Only the build craft enters: the delta the build does not state, one job per workflow with sub-workflows, naming for the debugger, the canvas note, guards early, branches that cannot overlap with a catch all, the five way failure path choice made in advance with the never skip fence on money and customer records, three layer error handling, the set against append audit, find or create, credential fences, and the zero count check.

## M1. Say the build in one sentence

Say every build as one trigger plus one or more actions, in one sentence, before opening the editor. The trigger is the event that starts the run. An action is a job the tool does next.
Source: Sift method C3 M1, Clone 3. Source: Zapier Help Center, "Zap workflows quick start guide".
Test: Read a build before the editor is opened. It is stated in one sentence as one trigger plus one or more actions.

## M2. Use the five helper steps

Use the five built in helper steps between trigger and actions: search, filter, formatter, delay, paths. A search step finds a record that already exists. A filter step lets the run go on only if a condition is true. A formatter step cleans up text or dates. A delay step waits. A paths step splits the run into branches.
Source: Sift method C3 M2, Clone 3. Source: Zapier Help Center, "Zap workflows quick start guide".
Test: Read a build. Where a helper job is needed, it uses one of the five built in helper steps, search, filter, formatter, delay, or paths, named as such.

## M3. Count the cost by action steps

Count the cost of a build by its action steps and state the per run task cost before go live. An early filter is both a correctness step and a cost step, because it stops paid actions from running on records nobody wants.
Source: Sift method C3 M3, Clone 3. Source: Zapier Help Center, "Zap workflows quick start guide".
Test: Read a build before go live. It states the per run task cost counted by action steps, and any early filter is counted as a cost step as well as a correctness step.

## M4. Start from a template only as a first draft

Start from a template only as a first draft frame, then rebuild it to the real process, its fields, and its failure paths. The template knows nothing about this business, its fields, or its failure paths.
Source: Sift method C3 M4, Clone 3. Source: Zapier Help Center, "Zap workflows quick start guide".
Test: Read a build that started from a template. It was rebuilt to the real process, its fields, and its failure paths, and no part stands as the template left it.

## M5. Read the run history as part of the build

Read the run history as part of the build, and end every build guide with where the run log lives and what a good run looks like in it. The log is the first place to check when a run does the wrong thing.
Source: Sift method C3 M5, Clone 3. Source: Zapier Help Center, "Zap workflows quick start guide".
Test: Read a build guide. It ends with where the run log lives and what a good run looks like in it.

## M6. Draw the build on paper first

Draw the branches, filters, and failure paths on paper before adding any modules. It is far cheaper to move a box on paper than to rewire a live build.
Source: Sift method C3 M6, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Check a build. Its branches, filters, and failure paths were drawn on paper before any modules were added.

## M7. One job per workflow, sub-workflows for repeats

Give each workflow one job that can be said in one sentence. Move repeated step sets into a sub-workflow, a smaller workflow that other workflows call, with named, typed inputs, so a caller that forgets a field fails at the door instead of failing steps later. This is also the build form of the shared steps rule: shared steps live in one shared place, never copied.
Source: Sift method C3 M7, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read a workflow. Its job can be said in one sentence, and any step set that repeats across workflows lives in one sub-workflow with named, typed inputs, not copied into each caller.

## M8. Name everything for the debugger

Name every node, module, router, and workflow for the person who will debug it at a bad moment. Name branches after the decision they make, not after the system they call.
Source: Sift method C3 M8, Clone 3. Sources: 2V Automation, "n8n Best Practices for Production (2026)"; Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read a workflow cold. Every node, module, router, workflow, and branch name tells the debugger what it does or what decision it makes, with no name that is only a tool word and a number.

## M9. Put a note on the canvas

Put a short note on the canvas of every workflow: what starts it, what it changes, who owns it, what to do when it fails.
Source: Sift method C3 M9, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Open a workflow. Its canvas note answers all four points: what starts it, what it changes, who owns it, and what to do when it fails.

## M10. Pass only the data each step needs

Pass only the data each step needs. Trim fields early and filter out items that will not be processed before the expensive steps.
Source: Sift method C3 M10, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read a build. Fields are trimmed early, items that will not be processed are filtered out before the expensive steps, and no step carries data it does not need.

## M11. Use built in steps first

Use built in steps first. Use a code step only when code is genuinely clearer than the built in steps.
Source: Sift method C3 M11, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read a build with a code step. The code step stands only where code is genuinely clearer, and every other job uses a built in step.

## M12. Decide router or separate workflow by test

Decide router or separate workflow with a stated test: same data source, shared steps, or one success or fail fate means a router. Different triggers, schedules, rate limits, owners, or change rhythms mean separate workflows.
Source: Sift method C3 M12, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read a split build. The router or separate workflow choice matches the stated test on its facts: source, shared steps, and fate on one side; triggers, schedules, rate limits, owners, and change rhythms on the other.

## M13. One clear job per branch

Give each branch one clear job. A branch that creates a record does not also send the alert and write the log.
Source: Sift method C3 M13, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read each branch of a build. Each branch does one clear job, and no branch creates a record and also sends the alert and writes the log.

## M14. Use filters as guards, placed early

Use filters as guards, placed early, so bad data is blocked at the door instead of failing deep in the build, where the error is harder to read.
Source: Sift method C3 M14, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read a build. Its guard filters stand early, near the start, and bad data is blocked there, not deep in the build.

## M15. Filter on stable fields, in full

Filter on stable fields and write comparisons out in full, explicit about empty and missing values. Use fields that are always present and well defined, not optional or free text fields.
Source: Sift method C3 M15, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read a build's filters. Each one filters on a stable field, each comparison is written out in full, and empty and missing values are handled in the open.

## M16. Branches that cannot overlap, plus a catch all

Make branch filters mutually exclusive, meaning only one branch can match a record, and add a final default branch that catches and logs anything no other branch matched.
Source: Sift method C3 M16, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Run records against a build's branch filters. Only one branch can match any one record, and a record that matches none lands on the final default branch, which catches and logs it.

## M17. Layer routers, keep nesting shallow

Layer routers when one router would have to answer two questions at once. Keep nesting to two or three levels, with a note on each router saying what it decides.
Source: Sift method C3 M17, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read a layered build. Each router answers one question, nesting stays at two or three levels, and each router carries a note saying what it decides.

## M18. Check the input at the door

Check the input at the door, right after the trigger: required fields present, email shaped like an email, amount a number above zero. For webhooks, send back a refusal code for bad input instead of a success code, so the sending system knows its data was refused.
Source: Sift method C3 M18, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Feed a build bad input at the door. The check right after the trigger catches missing required fields, a bad email shape, and a bad amount, and a webhook build sends back a refusal code, not a success code.

## M19. Decide the failure path in advance

For every step that can fail, decide the failure path in advance: skip, retry, fallback, keep what ran, or undo. Never leave the choice to the tool default.
Source: Sift method C3 M19, Clone 3. Source: Pravin Kumar, "How to design error routes in a Make scenario".
Test: Read a build. Every step that can fail names its failure path in advance, chosen from skip, retry, fallback, keep what ran, or undo, and no step is left to the tool default.

## M20. Match the handler to the kind of failure

Match the handler to the kind of failure: skip for one bad record in a low stakes list, retry for temporary problems, resume with a fallback value where one exists, commit where steps already done should stay, rollback where half done is worse than none.
Source: Sift method C3 M20, Clone 3. Source: Pravin Kumar, "How to design error routes in a Make scenario".
Test: Read a build's handlers against its failures. Each handler matches its kind: skip only for one bad record in a low stakes list, retry for temporary problems, resume where a fallback value exists, commit where done steps should stay, and rollback where half done is worse than none.

## M21. Never skip money, customer, or legal records

Never skip anything that touches money, customers, or legal records. For those, retry or stop the run.
Source: Sift method C3 M21, Clone 3. Source: Pravin Kumar, "How to design error routes in a Make scenario".
Test: Read a build that touches money, customers, or legal records. No step on those records uses skip; each one retries or stops the run.

## M22. Put a notice step on the error route

Put a notification step on the error route itself, before the handler, to a named person, with the scenario name, the failed module, the error message, and a link to the run. Log every time a fallback fires.
Source: Sift method C3 M22, Clone 3. Source: Pravin Kumar, "How to design error routes in a Make scenario".
Test: Set off a handled error in a copy. The notice goes out before the handler runs, to a named person, with the scenario name, the failed module, the error message, and a link to the run, and any fallback that fires is logged.

## M23. Force each error on purpose before go live

Force each error on purpose before go live, in a copy, never the live build, and write down what each error route is meant to do.
Source: Sift method C3 M23, Clone 3. Source: Pravin Kumar, "How to design error routes in a Make scenario".
Test: Read a build's pre launch record. Each error was forced on purpose in a copy, never the live build, and what each error route is meant to do is written down.

## M24. Handle errors in three layers

Handle errors in three layers: retry on fail for outside calls, an error output that sends bad items down a separate branch while good items keep moving, and one shared error workflow on every production build that alerts a person.
Source: Sift method C3 M24, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read a production build. All three layers stand: retry on fail for outside calls, an error output that sends bad items down a separate branch while good items keep moving, and one shared error workflow that alerts a person.

## M25. Tune the error plan per system

Tune the error strategy per system, not per habit: systems of record get fewer retries, more logging, and a bias to stop. Notification tools can be skipped after a brief retry. Rate limited services get longer, growing waits.
Source: Sift method C3 M25, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read a build's error plan by system. Systems of record get fewer retries, more logging, and a bias to stop; notification tools are skipped only after a brief retry; rate limited services get longer, growing waits.

## M26. Check counts where zero is wrong

Check counts where zero is wrong: after the step that fetches the work, fail the run on purpose if the count is zero, and reconcile once a day, what should have happened against what did.
Source: Sift method C3 M26, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Run a build where the fetch step returns zero and zero is wrong. The run fails on purpose with a clear message, and the daily reconcile compares what should have happened against what did.

## M27. Make every write safe to run twice

Design every write so running it twice gives the same result as running it once, because senders retry and the second run cannot be stopped, only made harmless.
Source: Sift method C3 M27, Clone 3. Source: Pravin Kumar, "What should you do when an automation runs twice?".
Test: Run a build's write steps twice on the same input. The result is the same as running them once, with no twin record, row, message, or charge.

## M28. Audit set against append actions

Audit any workflow by asking of each action: does it set a value, or does it append one. Put the duplicate protection on the appends: creating a record, adding a row, sending a message, charging a card.
Source: Sift method C3 M28, Clone 3. Source: Pravin Kumar, "What should you do when an automation runs twice?".
Test: Read a workflow audit. Each action is marked set or append, and every append, creating a record, adding a row, sending a message, or charging a card, carries duplicate protection.

## M29. Build a find or create guard

Where the tool gives no built in duplicate guard, build one: look up whether the record exists before creating it, matched on a field that is unique, always present, and never edited by a person.
Source: Sift method C3 M29, Clone 3. Source: Pravin Kumar, "What should you do when an automation runs twice?".
Test: Read a create step with no built in guard. It looks the record up before creating, matched on a field that is unique, always present, and never edited by a person, so the step acts as find or create.

## M30. Dedupe in n8n form before writes

In n8n form: dedupe before writes, prefer create or update (an upsert) over plain create, send a duplicate guard key built from the source event where the target accepts one, and match people on email or phone, never name alone.
Source: Sift method C3 M30, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read an n8n build. It dedupes before writes, prefers create or update over plain create, sends a guard key built from the source event where the target accepts one, and matches people on email or phone, never name alone.

## M31. Keep secrets in the credential store only

Keep secrets only in the tool credential store, give each credential the narrowest access the job needs, and keep test and production credentials apart.
Source: Sift method C3 M31, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read a build and its credentials. No secret stands pasted into a step or a field, each credential holds only the narrowest access its job needs, and test and production credentials are apart.

## M32. Test with real shapes of data

Test with real shapes of data: a duplicate, an empty field, very long text, an attachment, a second event for the same record. Build in a staging copy, promote to production, and name the version published.
Source: Sift method C3 M32, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read a build's test record. It covers a duplicate, an empty field, very long text, an attachment, and a second event for the same record, the work was done in a staging copy and promoted to production, and the version published is named.

## M33. Log on purpose and split grown workflows

Log on purpose, not everything: unexpected branches, validation failures, and every error that is not a passing glitch. Review filters on a set rhythm. Split any workflow that has grown to do everything for a whole area.
Source: Sift method C3 M33, Clone 3. Source: Framworq, "Make advanced scenarios with routers, filters and error handling".
Test: Read a build's logging and upkeep record. Unexpected branches, validation failures, and every error that is not a passing glitch are logged, filters are reviewed on a set rhythm, and any workflow that has grown to do everything for a whole area is split.

## M34. Batch high volume calls

For high volume steps, batch calls to outside services where bulk endpoints exist, loop in chunks, and wait briefly between chunks where call limits apply.
Source: Sift method C3 M34, Clone 3. Source: 2V Automation, "n8n Best Practices for Production (2026)".
Test: Read a high volume step. Calls are batched where bulk endpoints exist, items are looped in chunks, and a brief wait stands between chunks where call limits apply.

## Fences from the sift's leaves

Fence, L1, building a Zap from an AI description as the main build method: building a Zap from an AI description is left as the main build method. It is fine as a first sketch only. As a main method it skips the map, the field checks, and the failure path decisions the desk is paid to make. Source of the fence: sift Section 4, Clone 3, L1.
Fence, L2, plain "Continue" on error in n8n with no handling: plain "Continue" on error in n8n, carrying on past a failed node with no handling, is left. It is how silent failures are born. Use the error output, or stop. Source of the fence: sift Section 4, Clone 3, L2.
Fence, L3, deep router nesting beyond three levels: deep router nesting beyond three levels, to model every case in one scenario, is left. Nobody can trace one run through it. Split the scenario instead. Source of the fence: sift Section 4, Clone 3, L3.
Fence, L4, skip as a general purpose error handler: skip as a general purpose error handler is left. Skip survives only inside M19 and M20's five way choice, for low stakes work where losing the record is truly acceptable, always with a log or an alert attached. Source of the fence: sift Section 4, Clone 3, L4.
Fence, L5, trying to stop duplicate runs at the source as the main duplicate strategy: trying to stop duplicate runs at the source as the main duplicate strategy is left. Most retries come from layers the builder does not own. The taken rule makes every write safe to repeat. Source of the fence: sift Section 4, Clone 3, L5.
