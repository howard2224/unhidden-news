# SKILL: FRONT-END CSS METHOD (blog harvest, 2026-11-18)

A companion method layer for the Front-End desk, harvested from practitioner blogs under Will's blog harvest order (2026-11-18) and sifted at the desk. This skill sits under the seated skill `front_end_front_end` and the house standing rules. Where anything here conflicts with them, they win.

## 1. **Reserved media boxes**

- Put the ratio on a wrapper with `aspect-ratio` and let the media fill it with `object-fit: cover` [Eckles; Shadeed].

  ```css
  .media-frame { aspect-ratio: 16 / 9; }
  .media-frame img, .media-frame video { width: 100%; height: 100%; object-fit: cover; }
  ```

- Carry `width` and `height` attributes on every `img` so the browser derives the ratio before CSS arrives [Eckles].

- Keep the ratio on the wrapper rather than the element itself, because Safari collapses a failed image ratio to a square and the wrapper holds the box when the asset fails [Shadeed].

- Verify with images blocked and again with a wrong-ratio image in the slot. The slot height stays identical and the surrounding layout shifts by zero.

- Read the CLS numbers in `front_end_performance_method`. This section owns the box, that skill owns the budget.

## 2. **Defensive minimums**

- Give flex and grid children that hold text permission to shrink below their content size [Shadeed].

  ```css
  .card-body { min-width: 0; }
  .split { grid-template-columns: 16rem minmax(0, 1fr); }
  ```

- Add `overflow-wrap: break-word` to prose and titles so long unbroken strings wrap instead of pushing the frame out [Shadeed].

- Verify by injecting a 60-character unbroken string and a doubled-length headline. `scrollWidth` equals `innerWidth` and the frame stays intact at phone and desktop widths.

## 3. **Intrinsic card grids**

- Size card and tile grids from a minimum item width so the grid decides its own column count [Comeau; Every Layout].

  ```css
  .tiles { display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(min(16rem, 100%), 1fr)); }
  ```

- Treat the `min(16rem, 100%)` guard as load-bearing. Without it the `minmax` floor overflows narrow phones [Every Layout].

- Verify at 320, 390, 768 and 1280. Columns change with width, tiles never drop below the floor until the floor itself yields, and nothing overflows at 320.

## 4. **Layout primitives over bespoke CSS**

- Build pages from a small hand-written primitive set reused across pages: Stack, Cluster, Sidebar, Switcher and Frame [Every Layout].

- Inject spacing from the parent as a relationship between siblings, as in `.stack > * + * { margin-block-start: var(--space) }`, and never glue stray margins onto elements [Every Layout].

- Verify by rendering the same primitive in two different page contexts. Spacing behaviour matches and gap values come from computed styles rather than eyeballing.

## 5. **Fluid type and spacing with clamp**

- Write fluid sizes as one `clamp()` declaration with bounds in `rem` so browser zoom and user font-size settings still work [Eckles; Smashing].

  ```css
  h1 { font-size: clamp(2rem, 1.4rem + 3vw, 3.25rem); }
  section { padding-block: clamp(2rem, 6vw, 5rem); }
  ```

- Never size type with `vw` alone, because a pure viewport term cancels the user's own font settings [Eckles].

- Read the governing scale method in `front_end_typography_method`. This skill owns the `clamp()` form, that skill owns the scale behind it.

## 6. **Container queries for components, media queries for the page**

- Use container queries where a component changes shape by its own width. Browser support is real at about 94 percent across current engines [Smashing; Eckles].

- Put `container-type` on a wrapper, because the styled element cannot be its own container [Eckles].

  ```css
  .card-wrap { container-type: inline-size; }
  @container (min-width: 34rem) { .card { grid-template-columns: 12rem 1fr; } }
  ```

- Let containers change layout shape only. Never fluid-size global heading ranks by container, because same-rank headings rendering at different sizes break the hierarchy [Smashing].

- Verify one component in a narrow slot and a wide slot on the same page. The shape differs, the heading ranks stay uniform, and the base layout survives with container queries unsupported.

## 7. **Focus ring CSS form**

- Ship one global keyboard-focus rule for the whole house and style it through `:focus-visible` so pointer users never see lingering rings [Shefali; WCAG 2.2 practice].

  ```css
  :where(a, button, input, select, textarea, summary):focus-visible { outline: max(2px, 0.08em) solid var(--focus); outline-offset: 3px; }
  ```

- Keep the offset at 3px so the ring clears gold frames instead of merging with them [Shefali].

- Add `scroll-margin-top` to anchored sections so a sticky header never covers the focused element [WCAG 2.2 practice].

- Read the governing focus law in `front_end_accessibility_method`. This section owns the ring's CSS form.

## 8. **Reduced-motion cascade form**

- Gate decorative motion behind `prefers-reduced-motion: no-preference` so it only runs for users who have not asked for calm [css-animation.com].

  ```css
  @media (prefers-reduced-motion: no-preference) { .reveal { transition: transform .4s, opacity .4s; } }
  @media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; } }
  ```

- Under `reduce`, collapse durations and land the information the motion carried as a static high-contrast state. A state change that animated in must still arrive with the animation gone [css-animation.com].

- Read the governing motion law in `front_end_accessibility_method`. This section owns the cascade form.

## 9. **Unit discipline**

- Decide every unit with one test: should this value scale when the user changes their browser font size [Comeau].

- Answer yes with `rem` or `em`. Answer no with `px`, which covers hairline borders and the gold frame's 1px to 2px lines [Comeau].

- Set prose measure in `ch` so line length is counted in characters rather than pixels [Comeau].

- Verify at 150 and 200 percent default font size. Spacing breathes with the text, the prose measure holds in characters, and hairlines stay hairlines.

## 10. **Cascade layers**

- Open every shared stylesheet with one ordering line so layer order, not selector weight, settles conflicts across pages [web.dev Learn CSS lineage].

  ```css
  @layer reset, base, layout, components, utilities;
  ```

- Keep every rule inside a layer. Unlayered styles beat all layered ones, so one stray unlayered rule silently inverts the whole system [web.dev Learn CSS lineage].

- Verify with a page where a utility rule and a component rule collide. The later layer wins regardless of selector weight, read from computed styles.

## 11. **Architecture amendment (P-172 redo tranche-one amendment of 2026-11-18)**

- Write the sheet in specificity order so the specificity graph trends upward from first rule to last, and judge the sheet by that trend, never by local smoothness between neighbouring rules [CSS Wizardry]
- Use no ID selectors anywhere in the sheet, and raise specificity only by self-chaining a class to itself, never by adding weight from outside the component [CSS Wizardry]
- Run the BEMIT role namespaces as the audit index for the whole sheet: o- for objects, c- for components, u- for utilities, t- for themes, s- for scopes, is- and has- for state, js- for behaviour hooks, qa- for test hooks, and the underscore prefix for hacks [CSS Wizardry]
- Quarantine every hack under the underscore namespace so stylesheet debt stays visible and countable in a single grep, instead of hiding inside ordinary component names [CSS Wizardry]
- Declare layer order once, up front, with everything layered, extending the ordering line in section 10; layers carry priority between groups, and important inside a layer is protection only, never a weapon against another layer [OddBird; CSS Wizardry]
- Park vendor CSS in its own early layer, before the house layers, so third-party weight is contained and can never outrank house rules by accident [OddBird]
- Refactor by re-homing a rule to its correct namespace and layer, never by appending an override later in the file; an appended override is a defect, not a fix [CSS Wizardry]
- Dead CSS detection enters at framing level only: the sheet is audited for rules that match nothing the house ships, and the count is reported, but no detection technique from the redo sources is coded here. Reading state, stated on this face: the source articles for detection detail were rate-limited and never opened, so the detail is flagged as unopened and only the framing is claimed

## 12. **Left out at the sift**

- Tailwind and utility frameworks stay out, because they need a build step and a class-soup markup style this house does not ship.
- Sass-only techniques stay out, because the preprocessor is a dependency and every surviving idea has a native `clamp()` or custom-property form, which is what this skill takes.
- CSS-in-JS stays out, because no page here renders through JavaScript and only the layout mental models transfer.
- Container style queries and view transitions stay out as load-bearing features, because they are too new to hold up production static pages.
- The padding-bottom aspect-ratio hack stays out as a primary technique, because native `aspect-ratio` supersedes it and section 1 carries the replacement.
