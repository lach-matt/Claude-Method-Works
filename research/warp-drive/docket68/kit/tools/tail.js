const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 700 }, deviceScaleFactor: 1 });
  await p.goto('file:///home/user/Claude-Method-Works/research/warp-drive/docket68/chainmap.html');
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  for (const id of ['information', 'ends']) {
    const box = await p.evaluate(id => { const e = document.getElementById(id); const r = e.getBoundingClientRect(); return { y: r.bottom + window.scrollY, h: r.height }; }, id);
    await p.evaluate(y => window.scrollTo(0, y - 520), box.y); await p.waitForTimeout(200);
    await p.screenshot({ path: `/tmp/claude-0/s/274122499401/scratchpad/r1082/shots/tail-${id}.png` });
  }
  const n = await p.evaluate(() => [...document.querySelectorAll('p.src')].filter(e => e.textContent.includes('audit of both maps (1074)')).length);
  const w = await p.evaluate(() => document.documentElement.scrollWidth);
  console.log('audit lines', n, 'page width', w, 'errors', errs.length);
  await b.close();
})();
