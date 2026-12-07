# Sources: janus_performance_method

Provenance record for the Blog Harvest (Will's order, 2026-11-18). Assembled from Janus's Blog Harvest closing report (Roundtable Live, 2026-11-18), cross-checked against the working sources cited in this skill's own SKILL.md body. Where a source reached the skill through an excerpt or a secondary chain rather than a full direct read, that is labelled on its line.

## Sources and what was taken

- web.dev (Google): the Core Web Vitals thresholds (LCP at or under 2.5s, INP at or under 200ms, CLS at or under 0.1), reading each number at the 75th percentile with mobile and desktop kept separate, the four LCP sub-parts and their expected shares, image sizing and aspect-ratio discipline, and the font practice (WOFF2 only, subsetting, preload limits, font-display choices, the under 100KB font payload guide). Cited throughout the SKILL.md body as [web.dev].
- DebugBear: render-blocking diagnosis and LCP debugging. Taken: never lazy-load the LCP image, fetchpriority high on exactly one image, the LCP image as a real img element rather than a CSS background, no @import stylesheet chaining, defer and async script discipline, self-hosting or inlining a last blocking third-party stylesheet. Cited in the body as [DebugBear].
- CSS Wizardry / Harry Roberts: performance budgets treated as safeguards. Taken: set the budget from the representative worst of recent data, never worse than current performance, never as an aspirational target, and name any regression past the budget line as a defect. Cited in the body as [CSS Wizardry].
- SpeedCurve: starting budget thresholds for a page with no data yet (TTFB 1s, Start Render 2s, LCP 2.5s, CLS 0.1, TBT 200ms). Cited in the body as [SpeedCurve].
- SpeedVitals: GitHub Pages header measurements. Taken: the host sends Cache-Control max-age=600 on everything, no custom headers are available, served bytes must be re-read after every push, and no long-cache performance may be promised on this host. Cited in the body as [SpeedVitals].
- Patrick Stox: LCP and image sizing digests, named in Janus's closing report as a source for this skill. The SKILL.md body does not cite Stox by name on its performance rules (his digest material arrives folded into the web.dev and DebugBear lines above, and he is cited by name in janus_typography_method for web.dev font practice). Recorded here as report-level provenance, honestly labelled: no separate Stox rule is coded in this skill's body.

## Chain and read notes

- Janus's closing report records two honest gaps for the harvest as a whole: CSS-Tricks would not open and is not counted as read anywhere in the harvest, and two Baymard articles were rate-limited mid-pass (that gap belongs to the checkout and landing skills; it does not touch this skill's sources).
- No source for this skill is labelled excerpt-only or secondary in the closing report; the body citations above are the desk's own attribution of each rule to its source.


## Redo provenance: P-172 redo tranche-one amendment (2026-11-18)

- Origin: the P-172 redo of this desk's Blog Harvest formation (Supervisor verdict NOT APPLIED on the first formation; redo run under the coded Skill Harvest procedure, Sophia's gate passed at dispatch). Redo angle A1, Field Measurement, sources exclusively the web.dev Vitals corpus and the SpeedCurve blog, read for this amendment and cited in the amendment section as [web.dev] and [SpeedCurve].
- What was taken: p75 judgement segmented by form factor with all three vitals passing in segment; field and lab divergence read as information; the bar on measuring INP from a load-only lab run and on treating TBT as an INP substitute; INP attribution by phase; CrUX as existence evidence only, with cause attribution reserved to the page's own field data; the INP calculation quirks (worst interaction, iframe blind spot, bfcache reset); the no-field-data rule and the fixed lab configuration baseline with the median filed and labelled lab; and the cohort check before the code check when RUM and CrUX disagree.
- Reading state, honest per item: the amendment's rules rest on the A1 redo returns from the two named sources. One item is excerpt-grade and is labelled excerpt-grade on the skill's face and here: TTFB read as a sum of its parts. Its article was rate-limited and never opened in full during the redo; the item enters from an excerpt only and carries that label until a full read replaces it.
