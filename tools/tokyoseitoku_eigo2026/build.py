# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content
from parts import CSS, KAK
from weasyprint import HTML
html = ('<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>東京成徳大深谷 2026年度 英語 くわしい解説</title>'
        f'<style>{CSS}</style></head><body>' + "".join(content.H) + content.tail() + '</body></html>')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'tokyoseitoku-2026-eigo-kaisetsu.html'), 'w', encoding='utf-8').write(html)
doc = HTML(string=html, base_url=out).render()
doc.write_pdf(os.path.join(out, 'tokyoseitoku-2026-eigo-kaisetsu.pdf'))
print('pages', len(doc.pages), 'kakunin', len(KAK))
