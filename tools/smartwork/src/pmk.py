"""学校プリント（書きこみのある写真）を、打ち直した問題PDFにする部品（2026-12-24 上柴中の冬休み課題）。
 build(名前, html, css) → ../pm/名前.pdf（幅760×高さ1075px のページ）と 名前.pos.json（番号の位置）。
 番号には <i class="k" data-d="大問" data-l="番号">、大問の見出しには class="h" data-d="大問" を付ける。切り抜く行は class="row"。"""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); PM = os.path.join(HERE, '../pm/')
CSS = '''@page{size:760px 1075px;margin:0}*{box-sizing:border-box}html,body{margin:0;padding:0;font-family:"BIZ UDPGothic";color:#111;-webkit-print-color-adjust:exact}
.pg{width:760px;height:1075px;padding:30px 38px 34px;position:relative;overflow:hidden;break-after:page;font-size:16px;line-height:1.75}
.pg>.no{position:absolute;bottom:9px;left:0;right:0;text-align:center;font-size:13px;color:#555}
.ttl{display:flex;align-items:center;gap:12px;border-bottom:3px solid #1F4E79;padding:0 0 6px;margin:0 0 10px;font-size:21px;font-weight:bold;color:#1F4E79;line-height:1.4}.ttl .g{background:#1F4E79;color:#fff;border-radius:5px;padding:2px 11px;font-size:15px;white-space:nowrap}.ttl .nm{margin-left:auto;font-size:14px;color:#333;font-weight:normal;white-space:nowrap}
.h{background:#E8F0F8;border-left:7px solid #1F4E79;padding:3px 10px;font-weight:bold;margin:10px 0 6px;color:#1F4E79;font-size:17px;line-height:1.6}
.ttl .g rt{color:#fff}i.k{font-style:normal;font-weight:bold;color:#1F4E79}rt{font-size:8.5px;color:#444;font-weight:normal;letter-spacing:0;line-height:1.1}ruby{ruby-align:center}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.15;margin:0 2px;font-size:.92em}.fr>span:first-child{border-bottom:1.3px solid #111;padding:0 3px 1px}.fr>span:last-child{padding:1px 3px 0}
.bk{display:inline-block;border-bottom:1.3px solid #333;min-width:104px;height:1.25em;vertical-align:-3px}
'''
JS = '''()=>[...document.querySelectorAll('.pg')].map(p=>{const R=p.getBoundingClientRect(),f=e=>{const r=e.getBoundingClientRect();return [r.left-R.left,r.top-R.top,r.right-R.left,r.bottom-R.top].map(v=>Math.round(v*10)/10)};
 const L=p.lastElementChild,B=[...p.children].filter(e=>!e.classList.contains('no'));const bot=Math.max(...B.map(e=>f(e)[3]));
 return {bot,right:Math.max(...[...p.querySelectorAll('*')].map(e=>f(e)[2])),h:[...p.querySelectorAll('.h')].map(e=>({d:e.dataset.d,r:f(e),box:e.closest('.sec')?f(e.closest('.sec')):null})),k:[...p.querySelectorAll('i.k')].map(e=>({d:e.dataset.d,l:e.dataset.l,r:f(e),row:e.closest('.row')?f(e.closest('.row')):null}))}})'''
def build(name, body, css='', ruby=None):
    from playwright.sync_api import sync_playwright
    os.makedirs(PM, exist_ok=True); h = f'<!DOCTYPE html><html lang="ja"><meta charset="utf-8"><style>{CSS}{css}</style><body>{ruby(body) if ruby else body}</body></html>'
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); g = b.new_page(viewport={'width': 760, 'height': 1075}); g.set_content(h); g.evaluate('document.fonts.ready'); r = g.evaluate(JS)
        g.pdf(path=PM + name + '.pdf', prefer_css_page_size=True, print_background=True, tagged=False); b.close()
    json.dump(r, open(PM + name + '.pos.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    for i, q in enumerate(r, 1):
        if q['bot'] > 1046 or q['right'] > 741: print('⚠', name, i, 'はみ出し', q['bot'], q['right'])
    print(name, len(r), 'ページ', [round(q['bot']) for q in r]); return r
def pos(name): return json.load(open(PM + name + '.pos.json'))
F_ = lambda n: '../../tools/smartwork/pm/' + n + '.pdf'
