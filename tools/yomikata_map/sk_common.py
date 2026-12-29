# -*- coding: utf-8 -*-
"""私立の国語 読み方マップ：どの学校にも同じ所（手順カード・色の見方・表紙の文）。"""
LEG = [("y", "黄色", "答えの根拠。じっくり"), ("f", "赤わく", "傍線部。ここで解く"), ("n", "丸の数字", "問の番号")]
LAST = ("傍線まで来たら解く", "<b>赤わく</b>まで読んだら、下の設問メモの問題へ。<b>黄色</b>が答えの根拠。")
QFIRST = ("設問は「問いの文」だけ", "先に設問のページを見る。<b>傍線部の記号</b>と<b>聞かれること</b>に○。<b>選択肢は読まない</b>（読むのは解くとき）。")
CONJ = ["けれども", "しかし", "だが", "つまり", "ところが", "このように", "したがって"]


def kinds(t_ron, t_sho, t_ko, t_zui=None):
    K = {
        "論説文": dict(time=t_ron, conj=CONJ,
                    cards=[QFIRST, ("本文：傍線の前後と接続語", "<b>赤わく</b>の前後と、<b>緑の丸</b>（しかし・つまり など）の後ろをじっくり。うすい所は、たとえ・くわしい説明。"), LAST],
                    legend=LEG + [("g", "緑の丸", "接続語。後ろが大事"), ("s", "うすい字", "とばしてOK")]),
        "小説": dict(time=t_sho,
                   cards=[QFIRST, ("本文：だれが・どんな気持ち", "<b>人物</b>と<b>気持ちの言葉</b>に印をつけながら読む。うすい所は速く目で追う。"), LAST],
                   legend=LEG + [("s", "うすい字", "速く目で追う（1行2秒）")]),
        "古文": dict(time=t_ko, fade=False,
                   cards=[("（注）と設問を先に", "本文の横の<b>（注）</b>と、設問の<b>問いの文</b>を先に見る。話の中身のヒントになる。"),
                          ("本文：だれが・何をした", "<b>主語</b>をおぎないながら読む。「　」は、だれの言葉かを確かめる。"), LAST],
                   legend=LEG),
    }
    K["随筆"] = dict(K["論説文"], time=t_zui or t_ron)
    K["説明文"] = dict(K["論説文"])
    K["漢文"] = dict(K["古文"])
    return K


def kind_of(title):
    for k in ("古文", "漢文", "小説", "随筆"):
        if k in title:
            return k
    if "物語" in title and "古" not in title:
        return "小説"
    if "説明文" in title:
        return "説明文"
    return "論説文"


def cover(name, label, total, times, sub, kobun=True):
    return dict(
        kyoka="国語", cover_title="長文 読み方マップ　%s %s" % (name, label), cover_sub=sub,
        lead="文章を<b>はじめから全部ていねいに</b>読むと、時間が足りなくなります。<b class='r'>先に設問の「問いの文」を見て、答えに関係する所をじっくり、ほかは速く読む</b>と、同じ点数をもっと短い時間で取れます。このマップは、%sの問題用紙に「読む所」を色でかきこんだものです。" % label,
        total=total, times=times,
        time_note="※ 時間は目安です。<b>1問に2分以上かかったら、印をつけて次へ</b>進みます。漢字・語句・文学史の問題は、本文を読まなくても解けるので先に。",
        steps=[("設問の「問いの文」", "本文の後ろの設問を先に見る。<b>傍線部の記号</b>と<b>何を聞かれるか</b>だけ。選択肢は読まない。", "1分"),
               ("本文を読みはじめる", "論説文は<b>接続語</b>、小説は<b>人物と気持ち</b>に印。うすい所は速く目で追う。", "速く"),
               ("傍線で止まる", "<b>傍線部</b>まで来たら、その設問を解く。根拠は<b>傍線の前後</b>に多い。", "その場で"),
               ("選択肢は「ちがい」", "選択肢は全部を読みくらべず、<b>ちがう所</b>に線を引き、本文とくらべる。", "1問1分")],
        legend=[("先生が言った", "y", "黄色", "答えの根拠。じっくり読む。"),
                ("それは", "f", "赤わく", "傍線部。ここまで来たら解く。"),
                ("たとえば昔", "s", "うすい字", "速く目で追う所（論説文・小説）。"),
                ("問1", "c", "丸の数字", "その印が、どの問題のものか。")],
        ng=[("1行目から全部ていねいに読む", "設問を見てから、色の所をじっくり読む"),
            ("本文を全部読んでから設問を見る", "傍線部まで来たら、その場で解く"),
            ("選択肢を全部ていねいに読みくらべる", "選択肢の「ちがう所」だけ本文とくらべる"),
            ("古文を1語ずつ訳す" if kobun else "わからない言葉で止まる", "（注）と設問から話をつかみ、主語をおぎなう" if kobun else "前後の文から意味を考えて、先へ進む")],
        eye=dict(blocks=[("設問（本文の後ろ）", 0.30, 1, "E8F5E9"), ("本文", 0.70, 2, "FFF6B3")],
                 text="<b class='o'>① 設問の「問いの文」</b> → <b class='o'>② 本文</b>の順に目を動かします。<br>本文は、<b>赤わく（傍線部）まで来たら止まって解く</b>。<br>各ページの下の「設問メモ」に、その問題で<b>どこを読むか</b>が書いてあります。"),
        use="<b>① 1回目</b>：時間をはかって、ふつうに解く。<b>② 2回目</b>：このマップを横に置き、色の所をじっくり・うすい所を速く読んで解く。どれだけ速くなるかをくらべる。<br><b>③ 3回目</b>：ほかの回の過去問で、<b>自分で</b>傍線部の前後にマーカーをつけて解く。答え合わせは［解説］で。",
    )


KAN = {c: i for i, c in enumerate("一二三四五六七八九十", 1)}


class _Dm(str):
    """解説ツールの部品のかわり（中身はいらないので、何を聞かれても空の文字を返す）。"""
    def __getattr__(self, k):
        if k.startswith("__"):
            raise AttributeError(k)
        return _Dm("")

    def __getitem__(self, k):
        return _Dm("")

    def __call__(self, *a, **k):
        return _Dm("")

    def __iter__(self):
        return iter(())


def load_api(moddir, name, src, apidir=None, mock=("kobun",)):
    """農大三・本庄東・正智の解説データ（api.py の Dai・Q・B・E で書いたもの）を読む → shk.py の形。
    apidir＝api.py のある所（なければ農大三のもの）。mock＝中身のいらない部品（kobun・r4load など）は空のものに置きかえる。"""
    import importlib
    import json
    import os
    import re
    import sys
    import types
    here = os.path.dirname(os.path.abspath(__file__))
    apidir = apidir or os.path.join(here, "..", "nousan_kokugo")
    for p in (apidir, moddir):
        p = os.path.abspath(p)
        if p in sys.path:
            sys.path.remove(p)
        sys.path.insert(0, p)
    for m in ("api", name) + tuple(mock):
        sys.modules.pop(m, None)
    for m in mock:
        mod = types.ModuleType(m)
        mod.__getattr__ = lambda k: _Dm("")
        sys.modules[m] = mod
    import api
    api.DAI.clear()
    api.QS.clear()
    importlib.import_module(name)
    out = []
    for did, D in api.DAI.items():
        n = KAN[did]
        qs, memo = [], {}
        for q in api.QS:
            if q["dai"] != did:
                continue
            m = re.match(r"問([一二三四五六七八九十]|\d+)", q["no"])
            if not m:
                continue
            qn = KAN.get(m.group(1)) or int(m.group(1))
            for x in q["m"]:
                qs.append((qn, "bs" if x["k"] == "bou" else "hl", x["t"], None))
            t = "<b>%s</b>" % (q.get("theme") or re.sub(r"<[^>]+>", "", q["ask"]))
            if q.get("how"):
                t += "<br>" + q["how"]
            memo[qn] = t
        if qs:
            out.append(dict(n=n, kind=kind_of(D["title"]), title=D["title"], pages=None, qs=qs, memo=memo))
    return out


KSTEP = {
    "小説": (["設問は<b>「問いの文」だけ</b>読む。傍線部の記号と聞かれることに○。<b>選択肢は読まない。</b>",
            "本文は<b>人物と気持ちの言葉</b>に印をつけながら読む。",
            "<b>傍線まで来たら、すぐその問題を解く。</b>根拠は傍線の前後に多い。"], "気持ちの言葉・会話をじっくり。様子の説明は速く。"),
    "論説文": (["設問の<b>傍線部の言葉</b>と聞かれることに○。選択肢は読まない。",
             "本文は<b>しかし・つまり</b>の後ろをじっくり読む。",
             "<b>傍線まで来たら、すぐその問題を解く。</b>指示語は直前を見る。"], "たとえ・くわしい説明は、とばしてOK。"),
    "古文": (["本文の横の<b>（注）</b>と、設問の<b>問いの文</b>を先に見る。",
            "<b>主語</b>をおぎないながら読む。「　」はだれの言葉かを確かめる。",
            "<b>傍線まで来たら、すぐその問題を解く。</b>"], "古文は短い。全部読むが、順番を変えるだけで速くなる。"),
}
KCOL = {"論説文": "2E7D32", "随筆": "2E7D32", "説明文": "2E7D32", "小説": "1565C0", "古文": "E65100", "漢文": "E65100"}


def land(c, dais):
    """cover() の表紙データ → 横向きの表紙（kokugo.cover_land）の形。問題用紙が横長の学校で使う。"""
    c = dict(c)
    kinds = []
    for d in dais:
        base = "小説" if d["kind"] == "小説" else "古文" if d["kind"] in ("古文", "漢文") else "論説文"
        st, tail = KSTEP[base]
        kinds.append(("%s（大問%d）" % (d["kind"], d["n"]), KCOL.get(d["kind"], "2E7D32"), st, tail))
    c["kinds"] = kinds
    c["kind_h"] = 168
    c["legend"] = [("y", "黄色", "答えの根拠。じっくり読む。"), ("f", "赤わく", "傍線部。ここまで来たら解く。"),
                   ("n", "丸の数字", "問の番号（設問メモと同じ色）。"), ("g", "緑の丸", "接続語。後ろが大事（論説文）。"), ("s", "うすい字", "速く目で追う所。")]
    c["use"] = c["use"].replace("<br>", "")
    return c
