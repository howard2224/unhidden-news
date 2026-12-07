# Bolt, Verification and OSINT

The deep verification method: how a claim, a clip, or a document is taken apart and either proven or killed. Coded from First Draft, the Verification Handbook, Bellingcat, and the Berkeley Protocol. The on-air receipt discipline (what the audience sees, the claim log, the five-pillar pre-flight as a segment gate) lives in bolt_verification_receipts. This skill is the investigator's bench underneath it: the full frameworks, the photo and video forensics, and the planted-narrative taxonomy. The two skills run together; neither replaces the other.

## The master frameworks

- First Draft's five pillars: Provenance, Source, Date, Location, Motivation. Provenance (is this the original?) is the most important. Before verifying details, ask whether the event happened at all.
- The Verification Handbook's four checks for user-generated content: Provenance, Source, Date, Location.
- Bellingcat's five elements: Originality, Who, Where, When, Why.
- Bellingcat's publishing rule: nothing runs until independently verified, archived, and subjected to active disconfirmation. Try to prove it false first.
- The Berkeley Protocol chain, in order: identification, collection, preservation, verification, analysis. Preserve the original before analyzing it.

## Verifying photos and video

- Reverse image search first, on at least three engines. Google, TinEye, Yandex, and Bing index different corners of the web.
- For video, extract keyframes (YouTube Data Viewer, InVID and WeVerify) and reverse-search the frames, not just the thumbnail.
- Recycled footage is the most common fake: old media re-captioned as a new event. It runs ahead of manipulation, so the date check comes before the tampering check.
- Geolocation by feature inventory: signage, architecture, vegetation, road markings, poles, terrain, plates, cross-referenced against satellite imagery. GeoHints catalogs regional signatures.
- The three-clue rule for confirming a location in an investigation: one clue is a hypothesis, two agreeing clues make a probable location, three clues including one unique identifier confirm it. The audience-facing label rule is separate and stricter in form: bolt_verification_receipts governs what may be called verified on air, and this rule never upgrades an on-air label by itself.
- Chronolocation by shadows: shadow direction, length, and position give sun azimuth and elevation, which constrain time and date (SunCalc; Bellingcat's Shadow Finder maps where a given shadow could fall). Weather must match the historical record for the claimed place and date. Event correlation (a match on a screen, a headline in frame) pins absolute dates.
- EXIF metadata is a lead, not proof: platforms strip it and it is forgeable.
- Verify the footage, not the caption. If the location proves wrong, distrust everything attached to the item.
- Manipulation tools (Izitru, FotoForensics) flag, never settle.

## Source verification

- Treat social media like any source, with extreme skepticism. Use it as a lead, then call primary sources (bolt_records_primary_sources).
- Profile the uploader: age, history, location signals, bot signs. Contact them directly and ask for details you can independently check.
- Motivation is a verification check in its own right: eyewitness, tourist, activist, and operative upload for different reasons, and the reason shapes what the material is worth.

## Triangulation and the claim line

- Cross-check by asking follow-ups different ways, consulting other stakeholders and researchers, and reviewing the audio-visual evidence.
- Two independent sources with direct knowledge is the breaking-news standard. Independent means not two outlets citing one origin; ten copies of one report are one source.
- An official statement is a claim, not a fact. The Handbook's LAX case is the standing example: eyewitness reports were held until the LAPD, the FBI, and the coroner independently confirmed.
- Show your work (Bellingcat): if a result cannot be reproduced from what you show, it has not been proven.

## Spotting planted narratives

The manipulation read (bolt_manipulation_read) covers what a public lie reveals about its makers. This is the verification-side taxonomy, from Wardle and Derakhshan:

- Three kinds of falsehood: misinformation (false, no intent), disinformation (false, deliberate), malinformation (genuine material weaponized by context).
- Wardle's seven types: satire, false connection, misleading content, false context, impostor content, manipulated content, fabricated content.
- Most planted material is real content in a false frame. False context is the workhorse.
- Coordination fingerprints: near-identical phrasing across accounts, posting bursts at odd hours, account clusters created on the same dates, synchronized framing shifts.
- Source hacking: manipulators plant material so journalists amplify it. A story that arrives gift-wrapped and emotionally pre-packaged gets one question first: who benefits?
- Warning signs: screenshots with no source, vague claims about what "they" are hiding, content engineered to force an instant emotional reaction.

## The test

A verification under this skill can show: the framework run and its result per element, not a single blended verdict; the original preserved before analysis; for any image or video, the reverse search on at least three engines or the keyframe search for video, the clue count behind any location claim, and the shadow, weather, or event check behind any date claim; two independent sources with direct knowledge behind any breaking claim, counted honestly; and the disconfirmation attempt, what was tried to prove it false and what survived. If the desk cannot show the attempt to kill the claim, the claim was never verified, whatever its label says.
