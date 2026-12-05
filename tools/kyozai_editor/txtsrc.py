# -*- coding: utf-8 -*-
"""文章が「行ごとの命令＋文章」のテキスト（DSL）で書いてある教材（東京成徳 国語 v3 の content/YEAR.txt など）を扱う。
1行 = 命令（問・選・Q・T・正解 …）＋文章。表や「;;」「||」「::」「→」「|」で区切った部分は、1つずつ別の文章として取り出す。
INCLUDE の行は、その場所に別ファイル（本文 passages/…）の行を差しこむ。"""
import os, re

TXT_LABEL = {
    'H1': '見出し', 'SUB': '表紙の説明', 'LEAD': '大問の説明', 'LI': '使い方', 'LAB': '見出し', 'P#': '本文', 'P': '本文',
    'P0': '本文', 'SUM': '要約', 'GL': '語句', '問': '問題', '選': '選択肢', '空': '問題', '>>': '手順の見出し',
    'Q': '本文の引用', 'FLOW': '流れ', 'VS': 'くらべる図', 'MASU': '書き抜きの答え', 'REP': '言いかえ', 'N': '注記',
    '正解': '正解', '根拠': '答えの理由', '覚': '覚えよう', '型': '次も使える解き方', '誤': 'まちがえた人へ',
    '確': '確認問題', 'T': '表', 'KO': '古文と訳', '==': '大問の見出し', '@q': '問題の見出し', '': '解説',
}
SKIP = ('STROKE', 'INCLUDE', '@cover', '//')
SEP = re.compile(r'\s*(?:\|\||;;|::|\||→|//)\s*|\s+/\s+')
# 修正で新しく入れてはいけない区切り記号（DSL の形がこわれるため）
SEP_TOKENS = ['||', ';;', '::', '|', '→', '//', ' / ', '\n']
HAS_TEXT = re.compile(r"[ぁ-んァ-ヶ一-龠ー々A-Za-zＡ-Ｚａ-ｚ0-9０-９①-⑳]")


def _cells(line):
    """1行を (タグ, [(行の中の位置, 文章), ...]) に分ける。"""
    if line.startswith('@q'):
        spec = line[2:]
        i = 0
        while i < len(spec) and spec[i] in '!~': i += 1
        parts = [p for p in re.finditer(r'[^|]+', spec[i:])]
        if len(parts) >= 2:
            p = parts[1]; s = p.group(0)
            return '@q', [(2 + i + p.start() + len(s) - len(s.lstrip()), s.strip())]
        return '@q', []
    if line.startswith('== '):
        return '==', [(3, line[3:].strip())]
    tag, sp, rest = line.partition(' ')
    if tag not in TXT_LABEL or not sp:
        tag, rest, base = '', line, 0
    else:
        base = len(tag) + 1
    if tag == 'P#':  # "(1) 本文" の番号は飛ばす
        n, _, t = rest.partition(' '); base += len(n) + 1; rest = t
    if tag == 'Q' and '::' in rest:  # "(3) :: 引用" の段落番号は飛ばす
        h, _, t = rest.partition('::'); base += len(h) + 2; rest = t
    out, pos = [], 0
    for m in list(SEP.finditer(rest)) + [None]:
        end = m.start() if m else len(rest)
        seg = rest[pos:end]
        lead = len(seg) - len(seg.lstrip(' 　!>*'))
        s = seg.strip(' 　').lstrip('!>*').strip()
        if s: out.append((base + pos + lead, s))
        if m: pos = m.end()
    return tag, out


def literals_txt(root, rel, _seen=None):
    """root/rel を読み、文章のかたまりを本の順に返す（INCLUDE 先の文章も、その場所に入る）。"""
    path = os.path.join(root, rel)
    res, grp = [], None
    for ln, line in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        if not line.strip() or line.startswith(SKIP[3]): continue
        if line.startswith('INCLUDE '):
            inc = os.path.join(os.path.dirname(rel), line[8:].strip())
            for f in literals_txt(root, inc):
                f['g'] = f['g'] or grp; res.append(f)
            continue
        if line.startswith('@cover'): grp = '表紙'; continue
        if line.split(' ')[0] in SKIP: continue
        tag, cells = _cells(line)
        if tag == '@q':
            spec = line[2:].lstrip('!~').strip()
            grp = spec.split('|')[0].strip()
        elif tag == '==':
            grp = line[3:].strip().split('　')[0].split(' ')[0]
        for off, s in cells:
            if not HAS_TEXT.search(s): continue
            res.append(dict(f=rel, l=ln, o=s, k=TXT_LABEL.get(tag, ''), g=grp, ok=line.count(s) == 1, pos=f'{ln}.{off}'))
    return res


def apply_txt(path, line, old, new):
    """テキスト原稿の line 行目の近くで、old がちょうど1回出てくる行の old を new にする。だめなら理由を返す。"""
    for t in SEP_TOKENS:
        if new.count(t) != old.count(t):
            return f"区切りの記号（{t.strip() or '改行'}）を足したり消したりすると原稿の形がこわれるので書きこめない"
    lines = open(path, encoding='utf-8').read().split('\n')
    cands = [i for i, s in enumerate(lines) if s.count(old) == 1]
    if not cands:
        return "元の文字列が見つからない（すでに直っているか、別の人が書きかえた）"
    cands.sort(key=lambda i: abs(i + 1 - line))
    if len(cands) > 1 and abs(cands[0] + 1 - line) == abs(cands[1] + 1 - line):
        return "同じ文字列が近くに2か所以上あり、どちらか決められない"
    i = cands[0]
    if abs(i + 1 - line) > 30:
        return f"行がずれすぎている（{abs(i + 1 - line)}行）"
    lines[i] = lines[i].replace(old, new, 1)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))
    return None
