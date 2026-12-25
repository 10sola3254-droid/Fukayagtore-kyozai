# -*- coding: utf-8 -*-
"""公立入試 国語 大問4（古文）2021〜2026 → src/k20XX.json
   もと：tools/nyushi_kokugo_2024_2025_r4/d21〜d25.py、2026 は r7 の kobun.py と解説PDFの内容（下に手で書いたもの）"""
import os, re, json, ast, importlib.util
from common import HERE, TOOLS, split_opts, save

def load(path, name):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def conv_q(q):
    text, opts, labels = split_opts(q['mondai'])
    ans = q['kotae']
    why = []
    if q.get('toki'): why.append(q['toki'])
    for s in q.get('steps', []):
        s = [x for x in s if x]
        why.append(s[0] + '　' + '　'.join(s[1:]))
    judge = [[h[0], h[3], h[1], h[2]] for h in q.get('hantei', [])]
    return dict(no=q['key'].split('-')[1], title=q['title'], text=text, opts=opts, labels=labels, ans=ans,
                kiku=q.get('kiku', ''), why=why, judge=judge, miss=q.get('machigai', ''), goku=q.get('goku', ''))

WORK = {2021: '徒然草', 2022: '俊頼髄脳', 2023: '浮世物語', 2024: '一休ばなし', 2025: '古今著聞集', 2026: '宇治拾遺物語'}

def main():
    for y in (21, 22, 23, 24, 25):
        m = load(os.path.join(TOOLS, 'nyushi_kokugo_2024_2025_r4', 'd%d.py' % y), 'd%d' % y)
        year = 2000 + y
        d = dict(id='k%d' % year, group='koritsu', year=year, kai='', label='%d入試 公立 国語 大問4' % year, short='%d' % year,
                 work=WORK[year], intro=m.KOBUN_INTRO, tips='',
                 S=[[a, b, [list(g) for g in gl]] for a, b, gl in m.KOBUN],
                 Q=[conv_q(q) for q in m.Q if q['dai'] == 4])
        save(d)
    # ---- 2026：本文は r7 の kobun.py の S、設問は解説 r7（p.47〜54）と同じ内容
    src = open(os.path.join(TOOLS, 'nyushi_kokugo2026_r7', 'kobun.py'), encoding='utf-8').read()
    i = src.index('S=['); depth = 0
    for j in range(i + 2, len(src)):
        if src[j] == '[': depth += 1
        elif src[j] == ']':
            depth -= 1
            if depth == 0: break
    S = ast.literal_eval(src[i + 2:j + 1])
    Q = [
     dict(no='問1', title='主語の組み合わせ', text='＝＝部A〜C（A 寄りて見れば　B 飛びそこなひて　C 助けし）の主語の組み合わせとして正しいものを、次のア〜エの中から一つ選び、その記号を書きなさい。',
          opts=['A荘子　B鮒　C荘子', 'A河侯　B河伯神　C河侯', 'A鮒　B河伯神　C荘子', 'A荘子　B鮒　C河伯神'], labels=['ア', 'イ', 'ウ', 'エ'], ans='ア',
          kiku='Ａ〜Ｃの動作をしたのはだれか。',
          why=['現代語にして「だれが？」と聞く。会話の中の「我」＝話している人。',
               'Ａ 寄りて見れば　「何ぞの鮒にかあらんと思ひて」＝何の鮒かと思って近寄った → 荘子',
               'Ｂ 飛びそこなひて　「我は河伯神の使」＝鮒が自分のことを話している → 鮒',
               'Ｃ 助けし　鮒が「助けよ」と言ったので助けた → 荘子'],
          judge=[], miss='Ｂを河伯神にしない。「河伯神の使」まで読む。使いは鮒。', goku='主語の省略…古文は主語を書かないことが多い　／　河伯神…河の神'),
     dict(no='問2', title='現代仮名遣い', text='傍線①「おはせよ」とありますが、この部分を「現代仮名遣い」に直し、ひらがなで書きなさい。',
          opts=[], labels=[], ans='おわせよ', kiku='「おはせよ」を今のかなづかいで書く。',
          why=['語の最初以外の「は・ひ・ふ・へ・ほ」をさがして「わ・い・う・え・お」に変える。', 'おはせよ → 「は」は語の最初ではない → おわせよ'],
          judge=[], miss='「いらっしゃい」と訳を書かない。聞かれているのは読み方だけ。', goku='歴史的仮名遣い…昔のかなづかい　／　おはす…いらっしゃる'),
     dict(no='問3', title='荘子の答え（記述）', text='傍線②「我を助けよ」とありますが、この訴えに対してどのようなことを答えていますか。空欄Ⅰにあてはまる内容を書きなさい。\n　二、三日後に【　Ⅰ　】こと。',
          opts=[], labels=[], ans='（例）江湖に連れて行き放す', kiku='「助けて」と言われた荘子は、何をすると答えたか。',
          why=['「答へて曰く」のあとの『 』を読む。「そこ」は名前（江湖）に直して書く。',
               '鮒「我を助けよ」', '荘子の答え「そこにもて行きて放さん」＝持って行って放そう', '指示語「そこ」＝江湖'],
          judge=[], miss='「江湖に遊びに行く」だけでは×。鮒をどうするか（連れて行って放す）まで書く。', goku='江湖…大きな川や湖　／　曰く…言うことには'),
     dict(no='問4', title='荘子が伝えたかったこと（会話の空欄）',
          text='次は、この文章を読んだあとの先生とAさんの会話です。空欄Ⅱにあてはまる内容として最も適切なものを、あとのア〜エの中から一つ選び、その記号を書きなさい。\nAさん「本文中に『鮒のいひし事、我が身に知りぬ』とあります。荘子は自分と鮒の境遇を重ねて【Ⅱ】ということを伝えたかったのではないかと思います。」\n先生「そのとおりです。この話から『後の千金』という故事成語が生まれました。」',
          opts=['大金の援助を受けても、実際に役立つかどうかは後になってみないとわからない', '必要な時に援助を得ることができなければ、たとえ大金をもらったとしても意味がない',
                '今日を生き延びるためにわずかでも金が必要であり、機会を逃すと利益はあげられない', '理解のある人に自ら助けを求めなければ、千両の金のような貴重なものは得られない'],
          labels=['ア', 'イ', 'ウ', 'エ'], ans='イ', kiku='荘子が鮒の話で河侯に伝えたかったことは何か。',
          why=['会話で引用された文をさがし、直後の結論を現代語にする。', '合図「鮒のいひし事、我が身に知りぬ」＝鮒の言ったことが、身にしみてわかった',
               '結論「今日の命、物食はずは生くべからず」＝今日食べないと生きられない', '結論「後の千の金さらに益なし」＝あとの千金はまったく役に立たない',
               '荘子（今日の粟 ⇔ 五日後に千両）と鮒（今日の一提の水 ⇔ 二、三日後に江湖へ）は同じ境遇 → 必要な「今」に助けがないと、あとの大金は役に立たない'],
          judge=[['ア', '×', '後になってみないとわからない', '「さらに益なし」と言い切っている'], ['イ', '○', '必要な時に援助がなければ意味がない', '「今日の命…」「後の千の金さらに益なし」'],
                 ['ウ', '×', '機会を逃すと利益はあげられない', 'もうけの話ではない'], ['エ', '×', '自ら助けを求めなければ', '荘子はもう求めている']],
          miss='アにしない。「さらに益なし」は言い切り。「まだわからない」ではない。', goku='後の千金…時機におくれて役に立たない援助のたとえ　／　さらに〜なし…まったく〜ない'),
    ]
    save(dict(id='k2026', group='koritsu', year=2026, kai='', label='2026入試 公立 国語 大問4', short='2026', work=WORK[2026],
              intro='（はじめに）荘子は家がひどく貧しく、食べるものがなくなった。そこで隣の河侯のところへ行き、今日食べる分の粟（食料）を求めた。',
              tips='①かっこでだれが話しているかを区切る（「 」＝荘子が河侯に／『 』＝昔話の中の鮒や荘子）　②主語がないときは前に動いた人　③語の最初以外の「は・ひ・ふ・へ・ほ」→「わ・い・う・え・お」',
              S=[[a, b, [list(g) for g in gl]] for a, b, gl in S], Q=Q))

if __name__ == '__main__':
    main()
