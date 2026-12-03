# Road A pass, 2026-12-03: real images recovered for imageless stories

Under Will's order of 2026-12-03 (every story and article carries
an image), each standing story whose record carried no renderable
image was re-attempted against its own source before the branded
card road was allowed to carry it. The record was never written;
recoveries stand in build/source-images.json, which the build
consults as an overlay. Every candidate image was downloaded and
read by eye before it was accepted: an image stands only where it
is the story's own subject, is not a generic platform card, and
carries a credit that names its origin.

## Standing set worked

20 standing stories; 6 already pictured by their records (93, 122,
135, 145, 152, 163); 14 re-attempted here.

## Recovered (5), standing in the overlay

- 47 (trenbuzz.com): the source's story photograph of the US
  Department of Housing and Urban Development headquarters,
  served as AVIF. The file was converted and read by eye in this
  pass; the overlay carries the source's own AVIF address, which
  current browsers render. Credit: trenbuzz.com.
- 83 (theoverlooked.news): the source serves the story only
  inside its edition PDF. The PDF's front page is this story, and
  its photograph (captioned by the source as an explainer image,
  the Bolivian Altiplano, Diego Delso, CC BY-SA 4.0 via Wikimedia
  Commons) was extracted from the PDF and matched pixel for pixel
  against the Commons original, Laguna Verde, Bolivia, 2016-02-02,
  DD 79-82 PAN (mean channel difference 4.35 on a 0 to 255 scale
  at the same frame). The overlay carries the Commons address and
  the photograph's own credit, not the outlet's name.
- 144 (fanchecked.com): the article's own cover illustration,
  served from the article's own folder (gavel, VPN path, blocked
  page). Credit: fanchecked.com.
- 155 (www.youtube.com): the source is a video page; its own
  served still, the video's title card (Gaza Meningitis Epidemic,
  most of the patients babies), is the story's subject exactly.
  Credit: www.youtube.com.
- 172 (www.aihustlehq.com): the article page serves no share
  image, but its body carries a photograph of the story's own
  event, the inauguration of the China-aided water supply project
  in El Salvador, flags of both countries at the podiums. Credit:
  www.aihustlehq.com.

## Credit cure, 2026-12-03 (relay's cure order, Log 1 entry 9)

- 163 (www.yeandel.co.uk): the record carries the story's own
  image and its credit ends in a dangling slash ("Department for
  Science, Innovation and Technology /"), which stood twice in
  the live front page HTML. The source page's own caption carries
  the whole form: "Photo: Department for Science, Innovation
  and Technology / Wikimedia Commons, CC BY 2.0." The overlay
  carries the record's own image address with that whole credit
  (the license included, as with 83's credit); the image itself
  is unchanged, and the record was never written.

## Not recovered (9), carried by the branded card, with reasons

- 44: the source page's only image is a watermarked Alamy stock
  comp of the Department of Justice seal, preview bars and all.
  A watermarked comp is not a publishable picture. A later pass
  could cure this if the source swaps the comp for a clean image.
- 89: the source (medindia.net) answered 403 to every fetch in
  this pass, repeated with different agents. A later pass through
  a browser session could cure this.
- 98 and 147: the source (massarbitration.co) serves one generic
  og-card.png for every story, an abstract funnel graphic naming
  no subject. A generic platform card never stands as a story's
  picture.
- 119: the source's share image is the company's own brand card
  (Veteran Services, with its tagline), not the ruling the story
  reports. The same class as a subscribe card; it does not stand.
- 148: the source's share image is its subscribe card
  (subscribe-card.jpg), the barred class, confirmed by eye again
  in this pass.
- 173: the source's share image is the platform's brand card
  (CrowdfundedWealth, with its slogan), not the SEC complaint the
  story reports.
- 178: the source (Reuters) answered 401 to the fetch; the story
  could not be read for an image from this desk. A later pass
  through a browser session could cure this.
- 179: the source page carries no story image at all; the images
  it serves are book covers and site furniture.
