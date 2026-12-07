# SKILL: FRONT-END TYPOGRAPHY METHOD (blog harvest, 2026-11-18)

A companion method layer for the Front-End desk, harvested from practitioner sources under Will's blog harvest order (2026-11-18), sifted at the desk, and coded here. It sits under the seated skill front_end_front_end and the house standing rules, and those win on any conflict. The house's locked faces and the Maya face ruling outrank every source here; this skill governs how type is set and checked, never which face is chosen.

Label amendment (P-172 redo tranche one, 2026-11-18), applied in place: every number in this skill cited to Butterick is practitioner consensus, not a measured optimum. The numbers themselves are unchanged; only their honest label is new.

## 1. **Measure**

- Set body columns to average 45 to 90 characters per line, including spaces [Butterick; Bringhurst via Rutter].
- Target 55 to 75 characters per line for single-column prose [Butterick; Bringhurst via Rutter].
- Set the column max-width in ch units, at about 60 to 70ch [Butterick].
- Never let prose run edge to edge on desktop [Butterick].
- Verify by counting characters on full lines in the rendered read, at phone and desktop widths.

## 2. **Body size and leading**

- Set web body text between 15 and 25px, and work in the house band of 17 to 20px [Butterick].
- Set body line-height between 1.2 and 1.45, and always write it unitless [Butterick].
- Run headings inverse, at about 1.0 to 1.25 line-height [Rutter].
- Tighten heading line-height as the size grows, so a wrapped heading never reads as two headings [Rutter].
- Verify from computed styles at both widths.

## 3. **Vertical rhythm**

- Take the rhythm unit as body font size times body line-height [Rutter].
- Make every vertical margin a whole multiple or a simple half of that unit [Rutter].
- Make every vertical padding a whole multiple or a simple half of that unit [Rutter].
- Make every heading space a whole multiple or a simple half of that unit [Rutter].
- Express rhythm values in em or rem, never in fixed px [Rutter].
- Verify by measuring block offsets in the rendered DOM against the unit.

## 4. **One modular scale**

- Derive every font size on the page from one scale, size(n) equals base times ratio to the n [Tim Brown].
- Use a ratio of 1.2 to 1.25 for quiet pages [Tim Brown].
- Use a ratio of 1.333 when the hierarchy must shout [Tim Brown].
- Keep adjacent steps perceptibly different from each other [Tim Brown].
- Treat a heading within about 15 percent of body size as a failed hierarchy [Tim Brown].
- Verify by collecting every computed font size in the rendered read and matching each one to a declared scale step.

## 5. **Fluid type, the Utopia method**

- Define the scale at a min viewport of 320px, with a base of about 17px and a ratio of 1.2 [Utopia via Piccalilli].
- Define the scale again at a max viewport of 1240 to 1500px, with a base of about 20px and a ratio of 1.25 [Utopia via Piccalilli].
- Emit one clamp per scale step between those two definitions [Utopia via Piccalilli].
- Mix rem with a viewport unit in the clamp preferred term, and never use bare vw, because bare vw ignores browser zoom [Utopia via Piccalilli].
- Keep each step's max at or under 2.5 times its min, so 200 percent zoom passes at every width [Utopia via Piccalilli].
- Generate fluid space tokens with the same two-definition method [Utopia via Piccalilli].
- Verify at 320px, at about 768px, at desktop width, and at 200 percent zoom.
- Take the clamp CSS form itself from front_end_css_method.

## 6. **Letter-spacing by role**

- Give all-caps runs plus 0.05em to 0.12em of letter-spacing [Butterick].
- Give small-caps runs plus 0.05em to 0.12em of letter-spacing [Butterick].
- Give lowercase body text zero letter-spacing, and never letterspace lowercase [Butterick].
- Tighten large display type, at about 32px and up, by about minus 0.01em to 0.03em [Butterick].
- Verify from computed letter-spacing per role in the rendered read.
- Fail any positive tracking found on lowercase body text.

## 7. **Capitals discipline**

- Use capitals as a short-label device only [Butterick].
- Remember that continuous caps reads about 10 to 15 percent slower than mixed case [Tinker via Transformcase].
- Remember that continuous caps takes about 35 percent more space than mixed case [Tinker via Transformcase].
- Keep a caps heading under about 5 to 6 words [Butterick].
- Keep a caps heading to one line [Butterick].
- Carry the rule 6 tracking on every caps heading [Butterick].
- Check that every heading renders in the exact case its string is written in.
- Treat a text-transform that silently turns a mixed-case heading all-caps as a defect, not a style.
- Verify by comparing rendered heading text against the source strings character for character in case, at both widths.

## 8. **Metric-matched fallback**

- Declare a local fallback font-face for each web font the page loads [web.dev via Stox].
- Tune the fallback with size-adjust so it occupies the web font's box [web.dev via Stox].
- Tune the fallback with ascent and descent overrides alongside size-adjust [web.dev via Stox].
- Expect the tuned fallback to cut swap shift by 80 to 95 percent [web.dev via Stox].
- Set font-size-adjust to the first-choice face's aspect value [MDN; Rutter].
- Never let the check depend on the overrides alone, because Safari supports size-adjust but not yet the overrides [MDN].
- Verify with the web font blocked, and require line breaks and block heights to stay near-identical to the loaded render.
- Take font loading mechanics, covering WOFF2, subsetting, preload, and font-display, from front_end_performance_method.

## 9. **Token discipline in plain CSS**

- Keep three token tiers even inside one hand-written stylesheet [Frost; Curtis].
- Hold raw values in Tier 1 primitives [Frost; Curtis].
- Name Tier 2 semantic aliases for intent and purpose, and never for appearance [Frost; Curtis].
- Create Tier 3 component tokens only where a component genuinely varies [Frost; Curtis].
- Keep every token in one root block [Frost; Curtis].
- Let components reference Tier 2 and Tier 3 tokens only [Frost; Curtis].
- Verify by grepping the stylesheet for raw values outside the token block.
- Verify again by flipping one Tier 1 value in a test copy and confirming the alias chain re-skins every dependent component.

## 10. **Spacing tokens**

- Draw all spacing from a small declared set tied to the rhythm unit [Utopia; Rutter].
- Expose that set as tokens [Utopia].
- Use fluid one-up pairs from the set for section padding [Utopia].
- Separate paragraphs with space or with a first-line indent, and never with both [Butterick].
- Make heading space-before exceed space-after, so the heading binds to what follows it [Rutter].
- Verify from computed margins and paddings in the rendered read against the declared tokens.

## 11. **Evidence amendment (P-172 redo tranche-one amendment of 2026-11-18)**

- Hold the two axes of figures independent: lining against oldstyle is one axis, tabular against proportional is the other, and a face choice on one axis settles nothing on the other [Beier; Butterick]
- Require tabular figures in aligned columns of prices and figures, and test the choice with the zeroes-over-ones read: in a tabular face every digit takes the same advance width, so a column of 0s and a column of 1s align exactly [Beier]
- Judge legibility by stroke contrast, not by serif against sans: stroke contrast is the variable that interacts with size, so a high-contrast face taxes small sizes in a way its category label never predicts. Reading state: a measured finding, reported secondhand through the redo return, and labelled as secondhand here and in the sources file [Beier]
- Protect recognition at a glance and at threshold with open apertures and distinctive letterforms, so confusable characters stay separable at speed and at small sizes. Reading state: measured [Beier]
- Log familiarity and speed separately in every font evaluation: familiarity moves preference, not reading speed, and a face readers prefer is not thereby a face they read faster [Beier]
- Rest dyslexia-facing claims on adjustable width and spacing the reader can tune, never on one branded letterform set. Reading state: measured, on a child sample, and labelled with that limit here and in the sources file [Beier]
- Count light weights and low contrast as a tax on search and on confidence, not only on reading speed, when a page is judged at a glance [Beier]

## 12. **Left out**

- Font shopping and recommendation lists stay out, because the faces are locked decisions.
- Style Dictionary, DTCG token pipelines, and Figma sync stay out, because they are platform machinery this hand-built house does not run, and the three-tier idea is already taken and hand-kept in section 9.
- Enterprise component systems stay out, because they are app engineering, not pages.
- Golden-ratio mysticism stays out, because its only checkable residue is the modular scale in section 4.
- Butterick's print and document rules stay out, because they were written for documents, not rendered pages.
- Legacy sizing hacks stay out, because they serve browsers that no longer exist.
