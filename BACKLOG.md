# Backlog

Open work on this repository, written so a later session can pick it up. An item goes once it is done.

## Open questions

Questions for the owner, asked one at a time (CLAUDE.md, Questions: one at a time). A question goes once it is resolved.

The event box for World of Concrete Europe 2027 (21 to 24 April 2027, Paris-Nord Villepinte) is built, with the logo retraced as SVG. Its texts are drafts; the owner wrote a first text on 3 December 2026, which is being reviewed:

> We are attending EVENT NAME FROM TO IN PARIS.
>
> We will bring our study on Gas Replacement with Renewable Energy, Measurement and Utilisation of Missed Opportunities in Precast Concrete Plants, as well as our energy management capabilities and our capabilities to steer machines, processes and procurement based on available and predicted energy.

The text as reviewed so far (the study is the full work; the use case below the box is a derived and much shortened part of it, decided 3 December 2026; procurement means both, of energy and of materials; the energy management capabilities and the capabilities to steer are two things, both named; decided the same day):

> We are attending World of Concrete Europe, from 21 to 24 April 2027 in Paris.
>
> We will bring our study on precast concrete plants: how to replace gas with renewable energy, and how to measure and use missed opportunities. The use case below is a short excerpt from this study. We will also bring our energy management capabilities, and our capabilities to steer machines, processes and the procurement of energy and materials, all based on the energy that is available now and the energy that is predicted.

> Wir nehmen an der World of Concrete Europe teil, vom 21. bis 24. April 2027 in Paris.
>
> Wir bringen unsere Studie über Betonfertigteilwerke mit: wie man Gas durch erneuerbare Energie ersetzt, und wie man verpasste Gelegenheiten misst und nutzt. Das Anwendungsbeispiel unten ist ein kurzer Auszug aus dieser Studie. Außerdem bringen wir unsere Kompetenz im Energiemanagement mit, und unsere Kompetenz, Maschinen, Prozesse und den Einkauf von Energie und Material zu steuern: alles auf Grundlage der Energie, die jetzt verfügbar ist, und der Energie, die vorhergesagt wird.

Open, before the text goes on the site:

1. **The label in German**: "Messe" (as now) or "Event"?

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

