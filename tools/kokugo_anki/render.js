// 使い方: node render.js in.html out.pdf   （puppeteer-core と google-chrome が必要）
const path = require('path');
let puppeteer;
try { puppeteer = require('puppeteer-core'); } catch (e) { puppeteer = require('/home/user/build/node_modules/puppeteer-core'); }
(async () => {
  const [inp, out] = process.argv.slice(2);
  const exe = process.env.CHROME || '/usr/bin/google-chrome';
  const b = await puppeteer.launch({ executablePath: exe, args: ['--no-sandbox', '--font-render-hinting=none'] });
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => Array.from(document.querySelectorAll('.page')).map((el, i) => {
    const c = el.querySelector('.body'); return c && c.scrollHeight > c.clientHeight + 1 ? (i + 1) + 'ページ: ' + (c.scrollHeight - c.clientHeight) + 'px あふれ' : null; }).filter(Boolean));
  if (over.length) console.log('⚠ ' + over.join(' / ')); else console.log('ok: あふれなし');
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
