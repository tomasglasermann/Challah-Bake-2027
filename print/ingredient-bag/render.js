// node print/ingredient-bag/render.js  ->  ingredient-bag-6x9-bleed.pdf (page 1 front, page 2 back) + previews
const { chromium } = require('playwright');
const path = require('path');
const dir = __dirname;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 600, height: 888 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(dir, 'bag.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.pdf({ path: path.join(dir, 'ingredient-bag-6x9-bleed.pdf'), width: '6.25in', height: '9.25in', printBackground: true, preferCSSPageSize: true });
  const pages = await p.$$('.page');
  await pages[0].screenshot({ path: path.join(dir, 'preview-front.png') });
  await pages[1].screenshot({ path: path.join(dir, 'preview-back.png') });
  await pages[2].screenshot({ path: path.join(dir, 'preview-window-mask.png') });
  await b.close();
})();
