# CLAUDE.md

The website of Ivor Jüchtern UG, https://ivorjuechtern.de: German at the top level, English under `/english/`. It is a static site built by [generator.js](https://github.com/dahoum/generator.js) from Markdown in `content/` and the templates in `templates/`.

## Branches and pull requests: the most important rule

The owner asked for this, and it comes before everything else in this file.

- **Never push to `main`.**
- Every change goes on a branch and into a pull request: create the branch, push it, open the pull request.
- **Never merge a pull request**, not even with auto-merge: only a human merges.

## Questions: one at a time

The owner asked for this too, and after the rule above it matters more than anything below. A long list of questions is overwhelming, and hard to answer together with its follow-ups.

- Write your questions into `BACKLOG.md`, under **Open questions**, as they come up, not into a reply. A question goes from there once it is resolved; what was decided goes where it belongs (the code, a document, an item of the backlog).
- Ask **one question per message**. Say where you are, for example "Question 2 of 5", and give your recommendation with it when you have one.
- Stay on that question until it is resolved: discuss it, ask its follow-ups, then go on to the next one on the list.
- A new question that comes up along the way, from the discussion or from the work, goes into `BACKLOG.md` too, and is asked in its turn.
- Go on until the list is empty. Questions still open when the work stops stay in `BACKLOG.md`, so the next session picks them up there.

## Working on this repository

- Refer to a pull request always by its full link, for example `https://github.com/<owner>/<repo>/pull/24`, never by its number alone.
- For visual changes, show a mockup first (screenshots of before and after, desktop and phone) and wait for approval before building. The owner reviews on an iPad and a phone.
- Check every page at desktop width and at phone width (390 px, iPhone): nothing may scroll sideways, long German words must hyphenate, not run off the screen.
- When a change should not alter the look (a clean-up), compare screenshots of every page before and after, pixel by pixel.
- The owner often dictates by voice, so words can be mistranscribed. Ask when a request is unclear; never guess at something hard to undo.

## Build and deploy

```
npm ci
npm run build        # writes public/
```

- statichost.eu builds the site on every push to `main` (`statichost.yml`: `npm ci && npm run build`, publishes `public/`). `public/` is never committed.
- generator.js is pinned by commit in `package-lock.json` (`resolved: …generator.js.git#<commit>`). To use a new generator version: the owner merges its PR in dahoum/generator.js **with a merge commit** (a squash would drop the pinned commit), then update `version` and the commit in `package-lock.json`, and check that `npm ci` installs it.
- `generate.js` holds the settings: `siteUrl`, and the languages `de` (path `''`) and `en` (path `english`).

## Content

```
content/<section>/<lang>-<slug>.md            section name, per language
content/<section>/<article>/<lang>-<slug>.md  article, per language
content/<section>/<article>/images/           shared by both languages
```

- The file name gives the language and the address: `de-das-netz.md` becomes `/erneuerbare-energie/das-netz.html`, `en-the-grid.md` becomes `/english/renewable-energy/the-grid.html`. The folder pairs the translations.
- Section name file: `title` (required) and `order`. Text below its frontmatter is the section's introduction on the home page. `order` sets the place of the section on the home page, lowest first (Renewable Energy 1, Computer Science 2); a section without it comes after those with one, by folder name. Give both languages' files the same `order`. Articles within a section are ordered the same way, by the `order` in their frontmatter.
- Article frontmatter: `title` (required), `authors`, `image`, `explanation` (caption of the title photo), `order`, `toc: false` (not listed on the home page), `draft: true` (not published), `home: true` (the home page article).
- A Markdown file without a language prefix (`discussion.md`, `ai/ai/ai.md`) is a note and is not published.
- An article may exist in one language only. When an article exists in both, a change to one usually needs the same change in the other.
- Images and PDFs are published under `/media/`.

## Templates

- `templates/index.html` (home), `article.html`, `footer.html`, `style.css`, `fonts/`, `images/`.
- Fixed texts per language: `templates/texts/de.json` and `en.json`, used as `{{text.key}}`. Every key must exist in both.
- The generator fills `{{root}}`, `{{languageSwitch}}`, `{{alternateLinks}}`, `{{languageRedirect}}`, `{{footer}}` and `{{link:section/article}}`.
- The footer is the Impressum (legal notice): company, address, "Vertreten durch" and "Verantwortlich für die Inhalte" (both Ivor Jüchtern), register court, VAT ID, contact. Do not remove or shorten it.

## Design rules

- Fonts are served from `templates/fonts/` (League Spartan for text, Poiret One for the logo, the language buttons and the reference), never from Google Fonts or another CDN.
- No cookies, no tracking, no external requests: the privacy policy (`content/legal/datenschutz/`) says so, and it must stay true.
- `style.css` defines the titles, the section headings and the running text once, shared by the home page and the articles; keep them shared, so the two cannot drift apart.
- Links never change on hover, press or tap (no colour, no tap flash).
- Photo captions are smaller than the text and centred.
- The home page content sits in one centred column with equal space left and right; the phone layout starts at 768 px.
- The logo is "Ij" in Poiret One, white on black, top left; the language buttons "Deutsch" and "English" touch, top right.
- A link to a person's LinkedIn page: the LinkedIn logo and our own arrow, after their name (`svg.linkedin-icon` in `style.css` describes it). Keep the arrow's shape.
- A photo that opens at full size shows our own small white magnifying glass with a plus in its bottom right corner (`svg.zoom-icon` in `style.css`). Like the arrow, it follows Poiret One: thin lines, cut ends, no line touching another. Keep its shape.
- The logos of other organisations (De Hoop Pekso, Oliva Energy, Phoenix Contact, World of Concrete Europe) are shown as they are: never changed, never recoloured. When an organisation publishes its logo only as a soft picture, it is retraced as SVG, faithfully, so that it is sharp on every screen (`tools/trace-woce-logo.py`).

## Photos and privacy

- The repository is public. A photo must carry no GPS location or other metadata when it is committed: check it before every commit (`tools/check-photos.py`), and strip it if needed (`tools/prepare-photo.py`). The build removes metadata from the published site, but not from the repository.
- Old pull requests still hold two photos with GPS locations; see `BACKLOG.md`.

## Tools

`tools/` holds the scripts used on this site; they are not part of the build. Save a new one there too, with a note on how to run it at its top, and list it here.

- `prepare-photo.py`: a photo made ready for the site: upright, sRGB, optionally smaller, without metadata.
- `check-photos.py`: lists the images that carry metadata (GPS, EXIF, XMP, ...); run it before committing a photo.
- `screenshots.js`: every page of a build at desktop and at phone width, and the pages that scroll sideways.
- `compare-screenshots.py`: two folders of screenshots compared pixel by pixel, for example the builds of `main` and of a branch.
- `icons.py`: our own icons (the arrow, the magnifying glass with a plus), drawn from their measurements; prints the SVG for `templates/index.html`.
- `trace-woce-logo.py`: the logo of World of Concrete Europe, retraced as SVG from the organisers' picture: the lettering set in its font (Open Sans) and fitted letter by letter, the symbol as polygons. A model for retracing another logo.
- `mockup-event-box.py`: the mockup of the event box on the home page, made on a copy of the build; a model for the next mockup.
- `screenshot-area.js`: one area of the home page, in both languages, at desktop and at phone width; for the before and after of a mockup.

## Open work

`BACKLOG.md` lists what is still to do.
