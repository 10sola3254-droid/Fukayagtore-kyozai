const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage();
  for (const f of process.argv.slice(2)) {
    await p.goto('file://' + f, { waitUntil: 'networkidle' });
    await p.waitForFunction('window.__done === true');
    const r = await p.evaluate(() => {
      const W = document.body.getBoundingClientRect().right + 1;
      const out = [];
      document.querySelectorAll('.katex, svg, table, .kotae').forEach(e => {
        const r = e.getBoundingClientRect();
        if (r.right > W) { const s = e.closest('section'); out.push((s ? s.querySelector('.no, .an')?.textContent : '?') + ' :: ' + e.tagName + ' ' + Math.round(r.right - W) + 'px :: ' + e.textContent.slice(0, 40)); }
      });
      return { errs: window.__errs, out };
    });
    console.log(f.split('/').pop(), 'katexErr=', r.errs.length, r.errs.join(' | '));
    r.out.forEach(x => console.log('  OVF', x));
  }
  await b.close();
})();
