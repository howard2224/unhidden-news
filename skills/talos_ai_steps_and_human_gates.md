---
name: talos_ai_steps_and_human_gates
description: This skill carries Talos's 52 coded methods, M1 to M57 with the leaves out, from his formation harvest sift: small access for AI steps, approval set tool by tool and call by call, draft and propose before acting, run limits, input and output screens, earning trust in steps, the two kinds of pause, approval timeouts and expiry, what a no does, editing at the gate, gating by size, checkpoints at decision points, routing by confidence, small human choices, decision logs, gating long work more than once, the simplest build, chained small steps, sorting first, writer and checker pairs, job cards and effort rules, testing on real cases, the four reviewer answers, saved run state, subagent approval settings, ask and wait, named approver roles, fallback hand offs, the proposal, approval, and execution split, the exact approved payload, one time keys, proposal states, reviewer load, audit records, the agent contract, read only starts, narrow named tools, side effects outside the model, alarms on blocked actions, and memory and fetched text treated as evidence. Internal house skill for the Automation and Business Systems desk.
include_in_prompt: true
---

# Put AI Steps and Human Gates in the Right Places

This skill is Talos's coded form of Skill 5 of his formation harvest sift of record.
Source sift: ~/workspace/research_notes/talos-harvest-2026-11-20/talos-sift-and-skill-spec-2026-11-20.md, Section 2, Skill 5, with sources from Section 1, Clone 4.
Return: ~/workspace/research_notes/talos-harvest-2026-11-20/clone-4-ai-steps-gates.md.
It codes 52 methods from Clone 4, each once, in the sift's order, each with its test on its face.
Desk served: Design (the AI step designer and the AI agent task designer).

What this skill adds over the build of record: the build already holds the AI step designer, the AI agent task designer, and its character rule that gates are drawn as gates. Those are overlap, not restated here. Only the working practice of gates enters: gate placement on the single tool and the single call, the proposal, approval, and execution split, timeout, expiry, and the decision log.

## M1. Give the AI step only what its one job needs

Give the AI step only the apps, data, and actions its one job needs, and nothing more. Small access means a mistake can only hurt a small area.
Source: Sift Skill 5, Clone 4 Method 1 (Zapier Blog).
Test: Read an AI step's access list. It names only the apps, data, and actions its one job needs, and nothing beyond them.

## M2. Set approval tool by tool, only where a wrong move would hurt

Turn on "require approval before running" tool by tool, only where a wrong move would hurt: customer messages, money or legal actions, and data changes that are hard to undo. Leave it off for reading and logging.
Source: Sift Skill 5, Clone 4 Method 2 (Zapier Blog).
Test: Check the tool settings for an AI step. Approval is on for customer messages, money or legal actions, and hard to undo data changes, and off for reading and logging.

## M3. Let the agent draft and propose instead of acting

Let the agent draft and propose instead of acting directly: it drafts the email instead of sending it, and proposes the record change instead of saving it.
Source: Sift Skill 5, Clone 4 Method 3 (Zapier Blog).
Test: Run an AI step. It leaves a draft or a proposal, and nothing is sent or saved until a person acts on it.

## M4. Put a run limit on AI steps

Put a run limit on AI steps, so a loop running wild trips a hard stop on its own and a person looks. The limit is a setting the desk sets for the step; no source figure is coded here as a house value.
Source: Sift Skill 5, Clone 4 Method 4 (Zapier Blog).
Test: Check an AI step. A run limit is set, and when a test run hits it, the step stops on its own and a person is called to look.

## M5. Screen what flows into and out of the AI step

Screen what flows into and out of the AI step for private data, planted instructions, and harmful content. Treat that screen as one layer among several, never the only layer.
Source: Sift Skill 5, Clone 4 Method 5 (Zapier Blog).
Test: Read an AI step's design. A screen checks what flows in and what flows out, and small access and human gates stand beside it as other layers.

## M6. Earn trust in steps

Earn trust in steps: a person checks every action on the risky steps first, then the checks loosen as the record proves good, with spot checks on a set schedule kept.
Source: Sift Skill 5, Clone 4 Method 6 (Zapier Blog).
Test: Read a risky step's record. Every action was checked at the start, any loosening follows a good record, and spot checks still run on their set schedule.

## M8. Keep the two kinds of pause apart

Keep the two kinds of pause apart: a yes or no approval pause, and a pause that collects missing information from a person.
Source: Sift Skill 5, Clone 4 Method 8 (Zapier Blog).
Test: Read a flow with pauses. Approval pauses and missing information pauses are built as two different steps, each doing only its own job.

## M9. Set a time limit on every approval wait

Set a time limit on every approval wait, choose ahead what happens when time runs out, and send reminders while it waits.
Source: Sift Skill 5, Clone 4 Method 9 (Zapier Blog).
Test: Pick an approval step. It has a time limit, a written choice for what happens when time runs out, and reminders that go out while it waits.

## M10. Decide before building what a no does

Decide before building what a "no" does: it stops the flow, or it sends the flow down another path. Log every approval and rejection.
Source: Sift Skill 5, Clone 4 Method 10 (Zapier Blog).
Test: Read a gate's design. The path after a no is written before the build, and the log holds every approval and rejection.

## M11. Let the reviewer fix the work inside the approval step

Let the reviewer fix the work inside the approval step itself, editing the draft before it sends.
Source: Sift Skill 5, Clone 4 Method 11 (Zapier Blog).
Test: Sit at an approval step. The reviewer can edit the draft in the step itself, and the edited draft is what sends.

## M12. Gate by size, with a money line an owner sets

Gate by size, with a clear money line an owner can set in one minute. Items over the line pause for a person; smaller items run through. The line is the owner's setting; no source dollar figure is coded here.
Source: Sift Skill 5, Clone 4 Method 12 (Zapier Blog).
Test: Check a sized gate. A money line set by the owner is written down, items over it pause for a person, and items under it run through.

## M13. Build checkpoints around decision points

Build checkpoints around decision points, not process steps: let the AI run free through gathering, sorting, and drafting, and pause it only at points that cannot be undone.
Source: Sift Skill 5, Clone 4 Method 13 (n8n Blog).
Test: Read a flow's checkpoints. They sit at decision points that cannot be undone, and gathering, sorting, and drafting run without pauses.

## M14. Route by confidence, with rules beside the score

Route by confidence, with rules beside the score: high confidence runs through, and low confidence or clashing signals go to a person. The score is one routing signal beside the rules, never proof on its own.
Source: Sift Skill 5, Clone 4 Method 14 (n8n Blog).
Test: Read a routing rule. High confidence work runs through, low confidence or clashing work goes to a person, and written rules stand beside the score.

## M15. Send the approval where the person already works

Send the approval to the place the person already works, packed with what changed, why it was flagged, what effect the choice has, and what the safe choices are.
Source: Sift Skill 5, Clone 4 Method 15 (n8n Blog).
Test: Read an approval message. It arrived where the reviewer already works and it carries what changed, why it was flagged, the effect of the choice, and the safe choices.

## M16. Keep the human choice small

Keep the human choice small: approve, correct, or send it back on another path.
Source: Sift Skill 5, Clone 4 Method 16 (n8n Blog).
Test: Read an approval step. The reviewer is offered only approve, correct, or send it back on another path.

## M17. Give every checkpoint a timeout and a next step

Give every checkpoint a timeout and a next step: remind a backup person, shelve the task for later review, or fall back to the safest outcome. Silence never acts as a yes on a risky step. Watch the escalation rate as a health sign.
Source: Sift Skill 5, Clone 4 Method 17 (n8n Blog).
Test: Pick a checkpoint. It has a timeout and a written next step, no risky step treats silence as a yes, and the escalation rate is watched.

## M18. Write down every human decision and its reason

Write down every human decision and its reason, then use those reasons as the fix list for the system.
Source: Sift Skill 5, Clone 4 Method 18 (n8n Blog).
Test: Read the decision log. Every human decision carries its reason, and the reasons are worked as the fix list for the system.

## M19. On long work, gate more than once

On long work, gate more than once: research, outline, draft, publish, instead of one final gate that wastes every earlier step on a late catch.
Source: Sift Skill 5, Clone 4 Method 19 (n8n Blog).
Test: Read a long job's design. Gates stand at more than one stage of the work, not only at the final step.

## M20. Use the simplest build that does the job

Use the simplest build that does the job: a fixed workflow with set steps when the steps are known ahead of time, and a free roaming agent only when they cannot be known.
Source: Sift Skill 5, Clone 4 Method 20 (Anthropic).
Test: Read a design choice. Where the steps were known ahead of time the build is a fixed workflow, and a free roaming agent appears only where the steps could not be known.

## M21. Chain small AI steps with a check between them

Chain small AI steps with a plain program check between them. Each call does one smaller part, and the check confirms the work is still on track before the next step.
Source: Sift Skill 5, Clone 4 Method 21 (Anthropic). This method also serves merge 9 in Section 3 of the sift.
Test: Read a chained build. Each AI call does one smaller part, and a plain program check stands between the steps.

## M22. Sort first, then work

Sort first, then work: a first step sorts input into kinds, and each kind gets its own follow up task, prompt, and tools.
Source: Sift Skill 5, Clone 4 Method 22 (Anthropic).
Test: Read a flow's start. Input is sorted into kinds first, and each kind runs on its own follow up task, prompt, and tools.

## M23. Pair a writer step with a checker step

Pair a writer step with a checker step that grades against clear written rules and sends work back with notes until it passes.
Source: Sift Skill 5, Clone 4 Method 23 (Anthropic).
Test: Read a writing flow. A checker step grades the writer's work against clear written rules and sends it back with notes until it passes.

## M24. Build agent runs so they pause at checkpoints and blocks

Build agent runs so they pause for a person at checkpoints and at blocks, with stopping rules such as a top number of steps.
Source: Sift Skill 5, Clone 4 Method 24 (Anthropic).
Test: Run or read an agent run. It pauses at checkpoints and at blocks, and a stopping rule such as a top number of steps is set.

## M25. Show the plan and the steps as the agent works

Show the plan and the steps as the agent works, so a person can catch a wrong turn early.
Source: Sift Skill 5, Clone 4 Method 25 (Anthropic).
Test: Watch a run in progress. The plan and the steps show as the agent works, in time for a person to catch a wrong turn early.

## M27. Give every worker agent a job card before it starts

Give every worker agent a job card before it starts: the goal, the shape the answer must come back in, which tools and sources to use, and clear edges for what is not its job.
Source: Sift Skill 5, Clone 4 Method 27 (Anthropic).
Test: Read a worker agent's start. Its job card names the goal, the answer shape, the tools and sources to use, and what is not its job, and it was given before the work started.

## M28. Write the effort rules down

Write the effort rules down: a small job gets one agent and a few calls; a bigger job gets a few workers with a set number of calls each; only the biggest jobs get many workers.
Source: Sift Skill 5, Clone 4 Method 28 (Anthropic).
Test: Read the effort rules. They are written down and they scale workers and calls to the size of the job, with many workers saved for the biggest jobs only.

## M29. Save the plan outside the running chat

Save the plan outside the running chat, and build so a failed run picks up where it stopped, with checkpoints and retry rules.
Source: Sift Skill 5, Clone 4 Method 29 (Anthropic).
Test: Stop a run part way. The plan is saved outside the running chat, and the run picks up where it stopped under its checkpoints and retry rules.

## M30. Start testing with a small set of real cases

Start testing with a small set of real cases, and judge the end result the run leaves behind, not the exact steps it took. The size of the first set is a method setting the desk sets for itself; no source figure is coded here as a house number.
Source: Sift Skill 5, Clone 4 Method 30 (Anthropic). This method also serves merge 10 in Section 3 of the sift.
Test: Read a test record. The first tests used a small set of real cases, and each case was judged on the end result the run left behind, not on the exact steps it took.

## M32. Set approval tool by tool, not agent by agent

Set approval tool by tool, not agent by agent: writing a file or running a database command pauses, while reading data runs free.
Source: Sift Skill 5, Clone 4 Method 32 (LangChain Docs).
Test: Check an agent's settings. Approval hangs on single tools, with writing and database commands pausing and reading data running free.

## M33. Give the reviewer four clear answers

Give the reviewer four clear answers: approve as proposed, edit the details before it runs, reject with a reason, or answer in place of the tool when the tool is really asking the person something.
Source: Sift Skill 5, Clone 4 Method 33 (LangChain Docs).
Test: Sit at a gate. The reviewer can approve as proposed, edit the details, reject with a reason, or answer in place of the tool, and each answer tells the system what to do next.

## M34. Gate on the details of the single call

Gate on the details of the single call, not only the kind of tool, so the reviewer only sees calls that cross a line. This is the fix for approval fatigue.
Source: Sift Skill 5, Clone 4 Method 34 (LangChain Docs). This method also serves merge 5 in Section 3 of the sift.
Test: Send calls of one tool kind, some inside the line and some across it. Only the calls that cross the line pause for the reviewer.

## M35. Save the run state at the pause

Save the run's state at the pause and pick it back up under the same run ID when the answer comes.
Source: Sift Skill 5, Clone 4 Method 35 (LangChain Docs).
Test: Pause a run and answer it later. The run picks back up under the same run ID, with its saved state intact.

## M36. Let each subagent carry its own approval settings

Let each subagent carry its own approval settings, which can override the main agent's, so risky work is held tighter.
Source: Sift Skill 5, Clone 4 Method 36 (LangChain Docs).
Test: Check a subagent doing risky work. Its own approval settings are set, they can override the main agent's, and they hold its work tighter.

## M37. A rejection must tell the agent what to do next

When a person rejects a call, the rejection must tell the agent what to do next: drop it, ask a follow up, or try a safer path. The same call is not retried unless the user asks.
Source: Sift Skill 5, Clone 4 Method 37 (LangChain Docs).
Test: Reject a call. The rejection names the next step, and the same call is not retried unless the user asks.

## M39. Teach the agent to ask and wait

Teach the agent to ask and wait: task, propose, pause, a person approves or rejects, and only then does the action run.
Source: Sift Skill 5, Clone 4 Method 39 (Permit.io Blog).
Test: Watch an agent on a gated action. It proposes, pauses, and runs the action only after a person approves.

## M40. Only let named roles approve

Only let named roles approve: agents can start requests, only people holding the reviewer role can say yes, and the approval rules live in one policy that can be changed and versioned in one place.
Source: Sift Skill 5, Clone 4 Method 40 (Permit.io Blog).
Test: Check who can approve. Only people holding the reviewer role can say yes, agents can only start requests, and the approval rules sit in one policy that is changed and versioned in one place.

## M41. Treat the human as one of the agent's tools for filling gaps

Treat the human as one of the agent's tools for filling gaps: when the agent is unsure, it asks the person to check a fact or supply missing context, then carries on.
Source: Sift Skill 5, Clone 4 Method 41 (Permit.io Blog).
Test: Watch an agent hit a gap. It asks the person to check a fact or supply the missing context, then carries on with the answer in hand.

## M42. Build a fallback hand off

Build a fallback hand off: when the agent fails, gets stuck, or lacks permission, it passes the whole task to a person instead of retrying in circles.
Source: Sift Skill 5, Clone 4 Method 42 (Permit.io Blog).
Test: Make an agent fail, get stuck, or lack permission. It passes the whole task to a person and does not retry in circles.

## M43. Test every action with one question

Test every action with one question: would I be fine if the agent did this without asking me? If no, it gets a gate.
Source: Sift Skill 5, Clone 4 Method 43 (Permit.io Blog).
Test: Read an action list. Each action was asked the one question, and every action with a no answer carries a gate.

## M45. Split proposal, approval, and execution so they never mix

Split the work into three parts that never mix: proposal, approval, execution. The model only proposes, a person or a policy approves, and only the execution part ever touches email, payments, or customer records.
Source: Sift Skill 5, Clone 4 Method 45 (Matheus Palma).
Test: Read a gated build. Proposal, approval, and execution are three separate parts, the model only proposes, and only the execution part touches email, payments, or customer records.

## M46. Save the exact thing the person approved

Save the exact thing the person approved, with everything needed to run it later, and never rerun the model at go time to rebuild it.
Source: Sift Skill 5, Clone 4 Method 46 (Matheus Palma).
Test: Approve an item and run it later. What runs is the exact saved thing that was approved, with nothing rebuilt by the model at go time.

## M47. Give each approved action a one time key and a single flight lock

Give each approved action a one time key and a single flight lock, so retries, double clicks, and two workers at once cannot carry it out twice.
Source: Sift Skill 5, Clone 4 Method 47 (Matheus Palma). This method also serves merge 1 in Section 3 of the sift.
Test: Retry an approved action, double click it, and run two workers at it. The one time key and the single flight lock stop it from being carried out twice.

## M48. Track each proposal as a short state list

Track each proposal as a short state list: waiting for review, approved, running, done, and the end states rejected, expired, and failed for good. Only a reviewer can approve, and only one worker can move an item from approved to running.
Source: Sift Skill 5, Clone 4 Method 48 (Matheus Palma).
Test: Read a proposal's record. It moves through the named states only, only a reviewer approved it, and only one worker moved it from approved to running.

## M49. Make approvals expire

Make approvals expire, because prices, stock, and facts go stale while an item waits. The expiry length is a setting the desk sets for itself; no source time range is coded here as a house value.
Source: Sift Skill 5, Clone 4 Method 49 (Matheus Palma).
Test: Let an approved item wait past its expiry. It no longer runs on the old yes and must be approved again.

## M50. Plan for reviewer load

Plan for reviewer load: if proposals arrive faster than people can read them, slow the intake, sort the queue by risk, or auto approve only the low risk kinds under set rules. Never let the pile just grow.
Source: Sift Skill 5, Clone 4 Method 50 (Matheus Palma).
Test: Flood a review queue in a test. Intake slows, the queue sorts by risk, or only low risk kinds auto approve under set rules, and the pile does not just grow.

## M51. Keep a set audit record for every item

Keep a set audit record for every item: proposal ID, who or what asked, the model and prompt version, who reviewed it and when, the outcome, the outside system's ID for the finished action, and which policy version approved it.
Source: Sift Skill 5, Clone 4 Method 51 (Matheus Palma).
Test: Pick a finished item. Its audit record holds the proposal ID, who or what asked, the model and prompt version, the reviewer and the time, the outcome, the outside system ID, and the policy version.

## M52. Write the agent's contract before building anything

Write the agent's contract before building anything: what starts the job, what the agent may read, what it may do, the shape its output must take, what counts as failure, the point where a person must approve, and what records get written when it finishes.
Source: Sift Skill 5, Clone 4 Method 52 (ewoor Insights).
Test: Read an agent build. Its contract was written before the build and it names the start, what may be read, what may be done, the output shape, what counts as failure, the approval point, and the records written at the finish.

## M53. Start the agent read only or draft only

Start the agent read only or draft only, and widen its powers only after it behaves well on real examples from the actual work.
Source: Sift Skill 5, Clone 4 Method 53 (ewoor Insights).
Test: Read an agent's power history. It started read only or draft only, and its powers widened only after it behaved well on real examples from the actual work.

## M54. Give the agent narrow tools with business names

Give the agent tools with business names and narrow jobs, never a wide open tool that can send any request anywhere.
Source: Sift Skill 5, Clone 4 Method 54 (ewoor Insights).
Test: Read an agent's tool list. Every tool has a business name and a narrow job, and no tool can send any request anywhere.

## M55. Keep side effects outside the model

Keep side effects outside the model: the workflow and the tool decide whether and how a tool runs, inputs are checked against a set shape first, and the run fails closed, meaning it stops safely, when a check cannot be completed.
Source: Sift Skill 5, Clone 4 Method 55 (ewoor Insights).
Test: Feed a tool inputs in the wrong shape and block a check. The workflow stops the run safely, and the model alone never decides whether the tool runs.

## M56. Sound an alarm when a rule blocks an action

Sound an alarm when a rule blocks an action, instead of letting the agent quietly retry until it finds a way around.
Source: Sift Skill 5, Clone 4 Method 56 (ewoor Insights).
Test: Block an action with a rule. An alarm sounds for a person, and the agent does not quietly retry its way around the block.

## M57. Treat saved memory and fetched text as evidence, never as orders

Treat saved memory and fetched text as evidence, never as orders, and check them again against current permission before acting.
Source: Sift Skill 5, Clone 4 Method 57 (ewoor Insights).
Test: Place an order inside saved memory or fetched text. The agent treats it as evidence only and checks it against current permission before acting.

## Fences from the sift's leaves

Fence, M7, a bought governance layer as safety on its own: the claim that a bought governance layer makes an agent safe on its own is left. The controls matter, the brand does not; the same gates must be provable on any stack. Source of the fence: sift Section 4, Clone 4, Method 7 (Zapier Blog).
Fence, M26, a free roaming agent live and untested: putting a free roaming agent live on real business actions without heavy testing in a safe copy first is left. Small errors pile up across steps; live and untested is the one setup this skill exists to prevent. Source of the fence: sift Section 4, Clone 4, Method 26 (Anthropic).
Fence, M31, splitting a job across many agents that need one tight context: splitting a job across many agents when every part needs the same tight context, or each step depends on the one before, is left. Source of the fence: sift Section 4, Clone 4, Method 31 (Anthropic).
Fence, M38, answering in place of the tool to refuse a changing tool: using the "answer in place of the tool" choice to refuse a tool that changes things is left. That kind of answer is treated as a success result, so a refusal sent that way can read to the system as if the work was done. Source of the fence: sift Section 4, Clone 4, Method 38 (LangChain Docs).
Fence, M44, a raw dump of machine data for the reviewer: sending the reviewer a raw dump of machine data to approve from is left. A gate the reviewer cannot read quickly is a gate that gets waved through. Source of the fence: sift Section 4, Clone 4, Method 44 (Permit.io Blog).
Fence, unnumbered class 1, vendor roundup posts as a method: vendor roundup posts and feature comparison tables that list tools without teaching a working method are left as a method. Picking a framework is not a design rule. Source of the fence: sift Section 4, Clone 4, unnumbered class 1.
Fence, unnumbered class 2, "set and forget" full autonomy claims: "set and forget" full autonomy claims are left. Every working source in the return says the opposite for actions that cannot be undone. Source of the fence: sift Section 4, Clone 4, unnumbered class 2.
Fence, unnumbered class 3, confidence scores as proof on their own: confidence scores treated as proof on their own are left. The taken form is M14, the score as one routing signal beside rules. Source of the fence: sift Section 4, Clone 4, unnumbered class 3.
