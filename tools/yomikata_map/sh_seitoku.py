# -*- coding: utf-8 -*-
"""東京成徳大学深谷高校 英語（大問1 長文・大問2 案内文・大問3 会話文）の読み方マップ。 python3 shi.py seitoku 2026 out.pdf
本文・根拠は くわしい解説のデータ（tools/tokyoseitoku_eigo_r6/y年/d1〜d3.py）をそのまま使う。"""
import os
import sh_nousan as N

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "..", "public", "materials")
KEYS = ["2026", "2025", "2024", "2023", "2022"]
NAME = "東京成徳深谷"
LAB = {}
FREE = {}          # (年, 大問) → 案内文・表（read が決める）
MINR = 0.72        # スキャンが荒い → 文のてらし合わせをきびしく（合わない根拠は、うすくしないだけ）


def src(key):
    return os.path.join(M, "tokyoseitoku-%s-eigo-mondai-r2.pdf" % key)


def data(key, dai):
    return os.path.join(HERE, "..", "tokyoseitoku_eigo_r6", "y" + key, "d%d.py" % dai)


def read(key, dai):
    """d3（会話文）は s("①", "Fumi", "英文", "訳")、d2（案内文）は表の中に [[問:…]] がある → shi.py が読める形にする。"""
    import re
    import eigo_auto as EA
    t = open(data(key, dai), encoding="utf-8").read()
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r'(?<![A-Za-z_])s\(\s*"[^"]*",\s*"[^"]*",\s*"', 'sl("', t)
    ask, sents = EA.parse(t)
    inside = sum(len(q) > 0 for _s, q, _f in sents)
    marks = list(re.finditer(r"\[\[(\d+):(.+?)\]\]", t))
    if len(marks) > inside * 2 + 2:
        # 表・案内の中の印：[[問:…]] の言葉を1つずつ「文」として足す（順番どおりでないので、毎回はじめからさがす）
        FREE[(key, dai)] = True
        have = " ".join(x[0] for x in sents)
        for m in marks:
            ph = re.sub(r"\s+", " ", m.group(2)).strip()
            if len(re.sub(r"[^A-Za-z0-9]", "", ph)) >= 6 and ph not in have:
                sents.append((ph, {int(m.group(1))}, False))
    return ask, sents


def label(key):
    return "%s年度" % key


P = dict(lab="paren", qfmt="(%d)")
DAI = {1: dict(P, name="長文", time="12分"), 2: dict(P, name="長文", time="8分"), 3: dict(P, name="会話文", time="8分")}
TIPS = {
    "長文": dict(tip="設問は本文の<b>あと</b>。先に設問を見て、空らん・下線部を本文でさがしてから読む。その場所に来たら、<b>その場で解く</b>。",
               tip_q="数字（料金・時間・年）を聞く問題は、<b>数字と表</b>だけをさがして読む。"),
    "案内文": dict(tip="案内・ポスターは<b>全部読まない</b>。設問の言葉（日付・名前・場所）を、表や見出しの中でさがす。",
                tip_q="設問の言葉に○をつけ、<b>同じ言葉</b>を案内の中でさがす。"),
    "会話文": dict(keep_t="場面のはじめの文（話の流れ）", body_t="<b>空らんの前後</b>（質問とその答え）だけ読む。",
                tip="会話文は<b>「？」の文と、その答えの文</b>が大事。空らんは、<b>すぐ前とすぐ後ろ</b>の文で決まります。",
                tip_q="本文と合うものを選ぶ問題は、選択肢の<b>人の名前</b>を本文でさがす。"),
}


def meta(key, dai):
    """大問の種類は年度でちがう → 解説データの題（title="長文読解（…）" など）から決める。"""
    import re
    t = open(data(key, dai), encoding="utf-8").read()
    m = re.search(r'title="([^"（(]+)', t)
    ti = m.group(1) if m else ""
    name = "会話文" if re.search(r"会話|対話|チャット", ti) else "案内文" if re.search(r"案内|ポスター|広告|お知らせ|掲示|ちらし|チラシ", ti) else "メール" if "メール" in ti else "長文"
    return dict(DAI[dai], name=name, **TIPS["長文" if name == "メール" else name])


def cover(key):
    c = N.cover(key)
    c.update(
        cover_title="長文 読み方マップ　%s %s" % (NAME, label(key)), cover_sub="大問1・2・3",
        lead=c["lead"].replace(N.label(key), label(key)),
        total=50,
        times=[("大問1 長文・メール", 12, "1565C0", 1), ("大問2 案内文など", 8, "2E7D32", 1), ("大問3 会話文", 8, "E65100", 1),
               ("大問4〜7 単語・文法・並べかえ", 17, "78909C", 1), ("見直し", 5, "CFD8DC", 0)],
        time_note="※ 試験は50分。時間は目安です。<b>大問4〜7（単語・文法・並べかえ）は本文を読まなくても解ける</b>ので、先に解いてもOK。1問に2分以上かかったら、印をつけて次へ。",
        steps=[("設問を先に", "本文の<b>あと</b>にある設問を先に見る。<b>何を聞かれるか</b>だけ（選択肢はまだ読まない）。", "1分"),
               ("番号に印", "設問に出てくる<b>空らん・下線部</b>（①②…）を、本文でさがして○をつける。", "20秒"),
               ("下の語注", "本文の下に日本語の語注があれば、<b>日本語だけ</b>見る。話の中身が見える。", "10秒"),
               ("本文は色の所", "番号の所に来たら<b>その文と前後だけ</b>じっくり読んで、すぐ解く。全部を日本語にしない。", "のこり")],
        eye=dict(blocks=[("本文（英語）", 0.50, 3, "FFF6B3"), ("下の語注", 0.14, 2, "E3F2FD"), ("設問（本文のあと）", 0.36, 1, "E8F5E9")],
                 text="上から下へ順番に読みません。<br><b class='o'>① 本文のあとの設問</b> → <b class='o'>② 本文の下の語注</b> → <b class='o'>③ 本文にもどる</b>。<br>本文は「設問に出てくる空らん・下線部」をさがしながら読みます。<br>その場所に来たら、その場で設問を解きます。"),
    )
    c["ng"] = [c["ng"][0], ("本文を全部読んでから設問を見る", "先に設問を見て、空らん・下線部を本文でさがす"), c["ng"][2], ("案内文・ポスターを全部読む", "設問の言葉を、表や見出しの中でさがす")]
    return c
