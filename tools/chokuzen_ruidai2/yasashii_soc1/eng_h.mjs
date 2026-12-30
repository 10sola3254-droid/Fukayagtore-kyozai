// 英語のやさしい解説で使う小道具（ふりがな・語順の箱・発音）
import { addRuby, setChip } from './lib.mjs';
export const eq = s => `<span class="eq">${s}</span>`;
// 英語＋カタカナ発音（アクセントは <b>）
export const en = (e, k) => `<ruby class="en">${e}<rt>${k}</rt></ruby>`;
// 語順の箱： [[英語, 発音, 日本語, 色(1〜5), 番号?], ...]
export const wb = (items, o = {}) => `<div class="wbrow"${o.style ? ` style="${o.style}"` : ''}>${items.map(a => `<div class="wb c${a[3] || 0}">${a[4] ? `<span class="n">${a[4]}</span>` : ''}<span class="k">${a[1] || '&nbsp;'}</span><span class="e">${a[0]}</span><span class="j">${a[2] || '&nbsp;'}</span></div>`).join('')}</div>`;
// 左右をつなぐ： [[左, 右, 記号], ...]
export const pairs = rows => rows.map(r => `<div class="pr"><div class="pb l">${r[0]}</div><div class="ps">${r[2] || '＝'}</div><div class="pb r">${r[1]}</div></div>`).join('');
// 流れ： ['a','b','c'] → a → b → c （'!' で始めると赤）
export const flow = (xs, o = {}) => `<div class="fl"${o.style ? ` style="${o.style}"` : ''}>${xs.map(x => `<div class="fb${x.startsWith('!') ? ' hit' : ''}">${x.replace(/^!/, '')}</div>`).join('<div class="fa">→</div>')}</div>`;
export const cap = s => `<div class="cap">${s}</div>`;
export const tbl = (head, rows, hit = -1, style = '') => `<table class="t" style="font-size:10pt;${style}">${head ? `<tr>${head.map(h => `<th>${h}</th>`).join('')}</tr>` : ''}${rows.map((r, i) => `<tr${i === hit ? ' class="hit"' : ''}>${r.map((c, j) => j === 0 && head ? `<th>${c}</th>` : `<td>${c}</td>`).join('')}</tr>`).join('')}</table>`;
export const CSS = `<style>body{line-height:1.43}.card{margin-bottom:2mm;padding-bottom:1.2mm}.card h2{padding:.4mm 3mm;margin-bottom:1.2mm}.ask{margin-bottom:.8mm}.fig{margin-bottom:1mm;padding-bottom:1mm}.foot{margin-top:1mm}.q.qt{margin-bottom:1.1mm}.lead{margin-bottom:2mm}.fig .cap{line-height:1.4}ol.steps>li{padding-bottom:.3mm;margin-bottom:.4mm}
ruby.en{font-weight:700;color:#1F4E79}ruby.en rt{font-size:7.5pt;color:#555;font-weight:400;letter-spacing:0}ruby.en rt b{color:#C00000}
.wbrow{display:flex;flex-wrap:wrap;gap:1.2mm;justify-content:center;margin:1mm 0}
.wb{position:relative;border:1.2px solid #888;border-radius:1.5mm;padding:.6mm 1.8mm;text-align:center;line-height:1.25;background:#fff}
.wb .k{display:block;font-size:7.5pt;color:#555}.wb .k b{color:#C00000}.wb .e{display:block;font-size:11.5pt;font-weight:700}.wb .j{display:block;font-size:8.5pt;color:#333}
.wb .n{position:absolute;left:-1.4mm;top:-1.6mm;background:#1F4E79;color:#fff;font-size:7.5pt;font-weight:700;border-radius:50%;width:3.6mm;height:3.6mm;line-height:3.6mm}
.wb.c1{background:#CFE3F7;border-color:#1565C0}.wb.c2{background:#FAD4D4;border-color:#C00000}.wb.c3{background:#D5EBD6;border-color:#2E7D32}.wb.c4{background:#FFF6B3;border-color:#C07000}.wb.c5{background:#E9DDF7;border-color:#6A3FA0}
.pr{display:flex;align-items:center;gap:1.5mm;margin:1mm 0}.pb{flex:1;border:1.2px solid #888;border-radius:1.5mm;padding:.8mm 2mm;font-size:10pt;line-height:1.4;text-align:left;background:#fff}
.pb.l{background:#FFF6B3;border-color:#C07000}.pb.r{background:#CFE3F7;border-color:#1565C0}.ps{font-weight:700;color:#C00000;font-size:13pt}
.pb small,.fb small{display:block;font-size:8.5pt;color:#444;font-weight:400}
.fl{display:flex;align-items:center;justify-content:center;gap:1.2mm;margin:1mm 0;flex-wrap:wrap}.fb{border:1.2px solid #888;border-radius:1.5mm;padding:.8mm 2mm;font-size:10pt;line-height:1.35;background:#fff;text-align:center}
.fb.hit{background:#FFF6B3;border-color:#C00000;color:#C00000;font-weight:700}.fa{font-weight:700;color:#555}
.q.qn .qlab{display:none}.q.qn{padding:1mm}
.ok{color:#C00000;font-weight:700}.ng{color:#555}
</style>`;
export function setupEnglish() {
  setChip('中3 英語');
  addRuby([
    ['会話', 'かいわ'], ['質問', 'しつもん'], ['伝言', 'でんごん'], ['放送', 'ほうそう'], ['現在完了', 'げんざいかんりょう'], ['過去分詞', 'かこぶんし'], ['原形', 'げんけい'], ['動詞', 'どうし'],
    ['疑問文', 'ぎもんぶん'], ['現在形', 'げんざいけい'], ['避難訓練', 'ひなんくんれん'], ['災害', 'さいがい'], ['緊急', 'きんきゅう'], ['割合', 'わりあい'], ['世代', 'せだい'], ['祖母', 'そぼ'],
    ['連絡', 'れんらく'], ['季節', 'きせつ'], ['最上級', 'さいじょうきゅう'], ['飼い主', 'かいぬし'], ['世話', 'せわ'], ['図書館', 'としょかん'], ['調査', 'ちょうさ'], ['直前', 'ちょくぜん'],
    ['条件', 'じょうけん'], ['柔道', 'じゅうどう'], ['剣道', 'けんどう'], ['両親', 'りょうしん'], ['種類', 'しゅるい'], ['手段', 'しゅだん'], ['空欄', 'くうらん'], ['修学旅行', 'しゅうがくりょこう'],
    ['学校祭', 'がっこうさい'], ['部活動', 'ぶかつどう'], ['年齢', 'ねんれい'], ['地震', 'じしん'], ['理由', 'りゆう'], ['場所', 'ばしょ'], ['結果', 'けっか'], ['原因', 'げんいん'], ['留守', 'るす'],
    ['選択肢', 'せんたくし'], ['指示語', 'しじご'], ['内容', 'ないよう'], ['時期', 'じき'], ['備える', 'そなえる'], ['訪ねる', 'たずねる'], ['紅葉', 'こうよう'], ['桜', 'さくら'], ['過去', 'かこ'],
  ], true);
}
// 文字の問題らん：qh('問題文', ['ア …','イ …'])
export const qh = (t, ch = []) => `<span class="ql">問題</span>${t}${ch.length ? '<br>' + ch.map(c => `<span class="ch">${c}</span>`).join('') : ''}`;
// ○×の表： [[選択肢, '○'|'×', 理由], ...]
export const ox = (rows, w = '') => `<table class="t ox" style="font-size:9.8pt;${w}">${rows.map(r => `<tr${r[1] === '○' ? ' class="hit"' : ''}><td style="text-align:left;white-space:normal">${r[0]}</td><td style="font-weight:700;color:${r[1] === '○' ? '#C00000' : '#555'}">${r[1]}</td><td style="text-align:left;white-space:normal">${r[2]}</td></tr>`).join('')}</table>`;
