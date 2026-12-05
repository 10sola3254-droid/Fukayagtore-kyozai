const { chromium } = require('playwright');
(async () => {
  const [,, html, pdf] = process.argv;
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'networkidle' });
  await p.waitForFunction('window.__done === true', null, { timeout: 60000 });
  const errs = await p.evaluate('window.__errs');
  if (errs && errs.length) console.log('KATEX ERRORS:\n' + errs.join('\n'));
  await p.pdf({ path: pdf, format: 'A4', printBackground: true,
    margin: { top: '11mm', bottom: '13mm', left: '13mm', right: '13mm' },
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="width:100%;font-size:9pt;font-family:\'BIZ UDPGothic\';color:#555;text-align:center;">— <span class="pageNumber"></span> —</div>' });
  await b.close();
})();
