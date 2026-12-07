# Sources: janus_css_method

Provenance record for the Blog Harvest (Will's order, 2026-11-18). Assembled from Janus's Blog Harvest closing report (Roundtable Live, 2026-11-18), cross-checked against the working sources cited in this skill's own SKILL.md body. Where a source reached the skill through an excerpt or a secondary chain rather than a full direct read, that is labelled on its line.

## Sources and what was taken

- Stephanie Eckles / Modern CSS Solutions: aspect-ratio boxes with width and height attributes on every img, fluid sizes written as one clamp() declaration with rem bounds, never sizing type with vw alone, and container query practice (container-type on a wrapper, since the styled element cannot be its own container). Cited in the body as [Eckles].
- Josh Comeau: self-sizing card and tile grids from a minimum item width, and the unit decision test (a value that should scale with the user's font size takes rem or em; hairline borders and the gold frame lines stay px; prose measure set in ch). Cited in the body as [Comeau].
- Ahmad Shadeed / Defensive CSS: defensive layout craft. Taken: the ratio kept on the wrapper because Safari collapses a failed image ratio to a square, flex and grid children given permission to shrink below content size, and overflow-wrap break-word on prose and titles. Cited in the body as [Shadeed].
- Every Layout (Heydon Pickering and Andy Bell): the layout primitive set (Stack, Cluster, Sidebar, Switcher, Frame), the min(16rem, 100%) guard as load-bearing against minmax overflow on narrow phones, and spacing injected from the parent as a sibling relationship rather than margins glued onto elements. Cited in the body as [Every Layout].
- Smashing Magazine: container-query and fluid-type practice. Taken: container queries where a component changes shape by its own width (support at about 94 percent across current engines), and containers changing layout shape only, never fluid-sizing global heading ranks by container. Cited in the body as [Smashing].
- Shefali (focus writing) and css-animation.com: the focus and motion forms. Taken from Shefali: one global keyboard-focus rule styled through :focus-visible, with the ring offset held at 3px so it clears gold frames. Taken from css-animation.com: decorative motion gated behind prefers-reduced-motion no-preference, and under reduce, durations collapsed with the information the motion carried landed as a static high-contrast state. Cited in the body as [Shefali] and [css-animation.com].
- web.dev Learn CSS: the cascade layer ordering line that opens every shared stylesheet, and the rule that unlayered styles beat all layered ones. Cited in the body as [web.dev Learn CSS lineage]; the lineage label is the desk's own, marking this as course material carried into the skill rather than a single article read.

## Chain and read notes

- Janus's closing report records that CSS-Tricks itself would not open during the harvest and is not counted as read; no rule in this skill rests on it.
- No other source for this skill is labelled excerpt-only or secondary in the closing report; the body citations above are the desk's own attribution of each rule to its source.


## Redo provenance: P-172 redo tranche-one amendment (2026-11-18)

- Origin: the P-172 redo of this desk's Blog Harvest formation (Supervisor verdict NOT APPLIED on the first formation; redo run under the coded Skill Harvest procedure, Sophia's gate passed at dispatch). Redo angle A2, Stylesheet Architecture, sources exclusively CSS Wizardry (Harry Roberts) architecture writing and OddBird (Miriam Suzanne), read for this amendment and cited in the amendment section as [CSS Wizardry] and [OddBird].
- What was taken: the sheet written in specificity order with the graph judged by its upward trend; no ID selectors, with specificity raised only by self-chaining; the BEMIT role namespaces (o-, c-, u-, t-, s-, is-, has-, the underscore hack namespace, js-, qa-) as the audit index, with hacks quarantined under the underscore so debt is countable; layer order declared once up front with everything layered, layers carrying priority and important held as protection only; vendor CSS parked in its own early layer; and refactoring by re-homing rules, never by appending overrides.
- Reading state, honest per item: the architecture rules above rest on the A2 redo returns from the two named sources. One item is framing level only and is flagged as such on the skill's face and here: dead CSS detection. Its source articles were rate-limited and never opened during the redo, so no detection detail is claimed or coded; only the framing (audit for rules matching nothing shipped, count reported) enters the skill.
