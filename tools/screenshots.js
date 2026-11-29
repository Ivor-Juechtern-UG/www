// Screenshot every page of a built site, at desktop and at phone width.
//
//     npm run build
//     node tools/screenshots.js public /tmp/after
//
// Every .html file under the build folder is opened at 1440 px (desktop) and
// as an iPhone 13 (390 px), in German or English after its path, and saved
// as a full-page screenshot: <out>/desktop__english__index.html.png and so
// on. A page that scrolls sideways is reported, and the script then exits
// with 1 (CLAUDE.md: nothing may scroll sideways).
//
// To check that a change does not alter the look, screenshot the build of
// `main` and the build of the branch into two folders, then compare them with
// tools/compare-screenshots.py.
//
// Needs Playwright with Chromium. In a Claude cloud session it is installed;
// elsewhere: npm install --no-save playwright && npx playwright install chromium

const fs = require('fs');
const path = require('path');
const { chromium, devices } = require('playwright');

const [buildDir, outDir] = process.argv.slice(2);
if (!buildDir || !outDir) {
  console.error('Usage: node tools/screenshots.js BUILD_FOLDER OUTPUT_FOLDER');
  process.exit(2);
}

const VIEWPORTS = [
  ['desktop', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }],
  ['phone', { ...devices['iPhone 13'], deviceScaleFactor: 1 }],
];

function pages(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) return pages(full);
    return entry.name.endsWith('.html') ? [full] : [];
  });
}

(async () => {
  const root = path.resolve(buildDir);
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  let sideways = 0;
  let count = 0;
  for (const [name, options] of VIEWPORTS) {
    for (const file of pages(root)) {
      const relative = path.relative(root, file);
      // The home page sends a browser to its language, so open each page in its own.
      const locale = relative.startsWith('english') ? 'en' : 'de';
      const context = await browser.newContext({ ...options, locale });
      const page = await context.newPage();
      await page.goto('file://' + file);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(250);
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (overflow > 0) {
        sideways += 1;
        console.log(`SIDEWAYS  ${name} ${relative}: ${overflow} px too wide`);
      }
      const shot = path.join(outDir, name + '__' + relative.split(path.sep).join('__') + '.png');
      await page.screenshot({ path: shot, fullPage: true });
      await context.close();
      count += 1;
    }
  }
  await browser.close();
  console.log(`${count} screenshot(s) in ${outDir}, ${sideways} page(s) scrolling sideways.`);
  process.exit(sideways ? 1 : 0);
})();
