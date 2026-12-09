# -*- coding: utf-8 -*-
"""農三 英語くわしい解説（tools/nousan_eigo/y{key}/d1〜d5.py）のデータを読み取る。
くわしい解説の部品関数を「記録係」に差しかえて import し、本文の文（sl）・選択肢の○×（ox）・答え・問題文などを取り出す。
とてもていねいな解説は、ここで取り出した本文・選択肢を使って、問題ごとの説明（やること・道具・一手・ステップ）だけを書く。"""
import sys, os, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
KW = os.path.join(HERE, "..", "nousan_eigo")


def _clean(s):
    s = re.sub(r"\[\[\d:(.+?)\]\]", r"\1", s)
    s = re.sub(r"</?u>", "", s)
    s = re.sub(r"\{\{(.+?)\}\}", r"\1", s)
    s = re.sub(r"##(.+?)##", r"\1", s)
    return s


class Src:
    def __init__(self, key, n):
        if KW not in sys.path:
            sys.path.insert(0, KW)
        import common
        self.buf = []
        self.sls, self.paras, self.cards, self.lt, self.ask = [], [], [], [], []
        B = self.buf

        def rec(name):
            def f(*a, **k):
                B.append((name, a, k))
                return ""
            return f
        for nm in ["prob", "askline", "link", "bub", "ans", "ox", "miss", "steps", "chunks", "tbl", "kata", "touan", "gen", "pre", "lis", "hint", "note", "words"]:
            setattr(common, nm, rec(nm))
        common.en = lambda t: f"<span class='en'>{t}</span>"
        common.pic = lambda name, w="80mm": f'<img class="pic" src="file://{KW}/imgs/{name}" style="width:{w}">'
        common.ch = lambda *xs: "<br>" + "　".join(xs)
        common.chl = lambda *xs: "<br>" + "<br>".join(xs)

        def sl(en, ja, kana=None, spk=None, label="問"):
            self.sls.append(dict(en=en, ja=ja, kana=kana, spk=spk, para=len(self.paras) - 1))
            return ""

        def para(t):
            self.paras.append(t)
            return ""

        def passage(title, body, how=""):
            self.ptitle = title
            return ""

        def asklist(rows):
            self.ask = rows
            return ""

        def lt(rows):
            self.lt = rows
            return ""

        def qcard(nn, no, pt, ttl, body, color=None):
            parts = [x for x in B]
            B.clear()
            d = dict(no=no, ttl=ttl)
            for name, a, k in parts:
                d.setdefault(name, []).append((a, k))
            self.cards.append(d)
            return ""
        for nm, f in dict(sl=sl, para=para, passage=passage, asklist=asklist, lt=lt, qcard=qcard).items():
            setattr(common, nm, f)
        import importlib.util
        dir_ = os.path.join(KW, f"y{key}")
        m = f"d{n}"
        spec = importlib.util.spec_from_file_location(f"_kw_{key}_{m}", os.path.join(dir_, m + ".py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.D = getattr(mod, m.upper())
        importlib.reload(common)

    # ---- 取り出し ----
    def q(self, i):
        """i 番目（1から）の問のデータ"""
        return self.cards[i - 1]

    def prob(self, i):
        return self.q(i)["prob"][0][0][0]

    def ox(self, i):
        return self.q(i)["ox"][0][0][0]

    def ans(self, i):
        return self.q(i)["ans"][0][0][0]

    def S(self, key):
        """本文の文を、文字列の一部でさがす（1つだけ見つかること）"""
        hit = [s for s in self.sls if key in _clean(s["en"])]
        if len(hit) > 1:
            hit = [s for s in hit if _clean(s["en"]).startswith(key)] or hit
        assert len(hit) == 1, (key, len(hit))
        return hit[0]


def clean(s):
    return _clean(s)
