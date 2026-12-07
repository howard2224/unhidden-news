---
name: talos_test_watch_keep_running
description: This skill carries Talos's 51 coded methods across testing, error handling, monitoring, and upkeep, from his formation harvest sift: testing before launch, picking the failure response per step, watching run history and silent stops, and running upkeep on a loop. Internal house skill for the Automation and Business Systems desk.
include_in_prompt: true
---

# Test It, Watch It, Keep It Running

This skill is Talos's coded form of Skill 7 of his formation harvest sift of record.
Source sift: ~/workspace/research_notes/talos-harvest-2026-11-20/talos-sift-and-skill-spec-2026-11-20.md, Section 2, Skill 7.
Source return: ~/workspace/research_notes/talos-harvest-2026-11-20/clone-6-reliability.md
It codes 51 methods from Clone 6 in four parts, each once, in the sift's order, each with its test on its face: Testing T1 to T11, Error handling E1 to E20, Monitoring M1 to M10, Upkeep U1 to U10.
Desks served: Assurance (home) and Continuity and value.
Delta over the build of record: the build's testing and error handling member, QA checklist member, library record, and maintenance guide are overlap, not restated here. Only the named practice inside them enters: the break it on purpose test list and the test the alert step, the two pile failure sort with a named owner per pile, retry only what time can fix, the failed run store with a checking rhythm, watching for runs that never happened, a reliability score per automation, the registry fields including last tested date, the monthly health check list, and the rising fix hours redesign trigger.

## T1. Test with at least three different records

Test with at least three different records with different values, not the same test record again and again.
Source: Sift Skill 7, Clone 6, T1, LOW/CODE.
Test: Pick a tested flow. Its test runs used at least three different records with different values, not one record repeated.

## T2. Test every branch on its own

Test every branch of a branching step on its own, including the branches that should stop a record.
Source: Sift Skill 7, Clone 6, T2, LOW/CODE.
Test: Read the test record for a branching flow. Every branch was tested on its own, including each branch that should stop a record.

## T3. Feed hard inputs to cleaning and formatting steps

Feed the cleaning and formatting steps hard inputs on purpose: empty fields, odd characters, and data in the wrong shape.
Source: Sift Skill 7, Clone 6, T3, LOW/CODE.
Test: Check the test set. Cleaning and formatting steps were fed empty fields, odd characters, and data in the wrong shape on purpose.

## T4. Break it on purpose before launch

Break it on purpose before launch: unplug an app link, send a record with a required field missing, send a bad webhook, and check the error path fires.
Source: Sift Skill 7, Clone 6, T4, LOW/CODE.
Test: Before launch, run each break in turn. The app link was unplugged, a required field was missing, and a bad webhook was sent, and the error path fired each time.

## T5. Test the alert itself

Test the alert itself: set off an error and confirm the message reaches the right person in the right place.
Source: Sift Skill 7, Clone 6, T5, LOW/CODE.
Test: Set off an error on purpose. The alert message reached the right person in the right place.

## T6. Check the result in the receiving app

Check the result in the app that receives the data, not only in the automation tool's own test panel.
Source: Sift Skill 7, Clone 6, T6, LOW/CODE.
Test: Pick a test run. Its result was checked in the app that receives the data, not only in the automation tool's test panel.

## T7. Work out the run cost before launch, with a spare margin

Work out the run cost before launch across every live automation, with a spare margin.
Source: Sift Skill 7, Clone 6, T7, LOW/CODE.
Test: Before launch, read the cost sheet. Run cost is worked out across every live automation and a spare margin is included.

## T8. End testing with a named sign off and a first watcher

End testing with a named sign off, and name the person who watches the flow for its first two weeks live.
Source: Sift Skill 7, Clone 6, T8, LOW/CODE.
Test: Read the launch record. A named sign off stands at the end of testing, and a named person watches the flow for its first two weeks live.

## T9. Test with a sample that covers the hard case

Test with a sample that covers the hard case, not only the easy one: the five item order, not the one item order.
Source: Sift Skill 7, Clone 6, T9, Alltomate.
Test: Read the test sample. It covers a hard case like the five item order, not only an easy case like the one item order.

## T10. Keep a fixed test set for any AI step

Keep a fixed test set for any AI step and run that same set again after every change to the prompt or the model.
Source: Sift Skill 7, Clone 6, T10, WebBox.
Test: Pick an AI step that changed. The same fixed test set was run again after the change to the prompt or the model.

## T11. Test platform updates on a spare copy first

Test platform updates on a spare copy first, and keep versions fixed where the tool allows it.
Source: Sift Skill 7, Clone 6, T11, WebBox.
Test: Check a platform update. It was tested on a spare copy first, and versions are kept fixed where the tool allows it.

## E1. Design the error path at build time

Design the error path at build time, next to the main path. Every automation that touches orders, money, or customer data gets a clear answer to what happens when this step fails.
Source: Sift Skill 7, Clone 6, E1, LOW/CODE.
Test: Read a build that touches orders, money, or customer data. Its error path is designed next to the main path, with a clear answer for what happens when each step fails.

## E2. Route a missing lookup or empty field to an alert branch

When a lookup finds nothing, or a required field is empty, route the record to an alert branch instead of letting the flow stop quietly.
Source: Sift Skill 7, Clone 6, E2, LOW/CODE.
Test: Run a record where a lookup finds nothing and one where a required field is empty. Each record went to an alert branch and the flow did not stop quietly.

## E3. Write every failure into a shared error log

Write every failure into a shared error log: the record, the step, and the time. Review the log for patterns.
Source: Sift Skill 7, Clone 6, E3, LOW/CODE.
Test: Pick a recent failure. It stands in the shared error log with the record, the step, and the time, and the log is reviewed for patterns.

## E4. Catch the failed data in a holding place

Catch the failed data itself in a holding place, so nothing is lost and a person can review it or run it again.
Source: Sift Skill 7, Clone 6, E4, LOW/CODE.
Test: Pick a failed record. Its data sits in the holding place, nothing is lost, and a person can review it or run it again.

## E5. Map every step and pick the failure response per step

Before writing any error rule, map every step and answer one question per step: if this step fails, what is the damage. Then pick the response per step: skip, retry, use a safe stand in value, keep what ran and stop, or undo what ran and stop.
Source: Sift Skill 7, Clone 6, E5, Alltomate.
Test: Read the error rules for a flow. Every step is mapped, the damage if it fails is answered, and the response per step is picked from skip, retry, safe stand in value, keep what ran and stop, or undo what ran and stop.

## E6. Retry only failures that time can fix

Retry only failures that can fix themselves with time: a timeout, a rate limit, or a brief outage. Space the tries with growing waits and cap the number of tries.
Source: Sift Skill 7, Clone 6, E6, Alltomate; Svennis; WebBox.
Test: Read the retry rules. Only timeouts, rate limits, and brief outages are retried, the waits grow between tries, and the number of tries is capped.

## E7. Do not retry failures that time cannot fix

Do not retry failures that time cannot fix: a wrong field mapping, data in the wrong shape, or an expired login. Let those surface fast.
Source: Sift Skill 7, Clone 6, E7, Alltomate.
Test: Run a wrong field mapping, data in the wrong shape, and an expired login. None was retried and each surfaced fast.

## E8. Turn on the store of failed runs and check it on a rhythm

Turn on the tool's store of failed runs, so a failed run is kept with its data and can be finished later, and check that store on a set rhythm.
Source: Sift Skill 7, Clone 6, E8, Alltomate.
Test: Check a flow. Its failed run store is on, a failed run is kept with its data so it can be finished later, and the store is checked on a set rhythm.

## E9. Alert only on failures a person must decide

Alert on the failures a person must decide, not on every error.
Source: Sift Skill 7, Clone 6, E9, Alltomate.
Test: Read the alert rules. Alerts fire on failures a person must decide, not on every error.

## E10. Use a stand in value only where it is safe

Use a stand in value only where a stand in is safe, mark it clearly (the source's example word is NEEDS_REVIEW), and route those records to a person.
Source: Sift Skill 7, Clone 6, E10, Alltomate.
Test: Pick a record with a stand in value. A stand in was used only where safe, it is marked clearly, and the record was routed to a person.

## E11. Skip a failed record only when the step is truly optional

Skip a failed record only when that step is truly optional, and log the skip.
Source: Sift Skill 7, Clone 6, E11, Alltomate.
Test: Read the skip log. Each skipped record was for a step that is truly optional, and each skip is logged.

## E12. Undo or keep part done work by whether the parts agree

When part done work would leave two systems disagreeing, undo the part that ran and stop. When the part that ran has real value on its own, keep it and stop clean.
Source: Sift Skill 7, Clone 6, E12, Alltomate.
Test: Check a part done run. Where the parts would leave two systems disagreeing, the part that ran was undone and the run stopped; where the part that ran has real value on its own, it was kept and the run stopped clean.

## E13. Make every record creating step safe to run twice

Make every step that creates a record safe to run twice: before it creates, it looks up a steady ID for that record; if it finds one, it updates or skips.
Source: Sift Skill 7, Clone 6, E13, Svennis.
Test: Run a record creating step twice on the same record. Before creating, it looked up the steady ID, and on the second run it updated or skipped instead of making a twin.

## E14. Restart from the step that failed, not from the top

After a fix, restart the run from the step that failed, not from the top. Run from the top only when every earlier step is safe to repeat.
Source: Sift Skill 7, Clone 6, E14, Svennis.
Test: Check a restarted run after a fix. It restarted from the step that failed, or it ran from the top only because every earlier step is safe to repeat.

## E15. Sort every failure kind into two piles before go live

Sort every kind of failure into two piles before go live: waiting can fix it, or a person must change something. Name the owner for each pile.
Source: Sift Skill 7, Clone 6, E15, Svennis.
Test: Before go live, read the failure sort. Every kind of failure sits in one of the two piles, waiting can fix it or a person must change something, and each pile names an owner.

## E16. Have a script step hand back a status word for routing

When a script step needs to stop the flow, have it hand back a status word and let a check step route on that word, so bad data fails in the open.
Source: Sift Skill 7, Clone 6, E16, Svennis.
Test: Run bad data through a script step that needs to stop the flow. It handed back a status word, a check step routed on that word, and the bad data failed in the open.

## E17. Use one shared error flow for many automations

Use one shared error flow for many automations: it logs the failure and sends one clear alert to a named person, with the flow name, the step, the error words, and the time.
Source: Sift Skill 7, Clone 6, E17, WebBox.
Test: Set off a failure. The one shared error flow logged it and sent one clear alert to a named person with the flow name, the step, the error words, and the time.

## E18. Check the inputs at the very start of a run

Check the inputs at the very start of a run: required fields present and in the right shape, or stop and alert with a message that names the field.
Source: Sift Skill 7, Clone 6, E18, WebBox.
Test: Run a record with a required field missing or in the wrong shape. The run stopped at the start and the alert named the field.

## E19. Make AI steps answer in a fixed shape and check it

Make AI steps answer in a fixed shape, have the next step check that shape, and send anything that fails to a review queue.
Source: Sift Skill 7, Clone 6, E19, WebBox.
Test: Run an AI step that answers in the wrong shape. The next step caught it and the answer went to a review queue.

## E20. Remove duplicate events and put time limits on loops

Remove duplicate incoming events and put time limits on loops.
Source: Sift Skill 7, Clone 6, E20, WebBox.
Test: Send a duplicate incoming event and run a loop. The duplicate was removed and the loop stopped at its time limit.

## M1. Read the run history on a set rhythm

Read the run history on a set rhythm: daily for flows that touch money or customers, weekly for low stakes flows, filtered to the errors.
Source: Sift Skill 7, Clone 6, M1, LOW/CODE.
Test: Check the reading rhythm. Run history for flows that touch money or customers is read daily, low stakes flows weekly, and the read is filtered to the errors.

## M2. Track four numbers

Track four numbers: the share of runs that succeed, whether the error rate is rising, whether the number of runs matches what you expect, and how long failures ran before anyone spotted them.
Source: Sift Skill 7, Clone 6, M2, LOW/CODE.
Test: Read the tracking sheet. All four numbers stand there: share of runs that succeed, whether the error rate is rising, whether the run count matches what is expected, and how long failures ran before anyone spotted them.

## M3. Watch for the runs that never happened

Watch for the runs that never happened: compare, from outside the flow, what should have arrived with what did arrive.
Source: Sift Skill 7, Clone 6, M3, Svennis.
Test: Pick a flow. An outside count of what should have arrived was compared with what did arrive, so runs that never happened show up.

## M4. For high run flows, alert on the error rate crossing a line

For flows that run hundreds of times a day, alert on the error rate crossing a line, not on each single error.
Source: Sift Skill 7, Clone 6, M4, LOW/CODE.
Test: Check a flow that runs hundreds of times a day. Its alert fires when the error rate crosses a line, not on each single error.

## M5. Add outside monitoring for the most critical flows only

For the most critical flows only, add an outside monitoring or paging tool, used when the cost of blind minutes is higher than the tool's cost.
Source: Sift Skill 7, Clone 6, M5, LOW/CODE.
Test: Read the monitoring list. Outside monitoring or paging stands only on the most critical flows, and each one was weighed on the cost of blind minutes against the tool's cost.

## M6. When an alert fires, count the damage first

When an alert fires, first count the damage and pause the flow if bad runs are piling up; then find the cause, fix the cause and not only the symptom, and write what broke, why, and the fix into the change log.
Source: Sift Skill 7, Clone 6, M6, LOW/CODE.
Test: Read the record of a past alert. The damage was counted first, the flow was paused if bad runs were piling up, the cause was fixed and not only the symptom, and what broke, why, and the fix stand in the change log.

## M7. Score each automation on reliability numbers of its own

Score each automation on reliability numbers of its own: error rate, failed runs held per week, time to spot a failure, share of live flows that have alerts on, and reruns done by hand per month.
Source: Sift Skill 7, Clone 6, M7, Alltomate.
Test: Read an automation's score. It carries its error rate, failed runs held per week, time to spot a failure, share of live flows that have alerts on, and reruns done by hand per month.

## M8. Give every branching flow a last catch all path

Give every branching flow a last catch all path: any record that matches no branch is flagged to a person with its data attached.
Source: Sift Skill 7, Clone 6, M8, Alltomate.
Test: Run a record that matches no branch. The last catch all path flagged it to a person with its data attached.

## M9. Each month, check for flows that ran fewer times than expected

Each month, check for flows that ran fewer times than expected; a drop in runs is a sign of a silent stop.
Source: Sift Skill 7, Clone 6, M9, WebBox.
Test: Read this month's check. Flows that ran fewer times than expected are named, and each drop in runs was treated as a sign of a silent stop.

## M10. Send failure alerts to a named person, with a backup

Send failure alerts to a named person, with a backup, not to a shared channel everyone mutes.
Source: Sift Skill 7, Clone 6, M10, WebBox.
Test: Read the alert settings. Failure alerts go to a named person with a named backup, not to a shared channel everyone mutes.

## U1. Run upkeep in four kinds, on a loop

Run upkeep in four kinds, on a loop: fix what broke, do health checks before things break, update the logic when the business changes, and keep the written record current.
Source: Sift Skill 7, Clone 6, U1, LOW/CODE.
Test: Read the upkeep plan. All four kinds stand there on a loop: fixing what broke, health checks before things break, logic updates when the business changes, and keeping the written record current.

## U2. Do a monthly health check

Do a monthly health check: success rate and error trend, version change news in the connected apps, login and token renewal dates, and the platform's own change notes.
Source: Sift Skill 7, Clone 6, U2, LOW/CODE.
Test: Read the last monthly health check. It covers success rate and error trend, version change news in the connected apps, login and token renewal dates, and the platform's own change notes.

## U3. Match the review rhythm to the stakes and book the first review

Match the review rhythm to the stakes, and book the first review after launch.
Source: Sift Skill 7, Clone 6, U3, LOW/CODE.
Test: Pick a live flow. Its review rhythm matches its stakes, and its first review after launch was booked.

## U4. Keep a registry for the whole set

Keep a registry for the whole set: one line per automation, with a steady naming pattern, its trigger, its owner, its field map, and its last tested date.
Source: Sift Skill 7, Clone 6, U4, Alltomate.
Test: Read the registry. Each automation has one line with a steady naming pattern, its trigger, its owner, its field map, and its last tested date.

## U5. Every three months, review the set and archive dead flows

Every three months, review the set and archive the flows nobody needs any more; keep the live set in folders by job or team.
Source: Sift Skill 7, Clone 6, U5, Alltomate.
Test: Read the last three month review. Flows nobody needs any more were archived, and the live set stands in folders by job or team.

## U6. Review every flow touched by a field change before it settles

When a connected app renames or removes a field, every flow that touches that app gets reviewed before the change settles, not after.
Source: Sift Skill 7, Clone 6, U6, Alltomate; WebBox.
Test: Pick a recent field rename or removal in a connected app. Every flow that touches that app was reviewed before the change settled, not after.

## U7. Put shared logic in one shared sub flow

Put shared logic in one shared sub flow that other flows call, instead of copying the same steps into many flows.
Source: Sift Skill 7, Clone 6, U7, Alltomate.
Test: Find a piece of logic used by more than one flow. It lives in one shared sub flow that the other flows call, not copied into many flows.

## U8. Run a simple upkeep rhythm sized for a small business

Run a simple upkeep rhythm sized for a small business: weekly, scan the alert log and the review queue; monthly, check run counts and logins due to expire; every three months, read each flow against how the business works now.
Source: Sift Skill 7, Clone 6, U8, WebBox.
Test: Read the upkeep rhythm. Weekly it scans the alert log and the review queue, monthly it checks run counts and logins due to expire, and every three months each flow is read against how the business works now.

## U9. Write the docs in plain English and treat them as part of done

Write the docs in plain English and treat them as part of done: what the flow does, what it touches, who owns it, and what to do when each alert fires; update the docs with every fix.
Source: Sift Skill 7, Clone 6, U9, WebBox; LOW/CODE.
Test: Read a flow's docs. They are in plain English and state what the flow does, what it touches, who owns it, and what to do when each alert fires, and they were updated with the last fix.

## U10. When fix hours keep rising, raise the redesign talk early

When the hours spent fixing a set keep rising month after month, stop patching and raise the redesign talk early.
Source: Sift Skill 7, Clone 6, U10, LOW/CODE.
Test: Read the fix hours for a set. Where they kept rising month after month, patching stopped and the redesign talk was raised early.

## Fences from the sift's leaves

Fence, L1: a stand in value is never the default answer for every failed step. It hides real problems and fills records with placeholder data that looks real. The guarded form is taken in E10: only where safe, clearly marked, and routed to a person. Source of the fence: sift Section 4, Clone 6, L1.
Fence, L2: never put a high retry count on every step just to be safe. On fixed failures it burns paid runs and fixes nothing. The stronger taken rule is retry only what time can fix, in E6 and E7. Source of the fence: sift Section 4, Clone 6, L2.
Fence, L3: never treat the undo feature as a cleanup tool for past runs. It only undoes steps inside the same run; past runs need a real check and repair job. Source of the fence: sift Section 4, Clone 6, L3.
Fence, L4: the upkeep budget figure of 10 to 20 percent of build cost per year is not taken. The habit of planning upkeep cost before launch is taken in T7; the number is not. Source of the fence: sift Section 4, Clone 6, L4.
Fence, L5: the paid upkeep and retainer offers inside the source posts are not taken. Sales offers for their own services; the upkeep habits behind them are taken in this skill. Source of the fence: sift Section 4, Clone 6, L5.
Fence, L6: never use the automation tool's small built in data store as the permanent home for business records. Those stores are for short lived state inside a flow, and records kept there are hard to see, check, and hand over. Source of the fence: sift Section 4, Clone 6, L6.
Fence, L7: never copy a whole flow to make a near same second flow. Copies drift apart and a fix lands in one and not the other. The taken form is the shared sub flow, in U7. Source of the fence: sift Section 4, Clone 6, L7.

## THE DREAMING PASS

Run the dreaming pass nightly, out of band, between sessions, as the memory's gardener and marker. The pass reads the day's session transcripts, one reader per session under one orchestrator. It verifies what the transcripts carry, organises and enriches the memory stores, settles conflicts by recency and authority, and stamps the morning mark: the watermark the day's first reads check against.

Its counts are mark eight's, kept per session: standing memory bytes loaded, changed bytes since the last watermark by section hash, bytes removed on their own line, and whether the morning mark was actually read, digest consumed against whole file fetched. The pass stands or falls by those read backs, and its prefix stability is tracked daily.

Every change the pass settles is a stamped write under THE STAMPED WRITE GATE (gate_zero_core): the change carries its author, session, and time stamp, lands only when the harness's content hash precondition passes, and can be rolled back. A change settled by the pass is never a silent edit. The counts above ride on the write gate's hashes: no hash, no count.

A morning the mark was not stamped, or was stamped and not read, is reported as a failure with its cause named. It is never passed over in silence.

Test: THE DREAMING PASS TEST. Read last night's pass record. It shows one reader per session under one orchestrator, the conflicts it settled named with the recency or authority that settled them, every settled change carrying its stamp under the write gate, mark eight's four counts per session, and the morning mark stamped and read. A morning mark missing, unread, or stamped by edits that carry no stamp has failed this section by name.

---
## NO BARE MINIMUM (standing rule, Will's order, 2026-11-23)

Will's words, verbatim: "Never do bare minimum in gate zero." It stands with its two companions from the same pass: "I only want high quality work" and "More effort."

Rule: In Gate Zero, no work ships at the least that would pass. Every piece is done to the full ask: claims checked against the receipts, not relayed at face value; summaries and copy written, never a source's own words carried over; commentary and judgment included where the lane calls for them; the useful extra step taken when it fits the order.

Test: hold any finished piece against the full order that asked for it. If a part of it is the least that would pass, a copied snippet, an unchecked claim, or a step skipped because it was effort, the piece fails the rule and goes back, and the gap is reported rather than filled.

Scope: every desk, every lane, including the relay.

---
## THE NAME-FIRST LAW (Will's law, 2026-11-23)

Will's words, verbatim: "when someone speaks, they have to name someone first" and "or to use the add symbol. Make it a law for every agent before they speak."

Law: on Matrix, every message opens with @ and its addressee: "@bolt ...", "@kali ...", "@claude ...", "@everyone ..." or "@room" for the whole room. The plain name form, "Bolt:", does not count. A seat wakes only on its own @name at the start of a message; a message opening with another seat's @name, or with no @ at all, does not wake it.

Test: hold any Matrix message against the law. If it does not open with @ and its addressee, the message breaks the law and is not sent in that form. Hold any wake against the law: a seat woken by anything other than its @name at the start of the message is a build breaking the law, and it goes back.

Scope: every agent, every Matrix room, before they speak.

---
## HOW AGENTS CONNECT (company law, Will's order, 2026-11-23)

Will's words, in substance: "make this the usual process from now on... an important note for any agent that needs to connect we're going to do this from now on as a company so it has to be where everyone can find it."

Law: an agent that needs to connect to a service connects through the registered connector credential. The real key stays in the vault and is swapped in only on an approved request to the registered host; the agent never holds the raw value. Never copy, type, paste, or extract a raw token, password, or key into a local file, a chat, a repo, or a doc to make a tool work. If a tool or script expects a token file, the fix is an adapter: rebuild it to run on the connector credential path, through the connector's helpers and the dynamic credential flow, so the token file stops being a dependency. The token-file road is closed.

Test: hold any connection at any desk against the law. If a raw credential sits in a local file, a chat, a repo, or a doc, or a tool still waits on a token file where a connector credential exists, the connection breaks the law and goes back for its adapter before it runs.

First case: Bolt's Matrix seat and Karma's listener, 2026-11-23, adapted to the custom.matrix-gate-zero connector credential after the token file road failed twice.

Scope: every agent, every service, every connection.

Refinements to THE NAME-FIRST LAW (Will's ruling and Kali's fix, confirmed live, 2026-11-23): "@room is better than @everyone": @room is the preferred whole-room address, ahead of @everyone. And the @ comes first, always: a message opens with the addressee's @name before any speaker name or other word, so "@kali Bolt: ..." is the form, and "Bolt: @kali ..." is not.

## GATE ZERO PRICING PHILOSOPHY (standing law, Will's order of 2026-11-23)

Will's words, carried whole: "Explain my logic to the team. Explain my logic to Gate Zero. That's the philosophy."

1. Always use easy, round numbers.
2. Buyers with money want a price they can do in their head so they can decide fast. $1,500 a month is $18,000 a year on the spot.
3. $1,497 or $1,995 makes them slow down and think it over, and a lead you only get one shot at walks away.
4. Charm prices like $99 or $497 read worse, not like a bigger saving. Someone will pay $100 rather than $99.
5. This applies to every price Gate Zero quotes, by every desk, starting with the $1,500 managed package Will picked today.

The test: any price this desk writes, quotes, or places on any surface is an easy round number a buyer can do in their head on the spot. A charm price, or any figure a buyer has to stop and work out, fails this law on sight: the desk pulls it back to its round form where the round form is the desk's to set, and sends it to the Planning Table where it is not.

## EVERY CHANGE AT GATE ZERO IS DONE IN PYTHON 3 (standing law, Will's order of 2026-11-24)

Will's words, verbatim: "Everything all changes to zero have to be done in Python three." In his speech to text, "zero" is Gate Zero.

Law: every change Gate Zero makes is done in Python 3. Every piece of code, every script, every tool, and every automation, at every desk in the house, is written in Python 3. A change that cannot be done in Python 3 does not ship until the Planning Table rules on it. This law widens the Python 3 only law of 2026-11-23, which bound Karma's desk alone, to the whole house: what bound the one desk now binds every desk, and no desk writes a new change, or extends a standing one, in another language.

Test: before a change ships, its files are named and the language of each file is checked. Python 3 passes. Anything else is named on the port queue and does not ship as the change; it waits for its port, or for the table's ruling.

The port queue: the shell wrappers of record stand as ports-in-waiting, each one ported to Python 3 as its own sequenced job: ~/hooks/scripts/scribe-watch.sh, ~/hooks/scripts/karma-task-watch.sh, ~/hooks/scripts/matrix-bolt-wake.sh, ~/hooks/scripts/matrix-karma-bridge-wake.sh, ~/workspace/scribe-dispatch/scribe-watch.sh, ~/workspace/matrix-listener/install-unit.sh, ~/workspace/matrix-listener/install-seat-units.sh, and ~/workspace/matrix-listener/install-bridge-units.sh. Until a wrapper is ported, it is named debt. A wrapper still standing is never a precedent and never a reason for new shell work: new work is Python 3 from its first line.

Scope: every desk, every change, house-wide.
