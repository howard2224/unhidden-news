# Sources

Sift file: ~/workspace/research_notes/talos-harvest-2026-11-20/talos-sift-and-skill-spec-2026-11-20.md
Section: Section 2, Skill 7; sources from Section 1, Clone 6
Return file: ~/workspace/research_notes/talos-harvest-2026-11-20/clone-6-reliability.md
Method count: 51, in four ID ranges: Testing T1 to T11 (11), Error handling E1 to E20 (20), Monitoring M1 to M10 (10), Upkeep U1 to U10 (10).
Read level: all Clone 6 sources are full page reads. No extract flags.
Clone 6 read in full, 9 posts across 4 publications:

- LOW/CODE Agency blog, "How to Fix Errors in Zapier Workflows Fast", https://www.lowcode.agency/blog/how-to-handle-errors-in-your-zapier-workflows
- LOW/CODE Agency blog, "Zapier QA Checklist: 10 Checks Before Launch", https://www.lowcode.agency/blog/zapier-qa-checklist
- LOW/CODE Agency blog, "Zapier Monitoring: Detect Automation Failures", https://www.lowcode.agency/blog/zapier-monitoring
- LOW/CODE Agency blog, "Zapier Maintenance Tips for Smooth Automations", https://www.lowcode.agency/blog/zapier-maintenance
- Alltomate (Miguel Carlos Arao), "Make.com Error Handling: Retries, Directives and Failures", https://alltomate.com/blogs/make-com-error-handling/
- Alltomate, "Make Automation Guide for Scalable Scenarios", https://alltomate.com/guides/make/
- Svennis, "Error Handling and Retries in Zoho Flow", https://www.svennis.eu/blog/error-handling-and-retries-in-zoho-flow
- WebBox, "Is Automation Hard to Maintain? What Breaks It", https://www.web-box.com/guides/ai-automation/is-automation-hard-to-maintain
- WebBox, "What Is n8n and What Can It Do for a Business?", https://www.web-box.com/guides/ai-automation/what-is-n8n

Gap on the face: three more pages could not be opened (rate limit): a Zoho Flow best practices guide, an n8n reliability post, and a Make error handling playbook from other practices. They are not counted as read, and no method comes from them.

Per method source citations, as the sift gives them:

- T1: Clone 6, T1, LOW/CODE.
- T2: Clone 6, T2, LOW/CODE.
- T3: Clone 6, T3, LOW/CODE.
- T4: Clone 6, T4, LOW/CODE.
- T5: Clone 6, T5, LOW/CODE.
- T6: Clone 6, T6, LOW/CODE.
- T7: Clone 6, T7, LOW/CODE.
- T8: Clone 6, T8, LOW/CODE.
- T9: Clone 6, T9, Alltomate.
- T10: Clone 6, T10, WebBox.
- T11: Clone 6, T11, WebBox.
- E1: Clone 6, E1, LOW/CODE.
- E2: Clone 6, E2, LOW/CODE.
- E3: Clone 6, E3, LOW/CODE.
- E4: Clone 6, E4, LOW/CODE.
- E5: Clone 6, E5, Alltomate.
- E6: Clone 6, E6, Alltomate; Svennis; WebBox, three sources in agreement.
- E7: Clone 6, E7, Alltomate.
- E8: Clone 6, E8, Alltomate.
- E9: Clone 6, E9, Alltomate.
- E10: Clone 6, E10, Alltomate.
- E11: Clone 6, E11, Alltomate.
- E12: Clone 6, E12, Alltomate.
- E13: Clone 6, E13, Svennis.
- E14: Clone 6, E14, Svennis.
- E15: Clone 6, E15, Svennis.
- E16: Clone 6, E16, Svennis.
- E17: Clone 6, E17, WebBox.
- E18: Clone 6, E18, WebBox.
- E19: Clone 6, E19, WebBox.
- E20: Clone 6, E20, WebBox.
- M1: Clone 6, M1, LOW/CODE.
- M2: Clone 6, M2, LOW/CODE.
- M3: Clone 6, M3, Svennis.
- M4: Clone 6, M4, LOW/CODE.
- M5: Clone 6, M5, LOW/CODE.
- M6: Clone 6, M6, LOW/CODE.
- M7: Clone 6, M7, Alltomate.
- M8: Clone 6, M8, Alltomate.
- M9: Clone 6, M9, WebBox.
- M10: Clone 6, M10, WebBox.
- U1: Clone 6, U1, LOW/CODE.
- U2: Clone 6, U2, LOW/CODE.
- U3: Clone 6, U3, LOW/CODE.
- U4: Clone 6, U4, Alltomate.
- U5: Clone 6, U5, Alltomate.
- U6: Clone 6, U6, Alltomate; WebBox.
- U7: Clone 6, U7, Alltomate.
- U8: Clone 6, U8, WebBox.
- U9: Clone 6, U9, WebBox; LOW/CODE.
- U10: Clone 6, U10, LOW/CODE.

Clone 6 quarantine and settings from Section 5:

- Claims, told cases, not checked in this run: the success rate example of a fall from 99 percent to 94 percent, used to show an early warning (LOW/CODE, Clone 6, Method M2); a failed run store that nobody checked for three weeks grew past 200 held runs, in a logistics case told by the source (Alltomate, Clone 6, Method E8); a routing case sent six weeks of leads to the wrong team through a missing catch all path (Alltomate, Clone 6, Method M8); a live case ran green for three weeks while sending only the first item of each order (Alltomate, Clone 6, Method T9). All are told cases, not checked in this run, and none enters this skill as a fact.
- Settings, source settings, not house values: the T7 margin, a run cost spare margin of 20 to 30 percent (LOW/CODE, Clone 6, Method T7); the M5 minute framing, outside paging framed as reaching someone in under a minute, weighed against the cost of 30 blind minutes (LOW/CODE, Clone 6, Method M5); the U3 day counts, a first upkeep review booked 30 days after launch, monthly reviews for revenue flows, and a three month rhythm for low stakes flows (LOW/CODE, Clone 6, Method U3). T7 codes working out run cost with a spare margin, with no figure as a house value. M5 codes outside monitoring for the most critical flows only, weighed on the cost of blind minutes, with no minute figures as values. U3 codes matching the review rhythm to the stakes and booking the first review after launch, with no day counts as values.

Fences carried from Section 4, Clone 6 leaves: L1, a stand in value as the default answer for every failed step (the guarded form is taken in E10); L2, a high retry count on every step just to be safe; L3, treating the undo feature as a cleanup tool for past runs; L4, the upkeep budget figure of 10 to 20 percent of build cost per year (the habit of planning upkeep cost before launch is taken in T7; the number is not); L5, the paid upkeep and retainer offers inside the source posts; L6, using the automation tool's small built in data store as the permanent home for business records; L7, copying a whole flow to make a near same second flow (the taken form is the shared sub flow, U7).

Merges naming this skill, from Section 3: this skill is the home of merge 3 (retry only what time can fix), merge 4 (one shared error flow and one shared error log), merge 11 (count what should have happened against what did), and merge 14 (shared steps live in one shared place, never copied). It carries the Assurance form of merge 2 (pick the failure response per step, in advance) in E1 and E5. E13 serves merge 1 (safe to run twice). M8 is named again under merge 6 (a catch all path for the case nobody matched).
