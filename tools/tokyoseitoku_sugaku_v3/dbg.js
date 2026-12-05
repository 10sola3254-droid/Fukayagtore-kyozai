const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' });
  await p.waitForFunction('window.__done === true');
  console.log(await p.evaluate(() => window.__h.join(' ')));
  await b.close();
})();
