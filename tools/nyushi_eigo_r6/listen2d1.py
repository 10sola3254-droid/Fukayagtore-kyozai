# -*- coding: utf-8 -*-
"""講師デスクのリスニング台本ページ（listen/kako-YYYY-*-listening.html）から、大問1のデータ d1.py を作る。
使い方: python3 listen2d1.py 台本.html 出力d1.py 年 g|s 画像の頭（例 y22）
台本ページの 黄色（mark.ev）→ [[n:…]]、赤太字（strong.key）→ {{…}}、ルビ → 発音カタカナ、和訳・語句・ヒント・正解・ひっかけ注意 をそのまま使う。"""
import sys, re
from bs4 import BeautifulSoup

src, out, year, kind, ipre = sys.argv[1:6]
S = BeautifulSoup(open(src, encoding='utf-8').read(), 'html.parser')
CIRC = {'⑴': 1, '⑵': 2, '⑶': 3}


def en_of(node, n):
    """英文：mark → [[n: ]]、strong → {{ }}。カタカナはルビから"""
    en, kana = [], []

    def walk(x):
        if isinstance(x, str):
            en.append(x)
            return
        if x.name == 'rt':
            return
        if x.name == 'ruby':
            en.append(''.join(t for t in x.find_all(string=True, recursive=False)))
            rt = x.find('rt')
            if rt:
                kana.append(rt.get_text())
            return
        if x.name == 'mark':
            en.append('[[%s' % (('%d:' % n) if n else ''))
            for c in x.children:
                walk(c)
            en.append(']]')
            return
        if x.name == 'strong':
            en.append('{{')
            for c in x.children:
                walk(c)
            en.append('}}')
            return
        for c in x.children:
            walk(c)
    walk(node)
    e = re.sub(r'\s+', ' ', ''.join(en)).strip()
    e = e.replace(' ,', ',').replace(' .', '.').replace('’', "'").replace('“', '"').replace('”', '"')
    e = e.replace('{{}}', '').replace('[[]]', '')
    return e, ' '.join(kana)


def mark_no(hint, qno, nsub):
    if nsub == 1:
        return qno if qno <= 9 else 0
    if not hint:
        return 0
    tag = '学力' if kind == 'g' else '選択'
    other = '選択' if kind == 'g' else '学力'
    h = hint
    if other in h and tag not in h:
        return 0
    m = re.search(tag + r'([⑴⑵⑶])', h) or re.search(r'([⑴⑵⑶])', h)
    if m:
        return CIRC[m.group(1)]
    if '時' in h:
        return 2
    return 0


secs = [s for s in S.select('section') if s.select('.turn')]
cards, words, asks = [], [], []
for qi, sec in enumerate(secs):
    no = sec.find('h3').get_text(strip=True)
    qn = int(no.split('.')[1])
    expl = sec.select('.expl')
    nsub = len(expl)
    lines = []
    for t in sec.select('.turn'):
        if t.get('data-t') == 'n':
            continue
        who = t.select_one('.who').get_text(strip=True)
        hint = t.select_one('.hint').get_text(strip=True)[3:] if t.select_one('.hint') else ''
        enode = t.select_one('.en')
        n = mark_no(hint, qn, nsub) if enode.select('mark') else 0
        if nsub == 1:
            n = 1
        e, k = en_of(enode, n)
        j = t.select_one('.jp').get_text(strip=True) if t.select_one('.jp') else ''
        voc = t.select_one('.voc')
        if voc:
            for v in voc.get_text(strip=True)[2:].split('／'):
                if '：' in v:
                    a, b = v.split('：', 1)
                    words.append((a.strip(), b.strip()))
        lines.append((e, j, k, who, hint))
    # 問題文
    qq = sec.select_one('.qq')
    chs = [c.get_text(' ', strip=True) for c in sec.select('.ch')]
    subs = []
    for i, ex in enumerate(expl):
        a = ex.select_one('.h b').get_text(strip=True)
        lis_ = [li.get_text(' ', strip=True) for li in ex.select('li')]
        tip = ex.select_one('.tip')
        tip = tip.get_text(' ', strip=True).replace('ひっかけ注意', '').strip() if tip else ''
        subs.append((a, lis_, tip))
    qtexts = []
    if nsub > 1:
        txt = qq.get_text(' ', strip=True) if qq else ''
        for i in range(nsub):
            m = re.search(r'\(%d\)\s*(Question %d.*?)(?:答え合わせ|$)' % (i + 1, i + 1), txt)
            qtexts.append(m.group(1).strip() if m else '')
    cards.append(dict(no=no, qn=qn, lines=lines, chs=chs, subs=subs, qtexts=qtexts, pic=(qn <= 3)))

# ---------- d1.py を書く ----------
R = repr
o = ['# -*- coding: utf-8 -*-', '# 講師デスクのリスニング台本ページから listen2d1.py で作成（%s）' % src.split('/')[-1], 'from core import *', '']
o.append('ASK1 = asklist([')
o.append('    (1, "会話を聞いて、質問に合う答え（絵）を選ぶ（各2点）", "質問の Which／What／Where と、答えになる語", "No.1〜3"),')
o.append('    (4, "場面を聞いて、その人が言うせりふを選ぶ（各2点）", "場面の最後の文（したいこと・こまっていること）", "No.4・5"),')
o.append('    (6, "ツアーガイドの話を聞いて、質問3つに答える（各3点）", "いちばん人気、時こく（今＋何分）、本当のこと", "No.6"),')
o.append('    (7, "2人の会話を聞いて、英語で答える（各3点）", "答えの文の（　）の前後の語を先に読む", "No.7"),')
o.append('])')
o.append('')
seen, wl = set(), []
for a, b in words:
    if a.lower() in seen or len(wl) >= 21:
        continue
    seen.add(a.lower())
    wl.append((a, '', b))
o.append('W1 = words(%s)' % R(wl))
o.append('')
o.append("HOW1 = ('<div class=\"lead\"><b>このプリントの使い方（大問1）</b>　放送台本は、英文の上に<span class=\"b\">発音（カタカナ）</span>、下に日本語訳をのせています。'")
o.append("        '<span class=\"mk\" style=\"background:#FFF2A3\">色のついたところ</span>が答えの根拠、<span class=\"r\">赤い太字</span>が答えになる語です。</div>')")
o.append('')
names = []
INST = {1: 'Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えを A〜D から選ぶ）',
        4: 'Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）',
        6: 'Listen to the tour guide on the bus, and choose the best answer for questions 1, 2 and 3.（バスのツアーガイドの話を聞いて、質問1〜3の答えを選ぶ）',
        7: 'Listen to the talk between Kayo and John, a student from the US, and read the questions. Then write the answer in English for questions 1, 2 and 3.（会話を聞いて、質問1〜3に英語で答える）'}
for c in cards:
    qn = c['qn']
    var = 'no%d' % qn
    names.append(var)
    multi = len(c['subs']) > 1
    pt = '各3点' if multi else '2点'
    ttl = {1: '会話を聞いて、絵を選ぶ', 2: '会話を聞いて、場所の絵を選ぶ', 3: '会話を聞いて、絵を選ぶ', 4: '場面を聞いて、せりふを選ぶ',
           5: '場面を聞いて、せりふを選ぶ', 6: 'ガイドの話を聞いて、質問3つに答える', 7: '会話を聞いて、英語で答える'}[qn]
    inst = INST[1 if qn <= 3 else 4 if qn <= 5 else qn]
    p = inst
    if c['pic']:
        p += '" + pic(%s, "115mm") + "' % R('%s-no%d.png' % (ipre, qn))
    elif c['chs'] and not multi:
        p += '<br><span class=\'en\'>' + '　'.join(c['chs']) + '</span>'
    if multi:
        for i, q in enumerate(c['qtexts']):
            chs = c['chs'][i * 4:(i + 1) * 4]
            p += '<br><b>(%d)</b> <span class=\'en\'>%s%s</span>' % (i + 1, q.replace('Answer:', '<br>Answer:'), ('<br>' + '　'.join(chs)) if chs else '')
    sl_lines = []
    for (e, j, k, who, hint) in c['lines']:
        lab = ', label="Q"' if multi else ''
        sl_lines.append('  sl(%s, %s, %s, %s%s)' % (R(e), R(j), R(k), R(who), lab))
    body = ' prob("%s") +\n' % p
    body += ' lis("放送台本（%s）",\n%s) +\n' % (c['no'], ' +\n'.join(sl_lines))
    if multi:
        for i, (a, lis_, tip) in enumerate(c['subs']):
            body += ' bub(%s) +\n' % R('<b>(%d)</b> ' % (i + 1) + '　'.join(lis_))
        body += ' ans(%s) +\n' % R('　'.join('(%d) %s' % (i + 1, s[0]) for i, s in enumerate(c['subs'])))
        tips = [s[2] for s in c['subs'] if s[2]]
        if tips:
            body += ' miss(%s))\n' % R('<br>'.join(tips))
        else:
            body += ' "")\n'
    else:
        a, lis_, tip = c['subs'][0]
        body += ' bub(%s) +\n' % R('　'.join(lis_))
        body += ' ans(%s) +\n' % R(a)
        body += (' miss(%s))\n' % R(tip)) if tip else ' "")\n'
    o.append('%s = qcard(%d, "%s", "%s", "%s",\n%s' % (var, min(qn, 7), c['no'], pt, ttl, body))
o.append('D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", head=ASK1 + W1 + HOW1, qs=[%s])' % ', '.join(names))
open(out, 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('ok', len(cards), 'cards', len(wl), 'words')
