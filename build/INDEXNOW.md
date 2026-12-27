# IndexNow on Unhidden News

Set up 2026-12-26 so new pages reach Bing fast. ChatGPT search leans on
the Bing index, and IndexNow is the road that tells Bing the moment a
page lands or changes.

## What stands

- Key file at the site root: `f0c536813103ed301d2147c15655d282.txt`,
  holding the key as its only line. It answers live at
  https://news.followyourwill.com/f0c536813103ed301d2147c15655d282.txt
- Ping step: `build/indexnow_ping.py` (Python 3). It reads the key from
  the key file, so the key lives in exactly one place.

## The habit for every publish

After any build that lands new or changed article or story pages, run:

    python3 build/indexnow_ping.py <each new or changed page URL>

or pass a text file of URLs, one per line:

    python3 build/indexnow_ping.py --file urls.txt

IndexNow answers 200 or 202 when a submission is accepted. Anything
else means the ping failed and the URLs were not reported.

## Still open, and whose hand it needs

Bing Webmaster Tools itself stands outside this setup. Site
verification, the sitemap submission inside the console, and the
IndexNow dashboard all need Will's sign-in at My Desk. The key file
above is also the file Bing Webmaster Tools can use for verification
by file if that road is chosen.
