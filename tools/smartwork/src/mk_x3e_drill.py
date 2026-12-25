"""藤沢中1年 冬休み課題 英語のチェッカー（drill/eigo.html?set=fuji1fuyu）のデータを x3e_data.py から作る。最後に tools/eigo_drill/kana.py もかけ、読みを FIX で直す（pip install cmudict）"""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import x3e_data as D, ekana
B = lambda s: re.sub(r'\[\[(.+?)\]\]', r'<b class="r">\1</b>', s)
yomi = lambda s: '<div style="margin-top:6px;line-height:2.1"><small style="color:#666">読み方</small><br><span class="en">' + ' '.join(f'<ruby>{w}<rt>{ekana.kana(re.sub("[^A-Za-z\'’]", "", w))}</rt></ruby>' if re.search('[A-Za-z]', w) else w for w in s.split()) + '</span></div>'
# 4択にする文：(番号, 何文目) → (問題の英文, 選択肢（1つ目が正解）)。ほかは並べかえ
CH = {(4, 1): ('（　　） brave.', ['Be', 'Do', 'Are', 'Is']), (5, 0): ('（　　） worry.', ["Don't", 'Not', "Isn't", "Aren't"]), (11, 1): ('Does Fumiya live near a beach? － Yes, （　　）.', ['he does', 'he is', 'he do', 'he lives']), (11, 2): ('Does Fumiya live near a beach? － No, （　　）.', ["he doesn't", "he isn't", "he don't", 'he does']), (14, 1): ("Whose ticket is this? － It's （　　）.", ['mine', 'my', 'your', 'our']), (18, 0): ('（　　） interesting!', ['How', 'What', 'Which', 'Whose'])}
JA = {(2, 0): '何時ですか。', (2, 1): '3時です。', (4, 0): '前に来なさい。', (4, 1): '勇気を出して。', (5, 0): '心配しないで。', (5, 1): 'あまり遅くならないように。', (6, 0): '窓を開けてもいいかな。', (6, 1): '手伝ってくれるかな。', (11, 0): 'フミヤはビーチの近くに住んでいますか。', (11, 1): 'はい、住んでいます。', (11, 2): 'いいえ、住んでいません。', (12, 0): '彼を知っていますか。', (12, 1): '彼女を知っていますか。', (14, 0): 'これは誰のチケットですか。', (14, 1): '私のです。', (18, 0): 'なんて面白いのでしょう！', (18, 1): 'なんておかしな言い訳なの！', (13, 0): '英語と日本語、（あなたは）どちらを話しますか。', (1, 0): 'あなたは何匹ウサギを飼っていますか。', (1, 1): '私は3匹のウサギを飼っています。'}
# 文法のチェッカー：文・選択肢（1つ目が正解）・わけ・訳。まちがいの選択肢を入れると、文として成り立たないものだけ
GR = [('How many (　) do you have?', ['rabbits', 'rabbit', 'a rabbit', 'the rabbit'], 'How many のうしろは複数形（s）。', 'あなたは何匹ウサギを飼っていますか。'),
      ('I like (　) sports.', ['playing', 'play', 'plays', 'played'], 'like ＋ ing形 ＝「〜することが好き」。', 'ぼくはスポーツをすることが好きです。'),
      ('I (　) to the library yesterday.', ['went', 'go', 'goes', 'goed'], 'yesterday（昨日）→ 過去形。go の過去形は went。', '私は昨日図書館に行きました。'),
      ('Fumiya (　) near a beach.', ['lives', 'live', 'living', 'to live'], '主語が1人（I・you以外）→ 動詞に s。', 'フミヤはビーチの近くに住んでいます。'),
      ('(　) Fumiya live near a beach?', ['Does', 'Do', 'Is', 'Are'], '主語が1人で、一般動詞 live の疑問文 → Does。', 'フミヤはビーチの近くに住んでいますか。'),
      ('Do you know (　)?', ['him', 'he', 'they', 'we'], '動詞のうしろは「〜を」の形。he → him。', '彼を知っていますか。'),
      ('(　) ticket is this?', ['Whose', 'Who', 'Where', 'How'], '「だれの〜」は Whose ＋ 名詞。', 'これは誰のチケットですか。'),
      ("I'm (　) TV now.", ['watching', 'watch', 'watches', 'to watch'], '今しているところ → be動詞 ＋ ing形。', '私は今テレビを見ているところです。'),
      ('(　) you taking a picture?', ['Are', 'Do', 'Does', 'Can'], '進行形の疑問文は be動詞を前に出す。', 'あなたは写真を撮っているのですか。'),
      ('(　) a funny excuse!', ['What', 'How', 'Which', 'Whose'], 'うしろに名詞（excuse）がある → What。', 'なんておかしな言い訳なの！')]
qs = []
for l in D.S.split('\n'):
    n, ja, en, sj, ty, pt, ms = l.split('|'); n = int(n); d = 1 if n <= 9 else 2; ES = en.split(' // '); JS = sj.split(' // ')
    for i, (e, j) in enumerate(zip(ES, JS)):
        full = e.replace(' / ', ' '); jj = JA.get((n, i), ja); q = {'tag': '文法' if (n, i) in CH else '並べかえ', 'gram': True, 'd': d, 'no': f'({n})' + ('①②③'[i] if len(ES) > 1 else ''), 'id': f'{d}-{n}-{i}'}
        if (n, i) in CH:
            s, c = CH[n, i]; q.update(mix=True, q=f'<span style="color:#555">{jj}</span><br><b>{s}</b>', ch=c, a=0)
        else:
            body = full.rstrip('.?!'); w = body.replace('English or Japanese', 'English_or_Japanese').replace("three o'clock", "three_o'clock").replace('the ', 'the_').replace(' a ', ' a_').split(); w = [x.replace('_', ' ') for x in w]
            if len(w) < 3: w = body.split()
            if w[0] not in ('I', "I'm", 'Fumiya'): w[0] = w[0][0].lower() + w[0][1:]
            assert len(set(w)) == len(w) and len(w) >= 3, w; q.update(type='order', q=f'<span style="color:#555">{jj}</span><br>の意味になるように、語（かたまり）をならべよう。', pre='', post=full[-1], words=w, ans=w)
        q['kai'] = f'正しい文：<b class="r">{full}</b><br>{B(ty)}<br>{B(pt)}' + yomi(full)
        q['more'] = [{'h': '語順の箱で見る', 'ck': [[[a, b, k % 4] for k, (a, b) in enumerate(zip(e.split(' / '), j.split(' / ')))]]}, {'h': 'どうしてその形？', 'p': B(pt)}, {'h': '間違えやすい', 'p': B(ms), 'tip': '箱の順番を、声に出して3回言おう。'}]; qs.append(q)
words = []; seen = set()
for l in D.W.split('\n'):
    n, en, ja, nt, ex, ej = l.split('|')
    if en in seen: continue
    seen.add(en); multi = len(re.findall("[A-Za-z']+", en)) > 1 and not re.search('[＞、⇔]', en)
    words.append({'t': '連語' if multi else '単語', 'e': en, 'k': ' '.join(ekana.kana(w) for w in re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)*", en.replace('(s)', 's').replace('〜ing', '〜'))) + (' ～イング' if '〜ing' in en else ''), 'm': ja, 'ex': ex.replace(' / ', ' ') + f'<br><small>{ej.replace(" / ", "・")}</small><br><small>{B(nt)}</small>'})
words += [{'t': '文法', 'q': q, 'ch': c, 'a': 0, 'm': m, 'ex': x} for q, c, m, x in GR]
assert all(len(set(q['ch'])) == 4 for q in qs if 'ch' in q)
J = {'title': '藤沢中1年 英語 冬休みの課題', 'short': '1年 冬休み課題', 'kind': 'honbun', 'dname': '', 'txtA': f'プリントの英文を1問ずつ（全{len(qs)}問）。ならべかえ・文法', 'txtB': f'プリントの単語・熟語と文法（{len(words)}個）。まちがえたら最後に覚えて再テスト', 'txtD': '英文を半分ずつチャレンジ（短く終わる）', 'copy': '学習空間　深谷上柴教室', 'audioBase': '', 'img': '',
     'daimon': [{'n': 1, 'name': '英文 1〜9', 'icon': '📗'}, {'n': 2, 'name': '英文 10〜18', 'icon': '📘'}], 'passages': {}, 'qs': qs, 'words': words, 'kana': {}}
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../public/drill/data/fuji1fuyu.js')
open(f, 'w', encoding='utf-8').write('/* 藤沢中1年 英語 冬休みの課題　チェッカー用データ（tools/smartwork/src/mk_x3e_drill.py で作る。手で直さない） */\nwindow.DRILL = window.DRILL || {};\nwindow.DRILL["fuji1fuyu"] = ' + json.dumps(J, ensure_ascii=False, indent=1) + ';\n')
print(len(qs), '問', len(words), '語'); [print(q['no'], q.get('words') or q['ch']) for q in qs]; print([(w['e'], w['k']) for w in words if w['t'] != '文法'])
import subprocess
subprocess.run([sys.executable, os.path.join(os.path.dirname(f), '../../../tools/eigo_drill/kana.py'), f], check=True)
FIX = {'lives': 'リヴズ', 'want': 'ウォント', 'popular': '*ポ*ピュラー', 'student': 'ス*テュー*デント', 'fumiya': 'フミヤ', 'goed': 'ゴウド', 'enjoy': 'エン*ヂョイ*', 'excuse': 'イクス*キュー*ス', 'library': '*ライ*ブラリー', 'subject': '*サ*ブジェクト', 'tomorrow': 'トゥ*モー*ロウ', 'watches': '*ワッ*チィズ', 'watching': '*ワッ*チング', 'playing': '*プレ*イング', 'rabbits': '*ラ*ビッツ'}
open(f, 'a', encoding='utf-8').write('Object.assign(window.DRILL["fuji1fuyu"].kana, ' + json.dumps(FIX, ensure_ascii=False) + ');\n')
