# -*- coding: utf-8 -*-
"""下調べ：記号だけの選択肢（ア〜？）の数を、問題用紙の文「ア～カの中から」から読み取って、いまの数とちがうものを出す。"""
import json, re, os, sys, subprocess, pymupdf, build
from PIL import Image
def ocr(path):
    return re.sub(r'\s+', '', subprocess.run(['tesseract', path, '-', '-l', 'jpn', '--psm', '6'], capture_output=True, text=True).stdout)
for sid in sys.argv[1:]:
    d = json.loads(open(os.path.join(build.DRILL, 'data', sid + '.js')).read().split('=', 2)[2].rstrip(';\n'))
    for i, q in enumerate(d['qs']):
        if q['type'] not in ('choice', 'multi') or q.get('mix') or any(q['ch']): continue
        if q.get('lab') and q['lab'][0] != 'ア': continue
        txt = ''
        for f in re.findall(r'src="(img/[^"]+)"', q['q']):
            if '/pg-' in f: continue
            txt += ocr(os.path.join(build.DRILL, f))
        m = re.findall(r'ア[～〜~ー一\-－—]+([ウエオカ])', txt)
        det = max(('アイウエオカ'.index(x) + 1 for x in m), default=None)
        flag = '' if det == len(q['ch']) else ('？' if det is None else '★')
        print(f"{sid} {i} {q['d']}{q['no']} {q['type']} n={len(q['ch'])} 読み取り={det} {flag} A:{q['ans'][:10]}")
