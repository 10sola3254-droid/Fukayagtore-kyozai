# -*- coding: utf-8 -*-
"""直前講習（講師アプリ）国語 第2〜5回の読み方マップ。 CZ_SRC=… CZ_TOOLS=… python3 shk.py cz 2 out.pdf
- 問題用紙（スキャン）は CZ_SRC に j2_mondai.pdf の名前で置く（講師アプリの chokuzen/2/jpn_mondai.pdf・4回からは kokugo_mondai.pdf。
  第3〜5回はページが横だおしなので、正しい向きに回したもの）。となりに j2_mondai.daimon.json（{"pages": [各ページの大問]}）。
- 傍線・根拠・題は、やさしい解説のデータ（講師アプリ tools/chokuzen.zip の j2a.mjs・j2b.mjs。CZ_TOOLS に解凍）から読む：
  qh('傍線①「…」…')＝傍線（赤わく）、tate('…<m>根拠</m>…')＝根拠（黄色）、steps の「…」のうち本文にそのままある言葉＝根拠。
- 設問メモは「題」と「何を聞かれているか（ask）」だけ。答え・解き方の中身は書かない。
- 大問2（漢字・文法・話し合い）は本文がないので作らない。第1回は 2026-12-30 に先生から問題用紙をもらって追加（向きを回したもの）。"""
import json
import os
import re

import sk_common as C

SRC = os.environ.get("CZ_SRC", "/home/claude/cz/src")
TOOLS = os.environ.get("CZ_TOOLS", "/home/claude/cz/tz/chokuzen")
KEYS = ["1", "2", "3", "4", "5"]
NAME = "直前講習"
QRE = r"[問間][1１]"
QWORD = r"選び、その記号|その記号を書き|書きなさい|選びなさい"
KIND = C.kinds("15分", "14分", "8分")
for _k in ("論説文", "随筆", "説明文", "小説"):
    KIND[_k] = dict(KIND[_k], ctx=3)       # 根拠は短い言葉が多い → 前後3列ずつ残す
MINHL = 3
MINREAD = 0.3        # 残る所が3割より少ないページは、うすくしない
OCR = dict(ymax=0.90)   # 下の帯（「埼－2」・ページ番号）は入れない
KINDS = {1: "小説", 3: "論説文", 4: "古文"}
CUT = re.compile(r"……|…")
VMERGE = 5           # 同じ列の四角をまとめる
MEMOALL = True       # 印のない問（表現の説明など）の設問メモも、本文の最後のページに出す
BS = {               # 傍線の場所の手直し：「印をつける言葉｜続きの文」（同じ言葉が前にも出る・OCR が読みちがえる所。切り抜き画像で確かめた）
    ("2", 3, 1): "家に住｜というのは、家との関わり",        # OCR は「む」が抜ける
    ("3", 3, 2): "ぜ、れほ長くリラドラミン",                # OCR の読みのまま（なぜ、これほど長くゴリラのドラミング）
    ("3", 3, 3): "注視｜し、さらに顔を近づけ",            # 2字の傍線（はじめに出てくる所。切り抜きで③を確かめた）
    ("3", 3, 4): "負けない姿勢｜にあると私は思ってい",
    ("3", 4, 2): "知らず｜。その時に、荘子",
    ("4", 3, 1): "言葉｜が生まれたの思い",
    ("5", 1, 1): "わたしの憂鬱｜が伝わっていないようだ",
}
MEMO = {}            # {(回, 大問, 問): "設問メモの2行目"}（答えが出てしまう行の手直し）
DROP = {("1", 4, 3, "そのゆえをとい"), ("2", 3, 5, "遺伝子による進"), ("3", 3, 2, "体験的に理解で"), ("4", 3, 4, "絶対的な正しさ"), ("4", 3, 4, "たとえや具体例"), ("4", 1, 4, "たとえや具体例"), ("4", 4, 4, "たとえや具体例")}         # {(回, 大問, 問, "根拠の言葉のはじめ")}（まちがった所に付く根拠を使わない）


def src(key):
    return os.path.join(SRC, "j%s_mondai.pdf" % key)


def label(key):
    return "第%s回" % key


def _txt(s):
    return re.sub(r"<[^>]+>", "", s).replace("\\'", "'").strip()


def _items(key):
    out = []
    for ab in "ab":
        t = open(os.path.join(TOOLS, "j%s%s.mjs" % (key, ab)), encoding="utf-8").read()
        for m in re.finditer(r"\{ id: '\w+', no: '大問(\d) 問(\d+)[^']*', title: '([^']*)'(.*?)(?=\n  \{ id: '|\n\];)", t, re.S):
            out.append((int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)))
    return out


def load(key):
    import shk
    dj = json.load(open(src(key).replace(".pdf", ".daimon.json"), encoding="utf-8"))["pages"]
    vs = shk.VSrc(src(key))
    def near(n, ph):
        for p, x in enumerate(dj):
            if x == n:
                r = vs.fuzzy(p, ph)
                if r and r[0] >= 0.86:
                    return True
        return False

    dais = {n: dict(n=n, kind=KINDS[n], title=KINDS[n], pages=None, qs=[], memo={}) for n in KINDS}
    for n, q, title, body in _items(key):
        if n not in dais:
            continue
        D = dais[n]
        seen = set(x[2] for x in D["qs"] if x[0] == q)

        def add(kind, ph):
            ph = _txt(ph)
            if len(ph) >= 4 and ph not in seen and (key, n, q, ph[:7]) not in DROP:
                seen.add(ph)
                D["qs"].append((q, kind, ph, None))

        qm = re.search(r"qh\('((?:[^'\\]|\\.)*)'", body)
        qt = _txt(qm.group(1)) if qm else ""
        b = re.search(r"傍線[①-⑳]?「([^」]+)」", qt)
        if (key, n, q) in BS:
            seen.add(BS[(key, n, q)])
            D["qs"].append((q, "bs", BS[(key, n, q)], None))
        elif b:
            add("bs", ([x for x in CUT.split(re.sub(r"（[^）]*）", "", b.group(1))) if len(x) >= 4] or [""])[0][:16])
        fig = re.sub(r"</m>／\s*<m>", "", body)                     # 行をまたぐ根拠は1つにつなぐ
        tates = "".join(re.findall(r"tate\('((?:[^'\\]|\\.)*)'", fig))  # たて書きで引いた本文：<m>＝根拠（あいまい一致でよい）
        for ph in re.findall(r"<m>(.*?)</m>", tates):
            for part in CUT.split(ph.replace("／", "")):
                if len(_txt(part)) >= 5:
                    add("hl", part)
        rest = fig
        for t in re.findall(r"tate\('((?:[^'\\]|\\.)*)'", fig):
            rest = rest.replace(t, "")
        st = re.search(r"steps: \[(.*?)\],\s*ans:", body, re.S)
        cands = re.findall(r"<m>(.*?)</m>", rest) + re.findall(r"「([^」]{6,40})」", st.group(1) if st else "")
        for ph in cands:                                           # 図・手順の中の引用：本文にほぼそのままある言葉だけ（選択肢の言葉は入れない）
            for part in CUT.split(ph.replace("／", "")):
                p2 = shk.nz(_txt(part))
                if len(p2) >= 6 and "〜" not in p2 and near(n, p2):
                    add("hl", part)
        ask = re.search(r"ask: r`([^`]*)`", body)
        line = MEMO.get((key, n, q)) or (_txt(ask.group(1)) if ask else "")
        if q not in D["memo"]:
            D["memo"][q] = "<b>%s</b>%s" % (_txt(title), "<br>" + line if line else "")
    return [dais[n] for n in sorted(dais) if dais[n]["qs"]]


def cover(key, dais):
    mins = {"小説": 14, "論説文": 15, "古文": 8}
    times = []
    for n in (1, 2, 3, 4):
        if n == 2:
            times.append(("大問2 漢字・文法など", 8, "607D8B", 1))
        else:
            times.append(("大問%d %s" % (n, KINDS[n]), mins[KINDS[n]], C.KCOL[KINDS[n]], 1))
    times.append(("見直し", 5, "CFD8DC", 0))
    c = C.cover(NAME, label(key), 50, times, "・".join("大問%d %s" % (d["n"], d["kind"]) for d in dais))
    c["time_note"] = c["time_note"].replace("漢字・語句・文学史の問題", "大問2（漢字・文法など）")
    return c
