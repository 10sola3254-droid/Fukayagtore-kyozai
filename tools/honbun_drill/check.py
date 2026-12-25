# -*- coding: utf-8 -*-
"""検品：タブレット用データを、本文（raw）と機械的に照らす。"""
import json, subprocess, re, model
N = model.norm
bad = 0
for k in model.KEYS:
    D = model.load(k); i = D["id"]
    J = json.loads(subprocess.check_output(["node", "-e", "global.window={};require(process.argv[1]);console.log(JSON.stringify(window.DRILL[process.argv[2]]))", "../../public/drill/data/%s.js" % i, i]))
    sens = {N(s["en"]) for P in D["parts"] for s in P["sens"]}
    qas = {N(re.sub(r"[()]", "", x["a"])) for P in D["parts"] for x in P["qa"]} | {N(re.sub(r"\s*\([^)]*\)", "", x["a"])) for P in D["parts"] for x in P["qa"]}
    kih = {N(x["en"]) for P in D["parts"] for x in P["kihon"]}
    T = lambda h: re.sub(r"<[^>]+>", "", h)
    def err(*a):
        global bad; bad += 1; print("✗", i, *a)
    ids = set()
    for q in J["qs"]:
        if q["id"] in ids: err("id重複", q["id"])
        ids.add(q["id"])
        if q.get("type") == "order":
            full = N((q["pre"] if q["pre"] != "A." else "") + " " + " ".join(q["ans"]) + " " + q["post"])
            if q["tag"] == "並べかえ" and full not in sens: err(q["no"], "並べかえが本文と合わない", full)
            if q["tag"] == "英問英答" and full not in qas: err(q["no"], "答えが合わない", full)
            if sorted(q["words"]) != sorted(q["ans"]) or len(set(q["words"])) != len(q["words"]): err(q["no"], "語の重複")
            if len(q["ans"]) > 9: err(q["no"], "語が多い", len(q["ans"]))
        else:
            ch = [c.strip().lower() for c in q["ch"]]
            if len(ch) != 4 or len(set(ch)) != 4 or q["a"] != 0: err(q["no"], "選択肢", q["ch"])
            if q["tag"] in ("連語", "文法"):
                en = T(q["q"].split("<br>")[1]); en = re.sub(r"^[^：]{1,20}：", "", en)
                import html as H
                f = N(H.unescape(en).replace("（　　）", " " + q["ch"][0] + " "))
                if f not in (sens if q["tag"] == "連語" else kih): err(q["no"], "入れた文が本文にない", f)
                for c in q["ch"][1:]:
                    g = N(H.unescape(en).replace("（　　）", " " + c + " "))
                    if g in sens or g in kih: err(q["no"], "まちがいの選択肢でも本文の文になる", c)
        for fld in ("kai",):
            if not q.get(fld): err(q["no"], "解説なし")
        if "pass" in q and q["pass"] not in J["passages"]: err(q["no"], "本文なし")
    for w in J["words"]:
        if w["t"] == "文法":
            if w["q"].count("(　)") != 1 or N(w["q"].replace("(　)", w["ch"][0])) not in kih: err("文法", w["q"])
        else:
            if not w["m"] or not w["e"]: err("語", w)
            if not w["k"]: err("読みなし", w["e"])
    K = J["kana"]; miss = set()
    for w in J["words"]:
        for t in re.findall(r"[A-Za-z][A-Za-z'’]*", (w["q"] + " " + " ".join(w["ch"])) if w["t"] == "文法" else w["e"]):
            if t.lower().replace("’", "'") not in K and t not in ("A", "B", "er", "ing"): miss.add(t)
    if miss: err("発音なし", sorted(miss))
    es = [w.get("e") for w in J["words"] if w["t"] != "文法"]
    if len(es) != len(set(es)): err("チェッカーに同じ語")
    nt = {t: sum(1 for w in J["words"] if w["t"] == t) for t in ("単語", "連語", "文法")}
    if min(nt["単語"], nt["連語"]) < 4: err("選択肢が作れない", nt)
print("まちがい", bad)
