# -*- coding: utf-8 -*-
"""正智深谷高校 英語（長文の大問3つ）の読み方マップ。 python3 shi.py seichi 2026-1 out.pdf
本文・根拠は くわしい解説 r6 のデータ（tools/seichi_eigo_teinei/r6data/y年_回b.py の X_PASS・asklist）をそのまま使う。
正智は1ページに大問がいくつも入るので、大問ごとの場所（ページと高さ）を問題用紙の .daimon.json（marks）から取る。"""
import glob
import json
import os
import re
import sh_nousan as N

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "..", "public", "materials")
R6 = os.path.join(HERE, "..", "seichi_eigo_teinei", "r6data")
KEYS = ["2026-1", "2026-2", "2025-1", "2025-2", "2024-1", "2024-2", "2023-1", "2023-2"]
NAME = "正智深谷"
LAB = {}
MINR = 0.66
OCR = dict(ymax=0.985)      # 本文がページの下のはしまである → 下の帯は「2026正智深谷高校(…)」の行だけ消す


def src(key):
    return os.path.join(M, "seichi-%s-eigo-mondai.pdf" % key)


def label(key):
    y, k = key.split("-")
    return "%s年度 第%s回" % (y, k)


def _segs(key):
    """{大問の番号（A=1…）: (記号, その大問のデータの文字列)}：長文（X_PASS がある b ファイルの大問）だけ。"""
    out = {}
    f = os.path.join(R6, "y%s%s.py" % (key.replace("-", "_"), "b"))
    t = open(f, encoding="utf-8").read()
    ms = list(re.finditer(r"^([A-J])_PASS\s*=", t, re.M))
    for i, m in enumerate(ms):
        seg = t[m.start():ms[i + 1].start() if i + 1 < len(ms) else len(t)]
        out[ord(m.group(1)) - 64] = (m.group(1), seg)
    return out


def dais(key):
    out = {}
    for n, (L, seg) in sorted(_segs(key).items()):
        ti = (re.search(r'title="([^"]+)"', seg) or [None, ""])[1]
        conv = bool(re.search(r"会話|対話", ti))
        out[n] = dict(label=L, name="会話文" if conv else "長文", time="9分", lab="paren", qfmt="(%d)",
                      tip="設問は本文の<b>すぐあと</b>。先に設問を見て、下線部（ア）（イ）…を本文でさがしてから読む。下線の所に来たら、<b>その場で解く</b>。",
                      tip_q="「当てはまらないもの」は、選択肢を1つずつ本文でさがして<b>ないもの</b>を選ぶ。")
    return out


def read(key, dai):
    import eigo_auto as EA
    seg = _segs(key)[dai][1]
    seg = re.sub(r"<[^>]+>", "", seg).replace("asklist(", "ASK = asklist(", 1)
    return EA.parse(seg)


def pages(key, dai):
    dj = json.load(open(src(key).replace(".pdf", ".daimon.json"), encoding="utf-8"))
    import pymupdf
    doc = pymupdf.open(src(key))
    st = {m[2]: (m[0] - 1, m[1]) for m in dj["marks"] if m[3] == 0}
    p0, y0 = st[dai]
    p1, y1 = st.get(dai + 1, (len(doc) - 1, 1.0))
    out = []
    for p in range(p0, p1 + 1):
        H = doc[p].rect.height
        a = y0 * H - 8 if p == p0 else 0
        b = y1 * H - 5 if p == p1 else H
        if b - a > 40:
            out.append((p, max(0, a), b))
    return out


def cover(key):
    c = N.cover(key)
    ds = dais(key)
    first = chr(64 + min(ds))
    times = [("大問A〜%s 発音・文法・会話文・並べかえ" % chr(64 + min(ds) - 1), 50 - 9 * len(ds) - 4, "78909C", 1)]
    for n, col in zip(sorted(ds), ("1565C0", "2E7D32", "E65100", "6A1B9A")):
        times.append(("大問%s %s" % (ds[n]["label"], ds[n]["name"]), 9, col, 1))
    times.append(("見直し", 4, "CFD8DC", 0))
    c.update(
        cover_title="長文 読み方マップ　%s %s" % (NAME, label(key)), cover_sub="大問" + "・".join(ds[n]["label"] for n in sorted(ds)),
        lead=c["lead"].replace(N.label(key), label(key)),
        total=50, times=times,
        time_note="※ 試験は50分。時間は目安です。<b>長文は1つ9分</b>。前半（発音・文法・並べかえ）で時間を使いすぎないこと。1問に2分以上かかったら、印をつけて次へ。",
        steps=[("設問を先に", "本文の<b>すぐあと</b>にある設問を先に見る。<b>何を聞かれるか</b>だけ（選択肢はまだ読まない）。", "40秒"),
               ("下線に印", "設問に出てくる<b>下線部（ア）（イ）…</b>と空らんを、本文でさがして○をつける。", "20秒"),
               ("（注）の日本語", "本文の下に（注）があれば、<b>日本語だけ</b>見る。話の中身が見える。", "10秒"),
               ("本文は色の所", "下線の所に来たら<b>その文と前後だけ</b>じっくり読んで、すぐ解く。全部を日本語にしない。", "のこり")],
        eye=dict(blocks=[("本文（英語）", 0.46, 3, "FFF6B3"), ("（注）", 0.12, 2, "E3F2FD"), ("設問（本文のあと）", 0.42, 1, "E8F5E9")],
                 text="上から下へ順番に読みません。<br><b class='o'>① 本文のあとの設問</b> → <b class='o'>② 本文の下の（注）</b> → <b class='o'>③ 本文にもどる</b>。<br>本文は「設問に出てくる下線部・空らん」をさがしながら読みます。<br>下線の所に来たら、その場で設問を解きます。"),
    )
    c["ng"] = [c["ng"][0], ("本文を全部読んでから設問を見る", "先に設問を見て、下線部を本文でさがす"), ("わからない単語で止まる", "（注）を見る。なければとばして次の文へ"), c["ng"][3]]
    return c
