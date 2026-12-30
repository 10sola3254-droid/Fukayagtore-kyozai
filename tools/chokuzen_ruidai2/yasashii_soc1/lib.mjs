// やさしい解説 共通ライブラリ（HTML → Chrome で PDF）
import katex from 'katex';
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';

export const C = { blue: '#1F4E79', red: '#C00000', green: '#2E7D32', orange: '#C07000', yel: '#FFF6B3', gray: '#F5F5F5', sky: '#CFE3F7', pink: '#FAD4D4', lgreen: '#D5EBD6' };

const MACROS = {
  // 約分：消す数に赤い斜線、残った数を小さく赤で（上／下）
  '\\ca': '\\overset{\\textcolor{C00000}{\\scriptstyle #2}}{\\textcolor{C00000}{\\cancel{\\textcolor{black}{#1}}}}',
  '\\cb': '\\underset{\\textcolor{C00000}{\\scriptstyle #2}}{\\textcolor{C00000}{\\cancel{\\textcolor{black}{#1}}}}',
  '\\cz': '\\textcolor{C00000}{\\cancel{\\textcolor{black}{#1}}}',
  '\\r': '\\textcolor{C00000}{#1}',
  '\\b': '\\textcolor{1565C0}{#1}',
  '\\g': '\\textcolor{2E7D32}{#1}',
  '\\y': '\\colorbox{FFF6B3}{$#1$}',
};
export function tex(s, display = false) {
  return katex.renderToString(s, { throwOnError: true, displayMode: display, macros: { ...MACROS }, trust: true, strict: false });
}

// ルビ辞書（長い語を先に）
const RUBY = [
  ['累積相対度数', 'るいせきそうたいどすう'], ['二等辺三角形', 'にとうへんさんかくけい'], ['直角三角形', 'ちょっかくさんかくけい'],
  ['平行四辺形', 'へいこうしへんけい'], ['素因数分解', 'そいんすうぶんかい'], ['連立方程式', 'れんりつほうていしき'],
  ['三平方の定理', 'さんへいほうのていり'], ['第1四分位数', 'だい1しぶんいすう'], ['第3四分位数', 'だい3しぶんいすう'],
  ['四分位範囲', 'しぶんいはんい'], ['四分位数', 'しぶんいすう'], ['相対度数', 'そうたいどすう'], ['因数分解', 'いんすうぶんかい'],
  ['2次方程式', '2じほうていしき'], ['方程式', 'ほうていしき'], ['解の公式', 'かいのこうしき'], ['反比例', 'はんぴれい'],
  ['円周角', 'えんしゅうかく'], ['中心角', 'ちゅうしんかく'], ['対頂角', 'たいちょうかく'], ['対角線', 'たいかくせん'],
  ['中央値', 'ちゅうおうち'], ['最大値', 'さいだいち'], ['樹形図', 'じゅけいず'], ['自然数', 'しぜんすう'], ['立方体', 'りっぽうたい'],
  ['正方形', 'せいほうけい'], ['係数', 'けいすう'], ['移項', 'いこう'], ['代入', 'だいにゅう'], ['底角', 'ていかく'], ['頂角', 'ちょうかく'],
  ['直径', 'ちょっけい'], ['半径', 'はんけい'], ['斜辺', 'しゃへん'], ['度数', 'どすう'], ['階級', 'かいきゅう'], ['底辺', 'ていへん'],
  ['合同', 'ごうどう'], ['錯角', 'さっかく'], ['仮定', 'かてい'], ['座標', 'ざひょう'], ['交点', 'こうてん'], ['約分', 'やくぶん'],
  ['符号', 'ふごう'], ['奇数', 'きすう'], ['偶数', 'ぐうすう'], ['分母', 'ぶんぼ'], ['分子', 'ぶんし'], ['展開', 'てんかい'],
  ['倍数', 'ばいすう'], ['面積', 'めんせき'], ['垂直', 'すいちょく'], ['内角', 'ないかく'], ['証明', 'しょうめい'], ['対辺', 'たいへん'],
  ['中点', 'ちゅうてん'], ['操作', 'そうさ'], ['合計', 'ごうけい'], ['枚数', 'まいすう'], ['曲線', 'きょくせん'], ['直線', 'ちょくせん'],
  ['範囲', 'はんい'], ['両辺', 'りょうへん'], ['連続', 'れんぞく'], ['対応', 'たいおう'], ['等しい', 'ひとしい'], ['求める', 'もとめる'],
  ['弧', 'こ'], ['項', 'こう'], ['比', 'ひ'], ['積', 'せき'], ['差', 'さ'], ['枝', 'えだ'], ['袋', 'ふくろ'],
];

const DROP = new Set(['求める', '等しい', '面積', '合計', '枚数', '直線', '曲線', '比', '差', '積', '対応', '操作', '連続', '枝']);
let RUBYS = RUBY.filter(([k]) => !DROP.has(k)).sort((a, b) => b[0].length - a[0].length);
// 教科ごとの語を足す（理科・社会など）。replace=true で数学の語を使わない
export function addRuby(pairs, replace = false) { RUBYS = (replace ? pairs : RUBYS.concat(pairs)).slice().sort((a, b) => b[0].length - a[0].length); }
let CHIP = '中3 数学';
export function setChip(t) { CHIP = t; }
// テキスト中の「タグの外」「数式の外」だけにルビをふる（1カードにつき各語1回）
export function ruby(html, used = new Set()) {
  const parts = html.split(/(<[^>]+>|\$[^$]+\$|@@\w+@@)/);
  let inRuby = 0, inSvg = 0;
  return parts.map(p => {
    if (!p) return p;
    if (p.startsWith('<')) {
      if (/^<svg/i.test(p)) inSvg++; if (/^<\/svg/i.test(p)) inSvg--;
      if (/^<(ruby|rt)\b/i.test(p)) inRuby++; if (/^<\/(ruby|rt)/i.test(p)) inRuby--;
      return p;
    }
    if (p.startsWith('$') || p.startsWith('@@') || inSvg > 0 || inRuby > 0) return p;
    // 1回の走査で置きかえる（置きかえた所を二重に処理しない）
    let out = '', i = 0;
    while (i < p.length) {
      let hit = null;
      for (const [k, y] of RUBYS) {
        if (p.startsWith(k, i)) {
          if (used.has(k)) { hit = [k, null]; break; }
          // 1文字語は前後が漢字のとき（別の熟語の一部）はふらない
          if (k.length === 1) {
            const a = p[i - 1] || '', b = p[i + 1] || '';
            const kan = c => /[\u4e00-\u9fff々]/.test(c);
            if (kan(a) || kan(b)) continue;
          }
          hit = [k, y]; break;
        }
      }
      if (hit && hit[1] === null) { out += hit[0]; i += hit[0].length; }
      else if (hit) { out += `<ruby>${hit[0]}<rt>${hit[1]}</rt></ruby>`; used.add(hit[0]); i += hit[0].length; }
      else { out += p[i]; i++; }
    }
    return out;
  }).join('');
}

export function math(html) {
  return html.replace(/\$\$([^$]+)\$\$/g, (_, t) => tex(t, true)).replace(/\$([^$]+)\$/g, (_, t) => tex(t, false));
}

// ---- SVG 小道具 ----
let uid = 0;
export function svg(w, h, inner, scale = 1) {
  const id = 'm' + (++uid);
  const defs = `<defs>
  <marker id="${id}r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="${C.red}"/></marker>
  <marker id="${id}b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1565C0"/></marker>
  <marker id="${id}k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker>
  <marker id="${id}g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="${C.green}"/></marker></defs>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w * scale}" height="${h * scale}" font-family="'BIZ UDPGothic'">${defs}${inner.replace(/url\(#(r|b|k|g)\)/g, `url(#${id}$1)`)}</svg>`;
}
export const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 12}" fill="${o.fill || '#222'}" text-anchor="${o.anchor || 'middle'}"${o.bold ? ' font-weight="bold"' : ''}${o.italic ? ' font-style="italic"' : ''}>${s}</text>`;
export const L = (x1, y1, x2, y2, o = {}) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${o.stroke || '#222'}" stroke-width="${o.w || 1.4}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}${o.arrow ? ` marker-end="url(#${o.arrow})"` : ''}${o.arrow2 ? ` marker-start="url(#${o.arrow2})"` : ''} stroke-linecap="round"/>`;
export const Rc = (x, y, w, h, o = {}) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.rx ?? 3}" fill="${o.fill || 'none'}" stroke="${o.stroke || '#222'}" stroke-width="${o.w ?? 1.2}"/>`;
export const Ci = (x, y, r, o = {}) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${o.fill || 'none'}" stroke="${o.stroke || '#222'}" stroke-width="${o.w ?? 1.2}"/>`;
export const Pg = (pts, o = {}) => `<polygon points="${pts.map(p => p.join(',')).join(' ')}" fill="${o.fill || 'none'}" stroke="${o.stroke || '#222'}" stroke-width="${o.w ?? 1.4}" stroke-linejoin="round"${o.op ? ` fill-opacity="${o.op}"` : ''}/>`;
export const Pa = (d, o = {}) => `<path d="${d}" fill="${o.fill || 'none'}" stroke="${o.stroke || '#222'}" stroke-width="${o.w ?? 1.4}"${o.arrow ? ` marker-end="url(#${o.arrow})"` : ''}${o.dash ? ` stroke-dasharray="${o.dash}"` : ''} stroke-linejoin="round" stroke-linecap="round"/>`;
// 角のしるし（頂点V、2方向の点P1・P2、小さいほうの角）
export function wedge(V, P1, P2, r, fill) {
  const a1 = Math.atan2(P1[1] - V[1], P1[0] - V[0]), a2 = Math.atan2(P2[1] - V[1], P2[0] - V[0]);
  const p1 = [V[0] + r * Math.cos(a1), V[1] + r * Math.sin(a1)], p2 = [V[0] + r * Math.cos(a2), V[1] + r * Math.sin(a2)];
  let d = a2 - a1; while (d <= -Math.PI) d += 2 * Math.PI; while (d > Math.PI) d -= 2 * Math.PI;
  const sweep = d > 0 ? 1 : 0;
  return `<path d="M${V[0]},${V[1]} L${p1[0].toFixed(1)},${p1[1].toFixed(1)} A${r},${r} 0 0 ${sweep} ${p2[0].toFixed(1)},${p2[1].toFixed(1)} Z" fill="${fill}" stroke="none"/>`;
}

// ---- カード ----
// q: {id, no, title, img?, imgw?, ask, fig, figpos:'right'|'top', figw, steps:[...], ans, matome, extra?}
export function card(q, imgdir) {
  const used = new Set();
  const figs = {};
  const hold = (h) => { const k = `@@F${Object.keys(figs).length}@@`; figs[k] = h; return k; };
  const rb = s => math(ruby(s, used));
  // q.clip = {i, w, h}：解説PDFの問題の部分を、あとで overlay.py がこの色の四角に重ねる（文字のまま・きれい）
  const img = q.img ? `<div class="q"><span class="qlab">問題</span>${[].concat(q.img).map(f => `<img src="${imgdir}/${f}" style="width:${q.imgw || 78}%">`).join('')}</div>`
    : q.qhtml ? `<div class="q qt"><div class="qtx">${q.qhtml}</div></div>`
    : q.clip ? `<div class="q qc"><span class="qlab">問題</span><div class="ph" style="width:${q.pw || 90}%;aspect-ratio:${q.clip.w}/${q.clip.h};background:rgb(253,${100 + q.clip.i * 4},251)"></div></div>` : '';
  const figHtml = `<div class="fig"><div class="lab l2">② 絵で見てみよう</div>${q.fig}</div>`;
  const askHtml = `<div class="ask"><span class="lab l1">① 何を聞かれている？</span>${rb(q.ask)}</div>`;
  const stepsHtml = `<ol class="steps${q.cols === 2 ? ' two' : ''}">${q.steps.map(s => `<li>${rb(s)}</li>`).join('')}</ol>`;
  const how2 = `<div class="how"><div class="lab l3">③ やり方</div>${stepsHtml}</div>`;
  let main;
  if (q.side) {
    const imgs = [].concat(q.img);
    const qb = f => `<div class="q side"><span class="qlab">問題</span><img src="${imgdir}/${f}" style="width:100%"></div>`;
    main = `<div class="row"><div style="width:${q.sidew || 46}%">${qb(imgs[0])}</div><div class="colR">${imgs[1] ? qb(imgs[1]) : ''}${askHtml}${figHtml}${q.side === 'top' ? '' : how2}</div></div>${q.side === 'top' ? how2 : ''}`;
  } else {
    const body = q.figpos === 'top' ? `${figHtml}${how2}` : `<div class="row"><div class="colL" style="width:${q.figw || 44}%">${figHtml}</div><div class="colR">${how2}</div></div>`;
    main = `${img}${askHtml}${body}`;
  }
  return `<section class="card" id="${q.id}">
  <h2><span class="chip">${q.chip || CHIP}</span><span class="no">${q.no}</span>${q.title}</h2>
  ${main}
  ${q.extra ? rb(q.extra) : ''}
  <div class="foot${q.anslong ? ' col' : ''}"><div class="ans"${q.ansmax ? ` style="max-width:${q.ansmax}%"` : ''}><span class="anschip">④ 答え</span>${math(q.ans)}</div><div class="matome"><span class="mlab">⑤ ひとことまとめ</span>${rb(q.matome)}</div></div>
</section>`;
}

export function page(title, footerRight, cardsHtml, workdir) {
  const kcss = path.resolve(workdir, 'node_modules/katex/dist/katex.min.css');
  return `<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>${title}</title>
<link rel="stylesheet" href="file://${kcss}">
<style>
@font-face{font-family:'BIZ UDPGothic';src:url('file://${path.resolve(workdir, 'fonts/BIZUDPGothic-Regular.ttf')}');font-weight:400}
@font-face{font-family:'BIZ UDPGothic';src:url('file://${path.resolve(workdir, 'fonts/BIZUDPGothic-Bold.ttf')}');font-weight:700}
@page{size:A4;margin:11mm 11mm 15mm 11mm;
  @bottom-left{content:"© 2026 学習空間 深谷上柴教室　無断転載・複製・配布を禁じます";font-family:'BIZ UDPGothic';font-size:7pt;color:#555}
  @bottom-center{content:"- " counter(page) " -";font-family:'BIZ UDPGothic';font-size:9pt;color:#333}
  @bottom-right{content:"${footerRight}";font-family:'BIZ UDPGothic';font-size:7pt;color:#555}}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:'BIZ UDPGothic',sans-serif;font-size:11pt;line-height:1.62;color:#222;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.katex{font-size:1.05em}
ruby rt{font-size:8pt;color:#444;font-weight:400;letter-spacing:-.7pt}
.katex .cjk_fallback{font-family:'BIZ UDPGothic'}
h1{font-size:13.5pt;margin:0 0 2mm;padding:1.4mm 4mm;background:${C.blue};color:#fff;border-radius:2mm;line-height:1.4}
h1 small{font-size:9.5pt;font-weight:400;margin-left:3mm}
.lead{font-size:9.5pt;border:1px solid ${C.green};background:#F2F9F2;border-radius:2mm;padding:.8mm 3mm;margin:0 0 2.5mm;line-height:1.6}
.card{break-inside:avoid;border:1.2px solid ${C.blue};border-radius:2.5mm;margin:0 0 3.2mm;padding:0 3mm 2mm;background:#fff}
.card h2{font-size:11.5pt;margin:0 -3mm 1.5mm;padding:.7mm 3mm;border-bottom:1.5px solid ${C.blue};color:${C.blue};background:#EAF1F8;border-radius:2.3mm 2.3mm 0 0;line-height:1.5}
.chip{background:${C.blue};color:#fff;font-size:9pt;padding:.6mm 2mm;border-radius:1mm;margin-right:2mm;vertical-align:middle}
.no{background:#fff;border:1px solid ${C.blue};border-radius:1mm;padding:0 1.6mm;margin-right:2mm;font-size:11pt}
.q{background:${C.gray};border:1px solid #ddd;border-radius:1.5mm;padding:1mm 2mm .6mm;margin:0 0 1.5mm;line-height:1;position:relative}
.q img{display:block;margin:0 auto;mix-blend-mode:multiply}
.q.side{padding-top:6mm}
.q.qc{padding:4.6mm 1mm .8mm;background:#F2F2F2}.q.qt{padding:1mm 2.5mm;line-height:1.45;font-size:9.6pt;color:#222}.q.qt .ql{display:inline-block;background:#666;color:#fff;font-size:8.5pt;font-weight:700;border-radius:1mm;padding:0 1.6mm;margin-right:1.5mm}.q.qt .ch{display:inline-block;margin-right:3.5mm}.q.qt i{font-style:italic}.q .ph{margin:0 auto}
.qlab{font-size:8pt;background:#888;color:#fff;border-radius:.8mm;padding:.3mm 1.5mm;position:absolute;left:1.5mm;top:1.2mm;line-height:1.4}
.lab{font-weight:700;font-size:10pt;border-radius:1mm;padding:.2mm 2mm;display:inline-block;line-height:1.6;margin-right:2mm}
.l1{background:${C.blue};color:#fff}.l2{background:${C.orange};color:#fff}.l3{background:${C.blue};color:#fff}
.ask{margin:0 0 1.5mm}
.row{display:flex;gap:3mm;align-items:flex-start}
.colR{flex:1;min-width:0}
.fig{border:1px dashed #C9A45A;border-radius:1.5mm;padding:1mm 1.5mm 1.5mm;background:#FFFDF5;margin:0 0 2mm;text-align:center}
.fig .lab{float:none;display:table;margin:0 0 1mm}
.fig svg{max-width:100%;height:auto;display:block;margin:0 auto}
.fig .katex svg{display:block;position:absolute;width:100%;height:inherit;max-width:none;margin:0}
.fig .cap{font-size:9.5pt;line-height:1.5;color:#333;text-align:left;margin-top:1mm}
.how .lab{margin-bottom:1mm}
ol.steps{list-style:none;margin:0;padding:0;counter-reset:s}
ol.steps>li{counter-increment:s;position:relative;padding:0 0 .5mm 7mm;border-bottom:1px dotted #bbb;margin:0 0 .6mm}
ol.steps>li:last-child{border-bottom:none;margin-bottom:0}
ol.steps.two{column-count:2;column-gap:5mm;column-rule:1px solid #ccc}
ol.steps.two>li{break-inside:avoid;min-height:7mm}
ol.steps>li::before{content:counter(s);position:absolute;left:0;top:1.3mm;width:5mm;height:5mm;border-radius:50%;background:${C.blue};color:#fff;font-size:9.5pt;font-weight:700;text-align:center;line-height:5mm}
.eq{display:block;margin:.5mm 0 .2mm 1mm}
.note{color:${C.green};font-size:9.5pt;margin-left:2mm}
.red{color:${C.red};font-weight:700}.blu{color:#1565C0;font-weight:700}.grn{color:${C.green};font-weight:700}
.mk{background:${C.yel}}
.foot{display:flex;gap:3mm;align-items:stretch;margin-top:1.5mm}.foot.col{flex-direction:column;gap:1.2mm}.foot.col .ans{max-width:none;font-size:10.8pt;line-height:1.45}
.ans{flex:0 0 auto;max-width:46%;border:1.5px solid ${C.red};border-radius:1.5mm;padding:1mm 3mm;color:${C.red};font-weight:700;font-size:12pt;display:flex;align-items:center;gap:2mm;line-height:1.5}
.anschip{background:${C.red};color:#fff;font-size:9.5pt;border-radius:1mm;padding:.3mm 2mm;white-space:nowrap}
.matome{flex:1;border:1.5px solid ${C.green};background:#F2F9F2;border-radius:1.5mm;padding:.6mm 3mm;font-size:10.5pt;line-height:1.65}
.mlab{color:${C.green};font-weight:700;font-size:9.5pt;margin-right:2mm;white-space:nowrap}
.warn{border:1.2px solid ${C.orange};background:#FFF8EC;border-radius:1.5mm;padding:.8mm 3mm;font-size:10.5pt;margin-top:2mm;line-height:1.7}
.warn b{color:${C.orange}}
.proof{border:1.2px solid ${C.red};border-radius:1.5mm;padding:1mm 3mm;margin-top:2mm;font-size:10.5pt;line-height:1.75}
.proof .ph{color:${C.red};font-weight:700;font-size:10pt}
table.t{border-collapse:collapse;margin:1mm auto;font-size:10.5pt;line-height:1.5}
table.t td,table.t th{border:1px solid #666;padding:.5mm 2mm;text-align:center;white-space:nowrap}
table.t th{background:#EAF1F8}
table.t tr.hit td{background:${C.yel};color:${C.red};font-weight:700}
.figm{font-size:11pt;line-height:2;text-align:left;padding:0 1mm}
</style></head><body>${cardsHtml}</body></html>`;
}

export function toPdf(htmlPath, pdfPath) {
  execFileSync('google-chrome', ['--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-pdf-tagging', '--virtual-time-budget=8000', `--print-to-pdf=${pdfPath}`, `file://${path.resolve(htmlPath)}`], { stdio: 'pipe' });
}
export { fs, path };
