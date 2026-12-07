# SKILL: FRONT-END CHECKOUT METHOD (blog harvest, 2026-11-18)

Companion method layer for the Front-End desk, harvested from research and practitioner sources under Will's blog harvest order (2026-11-18) and sifted at the desk. It sits UNDER the seated skill (`front_end_front_end`) and the house standing rules, and where anything here conflicts with them, they win. This house's law outranks every source here: no field may promise a step that is not live end to end, and a confirmation never claims a verification the page did not perform.

## 1. Field discipline

- Cap the flow at the minimum fields that complete the transaction, about 8 including card fields. The average checkout shows 11.3 fields, and 17 to 22 percent of shoppers have abandoned a purchase over complexity alone. [Baymard]
- Use a single name field and never split it into first and last, because 42 percent of shoppers type their full name into the first field anyway. [Baymard]
- Explain any field whose purpose is not self-evident, and explain the phone field above all. [Baymard]
- Mark required fields and optional fields both, and collapse optional fields behind a link instead of showing them open. [Baymard]
- Infer instead of asking: derive city and state from the postal code, and default billing to the address already given. [Baymard]
- For this house's hosted flow, ask for the buyer's email plus the rail's own card fields and nothing more.

## 2. Error handling

- Validate inline on blur, never on keystroke and never on first focus, and clear the error the moment the field turns valid. The best variant in the reference study measured +22 percent success and −22 percent errors. [Wroblewski; Baymard; NN/g]
- Place each error beside its field, make it specific and constructive, and preserve the buyer's input. [NN/g; Baymard]
- Never carry an error by colour alone or by a summary at the top of the page alone. [NN/g; Baymard]
- Never put a reset button on a checkout form. [NN/g]
- Build the semantic error architecture (label association, describedby wiring, focus movement) from `front_end_accessibility_method`, which governs it.

## 3. Card mechanics

- Auto-format the card number with spaces as the buyer types it. [Baymard]
- Format the expiry exactly as it is printed on the physical card. [Baymard]
- On a hosted rail, verify the rail's element settings actually produce both behaviours before the page ships.

## 4. Total cost early

- Treat extra costs as the top fixable abandonment cause, at about 40 percent of abandonments, and remember that 12 percent of shoppers abandon because the total was not visible up front. [Baymard]
- Show the same price with the same inclusions named at the CTA, on the checkout, and on the confirmation.
- Name any tax or fee before the pay button, never after it.

## 5. Trust carried by the rail

- Expect distrust over card details to drive about 19 percent of abandonment, and know that recognition of the actual payment brand outperforms generic trust seals. [Baymard]
- Name the real processor in the payment choice label.
- Fail any invented seal, and fail any payment brand shown that is not actually offered.

## 6. Method presentation

- Offer the two or three payment methods that matter, ordered by relevance. [Stripe; Baymard]
- Lay methods out as a vertical list once there are more than three, and put express options before manual card entry. [Stripe]
- Show only real working rails. A method joins the page the day its link is real and never before, because a subgroup of buyers relies on third-party options and will look for the one you named. [Baymard]

## 7. Currency consistency

- Keep the amount and the currency identical at the CTA and on the checkout. [Stripe]

## 8. Confirmation practice

- Let the buyer verify the purchase on the page itself, without waiting for an email to arrive. [Baymard]
- State what was bought, how much it cost, and the payment reference as the matching key. [Baymard]
- State what the house checks and where it checks it, and carry the next step as an action the buyer can take. [Baymard]
- Make the review state and the confirmation state look unmistakably different, especially on mobile. [Baymard]

## 9. Accounts after, never before

- Never gate the purchase behind account creation, which drives 18 to 19 percent of abandonment. [Baymard; Shopify]
- Place any account offer at confirmation or after it. [Baymard; Shopify]

## 10. Mobile

- Give every field the correct keyboard and the correct autocomplete token. [Baymard]
- Turn autocorrect and autocapitalize off for email and name fields. [Baymard]
- Make errors visible without scrolling at phone width, and run a separate mobile pass as a mandatory step rather than a spot check. [Baymard]
- Size tap targets at about 44 to 48px.
- Keep the flow single-column, and fail any two-column field row at phone width.
- Build form labels and field semantics from `front_end_accessibility_method`, which governs them.

## 11. Guest first

- Make guest checkout the default path and the most prominent one. [Baymard]
- Put the word Guest in the label, because shoppers scan for it. [Baymard]

## 12. Flow shape

- Build one page or clearly collapsed steps. [Shopify; Stripe; Baymard]
- Give the flow a progress indicator only past about five steps, where it earns its place. [Stripe]
- Collapse each completed step into a one-line summary with a way back to it. [Baymard]
- Govern form friction here under one rule: delete a field, delay it, or derive it. The landing-page side of friction lives in `front_end_landing_method`.

## 13. **Around the rail amendment (P-172 redo tranche-one amendment of 2026-11-18)**

- Treat the entry page's post-payment promises as true only if the rail settings behind them match them; a promise the rail is not configured to keep is a false promise, and the page fails until page and rail agree [Stripe]
- Configure brand continuity across the boundary on the rail itself (name, mark, and colours on the hosted surface) and match it on the entry page, so the buyer crosses one continuous surface rather than two designs [Stripe]
- Decide the matching identifier before the buyer leaves for the rail, and name on the entry page what the buyer should enter or expect to match, so the return can be tied to the purchase without guesswork [Stripe]
- Never treat arrival back on the page as evidence of payment; fulfillment follows the rail's confirmed payment state, read from the rail, which is Stripe's own fulfillment doctrine [Stripe]
- Treat the checkout session id as a lookup key, not a credential, and expose no personal details on the return page keyed on it alone [Stripe]
- Build three distinct return states, paid, failed, and still processing, each with its own copy and its own follow-up action; never let one generic return page stand for all three [Stripe]
- Remember that Stripe creates every receipt and emails almost none by default; receipt timing follows payment confirmation, not order completion, and an invoice PDF is a separate opt-in artefact, not part of the default receipt [Stripe]
- Know that Stripe-native recovery does not exist for a bare Payment Link; native recovery belongs to API-built sessions only [Stripe]
- Treat any recovery email as promotional email, with the buyer's consent as a hard precondition, never as a transactional message the house may send freely [Stripe]
- Write recovery copy that claims only what the system performs: no holds, expiries, or scarcity the system does not actually enforce [Stripe]
- Reading state, excerpt-grade: the limits on accelerated-entry promises (what express entry may and may not promise about steps skipped) enter at excerpt grade, from excerpts rather than a full read, and are labelled as such here and in the sources file [Stripe]
- Reading state, excerpt-grade: the separation of Shopify's own checkout surfaces from pages this house controls enters at excerpt grade, from excerpts rather than a full read, and is labelled as such here and in the sources file [Shopify]

## Left out at the sift

- Dark patterns and pre-ticked add-ons: they conflict with the house honesty law and with the trust data in section 5.
- Checkout upsells: a one-sitting page has one errand, and an upsell is not the buyer's.
- BNPL promotion: financing theatre for a $250 sitting.
- Vendor uplift numbers as targets: Stripe and Shopify figures are their own marketing, not benchmarks for this house.
- Enterprise A/B testing and personalisation infrastructure: it cannot run on a static page.
- Trust-seal programmes: section 5 covers why the rail's own name does the work.
- CAPTCHA on checkout: a measured 8 percent failure cost charged to honest buyers.
