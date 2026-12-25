// HTML → A4 の PDF（各ページの下にページ番号）。/home/claude/build（puppeteer-core がある所）で動かす。
// 使い方：node render.js 入力.html 出力.pdf "フッターの文字"
const pp = require(process.cwd() + "/node_modules/puppeteer-core");
(async () => {
  const [html, out, foot] = process.argv.slice(2);
  const b = await pp.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files"] });
  const p = await b.newPage();
  await p.goto("file://" + html, { waitUntil: "networkidle0" });
  await p.evaluate(() => document.fonts.ready);
  const esc = s => String(s).replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  await p.pdf({
    path: out, format: "A4", printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: "<span></span>",
    footerTemplate: '<div style="width:100%;font-size:7.5px;color:#555;padding:0 12mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>' + esc(foot || "") + '</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
    margin: { top: "11mm", bottom: "13mm", left: "12mm", right: "12mm" }
  });
  await b.close();
})();
