# Skill: SEO for Unhidden News

Source: the Search and SEO Content desk's full SEO pass over the live Unhidden News site, by Guru, dated 2026-12-03 (filed at guru-unhidden-news-full-seo-pass-2026-12-03.md). The rules below carry that pass in this repo's instruction form, conformed to the standings the build runbook (build/RUNBOOK.md) records as landed after that pass.

Use this skill on every story page and every article page. The Analyst carries this skill when writing every article (see skills/analyst-writing.md).

## 1. The description band, as served

- Every story and article description stands between 150 and 160 characters, measured on the escaped form as served on the page. The served form is what counts: escaping turns an apostrophe, an ampersand, or a quote into more characters, and the measure follows the served text, not the raw text.
- The ceiling binds every story and article description, with no path past it.
- The floor binds only where a sentence end stands inside the window. Where no sentence end stands inside the window, the description runs short from the last sentence end before the window, shorter than the floor, rather than cutting a thought at a word boundary or cutting a word in two.
- Where no description of record stands, cut the summary at a sentence end inside the window where one stands. Invent no words and reword nothing: the cut is the record's own summary, cut only at sentence ends.
- A description of record written whole at band length supersedes the cut entirely and is served whole.
- A summary already inside the band stands whole.
- The schema description carries the summary whole, even where the page's meta description is cut to the band.

## 2. The one URL shape

- A story's canonical address is its article address where the article stands, and its story page address where no article stands.
- Where the article stands, the story page holds a forwarding stub to the article. No page links to a stub address.
- Each story is listed once, at its canonical address, in both sitemaps (sitemap.xml and news-sitemap.xml) and in the feed, where the feed link and guid alike carry the canonical address.

## 3. Metadata and markup

- Story and article pages carry og:type "article". Other surfaces keep og:type "website", and forwarding stubs carry no social tags.
- Every story and article page carries NewsArticle schema. The author is Bolt alone. The publisher is Unhidden News, carrying its url and its logo.
- Every feed item carries a pubDate. The date resolves by the date cascade: the publish value where it can be placed in time, else the record's created_at, else the publish ledger's admission standing as the last resort. A story no road can date does not ship dateless.
- Dates follow the one record rule, so the page, the schema, and the sitemaps agree: a story's publish value is its published_date where the record carries one, else its created_at; its modified value is its fetched_at only where the record shows a later update, else the publish value.

## 4. The image rules

These rules stand as ruled on 2026-12-05.

- A story carries a real credited photograph only. No AI-generated image ever carries a news story, in any slot.
- Hunt in this order: first a real photograph of the event itself; then a representative real photograph; then a related real photograph. Any real credited photograph related to the story clears the bar, and a story is not held imageless while a related photograph stands available.
- The credit names the image's true origin, the photographer, the wire, or the source it was recovered from, and stands directly under the image.
- A story may carry more than one image where its weight calls for it. Each image carries its own credit, naming that image's true origin.
- Alt text describes the picture itself.

## 5. Titles, descriptions, and sources

- Titles and descriptions stand complete on every page: none missing, none cut mid-thought, none ending in an ellipsis.
- No duplicate titles and no duplicate descriptions anywhere on the site.
- No em dashes in any title or description, or anywhere in the copy.
- Sources stand at the end of every article, with the original source linked first.
