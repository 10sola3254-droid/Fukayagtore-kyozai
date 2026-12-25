#!/usr/bin/env python3
"""学校ワーク（数学・理科）の単元ごとの問題・くわしい解説・やさしい解説を「中2 ○○中/数学学校ワーク」に登録する（wk_*.py を全部読む。古い登録は入れかえ）。
   章をまとめたPDF（単元「数学（学校ワーク）」）は、そのまま残す。"""
import json, os, glob, importlib, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.join(HERE, "../../public"); P = os.path.join(ROOT, "materials.json"); SUB = tuple(f"/{s}{k}" for s in ("数学", "理科", "国語", "地理", "歴史", "社会", "英語") for k in ("学校ワーク", "冬休み課題", "学力アップ問題集", "期末テスト")) + ("/英語スマートワーク",)
# 問題だけをまとめて開くPDF：(学校, 単元, 細かい単元, ファイル)
WHOLE = [("中2 川本中", "理科（冬休み課題）", "冬休み課題 問題をまとめて（p.108〜127）", "rika-fuyu-kawa2-2026.pdf")]
# 国語2年 教科書本文（教育出版。先生が出版社・著者の許諾を確認ずみ 2026-12-23）。学校ごとに3学期期末の範囲だけ。PDFは src/kk_text.py
_T = {"botchan": "p.148〜158 坊っちゃん", "tanka": "p.166〜171 短歌の味わい・短歌十首", "natsu": "p.176〜184 夏の葬列", "gaia": "p.198〜205 ガイアの知性", "manabu": "p.228〜233 学ぶ力", "buta": "p.246〜247 豚", "merosu": "p.250〜266 走れメロス",
      "bunpo2": "p.294〜299 文法2 活用のある自立語", "fuzokugo": "p.301〜305 文法3 付属語のいろいろ（p.303をのぞく）", "hagaki": "p.317〜319 字のない葉書"}
_no = lambda *x: [k for k in _T if k not in ("bunpo2",) + x]
TEXT = {"中2 上柴中": _no(), "中2 幡羅中": _no(), "中2 川本中": _no(), "中2 藤沢中": _no("natsu"), "中2 三尻中": _no("natsu"), "中2 明戸中": [k for k in _T if k not in ("natsu", "gaia", "manabu")],
        "中2 南中": _no("fuzokugo"), "中2 江南中": _no("tanka", "natsu", "gaia")}
# やさしい教科書（教科書に問いと答え・心情・場面マップを書きこんだもの。src/ya_book.py。2026-12-24）
_Y = {"botchan": "坊っちゃん（p.148〜158）", "tanka": "短歌の味わい・短歌十首（p.166〜171）", "natsu": "夏の葬列（p.176〜184）", "gaia": "ガイアの知性（p.198〜205）", "manabu": "学ぶ力（p.228〜233）", "buta": "豚（p.246〜247）", "merosu": "走れメロス（p.250〜266）"}
YX = [{"教科": "定期試験対策", "フォルダ": sc, "単元": "国語（やさしい教科書）", "細かい単元": _Y[k], "URL": f"materials/kokugo-yasashii2-{k}.pdf"} for sc, L in TEXT.items() for k in L if k in _Y]
assert all(os.path.exists(os.path.join(ROOT, x["URL"])) for x in YX)
TX = [{"教科": "定期試験対策", "フォルダ": sc, "単元": "国語（教科書本文）", "細かい単元": _T[k], "URL": f"materials/kokugo-kyokasho2-{k}.pdf"} for sc, L in TEXT.items() for k in L]
assert all(os.path.exists(os.path.join(ROOT, x["URL"])) for x in TX)
# 中1（2026-12-24 先生の指示。範囲表の2学期期末までに出た作品は入れない）
_T1 = {"kumo": "p.134〜139 蜘蛛の糸", "kappa": "p.148〜150 河童と蛙", "otsuberu": "p.154〜168 オツベルと象", "kenri": "p.178〜182 子どもの権利", "isan": "p.208〜215 言葉がつなぐ世界遺産", "monozukuri": "p.218〜223 地域から世界へ", "shiki": "p.242〜243 四季の詩", "shonen": "p.248〜260 少年の日の思い出",
       "moji": "p.270〜272 言葉2 日本語の文字", "hogen": "p.274〜277 言葉3 方言と共通語", "tango": "p.286〜287 文法3 単語のいろいろ"}
_Y1 = {"kumo": "蜘蛛の糸（p.134〜139）", "kappa": "河童と蛙（p.148〜150）", "otsuberu": "オツベルと象（p.154〜168）", "kenri": "子どもの権利（p.178〜182）", "isan": "言葉がつなぐ世界遺産（p.208〜215）", "shiki": "四季の詩（p.242〜243）", "shonen": "少年の日の思い出（p.248〜260）"}
_n1 = lambda *x: [k for k in _T1 if k not in x]
TEXT1 = {"中1 上柴中": _n1("kappa", "otsuberu"), "中1 幡羅中": _n1(), "中1 岡部中": _n1("kumo", "kappa", "otsuberu", "moji"), "中1 藤沢中": _n1("otsuberu", "moji", "kenri"), "中1 三尻中": _n1("kumo")}
YX += [{"教科": "定期試験対策", "フォルダ": sc, "単元": "国語（やさしい教科書）", "細かい単元": _Y1[k], "URL": f"materials/kokugo-yasashii1-{k}.pdf"} for sc, L in TEXT1.items() for k in L if k in _Y1]
TX += [{"教科": "定期試験対策", "フォルダ": sc, "単元": "国語（教科書本文）", "細かい単元": _T1[k], "URL": f"materials/kokugo-kyokasho1-{k}.pdf"} for sc, L in TEXT1.items() for k in L]
assert all(os.path.exists(os.path.join(ROOT, x["URL"])) for x in YX + TX)
d = [x for x in json.load(open(P, encoding="utf-8")) if not str(x.get("フォルダ", "")).endswith(SUB) and "/gkt2-2026-" not in x.get("URL", "") and "GKT 学力アップ" not in str(x.get("フォルダ", "")) and x.get("URL", "")[10:] not in {w[3] for w in WHOLE} and not any(q in x.get("URL", "") for q in ("/kokugo-kyokasho1-", "/kokugo-kyokasho2-", "/kokugo-yasashii1-", "/kokugo-yasashii2-"))]
d += [{"教科": "定期試験対策", "フォルダ": a, "単元": b, "細かい単元": c, "URL": "materials/" + f} for a, b, c, f in WHOLE]
# 藤沢中1年 冬休み課題 英語のチェッカー（src/mk_x3e_drill.py。2026-12-25）。［冬休み］→［英語　冬休み課題］の下に出る
_F = {"教科": "定期試験対策", "フォルダ": "中1 藤沢中", "単元": "英語（冬休み課題）", "細かい単元": "単語・英文チェッカー（タブレットで1問ずつ）", "URL": "drill/eigo.html?set=fuji1fuyu"}
d = [x for x in d if x.get("URL") != _F["URL"]] + [_F]
# フォルダ名：KIND（社会の「地理」「歴史」）か SUBJ（教科）＋ BOOK（学校ワーク／冬休み課題／学力アップ問題集）
name = lambda W: getattr(W, "KIND", getattr(W, "SUBJ", "数学")) + getattr(W, "BOOK", "学校ワーク")
rows = {}
for f in sorted(glob.glob(HERE + "/wk_*.py")):
    n = os.path.basename(f)[3:-3]; W = importlib.import_module("wk_" + n)
    for sc, only in W.SCHOOLS.items():
        assert any(x.get("フォルダ") == sc for x in d), sc
        whole = [("0", W.WHOLE0, 0, 0, W.WHOLE0P)] if hasattr(W, "WHOLE0") else []      # GKT：まるごと（gkt_zen.py）
        for u in whole + W.UNITS:
            if only and u[0] not in only: continue
            b = {"教科": "定期試験対策", "フォルダ": sc + f"/{name(W)}", "単元": f"{u[0]} {u[1]}"}
            for t, k in ((f"問題（{u[4]}）", "mondai"), ("くわしい解説", "kaisetsu"), ("やさしい解説", "yasashii"), ("教科書（答えの根拠に黄色マーカー）", "kyokasho")):
                if k == "yasashii" and not getattr(W, "EASY", True): continue
                if k == "kyokasho" and not os.path.exists(os.path.join(ROOT, f"materials/work-{n}-{u[0]}-{k}.pdf")): continue      # 国語だけ
                if getattr(W, "SUBJ", "") == "国語" and "gkt" not in n and k == "kaisetsu": k += "-r2"; t = "くわしい解説（教科書つき）" if os.path.exists(os.path.join(ROOT, f"materials/work-{n}-{u[0]}-kyokasho.pdf")) else t      # 国語：教科書と合体した版（2026-12-24）
                if (getattr(W, "SUBJ", "") == "理科" or getattr(W, "FURI", False)) and k != "mondai": k += "-r2"      # 理科の解説は漢字すべてにふりがな（2026-12-23）
                if n == "em1" and k != "mondai": k += "-r2"      # 答えの赤・空らんを直した版（2026-12-25）
                r = {**b, "細かい単元": t, "URL": f"materials/work-{n}-{u[0]}-{k}.pdf"}
                assert os.path.exists(os.path.join(ROOT, r["URL"])), r["URL"]
                rows.setdefault((sc, name(W)), []).append((tuple(map(int, u[0].split("-"))), r))
for sc in rows: rows[sc] = [r for _, r in sorted(rows[sc], key=lambda x: x[0])]; print(sc, len({r["単元"] for r in rows[sc]}), "単元")
d += YX + TX + [r for v in rows.values() for r in v]
with open(P, "w", encoding="utf-8") as o: o.write("[\n" + ",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in d) + "\n]\n")
