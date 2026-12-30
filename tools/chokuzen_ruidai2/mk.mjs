import fs from 'fs';import katex from 'katex';import pp from 'puppeteer-core';
const [,,src,out]=process.argv;const D=JSON.parse(fs.readFileSync(src));fs.mkdirSync(out,{recursive:true});
const css=fs.readFileSync('node_modules/katex/dist/katex.min.css','utf8').replace(/url\(fonts\//g,'url(file://'+process.cwd()+'/node_modules/katex/dist/fonts/');
const my=`@font-face{font-family:'BIZ UDPGothic';src:url(file://${process.cwd()}/BIZUDPGothic-Regular.ttf);font-weight:400}@font-face{font-family:'BIZ UDPGothic';src:url(file://${process.cwd()}/BIZUDPGothic-Bold.ttf);font-weight:700}
*{box-sizing:border-box}body{margin:0;font:11pt/1.65 'BIZ UDPGothic';color:#222}p{margin:0}
.ttl{border-left:6px solid #C07000;padding:0 0 0 10px;margin-bottom:8px}h1{font-size:16pt;margin:0;color:#1F4E79;line-height:1.35}.ttl p{font-size:9.5pt;color:#555}
.intro{border:1.5px solid #1F4E79;border-radius:8px;padding:7px 11px;margin:0 0 9px;line-height:1.75;break-inside:avoid;break-after:avoid}
.q,.a{margin:0 0 9px}.q,.a{break-inside:avoid}.qh{display:flex;align-items:center;gap:8px;border-bottom:1.5px solid #1F4E79;margin-bottom:5px;break-after:avoid}
.no{background:#1F4E79;color:#fff;font-weight:700;border-radius:5px 5px 0 0;padding:1px 11px}.ty{font-size:9.5pt;color:#555}
.body{display:flow-root}.fg{float:right;margin:0 0 4px 10px;text-align:center}.body .fg{max-width:80mm}
.ch{display:grid;gap:3px 14px;margin:5px 0 0;justify-content:start}.ch b{color:#1F4E79}
.hi{font-size:9.8pt;color:#2E7D32;margin-top:4px}.hi b{border:1px solid #2E7D32;border-radius:4px;padding:0 6px;margin-right:7px;font-size:9pt}
.sp{border-bottom:1px dotted #aaa}
.ans-top{break-before:page}.ans-top h2{background:#C00000;color:#fff;font-size:13pt;margin:0 0 9px;padding:3px 12px;border-radius:6px}
.k{border-color:#C00000}.k .no{background:#C00000}
.rq{background:#F5F5F5;border-radius:6px;padding:4px 9px;font-size:9.5pt;line-height:1.55;margin-bottom:5px}.sm{margin-bottom:9px}
.an{border:1.5px solid #C00000;border-radius:7px;padding:3px 10px;color:#C00000;font-weight:700;font-size:12pt;margin-bottom:5px;break-inside:avoid;break-after:avoid;display:flex;gap:9px;align-items:baseline}.an>b{background:#C00000;color:#fff;border-radius:4px;padding:0 8px;font-size:9.5pt;flex:none}
.two{display:flow-root}ol{list-style:none;counter-reset:s;margin:0;padding:0;display:flow-root}li{counter-increment:s;padding:2px 0 2px 66px;position:relative;break-inside:avoid;min-height:24px}li::before{content:'ステップ' counter(s);position:absolute;left:0;top:5px;background:#1F4E79;color:#fff;font-size:8pt;border-radius:4px;padding:0 5px;line-height:1.6}
.mi{border:1.5px solid #C07000;border-radius:7px;padding:3px 9px;font-size:9.8pt;margin-top:4px;break-inside:avoid}.mi b{color:#C07000;margin-right:8px}
.tb{border-collapse:collapse;margin:3px 0;font-size:10pt}.tb td,.tb th{border:1px solid #888;padding:2px 8px;text-align:center}.tb th{background:#E6EEF6}.tb .r{color:#C00000;font-weight:700}
.fl{display:flex;flex-wrap:wrap;align-items:center;gap:5px;margin:3px 0}.fl span{border:1.4px solid #1F4E79;border-radius:7px;background:#F3F7FB;padding:2px 9px}.fl i{font-style:normal;color:#C00000;font-weight:700}
.m{background:#FFF6B3}.r{color:#C00000;font-weight:700}.box{display:inline-block;border:1.3px solid #222;padding:0 10px;line-height:1.35;font-weight:700}.bx{border:1.2px solid #888;border-radius:7px;padding:5px 10px;margin:4px 0}
u{text-underline-offset:3px}.k0{font-size:9pt;color:#666}.en{line-height:1.9}.katex{font-size:1.08em}svg{display:block;margin:auto}
.sl{display:flex;flex-wrap:wrap;gap:3px 11px;line-height:1.25;margin:0 0 4px}.sl>span{display:inline-block;max-width:100%}.sl ruby{ruby-align:center}.sl rt,rt{font-size:6.3pt;color:#444;font-weight:400}.sl i{display:block;font-style:normal;font-size:8.3pt;color:#1a5fa8;border-top:1px dotted #aac}.sp1{font-weight:700;color:#C07000;flex:none}.ps p{margin:0 0 4px}.ps{line-height:1.8}.para{margin:0 0 6px}.intro.main{break-inside:auto;break-after:auto}.tate{break-inside:avoid;writing-mode:vertical-rl;border:1.2px solid #888;border-radius:7px;padding:9px 11px;line-height:1.95;margin:4px 0 8px;width:100%}.tate.a4{height:88mm}`;
const tx=s=>s.replace(/\$([^$]+)\$/g,(m,a)=>katex.renderToString(a.replace(/\\frac/g,'\\dfrac').replace(/&lt;/g,'<'),{throwOnError:true,strict:false,output:'html'}));
const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});
for(const k in D){const x=D[k];const f=out+'/'+k+'.html';fs.writeFileSync(f,`<!doctype html><meta charset=utf-8><style>${css}${my}</style><body>${tx(x.html)}`);
 const p=await b.newPage();await p.goto('file://'+fs.realpathSync(f));await p.evaluate(()=>document.fonts.ready);
 const F64=n=>fs.readFileSync(n).toString('base64');
 await p.pdf({tagged:false,outline:false,path:out+'/'+k+'.pdf',format:'A4',printBackground:true,margin:{top:'15mm',bottom:'14mm',left:'13mm',right:'13mm'},displayHeaderFooter:true,
 headerTemplate:`<div style="font:7.5pt 'BIZ UDPGothic';width:100%;margin:0 13mm;color:#555;border-bottom:.5px solid #1F4E79;display:flex;justify-content:space-between"><span><b style="background:#1F4E79;color:#fff;padding:0 6px;-webkit-print-color-adjust:exact">中3 ${x.subj}</b>　${x.title}</span><span>直前講習 第2回　類題</span></div>`,
 footerTemplate:`<div style="font:7.5pt 'BIZ UDPGothic';width:100%;text-align:center;color:#555">- <span class="pageNumber"></span> -　　<span style="font-size:6pt">© 2026 学習空間 深谷上柴教室　無断転載・複製・配布を禁じます</span></div>`});await p.close()}
await b.close();
