# SKILL: FRONT-END ACCESSIBILITY METHOD (blog harvest, 2026-11-18)

Companion method layer for the Front-End desk, harvested from practitioner blogs under Will's blog harvest order (2026-11-18) and sifted at the desk. It sits under the seated skill `front_end_front_end` and the house standing rules, and they win on any conflict. This skill governs focus, motion, labels, and error semantics for the desk.

## 1. **Landmarks and native elements**

- Keep exactly one non-hidden main element on every page. [Roselli; HTMHell]
- Keep exactly one banner and one contentinfo landmark on every page. [Roselli; HTMHell]
- Give every nav element past the first a unique accessible name. [Roselli; HTMHell]
- Never add a role that duplicates a native element. [Roselli; HTMHell]
- Never let a div or span act as a control. [Roselli; HTMHell]
- Verify by counting landmarks in the DOM and scanning for clickable divs and redundant tabindex values.

## 2. **Heading order is the navigation map**

- Use exactly one h1 on every page. [Watson; Roselli]
- Never skip a heading level. [Watson; Roselli]
- Never use a heading for styling alone. [Watson; Roselli]
- Never style a paragraph to look like a heading. [Watson; Roselli]
- Verify by extracting the heading sequence and comparing visual sizes against DOM levels.

## 3. **Link text stands alone**

- Never use bare link text such as click here or read more. [Watson; HTMHell]
- Give a link that wraps an image the destination as its accessible name. [Watson; HTMHell]
- Never let an aria-label contradict the visible text. [Watson; HTMHell]
- Build links as anchors with href and actions as buttons, and never swap the two. [Watson; HTMHell]
- Verify by dumping every link's accessible name and failing duplicates that point at different destinations.

## 4. **Labels**

- Tie every control to a visible label with for and id. [O'Hara; GOV.UK]
- Never use a placeholder as the label. [O'Hara; GOV.UK]
- Put grouped controls in a fieldset with a legend. [O'Hara; GOV.UK]
- Use the correct type and autocomplete tokens on every control. [O'Hara; GOV.UK]
- Keep the native element in the accessibility tree when you style a control. [O'Hara; GOV.UK]
- Leave checkout-side field discipline to front_end_checkout_method.

## 5. **Error architecture**

- Re-render the form with the user's answers kept when a submit fails. [GOV.UK]
- Place an error summary at the top and move focus to it. [GOV.UK]
- Link each summary item to its field. [GOV.UK]
- Match the summary wording to the field wording exactly. [GOV.UK]
- Reference each field error with aria-describedby and set aria-invalid to true. [GOV.UK]
- Prefix each field message with a visually hidden Error label. [GOV.UK]
- Prefix the page title with Error. [GOV.UK]
- Validate on submit only. [GOV.UK]
- Carry errors as text, never as colour alone. [GOV.UK]
- Verify with a scripted bad-submit pass.

## 6. **Focus law**

- Never remove an outline without a replacement focus-visible style of at least 2 to 3px with an offset. [Soueidan; HTMHell]
- Draw the focus indicator with outline so it survives forced-colors mode. [Soueidan; HTMHell]
- Never use a positive tabindex. [Soueidan; HTMHell]
- Put a skip link first and land it on main. [Soueidan; HTMHell]
- Make every widget reachable and operable by keyboard alone. [Soueidan; HTMHell]
- Verify with a scripted Tab walk that records focus order against DOM order.
- Leave the ring's CSS form to front_end_css_method.

## 7. **Contrast in the real theme**

- Hold body text to a contrast ratio of at least 4.5 to 1. [GOV.UK; Watson]
- Hold large text to a contrast ratio of at least 3 to 1. [GOV.UK; Watson]
- Hold meaningful UI boundaries and focus indicators to at least 3 to 1 against adjacent colours. [GOV.UK; Watson]
- Distinguish links in body copy by more than colour. [GOV.UK; Watson]
- Pair colour with text or an icon in every state. [GOV.UK; Watson]
- Verify by sampling computed colour pairs in the live render and running a grayscale pass.

## 8. **Alt text by image class**

- Classify every image before it ships as decorative, informative, functional, or emotion-rich brand art. [Watson; Soueidan]
- Always include the alt attribute. [Watson; Soueidan]
- Give decorative images an empty alt. [Watson; Soueidan]
- Give informative images brief purpose-first text. [Watson; Soueidan]
- Make a linked image name its destination. [Watson; Soueidan]
- Give brand art that carries the page's feeling a real description, because emotion is content. [Watson; Soueidan]
- Name inline SVG with role img and a title child, or hide it when it is decorative. [Watson; Soueidan]
- Treat a manifest-listed brand asset with an empty alt as a defect. [Watson; Soueidan]
- Verify with a DOM scan plus a manifest cross-check.

## 9. **Motion law**

- Disable or flatten all non-essential motion under prefers-reduced-motion. [Soueidan]
- Keep autoplay slots muted and give each one a pause control. [Soueidan]
- Never flash content more than 3 times per second. [Soueidan]
- Verify with a static CSS scan plus a rendered read with the media emulated.
- Leave the cascade form to front_end_css_method.

## 10. **Text-spacing survival**

- Lose nothing when line-height rises to 1.5 times. [WCAG 1.4.12]
- Lose nothing when paragraph spacing rises to 2 times the font size. [WCAG 1.4.12]
- Lose nothing when letter-spacing rises to 0.12em. [WCAG 1.4.12]
- Lose nothing when word-spacing rises to 0.16em. [WCAG 1.4.12]
- Verify with overrides injected in a rendered read.
- Flag fixed-height text containers first, because they are the usual failure.

## 11. **Checkers are evidence, not the gate**

- Treat automated checkers as evidence only, because they disagree with each other and each one misses real defects. [Roselli]
- Run the gate on the structural checks in this skill plus the scripted walks. [Roselli]
- Let a checker run attach as evidence, and never let it override a structural fail. [Roselli]

## 12. **Tree amendment (P-172 redo tranche-one amendment of 2026-11-18)**

- Read the computed accessible name as an override chain, with aria-labelledby on top, then aria-label, then the native label or content, then title; a stray aria-label therefore silently replaces a working native label, and the chain, not the markup order, decides what is announced [Roselli; O'Hara]
- Author names native first and aria-label last: use the native element, its visible label, and its content before reaching for any ARIA naming attribute [Roselli; O'Hara]
- Remember that aria-label is invisible to translation tools, so a name carried only in aria-label ships untranslated while the visible page translates around it [Roselli]
- Require the accessible name to contain the visible label text, and require label association to be explicit, so voice control users can speak the label they see and land on the control [O'Hara; Roselli]
- Leave singleton landmarks unnamed; add a name only to disambiguate two landmarks of the same kind, and never include the role word itself in the name [Roselli]
- Treat form and section as name-gated landmarks: they enter the landmark list only when they carry an accessible name, and stay plain grouping elements without one [Roselli]
- Fail any role that duplicates the element's native role as a defect, extending section 1: the duplicate adds nothing to the tree and signals the markup was not trusted [Roselli; HTMHell]
- Treat title as a last-resort name source only, and know it can double-announce alongside other name sources in some pairings, so a control carrying both is checked, not assumed safe [Roselli]
- Build the document outline from headings, never from sectioning elements: sectioning nests the tree but does not create the outline a user navigates by [Roselli]
- Run tree checks in more than one browser, because what the tree exposes depends on the browser and assistive technology pairing, and a single-browser pass is evidence about one pairing only [Roselli]
- Reading state, excerpt-level: how names behave on dynamic content that changes after load enters at excerpt level, from excerpts rather than a full read, labelled as such here and in the sources file
- Reading state, excerpt-level: the test detail for title as a name source (which pairings double-announce) enters at excerpt level, from excerpts rather than a full read, labelled as such here and in the sources file

## **Left out**

- Framework component patterns and ARIA widget suites stay out, because no such widgets exist on these pages and the libraries do not transfer even though the semantics do.
- GOV.UK server-validation guidance stays out, because it was written for multi-page government transactions.
- Screen-reader bug workarounds stay out, because this desk builds to the standard.
- Legal and conformance-claim drafting stays out, because it is a publishing decision for Will and Rama rather than a build rule.
