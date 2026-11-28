# Backlog

Open work on this repository, written so a later session can pick it up. An item goes once it is done.

## Open questions

Questions for the owner, asked one at a time (CLAUDE.md, Questions: one at a time). A question goes once it is resolved.

1. The caption of the SPS photo (https://github.com/Ivor-Juechtern-UG/www/pull/27): name Daniel Buschatzky's role? The owner suggests "Ivor Jüchtern with Phoenix Contact's speaker for the PLCnext Community, Daniel Buschatzky", the LinkedIn link right after the name. Public sources: the PLCnext Community's webinar page of 19 May 2022 calls him "technology manager for the automation system PLCnext Technology from Phoenix Contact" and "product owner for the PLCnext Store"; he speaks at the community's webinars and answers in its forum. None calls him the community's speaker, and in German "Sprecher" reads as spokesperson. Recommendation: ask Daniel for the title he wants; until then a wording the sources carry, such as "Ivor Jüchtern with Daniel Buschatzky of Phoenix Contact (PLCnext Technology)".
2. "Use case", not "case study" (the owner, 28 November 2026): the English texts now say "use case" ("Read the use case"). Which German word replaces "Fallstudie" (button "Zur Fallstudie", the SPS sentence, the photo's description)? "Anwendungsfall" (the literal translation), "Anwendungsbeispiel", or "Use Case" as in English. Recommendation: "Anwendungsbeispiel" ("Zum Anwendungsbeispiel"), the usual German word for a project a manufacturer shows.
3. A feature for generator.js? It has none for photos beyond removing metadata (and keeping them upright): an image in an article becomes a plain `<img>` with its caption, no link to a larger version, no smaller version for the page. The SPS photo on the home page links to its full size by hand, in the template, with two sizes prepared by hand. Should generator.js do this for every photo: show a smaller version on the page and link it to the full-size file? It would need a way to resize images (a new dependency, or the sizes still prepared by hand). Recommendation: not now; only if more photos should open at full size.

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
