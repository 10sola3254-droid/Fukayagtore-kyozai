// stdin: JSON [[key, tex, display], ...] -> writes outdir/key.svg
const fs = require('fs');
const {mathjax} = require('mathjax-full/js/mathjax.js');
const {TeX} = require('mathjax-full/js/input/tex.js');
const {SVG} = require('mathjax-full/js/output/svg.js');
const {liteAdaptor} = require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require('mathjax-full/js/handlers/html.js');
require('mathjax-full/js/input/tex/AllPackages.js');
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({packages: ['base','ams','color','cancel','boldsymbol','newcommand','enclose','html']});
const svg = new SVG({fontCache: 'none', mtextFont: 'BIZ UDPGothic'});
const doc = mathjax.document('', {InputJax: tex, OutputJax: svg});
const items = JSON.parse(fs.readFileSync(0, 'utf8'));
const out = process.argv[2];
for (const [key, t, disp] of items) {
  const node = doc.convert(t, {display: !!disp, em: 16, ex: 8, containerWidth: 1000});
  let s = adaptor.innerHTML(node);
  if (s.includes('data-mjx-error') || s.includes('merror')) { console.error('ERR', key, t); continue; }
  fs.writeFileSync(`${out}/${key}.svg`, s);
}
