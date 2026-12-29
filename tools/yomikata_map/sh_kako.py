# -*- coding: utf-8 -*-
"""公立入試 2021〜2023 英語（学力検査 大問3・4・5／学校選択 大問2・3）の読み方マップ。講師アプリ「公立入試 過去問（講師用）」に入れる。
  python3 shi.py kako 2023g out.pdf        # 2021g 2021s 2022g 2022s 2023g 2023s
問題用紙は講師アプリの kako/年/eigo_mondai.pdf・eigo_s_mondai.pdf を /home/claude/kako/src/e2023g.pdf の名前で置く（場所は環境変数 KAKO_SRC）。
2021・2022 の問題用紙は画像だけなので、私立と同じく OCR の位置に色を重ねる。本文・根拠は tools/nyushi_eigo_r6/y年g(s)/dN.py。
大問のページは、講師アプリ index.html の NAV（nav_eigo.json に取り出したもの）から。"""
import json
import os
import d_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("KAKO_SRC", "/home/claude/kako/src")
KEYS = ["2023g", "2023s", "2022g", "2022s", "2021g", "2021s"]
MINR = 0.66
OCR = dict(ymax=0.955)
NAVF = os.path.join(SRC, "..", "nav_eigo.json")


def src(key):
    return os.path.join(SRC, "e%s.pdf" % key)


def data(key, dai):
    return os.path.join(HERE, "..", "nyushi_eigo_r6", "y" + key, "d%d.py" % dai)


def dais(key):
    base = C.G if key.endswith("g") else C.S
    out = {}
    for n, m in base.items():
        m = dict(m, notes_title="〔注〕の日本語")
        if m["name"] == "会話文":
            m["mid"] = True
        out[n] = m
    return out


def pages(key, dai):
    nav = json.load(open(NAVF, encoding="utf-8"))["kako/%s/eigo%s_mondai.pdf" % (key[:4], "_s" if key.endswith("s") else "")]
    st = {x[2]: x[0] for x in nav if x[3] == 0}
    import pymupdf
    n = len(pymupdf.open(src(key)))
    end = st.get(dai + 1, st[dai] + 1)          # 最後の大問は1ページ（その後ろは解答用紙）
    return list(range(st[dai] - 1, end - 1))


def cover(key):
    return C.cover(int(key[:4]), key[4])
