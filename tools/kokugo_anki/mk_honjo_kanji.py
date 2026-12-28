# 本庄東の漢字80語を tools/honjo_kokugo/h*.py から取り出し、honjo_kanji.json にする（u26 が読む）
import ast, json, re
CI = "①②③④⑤⑥⑦⑧⑨⑩"; out = []
for y, n in [(2026,1),(2026,2),(2025,1),(2025,2),(2024,1),(2024,2),(2023,1),(2023,2)]:
    s = open(f"../honjo_kokugo/h{y}_{n}.py", encoding="utf8").read()
    for node in ast.parse(s).body:
        c = getattr(node, "value", None)
        if isinstance(c, ast.Call) and getattr(c.func, "id", "") == "Q" and [a.value for a in c.args[:2]] == ["三", "問一"]:
            kw = {k.arg: k.value for k in c.keywords}
            ch = "　".join(ast.literal_eval(kw["choices"])); ck = {a: (b, m) for a, b, m in ast.literal_eval(kw["check"])}
            items = re.findall(r"([①-⑩])(.*?)(?=[①-⑩]|$)", ch)
            for m, t in items:
                t = t.strip("　 "); x = re.sub(r'<span class="bs">(.*?)</span>', r"＿\1＿", t); x = re.sub(r"<[^>]+>", "", x)
                assert x.count("＿") == 2, (y, n, m, t)
                a, note = ck[m]; out.append([f"{y}{CI[n-1]}", x, re.sub("（.*?）", "", a), re.sub("<[^>]+>", "", note), "w" if CI.index(m) < 5 else "r"])
json.dump(out, open("honjo_kanji.json", "w", encoding="utf8"), ensure_ascii=False, indent=0); print(len(out))
