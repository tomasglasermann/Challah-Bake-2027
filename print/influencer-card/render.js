// Render one 5x7 card per influencer (5.25x7.25 in with bleed).
// Usage: node print/influencer-card/render.js print/influencer-card/influencers.json
// influencers.json: { "chair": "Name", "site": "...", "people": [ { "name": "Ines", "code": "INES15", "handle": "@ines" } ] }
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const dir = __dirname;
const cfg = JSON.parse(fs.readFileSync(process.argv[2] || path.join(dir, 'influencers.json'), 'utf8'));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 504, height: 696 }, deviceScaleFactor: 2 });
  fs.mkdirSync(path.join(dir, 'out'), { recursive: true });
  for (const who of cfg.people) {
    const q = new URLSearchParams({ name: who.name || '', code: who.code || '', chair: cfg.chair || '', handle: who.handle || '' });
    if (cfg.site) q.set('site', cfg.site);
    await p.goto('file://' + path.join(dir, 'card.html') + '?' + q, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    const slug = (who.name || 'blank').toLowerCase().replace(/[^a-z0-9]+/g, '-');
    await p.pdf({ path: path.join(dir, 'out', `card-${slug}-5x7-bleed.pdf`), width: '5.25in', height: '7.25in', printBackground: true, preferCSSPageSize: true });
    await p.screenshot({ path: path.join(dir, 'out', `card-${slug}.png`) });
    console.log('rendered', slug);
  }
  await b.close();
})();
