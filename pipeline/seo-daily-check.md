# The daily SEO check: Unhidden News

Filed by Guru, Search and SEO Content, on Will's order GZ-2026-12-07-0014 (2026-12-06). Home: pipeline/seo-daily-check.md in the unhidden-news repo, beside the pipeline's own checks. The check runs every morning and reports to the main chat. The per-publish live check (pipeline/check_live.py) proves each new story at its landing; this check proves the whole site, every morning, as it stands. The lane standard it enforces is skills/seo.md as reconciled on 2026-12-06 (completeness governs the description rules).

## The set

Every address in sitemap.xml, read as served from https://news.followyourwill.com, plus the two sitemaps and robots.txt themselves. Nothing is checked from the build's own files or a desk's report; the served page is the only evidence.

## The checks, in order

1. Page answers: every address in the set answers 200.
2. Titles: present on every page, unique across the set, none carrying an em dash.
3. Descriptions: present on every page and unique. On story and article pages, each description measures 150 to 160 characters on the served (escaped) form and ends whole, at a sentence end. A description cut mid-thought fails by page, whatever its length. Homepage and hub descriptions are held to completeness and uniqueness.
4. Canonicals: self-referencing on every page in the set. Story pages where the article stands hold the forwarding shape to the article, and no page links to a stub address.
5. Schema: NewsArticle on every article page, author Organization "Unhidden News", publisher Organization "Unhidden News" with parentOrganization "Gate Zero". The anchor's name stands off the schema under Will's nameless public-voice order of 2026-12-26; an author reading "Unhidden News" passes this check, and any personal anchor name in the author or publisher field fails it. Dates full on every article, never a bare month, with datePublished, dateModified, the page's own date, and the sitemap's lastmod agreeing by day.
6. Sources: a sources section stands at the end of every article.
7. Share tags: og:title, og:description, og:image, and the twitter card and image stand on every article page, the image the story's own. Every hub page carries an og:image.
8. Images: each story's image a real credited photograph under the image rules in skills/seo.md, its credit standing under it. No AI-generated image in any slot.
9. Sitemaps and robots: the main sitemap current, lastmod standing on its entries; the news sitemap holding its entries inside the two-day window; robots allowing all and naming both sitemaps.
10. The weave: zero orphans, zero dead ends, no page deeper than three steps from the homepage, nothing in the set unreached.
11. The pushed stories: the previous day's social posts checked against their pages under the site-side push check (the post's address is the story's canonical article page, live, in the sitemap, its title reading as the post's headline reads).
12. The Google side, each claim on its own line, never merged: the Search Console property verified or the block named in the words the sign in gives; sitemaps submitted or not; pages indexed and seen-not-indexed as the Console reports them; clicks, impressions, and average position with the exact dates the read covers. A figure the read did not reach stands as unread, never estimated. The account of record for all of this work is howard2224@gmail.com, on Will's correction of 2026-12-09 (first given 2026-12-07); no other account is used, and any block stands reported under that address.
13. The favicon: the homepage's icon link read as served, the icon file answering, its format and size read off the file itself against Google's rule (a square whose side is a multiple of 48 pixels, in a format Google takes, and crawlable under robots). The search-result standing is reported as its own claim, as Google shows the result that day, never merged with the served claim: a cured icon and a shown icon are two standings, and the report names each. Where the served icon stands and the shown icon does not, the report names the recrawl ask and where that ask stands.

## The report and the cures

The morning report goes to the main chat: standings first, then every gap by page and rule. Cures route the same morning: build faults to Front-End, record faults to the News desk, wording through the Writing gate, each cure verified by a read-back at the live destination after it deploys, and the next morning's check reads the cured pages again. A check that could not run, in whole or in part, reports that by name, with the step that clears it; a silent morning is a failed check.
