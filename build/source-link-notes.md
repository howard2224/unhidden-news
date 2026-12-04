# Source-link standing notes, 2026-12-03: the Reuters 401 on story 178

Under Kali's website audit (medium item 1, relayed 2026-12-03
~17:47 CT): the outbound Reuters source link on story 178,
"Independent Tests Find No Lead Contamination Downwind of the
Iowa Lead Azide Blast," returns 401 where it stands on the front
page and on the article page. The cure order: cure the link to a
working source address, or name the standing on the story's face.

## The investigation

- The address of record (the story record's source_url, rendered
  unchanged on the front page card, the story page, and the
  article page):
  https://www.reuters.com/business/environment/independent-tests-find-no-contamination-downwind-iowa-lead-azide-blast-2026-12-03/
- Its answers on 2026-12-03 ~17:49 CT: 401 to a plain fetch and
  401 to a browser-user-agent fetch. The response headers name
  the cause: CloudFront serving a DataDome bot wall
  ("x-datadome: protected", "HTTP 401 HTTP Forbidden"). The
  audit's own link check read the same 401.
- The piece itself is real and is the story's receipt: the search
  index's cached copy of the page carries the full report (the
  University of Iowa team's 19-page report, the EPA match, the
  November 25 detonation at the Iowa Army Ammunition Plant), and
  Reuters's own Threads post of the same day promotes the piece.
  The record's check line already treats the mark as Reuters's
  claim, the receipt not re-checked here.
- No working address for the same piece stands. Searches for a
  syndicated copy of record (Yahoo, AOL, Investing, MSN) found
  none; the article's AMP form and its ?output=1 form answer the
  same 401; the Wayback Machine holds no snapshot of the
  address. Reuters's Threads post is a social post pointing back
  at the same walled address, not a copy of the report, so it
  cannot carry the receipt.

## The cure taken: the standing named on the story's face

With no working address standing, the receipt line for story 178
now names the standing in plain words beside the link, on every
surface the receipt line stands (the front page cards, the story
page, the article page, the beat hub, the Blindspots page). The
link itself and the record stand unchanged; the note stands in
build/source-link-notes.json, an overlay the build consults
(link_note_for in build.py): an entry applies only where the
entry's source_url matches the record's source_url exactly, so
the note can never land beside a different link, and a future
re-pull carrying a cured address drops the note on its own. The
record was never written.

The note's exact words, standing for the Writing desk's gate:
"The source page is not reachable from here right now (Reuters
answers 401)."

## Standing entry

- 178 (www.reuters.com): the record's source address, walled at
  401 by the host's bot protection. Note as above.
