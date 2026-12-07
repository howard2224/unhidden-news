# Sources

Sift file: ~/workspace/research_notes/talos-harvest-2026-11-20/talos-sift-and-skill-spec-2026-11-20.md
Return file: ~/workspace/research_notes/talos-harvest-2026-11-20/clone-8-data-integration.md
Section: Section 2, Skill 8; sources from Section 1, Clone 8.
Count: 29 entries, M1, M2, M3, M4, M5, M6, M7, M8, M9, M10, M11, M12, M13, M14, M15, M16, M17, M18, M19, M20, M21, M22, M23, M24, M25, M26, M27, M28, M29. Made of 28 full takes (M1 to M8 and M10 to M29) plus M9 as a partial take, counting rule only.
Read level: all Clone 8 sources are full page reads. No extract flags apply to this skill.

The clone's 4 posts, all read in full:

- Samioda blog, "Single Source of Truth with n8n: Master Data, Bidirectional Sync, and Conflict Resolution", https://samioda.com/en/blog/n8n-master-data-management-single-source-of-truth-sync-patterns
- CluedIn, "How to Fix Inconsistent Master Data Between ERP and CRM Systems", https://www.cluedin.com/resources/articles/how-to-fix-inconsistent-master-data-between-erp-and-crm-systems
- Revring blog, "CRM Data Deduplication: A Practitioner's Playbook", https://www.revring.com/blog/crm-data-deduplication
- OrderFactory, Sergey Nosov, "Canonical Data Model: When a Shared Message Format Pays Off", https://www.orderfactory.com/articles/canonical-data-model.html

Gap on the face: second posts from Samioda and CluedIn were planned and attempted, and the browser tool rate limited the opens (429). They were not read, and nothing from them is used. Each of the four sources above stands at one full post.

Per method citations, as the sift gives them:

- M1: Clone 8, Method 1. Source: Samioda.
- M2: Clone 8, Method 2. Source: Samioda.
- M3: Clone 8, Method 3. Source: CluedIn.
- M4: Clone 8, Method 4. Source: CluedIn.
- M5: Clone 8, Method 5. Source: CluedIn.
- M6: Clone 8, Method 6. Source: OrderFactory.
- M7: Clone 8, Method 7. Source: OrderFactory.
- M8: Clone 8, Method 8. Source: OrderFactory.
- M9: Clone 8, Method 9, partial take. Source: OrderFactory. Only the counting rule is coded; the shared shape itself for small setups is left.
- M10: Clone 8, Method 10. Source: CluedIn.
- M11: Clone 8, Method 11. Source: OrderFactory.
- M12: Clone 8, Method 12. Source: Samioda.
- M13: Clone 8, Method 13. Source: Revring.
- M14: Clone 8, Method 14. Source: Revring.
- M15: Clone 8, Method 15. Source: Revring.
- M16: Clone 8, Method 16. Source: Revring.
- M17: Clone 8, Method 17. Source: Revring.
- M18: Clone 8, Method 18. Source: Revring.
- M19: Clone 8, Method 19. Source: Samioda.
- M20: Clone 8, Method 20. Sources: Revring and Samioda.
- M21: Clone 8, Method 21. Source: Samioda.
- M22: Clone 8, Method 22. Source: Samioda.
- M23: Clone 8, Method 23. Source: Samioda.
- M24: Clone 8, Method 24. Source: Samioda.
- M25: Clone 8, Method 25. Source: CluedIn.
- M26: Clone 8, Method 26. Source: CluedIn.
- M27: Clone 8, Method 27. Source: Samioda.
- M28: Clone 8, Method 28. Source: CluedIn.
- M29: Clone 8, Method 29. Source: Revring.

Clone 8 quarantine and settings, from Section 5 of the sift. None of these is a house fact, and none enters the coded skill as a fact:

- Quarantined teaching example, in M11: money sent as 19.99 by one app and as 1999 cents by another, the OrderFactory teaching example for putting each app's quirks inside its mapping. Named here only as a quarantined teaching example; the figures are not stated as house facts in the skill.
- Source setting, in M16: a matching test sample of 100 to 200 hand checked records (Revring). A setting inside the source's method, listed here as a setting, not adopted as a house number in the skill.
- Source setting, in M29: losing merge records kept for at least a full quarter (Revring), the full quarter keeping period. A setting inside the source's method, listed here as a setting, not adopted as a house period in the skill.

Fences carried, from the Clone 8 leave list in Section 4 of the sift:

- Item 1: blanket last write wins across systems.
- Item 2: mesh sync, every app syncing straight to every other app.
- Item 3: matching records on email alone.
- Item 4: one blanket merge rule, such as most recent wins everything.
- Item 5: hard deleting losing records in a merge.
- Item 6: a canonical model (one shared shape in the middle) for a two or three app setup, the left half of M9.
- Item 7: two way sync set up before ownership and clash rules exist.

Merges naming this skill, from Section 3 of the sift:

- Merge 8, a named owner on everything: this skill holds the fullest form of merge 8 in M1 to M4, one owner per record and per field, with a named data steward and written human rules (Samioda; CluedIn).
- Merge 1, safe to run twice: M23 serves merge 1, look up the ID mapping table before creating, ignore a repeated event ID, and stamp each run with a key built from system, record type, record ID, and source update time (Samioda).
- Merge 4, one shared error flow and one shared error log: M27 carries the sync log form of merge 4, a sync log for every run and a conflict log for every clash, with checkpoints (Samioda).
