# -*- coding: utf-8 -*-
"""編集画面でためた「文言の修正」を元ファイルに書きこむ。
使い方:
  python3 apply.py edits.json --root main=/path/to/repo --root seichi-sugaku-r4=/path/to/worktree [--dry]
edits.json は [{"key": "...", "mid": "seichi-2026-1-kokugo", "f": "tools/...py", "l": 75, "o": "元の文字列", "n": "新しい文字列"}, ...]
（編集画面の db にたまった kind="text" の修正をそのまま並べたもの）
出力: 1件ごとに OK / NG（理由）と、作り直しが必要な教材の id 一覧（最後の行 REBUILD: ...）。
"""
import ast, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from materials import BY_ID
from srcform import find, to_src, fbrace
from txtsrc import apply_txt


def literal_spans(src):
    """文字列リテラル（f文字列の中の文字の部分も）を (始行, 終行, 始位置, 終位置, 値, f文字列全体のソース or None) で返す。"""
    lines = src.splitlines(keepends=True)
    offs = [0]
    for ln in lines: offs.append(offs[-1] + len(ln))
    def at(line, col):
        return offs[line - 1] + len(lines[line - 1].encode("utf-8")[:col].decode("utf-8", "ignore"))
    tree = ast.parse(src)
    fparts = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.JoinedStr):
            js = src[at(n.lineno, n.col_offset):at(n.end_lineno, n.end_col_offset)]
            for c in n.values:
                if isinstance(c, ast.Constant): fparts[id(c)] = js
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            yield n.lineno, n.end_lineno, at(n.lineno, n.col_offset), at(n.end_lineno, n.end_col_offset), n.value, fparts.get(id(n))


def apply_one(path, line, old, new):
    if path.endswith(".txt"):
        return apply_txt(path, line, old, new)
    src = open(path, encoding="utf-8").read()
    cands = []
    for l0, l1, a, b, val, qseg in literal_spans(src):
        if old not in val: continue
        seg = src[a:b]
        o2, n2 = (fbrace(old), fbrace(new)) if qseg else (old, new)
        f = find(o2, seg, qseg)
        if f is None: continue
        dist = 0 if l0 <= line <= l1 else min(abs(line - l0), abs(line - l1))
        cands.append((dist, a, b, seg, f, o2, n2, qseg))
    if not cands:
        return "元の文字列が見つからない（すでに直っているか、別の人が書きかえた）"
    cands.sort(key=lambda c: c[0])
    if len(cands) > 1 and cands[0][0] == cands[1][0]:
        return "同じ文字列が近くに2か所以上あり、どちらか決められない"
    dist, a, b, seg, f, o2, n2, qseg = cands[0]
    if dist > 30:
        return f"行がずれすぎている（{dist}行）"
    seg2 = seg.replace(f, to_src(n2, f, o2, seg, qseg), 1)
    src2 = src[:a] + seg2 + src[b:]
    try:
        ast.parse(src2)
    except SyntaxError as e:
        return f"書きかえると Python の文法エラーになる（{e.msg}）"
    open(path, "w", encoding="utf-8").write(src2)
    return None


def rebuild_ids(e):
    """直したファイルを使っている教材すべて（東京成徳 英語の common.py は全年度で共有）。"""
    ids = [x for x in BY_ID if e["f"] in BY_ID[x]["src"]]
    return ids if e["mid"] in ids else [e["mid"]] + ids


def main():
    args = sys.argv[1:]
    path = args.pop(0)
    roots = {}
    while "--root" in args:
        i = args.index("--root"); k, v = args[i + 1].split("=", 1); roots[k] = v; del args[i:i + 2]
    edits = json.load(open(path, encoding="utf-8"))
    rebuild = []
    for e in edits:
        m = BY_ID[e["mid"]]
        root = roots[m["branch"]]
        err = apply_one(os.path.join(root, e["f"]), int(e["l"]), e["o"], e["n"])
        print(("OK " if not err else "NG ") + e.get("key", "") + ("" if not err else "　" + err))
        if not err:
            ids = rebuild_ids(e)
            for x in ids:
                if x not in rebuild: rebuild.append(x)
    print("REBUILD:", " ".join(rebuild))


if __name__ == "__main__":
    main()
