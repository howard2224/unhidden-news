# The shared skill pool

This folder is the Unhidden News desk's shared skill home. It holds the desk's standing methods in skill form, in one place, so any AI working on Unhidden News uses the same methods the desk stands on.

## The skills in the pool

- [seo.md](seo.md): the SEO skill. Search and page rules for every story and article page: the description band, the one URL shape, metadata and markup, the image rules, and titles and descriptions.
- [take.md](take.md): Bolt's Take as a skill. The form of the Take that stands on every article.
- [analyst-writing.md](analyst-writing.md): the Analyst's writing skill. How the Analyst writes every article, in the article standard.
- [carousels.md](carousels.md): the blind spot carousel skill. How one story becomes one swipeable set for Instagram: seven slides, claims held at the story's marks, a real credited photo, and the schedule only, never a hand post.
- [talos_build_it_so_it_does_not_break.md](talos_build_it_so_it_does_not_break.md): the build it so it does not break skill. Automation build craft: failure paths chosen in advance, handlers matched to the failure, safe retries, guards and dedupe, writes safe to run twice, and batched calls.
- [talos_ai_steps_and_human_gates.md](talos_ai_steps_and_human_gates.md): the AI steps and human gates skill. Where AI steps and human approval gates go: approval set tool by tool and call by call, the proposal, approval, and execution split, the exact approved payload, and approval timeouts and expiry.
- [talos_test_watch_keep_running.md](talos_test_watch_keep_running.md): the test, watch, and keep running skill. Testing before launch, picking the failure response per step, watching run history and silent stops, and running upkeep on a loop.
- [talos_move_data_without_twins.md](talos_move_data_without_twins.md): the move data without twins skill. Moving data between apps without making duplicate records: the ownership table at field level, the ID mapping table, layered matching, and sync and conflict logs.
- [talos_map_the_work_as_it_runs.md](talos_map_the_work_as_it_runs.md): the map the work as it runs skill. Drawing a verified map of how work really flows: setting the scope, the normal and side paths, work time kept apart from wait time, and freezing the baseline.
- [talos_score_the_work_prove_the_return.md](talos_score_the_work_prove_the_return.md): the score the work and prove the return skill. Listing and scoring recurring tasks for automation and proving the return: honest return math, baselines, pilots, stop rules, and re-measurement.

- [bolt_selection_criteria/SKILL.md](bolt_selection_criteria/SKILL.md): Bolt's selection criteria (Will's order GZ-2026-12-08-0004). Whether a story is a story: the point test first, true is the floor and never the bar. `pipeline/pick.py` pulls it whole into the head of `shortlist.md` on every run.
- [bolt_story_hunt/SKILL.md](bolt_story_hunt/SKILL.md): Bolt's story hunt (Will's order GZ-2026-12-08-0005). The journalist-activist skillset for finding stories on Will's criteria. `pipeline/scout_prompt.py` pulls it whole into the head of the scout prompt.
- [devi_operating_rules/SKILL.md](devi_operating_rules/SKILL.md): Devi's operating rules (Will, 2026-12-07: guard rails). True is the floor, not the bar; blockers that need Will go to him at once in one line; a missed post is an alarm; answer the exact question first. Pulled whole into `shortlist.md` next to the selection criteria.

## Standing rule

The Analyst carries the SEO skill ([seo.md](seo.md)) when writing every article. The SEO rules are part of the writing, not a pass added after it.
