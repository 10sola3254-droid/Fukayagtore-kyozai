# -*- coding: utf-8 -*-
"""直前講習（第1回〜第5回）英語の読み方マップ。講師アプリ「上柴 講師デスク」の直前講習に入れる（Gトレには入れない）。
  python3 shi.py cz 2g out.pdf        # ＜回＞＜g＝学力検査／s＝学校選択＞
問題用紙（スキャン）と解説（文字つきPDF）を、CZ_SRC のフォルダに e2g_mondai.pdf・e2g_kaisetsu.pdf の名前で置く
（講師アプリの chokuzen/2/eng_gakuryoku_mondai.pdf・…_kaisetsu_mihon.pdf など）。
本文の文と、設問ごとの根拠は、解説PDFの文字から読む：大問ごとに「本文（英文→日本語訳）」→「問N」のまとまり。
設問のまとまりに出てくる英文と同じ本文の文＝その問の根拠（黄色）。答えは書かない（ヒントは問題の種類から作る）。"""
import difflib
import os
import re
import d_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("CZ_SRC", "/home/claude/cz/src")
KEYS = [r + k for r in "12345" for k in "gs"]
MINR = 0.66
OCR = dict(ymax=0.955)
_P = {}


def src(key):
    return os.path.join(SRC, "e%s_mondai.pdf" % key)


def _en(l):
    a = sum(1 for c in l if c.isascii() and (c.isalpha() or c in " ,.'?!\"-"))
    return len(l) > 3 and a / len(l) > 0.8 and re.search(r"[A-Za-z]{2}", l)


def _let(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def where_hint(what):
    w = what
    if re.search(r"英作文|文以上|語以上|自分の考え|あなた", w):
        return "本文より先に書いてもOK。<b>条件</b>（語数・文の数・使う語）に○をつける。"
    if re.search(r"入れる場所|補う|どこに入", w):
        return "入れる文の<b>名詞</b>と<b>指す言葉</b>（that・it・then など）に○。【　】の<b>前後</b>とつながる所をさがす。"
    if re.search(r"指す|指して", w):
        return "<b>すぐ前の文</b>を読む。指す言葉の中身は、前にある。"
    if re.search(r"内容と合う|内容に合う|合うもの|合わないもの", w):
        return "選択肢の<b>名詞・数字</b>に○。本文で同じ言葉をさがして、1つずつくらべる。"
    if re.search(r"理由|なぜ", w):
        return "下線の<b>前後</b>で so・because をさがす。"
    if re.search(r"質問|英語で答|問いに答|Question", w):
        return "質問の<b>疑問詞</b>と<b>名詞</b>に○。同じ名詞のある文をさがす。"
    if re.search(r"日本語", w):
        return "下線のある文と<b>すぐ前の文</b>を読んで、日本語にする。"
    if re.search(r"（\s*）|\(\s*\)|空欄|空らん|に入る|適する|選ぶ", w):
        return "空らん・下線のある文と、<b>その前後の文</b>を読む。"
    return "黄色の文と、その<b>前後</b>を読む。"


def parsed(key):
    if key in _P:
        return _P[key]
    import pymupdf
    L = []
    for p in pymupdf.open(os.path.join(SRC, "e%s_kaisetsu.pdf" % key)):
        for l in p.get_text().split("\n"):
            l = l.strip()
            if l and not l.startswith(("中3 英語", "学習空間", "©")) and not re.fullmatch(r"- \d+ -", l):
                L.append(l)
    heads = [i for i, l in enumerate(L) if re.match(r"大問\d[ 　]", l) and i + 2 < len(L) and "この大問で聞かれること" in "".join(L[i + 1:i + 4])]
    out = {}
    for k, h in enumerate(heads):
        n = int(L[h][2])
        B = L[h:heads[k + 1] if k + 1 < len(heads) else len(L)]
        title = L[h][3:].strip()
        qi = [i for i, l in enumerate(B) if re.fullmatch(r"問\d+", l)]
        tan = next((i for i, l in enumerate(B) if l.startswith("この大問の単語")), None)
        if tan is None or not qi:
            continue
        over = [i for i in qi if i < tan]
        blocks = [i for i in qi if i > tan]
        if not blocks:
            continue
        # 問の題と「見る所」（「この大問で聞かれること」の一覧。先に読むためのヒントなので、答えは書いていない）
        ask = []
        for j, i in enumerate(over):
            q = int(B[i][1:])
            end = over[j + 1] if j + 1 < len(over) else tan
            ls = [x for x in B[i + 1:end] if not re.fullmatch(r"各?\d+点", x)]
            what = (ls[0] if ls else "")[:60]
            where = "".join(ls[1:])[:60]
            gen = where_hint(what)
            ask.append((q, what, gen if (not where or re.search(r"英作文|文以上|語以上|並べかえ", what) or "照らす" in where) else where))
        # 本文と設問のまとまり：本文（英語の行 → 日本語訳の行）の間に「問N … まちがえやすい！」がはさまっている（会話文は場面ごと）
        sents, cur, first, blocks, blk = [], [], True, {}, None
        HEAD = re.compile(r"(第\d+段落|場面\s*\d|[０-９\d]\s*[（(《〈]|本文（)")

        def flush():
            nonlocal cur, first
            if cur:
                s = " ".join(cur)
                if len(s.split()) >= 3 or re.search(r"[.?!][\"”’']?$", s):
                    sents.append([s, set(), first])
                    first = False
                cur = []
        T = B[tan + 1:]
        for ti, l in enumerate(T):
            if not cur and _en(l):                                 # 単語の表（英語 → カタカナの読み → 意味）は本文ではない
                nx = next((x for x in T[ti + 1:ti + 4] if not _en(x)), "")
                if re.fullmatch(r"[ァ-ヶー・\s～（）()]+", nx):
                    continue
            if re.fullmatch(r"問\d+", l):
                flush()
                blk = blocks.setdefault(int(l[1:]), [])
                continue
            if blk is not None:
                if HEAD.match(l):
                    blk = None
                else:
                    blk.append(l)
                    if l.startswith("まちがえやすい"):
                        blk = None
                        first = True                               # 設問のあと＝次の場面のはじめ
                    continue
            if HEAD.match(l):
                flush()
                first = True
                continue
            if _en(l) and "～" not in l and (cur or len(l.split()) >= 4 or re.search(r"[.?!][\"”’']?$", l)):
                cur.append(l)
            else:
                flush()
                m = re.fullmatch(r"【\s*([A-Z])\s*】", l)                # 入れる場所の印 → 前の文につける
                if m and sents and not sents[-1][0].endswith("】"):
                    sents[-1][0] += " 【 %s 】" % m.group(1)
        flush()
        # 設問のまとまりに出てくる英文と同じ本文の文 → その問の根拠
        for q, bl in blocks.items():
            txt = _let(re.sub(r"【[^】]*】|\([^)]*\)|（[^）]*）|〔[^〕]*〕", " ",
                              " ".join(l for l in bl if re.search(r"[A-Za-z]{3}", l) and not l.startswith("まちがえやすい"))))
            for s in sents:
                a = _let(re.sub(r"【[^】]*】|\([^)]*\)|（[^）]*）|〔[^〕]*〕", " ", s[0]))
                if len(a) < 12:
                    continue
                m = difflib.SequenceMatcher(None, a, txt, autojunk=False).find_longest_match(0, len(a), 0, len(txt))
                if m.size >= (0.8 * len(a) if len(a) < 30 else max(18, 0.6 * len(a))):
                    s[1].add(q)
        if len(sents) >= 5:
            out[n] = dict(title=title, ask=ask, sents=[tuple(s) for s in sents])
    _P[key] = out
    return out


def read(key, dai):
    d = parsed(key)[dai]
    return d["ask"], d["sents"]


def dais(key):
    base = C.G if key.endswith("g") else C.S
    out = {}
    for n, d in parsed(key).items():
        m = dict(base.get(n) or base[max(base)], notes_title="〔注〕の日本語")
        t = d["title"]
        if "会話" in t:
            m["name"], m["mid"] = "会話文", True
        elif "メール" in t:
            m["name"] = "メール"
        elif m["name"] == "会話文":
            m = dict(base[max(base)], notes_title="〔注〕の日本語")
        if n >= (3 if key.endswith("g") else 2):
            out[n] = m
    return out


def pages(key, dai):
    """問題用紙のどのページか：本文の文のはじめ（18文字）が OCR の文字にあるページ。次の大問の前まで。"""
    import shi
    s = shi.WSrc(src(key), **OCR)
    ds = sorted(dais(key))
    first = {}
    for n in ds:
        heads = [_let(x[0])[:18] for x in parsed(key)[n]["sents"] if len(_let(x[0])) >= 18]
        best = []
        for pi in range(len(s.doc)):
            t = _let(s.chars(pi)[0])
            best.append(sum(1 for h in heads if h in t))
        hit = [pi for pi, b in enumerate(best) if b >= max(2, 0.15 * len(heads))]
        first[n] = (min(hit), max(hit)) if hit else None
    if not first.get(dai):
        return []
    p0, p1 = first[dai]
    nxt = [first[n][0] for n in ds if n > dai and first.get(n)]
    end = min(nxt) - 1 if nxt else p1 + (1 if key.endswith("s") else 0)     # 学校選択の長文：設問は次のページ
    end = min(end, len(s.doc) - 1)
    return list(range(p0, max(p1, end) + 1))


def label(key):
    return "直前講習 第%s回（%s）" % (key[0], "学力検査" if key.endswith("g") else "学校選択問題")


def cover(key):
    c = C.cover(2026, key[1])
    c["cover_title"] = "長文 読み方マップ　" + label(key)
    c["lead"] = c["lead"].replace("2026入試の問題用紙", "直前講習 第%s回の問題用紙" % key[0])
    return c
