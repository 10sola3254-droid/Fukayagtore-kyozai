# -*- coding: utf-8 -*-
"""国語の類題プリント（形C）：1大問＝1冊。
  A 型の確認①（短い文章＋問い）→ 次のページに答えと解説
  A 型の確認②                 → 次のページに答えと解説
  B 類題（新しく書いた本文＋本番と同じ形の設問）→ 次のページから答えと解説
データ（k年_回_NN.py）
  META = KMETA(2026, 1, "一", "小説", "心情・語句・空欄")
  SETS = [S(...A①...), S(...A②...), S(...B...)]
本文の書き方
  [[①|ことば]]  … 傍線部（番号つき）　[[ことば]] … 傍線（番号なし）
  ((A))         … 空欄（　A　）
  ==ことば==    … 黄色マーカー（解説の根拠）
  **太字**  !!赤!!  ^^緑^^
"""
import os, sys, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "r5"))
sys.path.insert(0, HERE)
from kaisetsu5 import css, FONTCSS, _resolve
from ruidai import EXTRA_CSS, B_CSS, C_CSS

MARU = "①②③④⑤⑥⑦⑧"
TOP = ("A で問題の型を確認してから、B で本番と同じ形の問題を解く。答えと解説は、それぞれの問題の次のページ。"
       "本番の問題の解説は「くわしい解説」を見る。")

def KMETA(year, kai, dai, kind, title):
    k = f"第{kai}回"
    return dict(title=f"類題プリント {year}年度 正智深谷 {k} 国語 大問{dai}",
                footer=f"類題プリント {year} 正智深谷 {k} 国語 大問{dai}",
                title2=f"類題プリント {year}年度 正智深谷 {k} 国語 大問{dai}　{kind}（{title}）", top=TOP, dai=dai, kind=kind)

def Q(no, ask, ch=None, ans="", steps=(), kon=(), ox=(), miss="", words="", kind="", sub=None, line=None):
    """1つの問い。ch=選択肢のリスト（①②…は自動）。sub=[("a","語", [選択肢…]), …] は小問のまとまり。
    ox=[("○", "理由"), ("×ちがう", "…"), ("×書いていない", "…"), …]（選択肢と同じ順）"""
    return dict(no=no, ask=ask, ch=ch, ans=ans, steps=list(steps), kon=list(kon), ox=list(ox), miss=miss, words=words,
                kind=kind, sub=sub, line=line)

def S(label, title, kind, text, qs, src="", note=""):
    return dict(label=label, title=title, kind=kind, text=text, qs=qs, src=src, note=note)

# ------------------------------------------------------------------ 文字の変換
def t(s):
    s = re.sub(r"\[\[([①-⑳ア-オA-Ea-e])\|(.+?)\]\]", r'<span class="bl"><span class="bn">\1</span><u>\2</u></span>', s)
    s = re.sub(r"\[\[(.+?)\]\]", r"<u>\1</u>", s)
    s = re.sub(r"\(\(([^()]{1,3})\)\)", r'<span class="kk">\1</span>', s)
    s = re.sub(r"==(.+?)==", r'<span class="mk">\1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"!!(.+?)!!", r'<b class="r">\1</b>', s)
    s = re.sub(r"\^\^(.+?)\^\^", r'<span class="g">\1</span>', s)
    return s

def _paras(text):
    out = []
    for p in text.strip().split("\n"):
        p = p.strip()
        if not p:
            continue
        if p.startswith("//"):          # 出典・注
            out.append(f'<p class="kc">{t(p[2:].strip())}</p>')
        elif p.startswith("##"):        # 和歌・俳句など（行を下げる）
            out.append(f'<p class="kw">{t(p[2:].strip())}</p>')
        else:
            out.append(f'<p class="kp">{t(p)}</p>')
    return "".join(out)

def _chs(ch, inline=False):
    if not ch:
        return ""
    if inline:
        return '<span class="chi">' + "　".join(f"{MARU[i]} {t(c)}" for i, c in enumerate(ch)) + "</span>"
    return '<div class="chs">' + "".join(f'<div class="ch"><span class="cn">{MARU[i]}</span>{t(c)}</div>' for i, c in enumerate(ch)) + "</div>"

def _q_html(q, last=False):
    body = f'<div class="qa"><span class="qn">{q["no"]}</span>{t(q["ask"])}</div>'
    if q.get("sub"):
        rows = "".join(f'<div class="sq"><span class="sl">{a}</span><span class="sw">{t(w)}</span>{_chs(c, inline=True)}</div>' for a, w, c in q["sub"])
        body += f'<div class="sqs">{rows}</div>'
    body += _chs(q["ch"])
    if last:
        body += '<div class="nx">答えと解説は次のページ。解いてから見ること。</div>'
    return f'<div class="kq">{body}</div>'

# ------------------------------------------------------------------ ページ
def _set_q(s, meta, first):
    head = (f'<div class="rhead"><div class="t1">{t(meta["title2"])}</div><div class="t2">{t(meta["top"])}</div></div>') if first else ""
    cls = "a" if s["label"].startswith("A") else ""
    note = f'<div class="knote">{t(s["note"])}</div>' if s.get("note") else ""
    src = f'<p class="kc">{t(s["src"])}</p>' if s.get("src") else ""
    text = f'<div class="ktext">{_paras(s["text"])}{src}</div>' if s["text"] else ""
    qs = "".join(_q_html(q, i == len(s["qs"]) - 1) for i, q in enumerate(s["qs"]))
    return (f'<section class="rq{" rq0" if first else ""}">{head}'
            f'<div class="rqh {cls}"><span class="tag">{s["label"]}</span><span class="tt">{t(s["title"])}</span>'
            f'<span class="kd">{s["kind"]}</span></div>{note}{text}<div class="kqs">{qs}</div></section>')

def _ans_block(q):
    ask = f'<div class="ap"><span class="apt">{q["no"]}</span>{t(q["ask"])}'
    if q.get("sub"):
        ask += "".join(f'<div class="sq"><span class="sl">{a}</span><span class="sw">{t(w)}</span>{_chs(c, inline=True)}</div>' for a, w, c in q["sub"])
    elif q["ch"]:
        ask += _chs(q["ch"], inline=True)
    ask += "</div>"
    kind = f'<div class="kk2"><b>聞かれていること</b>{t(q["kind"])}</div>' if q.get("kind") else ""
    kon = ""
    if q["kon"]:
        kon = '<div class="kon"><div class="kt">本文の根拠</div>' + "".join(
            f'<div class="kr"><span class="kb">根拠{MARU[i]}</span>「<span class="mk">{t(k)}</span>」</div>' for i, k in enumerate(q["kon"])) + "</div>"
    st = ""
    if q["steps"]:
        st = '<div class="kst">' + "".join(f'<div class="ks"><span class="ksn">ステップ{i + 1}</span>{t(x)}</div>' for i, x in enumerate(q["steps"])) + "</div>"
    ox = ""
    if q["ox"]:
        rows = ""
        for i, (m, r) in enumerate(q["ox"]):
            c = "o" if MARU[i] in q["ans"] else "x"
            rows += f'<tr class="{c}"><td class="n">{MARU[i]}</td><td class="m">{m}</td><td>{t(r)}</td></tr>'
        ox = f'<table class="ox"><tr><th colspan="3">選択肢を1つずつ確かめる（○本文と同じ／×本文とちがう／×本文に書いていない）</th></tr>{rows}</table>'
    left = kon + st
    body = f'<div class="kcols"><div>{left}</div></div>' if left else ""
    foot = ""
    if q.get("miss") or q.get("words"):
        foot = '<div class="kfoot">'
        if q.get("miss"):
            foot += f'<div class="kmiss"><b>間違えやすい！</b><br>{t(q["miss"])}</div>'
        if q.get("words"):
            foot += f'<div class="kword"><b>覚えておく言葉</b><br>{t(q["words"])}</div>'
        foot += "</div>"
    return (f'<div class="kab">{ask}<div class="ans"><span class="at">正解</span><span class="av">{t(q["ans"])}</span></div>'
            f'{kind}{body}{ox}{foot}</div>')

def _set_a(s, meta):
    head = (f'<div class="hd"><span class="tag">中3 国語</span><span class="tt"><span class="u">{s["label"]}</span>'
            f'{t(s["title"])}　答えと解説</span></div>')
    return f'<section class="pg">{head}' + "".join(_ans_block(q) for q in s["qs"]) + "</section>"

K_CSS = """
.ktext { border: 1.2px solid #B8C4B8; border-radius: 4px; padding: 2.5mm 4mm; margin-bottom: 3mm; background: #FCFDFC; }
.ktext p.kp { margin: 0 0 1.2mm; text-indent: 1em; font-size: 12.4pt; line-height: 1.9; }
.ktext p.kw { margin: 1mm 0 1.5mm 3em; font-size: 12.4pt; line-height: 1.8; }
.ktext p.kc, p.kc { margin: 1mm 0 0; font-size: 9.5pt; color: #555; text-indent: 0; }
.knote { font-size: 10.5pt; color: #333; margin: 0 0 2mm; }
.bl u { text-decoration: underline; text-decoration-thickness: 1.4px; text-underline-offset: 3px; }
.bn { font-size: 9.5pt; color: #fff; background: #333; border-radius: 2px; padding: 0 0.8mm; margin-right: 0.6mm; vertical-align: 1px; }
.kk { display: inline-block; border: 1.2px solid #333; min-width: 13mm; text-align: center; font-size: 10.5pt; margin: 0 1mm; line-height: 1.35; }
.mk { background: linear-gradient(transparent 35%, #FFF176 35%); }
.kqs { margin-top: 1mm; }
.kq { font-size: 12.2pt; line-height: 1.7; margin-bottom: 3.5mm; break-inside: avoid; }
.kq .qa .qn, .ap .apt { font-weight: bold; background: #2E7D32; color: #fff; padding: 0.2mm 2mm; margin-right: 2mm; border-radius: 2px; font-size: 10.5pt; }
.rq .rqh.a ~ .kqs .qn { background: #1F3F73; }
.chs { margin: 0.8mm 0 0 4mm; }
.ch { padding-left: 1.6em; text-indent: -1.6em; }
.ch .cn { display: inline-block; width: 1.6em; text-indent: 0; }
.sqs { margin: 0.8mm 0 0 4mm; }
.sq { margin: 0.4mm 0; }
.sq .sl { font-weight: bold; margin-right: 1.5mm; }
.sq .sw { font-weight: bold; margin-right: 3mm; }
.chi { font-size: 0.95em; }
.kab { border-top: 1.6px dashed #9DB3D3; padding-top: 2.5mm; margin-top: 3mm; break-inside: avoid; }
.hd + .kab { border-top: none; margin-top: 0; padding-top: 0; }
.ap { background: #F2F3F5; border: 1px solid #D5D8DD; border-radius: 4px; padding: 2mm 3mm; margin-bottom: 2mm; font-size: 10.5pt; line-height: 1.6; }
.ap .chi { display: block; margin-top: 0.5mm; }
.kk2 { background: #FFF4E3; border-left: 4px solid #E3A24A; padding: 1.2mm 3mm; margin-bottom: 2mm; font-size: 11pt; }
.kk2 b { color: #B5651D; margin-right: 3mm; }
.kon { border: 1.2px solid #E0C34A; border-radius: 5px; padding: 1.5mm 3mm; margin-bottom: 2mm; }
.kon .kt { font-weight: bold; color: #8A6D00; font-size: 10.5pt; }
.kr { font-size: 11pt; margin: 0.6mm 0; }
.kb { display: inline-block; background: #FFF59D; border: 1px solid #E0C34A; border-radius: 3px; font-size: 9pt; padding: 0 1.5mm; margin-right: 2mm; }
.kst { margin-bottom: 2mm; }
.ks { font-size: 11pt; margin: 0.8mm 0; padding-left: 0; }
.ksn { display: inline-block; background: #1F3F73; color: #fff; border-radius: 3px; font-size: 9pt; padding: 0 1.8mm; margin-right: 2mm; }
table.ox { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin-bottom: 2mm; }
table.ox th { background: #E8EDF5; font-size: 9.5pt; font-weight: normal; text-align: left; padding: 0.8mm 2mm; border: 1px solid #C9CED6; }
table.ox td { border: 1px solid #C9CED6; padding: 0.8mm 2mm; vertical-align: top; }
table.ox td.n { width: 7mm; text-align: center; }
table.ox td.m { width: 24mm; white-space: nowrap; font-weight: bold; }
table.ox tr.o td { background: #FFF0F0; } table.ox tr.o td.m { color: #CC0000; }
table.ox tr.x td.m { color: #555; }
.kfoot { display: flex; gap: 3mm; }
.kfoot > div { flex: 1; border-radius: 5px; padding: 1.5mm 3mm; font-size: 10.5pt; }
.kmiss { border: 1.5px solid #E3A24A; } .kmiss b { color: #B5651D; }
.kword { border: 1.5px solid #2E7D32; } .kword b { color: #2E7D32; }
"""

def build_k(meta, sets, out_pdf, keep_html=None):
    body = ""
    for i, s in enumerate(sets):
        body += _set_q(s, meta, i == 0) + _set_a(s, meta)
    links = "".join(f'<link rel="stylesheet" href="file://{FONTCSS}/{w}.css">' for w in ("400", "700"))
    doc = (f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{meta["title"]}</title>{links}'
           f'<style>{css(meta["footer"])}{EXTRA_CSS}{B_CSS}{C_CSS}{K_CSS}</style></head><body>{body}</body></html>')
    doc = _resolve(doc)
    tmp = keep_html or os.path.join(tempfile.mkdtemp(), "k.html")
    open(tmp, "w").write(doc)
    if os.path.exists(out_pdf):
        os.remove(out_pdf)
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={out_pdf}", f"file://{tmp}"], capture_output=True, text=True, timeout=300)
    if not os.path.exists(out_pdf):
        raise SystemExit(r.stderr[-2000:])
    check(sets)
    return out_pdf

def check(sets):
    """選択肢の数と ox の数、正解の○が1つか をたしかめる"""
    for s in sets:
        for q in s["qs"]:
            if q["ox"]:
                assert len(q["ox"]) == len(q["ch"]), (s["label"], q["no"], "ox の数")
                assert any(MARU[i] in q["ans"] for i in range(len(q["ch"]))), (s["label"], q["no"], "正解の番号がない")
