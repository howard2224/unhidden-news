# SKILL: FRONT-END PERFORMANCE METHOD (blog harvest, 2026-11-18)

Companion method layer for the Front-End desk, harvested from practitioner blogs under Will's blog harvest order (2026-11-18) and sifted at the desk. It sits UNDER the seated skill (`front_end_front_end`) and the house standing rules, and where anything here conflicts with them, they win. It covers how a page this desk ships earns its speed: the numbers it must hit, the image and font discipline that gets it there, and the budget that keeps it there.

## 1. **Pass numbers**

- Hold every shipped page to LCP at or under 2.5s, INP at or under 200ms, and CLS at or under 0.1 [web.dev]
- Read each number at the 75th percentile [web.dev]
- Read mobile and desktop separately, never as one blended figure [web.dev]
- Pass the page only when all three numbers are good [web.dev]
- Treat a lab run as a pre-ship proxy and label it lab in every report [web.dev]
- Never present a lab figure as a field figure [web.dev]

## 2. **LCP image discipline**

- Never lazy-load the LCP image [DebugBear, web.dev]
- Put fetchpriority="high" on exactly one image, the LCP image [DebugBear, web.dev]
- Make the LCP image a real img element in the HTML [DebugBear, web.dev]
- Never let the LCP image ride in as a CSS background [DebugBear, web.dev]
- Preload the LCP image only when it cannot be discovered in the HTML [DebugBear, web.dev]

## 3. **LCP diagnosis by sub-parts**

- Break a slow LCP into its four sub-parts before changing anything [web.dev]
- Hold TTFB to a target under 800ms [web.dev]
- Expect resource load delay to sit near 0 to 10 percent of the total [web.dev]
- Expect resource load duration to sit near 40 percent of the total [web.dev]
- Expect render delay to sit under 10 percent of the total [web.dev]
- Fix the sub-part that is over its share and leave the others alone [web.dev]

## 4. **Reserved boxes and CLS**

- Give every img and video a width and height, or an aspect-ratio [web.dev]
- Keep every candidate in a srcset at one shared ratio [web.dev]
- Sit every embed in a sized wrapper before anything loads [web.dev]
- Own the CLS consequence of a missing box at this desk [web.dev]
- Take the CSS craft of the boxes themselves from front_end_css_method [web.dev]

## 5. **No render-blocking by accident**

- Never chain stylesheets with @import [DebugBear]
- Never place a synchronous third-party script in the head [DebugBear]
- Give ordered scripts defer so they run in sequence after parsing [DebugBear]
- Give independent scripts async so they run the moment they arrive [DebugBear]
- Self-host or inline a third-party stylesheet when it is the last blocking request [DebugBear]

## 6. **Font loading**

- Ship WOFF2 only [web.dev]
- Subset every face to the characters the page actually uses [web.dev]
- Preload at most two above-the-fold faces [web.dev]
- Carry crossorigin on every font preload [web.dev]
- Choose font-display on purpose, never by default [web.dev]
- Use swap for display faces [web.dev]
- Use optional for body faces [web.dev]
- Preconnect both origins when the font CSS is hosted elsewhere [web.dev]
- Hold the total font payload to a guide of under 100KB [web.dev]
- Take the fallback-matching craft from front_end_typography_method [web.dev]

## 7. **INP insurance**

- Treat any task over 50ms as a long task [web.dev]
- Paint the visual response to an interaction first [web.dev]
- Yield to the browser before doing heavy work after that paint [web.dev]
- Suspect third-party widgets first when INP runs bad, because they are the usual killers [web.dev]

## 8. **Image weight**

- Serve WebP or AVIF, with a picture fallback for older engines [Patrick Stox, web.dev]
- Never serve an image wider than its rendered width times the device pixel ratio [Patrick Stox, web.dev]
- Give responsive images a srcset range with honest sizes [Patrick Stox, web.dev]
- Lazy-load images below the fold and nothing above it [Patrick Stox, web.dev]
- Audit every image byte count and served width against its rendered size [Patrick Stox, web.dev]
- Record that audit in every build report [Patrick Stox, web.dev]
- State the added initial-load weight as a number in every build report, as the house rule already requires [Patrick Stox, web.dev]

## 9. **Budgets as safeguards**

- Set the budget from the representative worst of the recent data [CSS Wizardry]
- Never set a budget worse than the page performs now [CSS Wizardry]
- Never set a budget as an aspirational target the page has never met [CSS Wizardry]
- Start with TTFB 1s, Start Render 2s, LCP 2.5s, CLS 0.1, and TBT 200ms when no data exists yet [SpeedCurve]
- Name any regression past the budget line as a defect in the build report [CSS Wizardry, SpeedCurve]

## 10. **GitHub Pages caching truth**

- Expect the host to send Cache-Control max-age=600 on everything [SpeedVitals]
- Expect no custom headers from this host, ever [SpeedVitals]
- Re-read the served bytes after every push until they match what was pushed [SpeedVitals]
- Keep assets few and small, because the host gives no long cache to hide behind [SpeedVitals]
- Never promise long-cache performance on this host [SpeedVitals]

## 11. **Field measurement amendment (P-172 redo tranche-one amendment of 2026-11-18)**

- Judge the pass numbers in section 1 in the field, at the 75th percentile, segmented by form factor, and pass the page only when all three vitals pass there in that segment [web.dev; SpeedCurve]
- Expect field and lab figures to diverge, and treat the size of the divergence as information about real conditions, not as an error in either run [web.dev; SpeedCurve]
- Never measure INP from a load-only lab run, because there is no interaction to measure; treat total blocking time as a proxy for responsiveness risk and never as a substitute for INP [web.dev]
- Attribute INP by phase before touching code: split the interaction into input delay, processing time, and presentation delay, and fix the phase that owns the time [web.dev]
- Use CrUX to show that a problem exists, never to show its cause; cause attribution requires the page's own field data, such as RUM timings with interaction attribution [web.dev]
- Carry the INP calculation quirks into every read: the reported value tracks the worst interaction for most pages, interactions inside iframes are a blind spot in the standard field read, and a bfcache restore resets the interaction set [web.dev]
- Give a page with no field data no field verdict; its honest baseline is a fixed lab configuration, repeated, with the median run filed and labelled lab [SpeedCurve]
- When RUM and CrUX disagree, run a cohort check before a code check: compare device, connection, geography, and page cohorts first, because a cohort difference explains most disagreements before any code does [web.dev; SpeedCurve]
- Read TTFB as a sum of its parts (redirects, connection setup, request and response phases) when diagnosing it, rather than as one opaque number. Reading state: excerpt-grade. This item enters from an excerpt; its article was rate-limited and never opened in full, and it is labelled excerpt-grade on this face and in the sources file until a full read replaces it

## 12. **Left out on purpose**

- SSR and hydration advice stays out, because this house ships hand-built static pages on GitHub Pages and has no app server to render on
- Service-worker precaching stays out, because this house ships hand-built static pages on GitHub Pages and the pages revalidate fine inside the 10-minute cache
- Early Hints and server tuning stay out, because this house ships hand-built static pages on GitHub Pages and controls no server knobs
- SPA code splitting stays out, because this house ships hand-built static pages on GitHub Pages and there is no bundle to split
- Image CDN services stay out, because this house ships hand-built static pages on GitHub Pages and optimises its few assets by hand
- Paid RUM monitoring contracts stay out, because this house ships hand-built static pages on GitHub Pages and reads its numbers from lab runs and free field data
