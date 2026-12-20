// usage: node render.js in.html out.pdf "フッターの題名"   （/home/claude/build に puppeteer-core と @fontsource/biz-udpgothic）
const puppeteer = require('/home/claude/build/node_modules/puppeteer-core');
const path = require('path');
(async () => {
  const [inp, out, title] = process.argv.slice(2);
  const browser = await puppeteer.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--allow-file-access-from-files']});
  const page = await browser.newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.goto('file://' + path.resolve(inp), {waitUntil: 'networkidle0'});
  await page.evaluate(() => document.fonts.ready);
  const foot = `<div style="width:100%;font-size:7.5pt;color:#777;padding:0 11mm;display:flex;justify-content:space-between;font-family:sans-serif">
   <span>© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span><span>${title||''}</span></div>`;
  await page.pdf({path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: foot});
  await browser.close();
})();
