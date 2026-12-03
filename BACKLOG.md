# Backlog

Open work on this repository, written so a later session can pick it up. An item goes once it is done.

## Open questions

Questions for the owner, asked one at a time (CLAUDE.md, Questions: one at a time). A question goes once it is resolved.

The event next year (asked for on 3 December 2026): World of Concrete Europe 2027, alongside INTERMAT in Paris (https://www.intermatconstruction.com/en/woce/presentation). To be announced on the home page in a box of its own between the introduction and the use case, in the same design: "Event" where the use case says "Reference", the name of the event as the title. It is an additional showcase of the use case (energy optimisation for precast concrete), after SPS 2026; the draft text says so without naming who presents it: "Our use case below, energy optimisation for precast concrete, will be showcased once more: at the European meeting place of the concrete industry, alongside INTERMAT." A mockup is made. Confirmed on the organisers' page: 21 to 24 April 2027, Paris-Nord Villepinte Exhibition Centre.

- **The logo** of World of Concrete Europe sits below the text, as the logos in the use case. The owner: use their original as it is, do not change it. The organisers' own version for a white background is a JPEG of 576 x 288 on the WOCE page (`/-/media/Project/Comexposium-Master1/Master1-intermat/woce/world-of-europe-europe-logo.jpg`), slightly soft on a phone. There is no SVG of it: the brochure has it only as pictures (white, for dark backgrounds), and the official media kit (https://media-kit.io/intermat-2027/) has SVGs of the INTERMAT logo only. A sharp version (SVG or EPS) would have to come from the organisers; the file can then be swapped.
- **The texts** (label, text, button, in both languages): the owner writes them later. Still open there: "Messe" or "Event" as the German label (the mockup says "Messe").

## 1. Photos with GPS locations, still reachable through old pull requests

Found on 24 November 2026. The history of `main` was cleaned of these photos, but GitHub keeps every pull request's commits, and anyone can still open the photos through the pull requests https://github.com/Ivor-Juechtern-UG/www/pull/1, https://github.com/Ivor-Juechtern-UG/www/pull/2 and https://github.com/Ivor-Juechtern-UG/www/pull/3 ("Files changed"). No branch reaches them any more. Both carry GPS coordinates of where they were taken:

| File | Blob |
| --- | --- |
| `main.jpeg` | `5df89a36cd` |
| `content/renewable-energy/the-grid/images/1.jpeg` | `3f4c1e2650` |

The live site is not affected: the build removes photo metadata (generator.js), and the photos on `main` carry no location.

To remove them, one of:

1. **Ask GitHub Support** to remove these three pull requests and their cached views (GitHub Docs: "Removing sensitive data from a repository", the part on pull requests and support).
2. **Recreate the repository** from the clean `main`: a new repository, `main` pushed to it, statichost.eu pointed at it, the old one deleted. Open pull requests and their discussions do not come along.

Done when a scan of every ref finds no image with GPS data:

```
git fetch origin '+refs/pull/*/head:refs/remotes/pr/*' '+refs/heads/*:refs/remotes/origin/*'
```

then read the EXIF of every .jpg, .jpeg, .png and .heic those refs reach.

## 2. Home page, reference box: the three logos on one line on the phone

Asked for on 28 November 2026, not urgent ("not really a problem, but one line would be better"). At phone width (390 px, iPhone) the logos of De Hoop Pekso and Oliva Energy sit side by side and Phoenix Contact wraps onto a row of its own. The row is 358 px wide; the logos are 80 px (square), 102 px and 169 px wide, with gaps of 40 px (`2.5rem`), 431 px in all. To fit, the phone layout (`@media (max-width: 768px)` in `templates/style.css`) needs smaller logos, a smaller gap, or both: about 70 px less. Mockup first (desktop and phone), as for every visual change.

## 3. Later, only if more photos should open at full size: a feature for generator.js

Decided on 29 November 2026: not now. generator.js removes metadata from photos and keeps them upright, nothing more: an image in an article becomes a plain `<img>` with its caption, without a link to a larger version and without a smaller version for the page. The SPS photo on the home page links to its full size by hand, in `templates/index.html`, with both sizes prepared by hand (`sps-2026.jpg`, 900 x 1200, and `sps-2026-large.jpg`, 1932 x 2576). If more photos should do the same, generator.js could make the smaller version itself and link it to the full-size file; it would need a way to resize images (a new dependency).

## 4. Two images on `main` still carry harmless metadata

Found on 29 November 2026 with `tools/check-photos.py`. Nothing private and no location, but CLAUDE.md asks for no metadata at all:

- `content/computer-science/death-by-quality/images/mutation-tests.png`: EXIF and XMP with its resolution (144 dpi), its size and the comment "Screenshot".
- `templates/images/references/phoenix-contact.png`: text chunks with the dates the file was saved (`date:create`, `date:modify`, `date:timestamp`).

The published site is not affected (the build removes metadata). To do: save both without metadata, check that they look the same pixel by pixel, and run `tools/check-photos.py` until it finds none.

