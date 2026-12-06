// usage: node render.js in.html out.pdf
const puppeteer = require('puppeteer-core');
const path = require('path');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const browser = await puppeteer.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--allow-file-access-from-files']});
  const page = await browser.newPage(); page.on('console', m => console.log('CONSOLE', m.text())); page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.goto('file://' + path.resolve(inp), {waitUntil: 'networkidle0'});
  await page.waitForFunction('window.__done === true', {timeout: 60000});
  await page.evaluate(() => document.fonts.ready);
  const rep = await page.evaluate(() => {
    const r = [];
    document.querySelectorAll('.page').forEach((p, i) => {
      const b = p.querySelector('.body');
      const over = b.scrollHeight - b.clientHeight;
      const free = b.clientHeight - [...b.children].reduce((m, c) => Math.max(m, c.offsetTop + c.offsetHeight - b.offsetTop), 0);
      r.push(`p${i + 1}: over=${over} free=${free}`);
    });
    const errs = [...document.querySelectorAll('.katex-error')].map(e => e.title || e.textContent);
    // wide check: elements wider than body
    const wide = [];
    document.querySelectorAll('.body *').forEach(e => { if (e.closest('svg')) return; const b = e.closest('.body'); if (e.getBoundingClientRect().right > b.getBoundingClientRect().right + 2) wide.push((typeof e.className==='string'?e.className:e.tagName) + ':' + (e.textContent||'').slice(0, 30)); });
    return r.join('\n') + '\nKATEX_ERR:' + JSON.stringify(errs) + '\nWIDE:' + JSON.stringify(wide.slice(0, 10));
  });
  console.log(rep);
  await page.pdf({path: out, format: 'A4', printBackground: true, preferCSSPageSize: true});
  await browser.close();
})();
