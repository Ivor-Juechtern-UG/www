// Screenshot one area of the home page, in both languages, at desktop and at phone width.
//
//     npm run build
//     node tools/screenshot-area.js public /tmp/shots after 'section.event, section.reference' 'section.reference:not(.event) .reference-text'
//
// Arguments: the build folder, the output folder, a name for this set (for
// example "before" or "after"), and two CSS selectors: the area starts a
// little above the first element the TOP selector finds and ends a little
// below the first element the BOTTOM selector finds. Saves
// <out>/<de|en>-<desktop|phone>-<name>.png, at the resolution of the screens
// the owner reviews on (desktop at 2x, the phone as an iPhone 13), and reports
// a page that scrolls sideways.
//
// Made for mockups of a change on the home page: screenshot the build of
// `main` as "before", the mockup (see tools/mockup-event-box.py) or the build
// of a branch as "after", and show both.
//
// Needs Playwright with Chromium; in a Claude cloud session it is installed.

const path = require('path');
const { chromium, devices } = require('playwright');

const [build, out, name, top, bottom] = process.argv.slice(2);
if (!bottom) {
  console.error('Usage: node tools/screenshot-area.js BUILD OUT NAME TOP_SELECTOR BOTTOM_SELECTOR');
  process.exit(2);
}

const PAGES = [['de', 'index.html'], ['en', 'english/index.html']];
const SIZES = [
  ['desktop', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 }],
  ['phone', { ...devices['iPhone 13'] }],
];
const ABOVE = 260; // px above the top element, to show what comes before it
const BELOW = 40;

(async () => {
  const browser = await chromium.launch();
  let sideways = 0;
  for (const [lang, page] of PAGES) {
    for (const [size, options] of SIZES) {
      const context = await browser.newContext({ ...options, locale: lang });
      const tab = await context.newPage();
      await tab.goto('file://' + path.resolve(build, page));
      await tab.evaluate(() => document.fonts.ready);
      await tab.waitForTimeout(300);
      const area = await tab.evaluate(([top, bottom]) => {
        const first = document.querySelector(top);
        const last = document.querySelector(bottom);
        if (!first || !last) return null;
        return {
          top: first.getBoundingClientRect().top + scrollY,
          bottom: last.getBoundingClientRect().bottom + scrollY,
          overflow: document.documentElement.scrollWidth - innerWidth,
        };
      }, [top, bottom]);
      if (!area) {
        console.error(`${lang} ${size}: a selector found nothing`);
        process.exit(1);
      }
      if (area.overflow > 0) {
        sideways += 1;
        console.log(`SIDEWAYS  ${lang} ${size}: ${area.overflow} px too wide`);
      }
      const y = Math.max(0, area.top - ABOVE);
      const file = path.join(out, `${lang}-${size}-${name}.png`);
      await tab.screenshot({
        path: file,
        fullPage: true,
        clip: { x: 0, y, width: options.viewport.width, height: area.bottom + BELOW - y },
      });
      await context.close();
    }
  }
  await browser.close();
  console.log(`Screenshots in ${out}, ${sideways} page(s) scrolling sideways.`);
  process.exit(sideways ? 1 : 0);
})();
