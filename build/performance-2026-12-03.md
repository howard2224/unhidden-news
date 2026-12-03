# Unhidden News site: performance measurement, 2026-12-03

Measured read-only against the live site at
https://news.followyourwill.com, standing head
78cc971419b4c78783885797d3304f689248d62f ("Picked cycle: backfill
extension lands, six pictured picks on the site"). The picked set
at measurement time: 12 stories, 6 carrying images.

## Method

- Served HTML byte size: the full HTML document as served
  (curl size_download), one figure per page, stable across the
  three fetches.
- Request count: counted from the page's own markup. One request
  for the HTML document itself, plus one per stylesheet link, one
  per font stylesheet link (the single Google Fonts CSS request),
  one per script with a src, and one per img with a src standing
  in the markup. Preconnect hints are not requests and are not
  counted. Image counts include pictured cards standing in a
  page's bands, since a reader's browser fetches those too.
- Timing: curl time to first byte and full HTML download time,
  three fetches per page, median reported with all three values
  kept in the working record.

## Method limits, named on the face of this report

The sandbox network is not a reader's network. Every fetch here
crosses the sandbox egress proxy, which re-signs TLS and adds its
own latency, so the timing numbers run slower and noisier than a
reader's direct fetch and cannot be read as a field measurement.
The timings are kept as the build's weight evidence only: the
served byte sizes and the markup request counts are exact, and
the timings show the pages are light enough that download time
tracks first-byte time closely (the HTML arrives in one short
fetch once the first byte lands). No browser rendering, no font
file fetches, and no image download weights are measured here;
image files live on the stories' own source hosts, outside this
site's build weight, and their sizes are not counted.

## Results

| Page | Served HTML bytes | Markup requests | Time to first byte, median (3 fetches) | Full HTML download, median (3 fetches) |
| --- | --- | --- | --- | --- |
| Front page (/) | 33,868 | 6 (HTML, 1 stylesheet, 1 font CSS, 1 script, 2 images) | 0.502 s | 0.531 s |
| Pictured story page (story 152) | 18,992 | 7 (HTML, 1 stylesheet, 1 font CSS, 1 script, 3 images) | 0.589 s | 0.626 s |
| Imageless story page (story 155) | 18,811 | 7 (HTML, 1 stylesheet, 1 font CSS, 1 script, 3 images) | 0.745 s | 0.754 s |
| Beat hub (Courts & Filings) | 17,935 | 7 (HTML, 1 stylesheet, 1 font CSS, 1 script, 3 images) | 0.553 s | 0.577 s |

Notes on the numbers:

- Every page carries the same shell weight: one local stylesheet
  (/assets/style.css), one Google Fonts stylesheet request
  (Playfair Display and Inter), one local script (/assets/site.js),
  and two preconnect hints that cost no request.
- Story 155 carries no image of its own. The 3 image requests on
  its page are pictured cards standing in its bands, the same
  band images the pictured story page and the hub carry. The
  imageless page's HTML is the smallest story page measured by
  only a small margin, because the shell and bands dominate.
- The front page is the heaviest HTML at 33,868 bytes, as the
  page carrying the whole picked set's standings.
