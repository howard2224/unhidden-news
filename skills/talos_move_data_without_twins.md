---
name: talos_move_data_without_twins
description: This skill carries Talos's 29 coded data integration take entries, M1 to M29, from his formation harvest sift: the ownership table at field level, the shared shape and its counting rule, field by field mapping, the ID mapping table, layered matching and tested merge rules, hub and spoke sync with owner wins, origin tags, sync and conflict logs, and safe bulk merges. Internal house skill for the Automation and Business Systems desk.
include_in_prompt: true
---

# Move Data Between Apps Without Making Twins

This skill is Talos's coded form of Skill 8 of his formation harvest sift of record.
Source sift: ~/workspace/research_notes/talos-harvest-2026-11-20/talos-sift-and-skill-spec-2026-11-20.md, Section 2, Skill 8; sources from Section 1, Clone 8.
Return: ~/workspace/research_notes/talos-harvest-2026-11-20/clone-8-data-integration.md.
It codes 29 take entries from Clone 8, made of 28 full takes plus the counting rule taken from Method 9, each once, in the sift's order, each with its test on its face.
Desk served: Design, the data and integration planner.
What it adds over the build of record: the build of record already holds one data and integration planner member, with field mapping between apps, transforms, the duplicate and error points and their handling, and a named owning system for each record. That member is the overlap, and its four parts are not re-entered here. Only the depth enters: ownership at field level with the human rules and a named steward beside the table, the ID mapping table, layered matching with thresholds tested on a hand checked sample, field by field merge survival, merge by remapping, origin tags to stop sync loops, owner wins written per field, the counting rule that keeps a shared shape out of small setups, and the sync and conflict logs with checkpoints.

## M1. Write the ownership table before any sync

Write an ownership table before any sync is built. Each kind of record, and the fields people argue about, gets one named home system. That home is the only place the field may be created or changed, every other system holds a read only copy, and when two systems disagree the owner wins.
Source: Clone 8, Method 1, Samioda.
Test: Pick a record kind. An ownership table written before the sync was built names one home system for it and for its argued about fields, other systems hold read only copies, and a past clash was settled by the owner winning.

## M2. Own at the level of the field

Own at the level of the field, not just the whole record. The table lists entity, field, owner, which way the sync flows, and what happens when values clash.
Source: Clone 8, Method 2, Samioda.
Test: Read the ownership table. Rows run field by field, and each row names the entity, the field, the owner, the sync direction, and the clash rule.

## M3. Pick the owner by where the work happens

Pick the owner by data area, using where the work really happens: product and prices to the system that runs the product list, relationship notes to the CRM, orders and shipping to the system that fulfils them.
Source: Clone 8, Method 3, CluedIn.
Test: Check three areas in the table. Product and prices sit with the product list system, relationship notes with the CRM, and orders and shipping with the fulfilment system, matching where each kind of work is done.

## M4. Write the human rules beside the table

Write down the human rules beside the table: who may approve a change in each area, when a non owner may override, what counts as an exception, who settles a dispute, and a named data steward per area.
Source: Clone 8, Method 4, CluedIn.
Test: Read the table's human rules. They name who approves changes per area, when a non owner may override, what counts as an exception, who settles a dispute, and a data steward per area.

## M5. Fix errors at the home system

Fix errors at the home system, never at the copy, and let the sync carry the fix out.
Source: Clone 8, Method 5, CluedIn.
Test: Pick a recent data error. The fix was made in the home system named in the table, not in a copy, and the sync carried the fixed value to the copies.

## M6. Use one shared shape in the middle

Use one shared shape in the middle, a canonical model, meaning one plain shared format per record kind that belongs to no app, so each app translates into it and out of it once. This rule is subject to the counting rule in M9.
Source: Clone 8, Method 6, OrderFactory.
Test: Pick a record kind that moves between apps. One shared format for it belongs to no app, and each app translates into it and out of it once, with no pair by pair formats in use.

## M7. Keep the shared shape small, neutral, and owned

Keep the shared shape small, neutral, and owned: only the fields that truly need to move, in neutral words, with one named owner for changes and changes versioned.
Source: Clone 8, Method 7, OrderFactory.
Test: Read the shared shape. It holds only fields that truly need to move, in neutral words, names one owner for changes, and its changes carry version marks.

## M8. Keep translation at the edges

Keep translation at the edges, never inside the main logic, so when a vendor changes its format only its translator changes.
Source: Clone 8, Method 8, OrderFactory.
Test: Check a recent vendor format change, or trace one app's odd field names. The odd names stay inside that app's translator, the main logic holds none of them, and only the translator changed.

## M9. Count the real pairs before paying for a shared shape

Count the real pairs before paying for a shared shape. A shared shape only saves work when the app pairs that truly swap data outnumber the translators. At two or three apps, direct mapping is the same cost or cheaper. Only this counting rule is taken from Method 9; the shared shape itself for small setups is left, and that left half also stands as a fence below.
Source: Clone 8, Method 9, partial take, OrderFactory.
Test: Pick a setup where a shared shape was proposed. The real pairs that truly swap data were counted first and compared with the translator count, and at two or three apps direct mapping was used instead.

## M10. Write the mapping down field by field

Write the mapping down field by field, with the change rules: splits, joins, and what happens when one system has many sites and the other has one account. If a mapping is not written down, treat it as if it does not exist.
Source: Clone 8, Method 10, CluedIn.
Test: Pick a pair of systems. A written field by field mapping covers it, with splits, joins, and the many sites to one account case stated, and no step relies on an unwritten mapping.

## M11. Put each app's quirks inside its mapping, once

Put each app's quirks inside its mapping, once, so every reader downstream sees values the same way. No reader downstream should have to guess how one app writes a value.
Source: Clone 8, Method 11, OrderFactory.
Test: Pick an app with a known quirk in how it writes a value. The quirk is handled once, inside that app's mapping, and downstream readers all see the value in the same form with no guessing.

## M12. Keep a mapping table of IDs across systems

Keep a mapping table of IDs across systems: one shared ID per real record, with its ID in each app. Every sync looks in the table before creating, and updates instead of making a twin.
Source: Clone 8, Method 12, Samioda.
Test: Pick a real record. The mapping table holds one shared ID for it and its ID in each app, and a recent sync looked in the table first and updated rather than creating a second copy.

## M13. Match in layers

Match in layers: exact keys first (email, tax ID, an ID from another system), then near matches, each layer with its own confidence level, and low confidence matches go to a human.
Source: Clone 8, Method 13, Revring.
Test: Run or read a matching pass. Exact keys were tried first, near matches after, each layer carries its own confidence level, and low confidence matches went to a human instead of merging on their own.

## M14. Clean the values before comparing them

Clean the values before comparing them, for comparison only: spaces and dashes out of phone numbers, nicknames lined up, company suffixes dropped. The stored value is not changed.
Source: Clone 8, Method 14, Revring.
Test: Check a matched pair whose raw values were written in different forms. The cleaning was applied for the comparison only, and the stored values still stand as they were.

## M15. Combine signals instead of trusting one field

Combine signals instead of trusting one field: email plus company domain, or name plus phone, together.
Source: Clone 8, Method 15, Revring.
Test: Pick a recent match decision. It rests on combined signals, such as email plus company domain or name plus phone, and no record was matched on one field alone.

## M16. Test the matching rules on a hand checked sample

Test the matching rules on a known hand checked sample of records before they touch live data, and set the auto merge threshold from the test, not by feel. The sample size the source used is a source setting, listed in the sources file, not a house fact.
Source: Clone 8, Method 16, Revring.
Test: Read the matching rule record. The rules ran on a hand checked sample before touching live data, and the auto merge threshold is written down as set from that test.

## M17. Decide field by field which value survives a merge

Decide field by field which value survives a merge, and join values like notes, phone numbers, and tags instead of overwriting, so no history is lost.
Source: Clone 8, Method 17, Revring.
Test: Read a recent merge. The surviving value was picked field by field, and notes, phone numbers, and tags were joined rather than overwritten, with no history lost.

## M18. Merge parents before children, and reattach everything

Merge parents before children, and reattach everything: accounts first, then their contacts, then check that deals, tickets, and activity history actually moved.
Source: Clone 8, Method 18, Revring.
Test: Read a recent account merge. The accounts merged before their contacts, and deals, tickets, and activity history are checked as moved to the surviving record, with nothing left pointing at a dead record.

## M19. Merge by remapping, not by deleting

Merge by remapping, not by deleting: point every app ID at the surviving shared ID, move the linked records, and mark the losing record as merged, kept for the audit trail.
Source: Clone 8, Method 19, Samioda.
Test: Read a recent merge. Every app ID now points at the surviving shared ID, the linked records moved, and the losing record stands marked as merged and kept, not hard deleted.

## M20. Stop duplicates at the door

Stop duplicates at the door: forms check for a twin at submit, integrations look up before creating, key fields carry a must be unique rule, and a regular scan runs for twins that slipped through.
Source: Clone 8, Method 20, Revring and Samioda.
Test: Check each place a record can be born. Forms check at submit, integrations look up before creating, key fields carry a must be unique rule, and the regular twin scan is on record as run.

## M21. Route sync through a hub and spoke shape

Route sync through a hub and spoke shape, the shared middle layer, not everyone syncing with everyone.
Source: Clone 8, Method 21, Samioda.
Test: Draw or read the sync routes. Changes pass through the shared middle layer, and no app syncs straight to every other app.

## M22. Owner wins, written per field

Owner wins, written per field, instead of last write wins. Beside it: prefer a filled value over an empty one, lock identity fields once verified, and send high risk fields to a human review queue.
Source: Clone 8, Method 22, Samioda.
Test: Pick a recent clash. The owner system's value won under a rule written per field, filled beat empty where that rule applied, verified identity fields stayed locked, and any high risk field went to the human review queue.

## M23. Make every sync step safe to run twice

Make every sync step safe to run twice: look up the mapping table before creating, update instead of creating, keep the event ID and ignore a repeat of it, and stamp each run with a key built from system, record type, record ID, and source update time.
Source: Clone 8, Method 23, Samioda.
Test: Run one sync step twice, or read a repeated run in the log. The second run updated instead of creating, a repeated event ID was ignored, and the run carries a key built from system, record type, record ID, and source update time.

## M24. Tag every change with where it came from

Tag every change with where it came from: source system, source event ID, and the sync run that carried it, so your own echo can be told apart from a real new edit.
Source: Clone 8, Method 24, Samioda.
Test: Pick a synced change. It carries its source system, source event ID, and sync run ID, and a change written by the sync itself is marked so it is not processed again as a new edit.

## M25. Default to one way sync

Default to one way sync, from owner to copies. Allow two way only for fields two systems truly both edit, and only with the clash rule written down first.
Source: Clone 8, Method 25, CluedIn.
Test: Read the sync list. Flows run one way from owner to copies by default, and every two way field has both systems truly editing it and its clash rule written down before the two way sync was set up.

## M26. Clean before you sync, and profile both systems first

Clean before you sync, and profile both systems first: duplicates, missing required fields, mismatched formats, clashing IDs, stale records. Align formats, codes, and key IDs before connecting.
Source: Clone 8, Method 26, CluedIn.
Test: Read the record of a recent connection. Both systems were profiled first for duplicates, missing required fields, mismatched formats, clashing IDs, and stale records, and formats, codes, and key IDs were aligned before the sync was connected.

## M27. Keep logs that can answer what happened

Keep logs that can answer what happened: a sync log for every run, a conflict log for every clash (which field, which system won, which lost, and why), and checkpoints so a failed run can be replayed from the right place.
Source: Clone 8, Method 27, Samioda.
Test: Pick a past run and a past clash. The sync log covers the run, the conflict log names the field, the winning system, the losing system, and why, and a checkpoint shows where a failed run would replay from.

## M28. Watch a few simple numbers after go live

Watch a few simple numbers after go live: duplicate rate, how complete records are, how fresh they are, how often syncs fail. Review them on a set rhythm with the data stewards, and test the big real journeys end to end.
Source: Clone 8, Method 28, CluedIn.
Test: Read the latest review. Duplicate rate, record completeness, freshness, and sync failure rate are all shown, the review happened on its set rhythm with the data stewards, and the big real journeys were tested end to end.

## M29. Work in a sandbox with a backup before any bulk merge

Work in a sandbox with a backup before any bulk merge: full backup, the whole merge run in a test copy, a human checks a sample, losing records kept for a set keeping period, and a permanent log of every merge and who approved it. The keeping period the source used is a source setting, listed in the sources file, not a house fact.
Source: Clone 8, Method 29, Revring.
Test: Read a recent bulk merge record. A full backup was taken first, the whole merge ran in a test copy, a human checked a sample, losing records are kept for the set keeping period, and a permanent log names every merge and who approved it.

## Fences from the sift's leaves

Fence, blanket last write wins across systems: never settle a clash across systems by newest edit wins. The newest edit is not the most correct edit, and clocks in different apps mean different things. Owner wins, written per field, stands in M22 against it. Source of the fence: Clone 8 leave list, item 1.
Fence, mesh sync: never let every app sync straight to every other app. It creates loops and clashes nobody can trace or own. Hub and spoke stands in M21 against it. Source of the fence: Clone 8 leave list, item 2.
Fence, matching on email alone: never match records on email alone. People change emails and share domains. Layered matching with combined signals stands in M13 and M15 against it. Source of the fence: Clone 8 leave list, item 3.
Fence, one blanket merge rule: never run one blanket merge rule, such as most recent wins everything. It silently throws away the best values in the older record. Field by field survival stands in M17 against it. Source of the fence: Clone 8 leave list, item 4.
Fence, hard deleting losing records: never hard delete the losing record in a merge. It destroys the audit trail and makes a bad merge impossible to undo. Merge by remapping stands in M19 against it. Source of the fence: Clone 8 leave list, item 5.
Fence, a shared shape for a two or three app setup: never build a canonical model, one shared shape in the middle, for a two or three app setup. The translator count math says it costs more than direct mapping at that size. This is the left half of Method 9; its counting rule is taken in M9. Source of the fence: Clone 8 leave list, item 6.
Fence, two way sync before the rules exist: never set up two way sync before ownership and clash rules exist. Without a written winner, the sync corrupts data on its own schedule. The written rules in M1, M2, and M25 stand against it. Source of the fence: Clone 8 leave list, item 7.
