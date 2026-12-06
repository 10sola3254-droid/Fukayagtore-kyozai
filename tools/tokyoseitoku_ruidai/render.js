// usage: node render.js in.html out.pdf
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const [inp, out, title, subj] = process.argv.slice(2);
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const page = await browser.newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.goto('file://' + path.resolve(inp), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const hdr = `<div style="font-family:'BIZ UDPGothic';font-size:8pt;width:100%;margin:0 11mm;color:#1F4E79;border-bottom:1.2pt solid #1F4E79;padding-bottom:1mm;display:flex;justify-content:space-between"><span><span style="background:#1F4E79;color:#fff;padding:0.3mm 1.6mm;border-radius:1mm;font-weight:bold;margin-right:2mm">${subj || "中3 英語"}</span><b>${title}</b></span><span style="color:#666">学習空間　深谷上柴教室</span></div>`;
  const ftr = `<div style="font-family:'BIZ UDPGothic';font-size:7.5pt;width:100%;margin:0 11mm;color:#777;display:flex;justify-content:space-between"><span>© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます</span><span style="color:#333;font-size:9pt">- <span class="pageNumber"></span> -</span></div>`;
  await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: false, displayHeaderFooter: true, headerTemplate: hdr, footerTemplate: ftr, margin: { top: '16mm', bottom: '13mm', left: '11mm', right: '11mm' } });
  await browser.close();
  console.log('ok');
})();
