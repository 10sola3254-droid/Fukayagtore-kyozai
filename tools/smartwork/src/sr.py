"""社会の解説の「ふりがな」。RT(html) が、むずかしい漢字（小学5年生以上でならう字・地名・人名・歴史の用語）に自動でふりがなを付ける。
 1. RB＝読みの辞書（長い言葉から順に当てはめる。sr_dic.txt に1行「言葉 よみ」）  2. のこった漢字は fugashi（unidic-lite）で読む。
 python3 sr.py ファイル… で、辞書になくて自動で読んだ言葉の一覧を出す（まちがいがあれば sr_dic.txt に足す）。"""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
G14 = set('一右雨円王音下火花貝学気九休玉金空月犬見五口校左三山子四糸字耳七車手十出女小上森人水正生青夕石赤千川先早草足村大男竹中虫町天田土二日入年白八百文木本名目立力林六'
 '引羽雲園遠何科夏家歌画回会海絵外角楽活間丸岩顔汽記帰弓牛魚京強教近兄形計元言原戸古午後語工公広交光考行高黄合谷国黒今才細作算止市矢姉思紙寺自時室社弱首秋週春書少場色食心新親図数西声星晴切雪船線前組走多太体台地池知茶昼長鳥朝直通弟店点電刀冬当東答頭同道読内南肉馬売買麦半番父風分聞米歩母方北毎妹万明鳴毛門夜野友用曜来里理話'
 '悪安暗医委意育員院飲運泳駅央横屋温化荷界開階寒感漢館岸起期客究急級宮球去橋業曲局銀区苦具君係軽血決研県庫湖向幸港号根祭皿仕死使始指歯詩次事持式実写者主守取酒受州拾終習集住重宿所暑助昭消商章勝乗植申身神真深進世整昔全相送想息速族他打対待代第題炭短談着注柱丁帳調追定庭笛鉄転都度投豆島湯登等動童農波配倍箱畑発反坂板皮悲美鼻筆氷表秒病品負部服福物平返勉放味命面問役薬由油有遊予羊洋葉陽様落流旅両緑礼列練路和'
 '愛案以衣位印英栄塩億加果貨課芽賀改械害街各覚完官管関観願希季旗器機議求泣給挙漁共協鏡競極訓軍郡群径景芸欠結建健験固功好候康差菜最材昨札刷察参産散残氏司試児治辞失借種周祝順初松笑唱焼照城臣信成省清静席積折節説浅戦選然争倉巣束側続卒孫帯隊達単置仲兆低底的典伝徒努灯働特徳熱念敗梅博飯飛必票標不夫付府副兵別辺変便包法望牧末満未民無約勇要養浴利陸良料量輪類令冷例連老労録')
K_ = re.compile('[一-龥々ヶケヵ]'); KJ = re.compile('[一-龥々]')
RB = {}
def load():
    for l in open(os.path.join(HERE, 'sr_dic.txt'), encoding='utf-8'):
        a = l.split()
        for i in range(0, len(a) - 1, 2): RB[a[i]] = a[i + 1]
load(); MX = max(map(len, RB), default=1); AUTO = {}; _tg = None
hira = lambda s: ''.join(chr(ord(c) - 96) if 'ァ' <= c <= 'ヶ' else c for c in s)
def rb(w, y):
    """送りがな・ひらがなは外して、漢字の所だけに付ける"""
    a = b = ''
    while w and y and not KJ.match(w[-1]) and hira(w[-1]) == y[-1]: b = w[-1] + b; w, y = w[:-1], y[:-1]
    while w and y and not KJ.match(w[0]) and hira(w[0]) == y[0]: a += w[0]; w, y = w[1:], y[1:]
    m = re.fullmatch('([一-龥々]+)([ぁ-んァ-ヶー]+)([一-龥々]+)', w)
    if m and hira(m[2]) in y[1:-1]: k = y.index(hira(m[2]), 1); return a + rb(m[1], y[:k]) + m[2] + rb(m[3], y[k + len(m[2]):]) + b
    return f'{a}<ruby>{w}<rt>{y}</rt></ruby>{b}' if w else a + b
def _auto(s):
    global _tg
    if not any(KJ.match(c) and c not in G14 for c in s): return s
    if _tg is None: import fugashi; _tg = fugashi.Tagger()
    o = ''
    for t in _tg(s):
        w = t.surface; y = getattr(t.feature, 'kana', None)
        if any(KJ.match(c) and c not in G14 for c in w) and y and y != '*': AUTO[w] = hira(y); o += rb(w, hira(y))
        else: o += w
        if any(KJ.match(c) and c not in G14 for c in w) and not y: AUTO[w] = '？'
    return o
def plainrt(s):
    o = buf = ''; i = 0
    while i < len(s):
        for n in range(min(MX, len(s) - i), 0, -1):
            w = s[i:i + n]
            if w in RB and not (n == 1 and (i and KJ.match(s[i - 1]) or i + 1 < len(s) and KJ.match(s[i + 1]))):      # 1字だけの言葉は、となりが漢字でないときだけ
                if RB[w] == '-': buf += '\0' + w + '\0'
                else: o += _fl(buf) + rb(w, RB[w]); buf = ''
                i += n; break
        else: buf += s[i]; i += 1
    return o + _fl(buf)
def _fl(b): return ''.join(x if k % 2 else _auto(x) for k, x in enumerate(b.split('\0')))
def RT(h):
    """HTML の文字だけに付ける（svg・タグ・すでにある ruby はそのまま）"""
    if not h: return h
    P = re.split(r'(<svg.*?</svg>|<ruby>.*?</ruby>|<[^>]+>)', h, flags=re.S)
    return ''.join(p if k % 2 else ''.join(q if j % 2 else plainrt(q) for j, q in enumerate(re.split(r'(&\w+;)', p))) for k, p in enumerate(P))
CSS = '.q.ri .ra{margin-left:34px}ruby{ruby-align:center}rt{font-size:8px;line-height:1.05;color:#444;font-weight:normal;letter-spacing:0}.an rt,.ra rt{font-size:8.5px;color:#8a1010}.rw,.kt{line-height:1.95!important}.us,.yz{line-height:1.9}.loc.tight .g{padding:0 2px;font-size:10.5px}.loc.tight .g b{font-size:11px;margin-right:0}.loc.tight .g span{min-width:13px}.loc.tight .t{padding:0 5px}'
