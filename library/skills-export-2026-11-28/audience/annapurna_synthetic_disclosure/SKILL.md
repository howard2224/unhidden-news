# Synthetic Disclosure

How this desk discloses synthetic personas and AI involvement before anything publishes, and which claims a synthetic persona may never make. Coded from the Sandman harvest sift of record, Territory E, angle 42, for Annapurna, the Audience and Growth desk.

## Patch: Disclosure stack

State: PLACED

Provenance: Territory E, angle 42. Evidence state per the Sift of Record, section 5, item 24: Territory E rests on search excerpts, with full page reads only in angle 42 (2 pages). The trust figures behind the disclosure direction (the DeyNix synthesis, the TikTok dataset, and the Reuters Institute comfort figures) support direction only and are never quoted as numbers in this skill. This patch installs as PLACED, not settled, until the full page recheck lands.

### (a) The five-layer disclosure gate

- Before publish, all five layers are in place: the platform label is set; the persona identity is stated in the bio and About where a new viewer lands; a named human carries the responsibility line; sources are stated for factual claims; and disclosure and originality are checked as two separate gates.

- A piece that passes the originality check has not thereby passed disclosure, and a piece that passes disclosure has not thereby passed originality. Each gate is checked on its own before publish.

### (b) The news disclosure rule

- On news channels, disclosure is always on and always prominent, with a spoken or on-screen line inside the video itself, not only a description label.

- Run with the Bolt desk.

### (c) The disclosure wording rule

- The AI role is stated plainly, and a human role is claimed only where it is real and specific; generic reviewed-by-a-human reassurance is banned.

- Run with Thoth.

Test: Take any published piece from this desk. Confirm the platform label is set, the persona identity stands in the bio and About, the responsibility line names a human, factual claims carry stated sources, and disclosure and originality were checked as two separate gates. On a news channel piece, confirm the disclosure line appears inside the video itself, spoken or on screen, not only in the description. Read the disclosure wording: the AI role is stated plainly, any human role claimed is real and specific, and no generic reviewed-by-a-human reassurance appears. Any missing layer fails the patch.

## Patch: Banned claims list for synthetic personas

State: PLACED

Provenance: Territory E, angle 42. Evidence state per the Sift of Record, section 5, item 24: Territory E rests on search excerpts, with full page reads only in angle 42 (2 pages). This patch installs as PLACED, not settled, until the full page recheck lands.

- No product use, health or body, taste, personal history, or I-was-there claims by a synthetic persona, in content or in sponsor copy.

- The ban covers all five claim types: claims that the persona uses a product, claims about health or the body, claims of taste, claims of personal history, and claims of having been present at an event.

- Run with the Ads desk.

Test: Scan the persona's content and sponsor copy for first-person claims in the five banned types: product use, health or body, taste, personal history, and I-was-there presence. Any claim of any one type, in content or in sponsor copy, fails the patch.

## Available connectors

- [YouTube](/opt/hatch/connectors/youtube/CONNECTOR.md), [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md), [Threads](/opt/hatch/connectors/threads/CONNECTOR.md), and [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for checking disclosure labels, bios, and About sections where a new viewer lands.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Sources and provenance](references/sources.md) for the research and publications each patch in this skill was coded from, kept beside the skill.
