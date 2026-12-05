# -*- coding: utf-8 -*-
# 使い方: python3 build_year.py 2025   （content2025.py を読む）
import sys, os, importlib
y = sys.argv[1]
os.environ["GT_YEAR"] = y
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
content = importlib.import_module(f"content{y}")
from parts import CSS, KAK
from weasyprint import HTML
html = (f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>東京成徳大深谷 {y}年度 英語 くわしい解説</title>'
        f'<style>{CSS}</style></head><body>' + "".join(content.H) + content.tail() + '</body></html>')
out = os.path.join(here, 'out'); os.makedirs(out, exist_ok=True)
open(os.path.join(out, f'tokyoseitoku-{y}-eigo-kaisetsu.html'), 'w', encoding='utf-8').write(html)
doc = HTML(string=html, base_url=out).render()
doc.write_pdf(os.path.join(out, f'tokyoseitoku-{y}-eigo-kaisetsu.pdf'))
print('pages', len(doc.pages), 'kakunin', len(KAK))
