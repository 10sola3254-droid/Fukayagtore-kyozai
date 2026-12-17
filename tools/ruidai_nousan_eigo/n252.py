# -*- coding: utf-8 -*-
"""農三 2025年度 第2回 英語 類題プリント（大問3 適語選択／大問4 物語・助けなかったウサギ／大問5 説明文・食品ロス）"""
from nk import *   # noqa
K = '252'
Q3 = '次の文の（　　）に入る最も適当なものを選び、その番号を書きなさい。'

# ============================ 大問3 ============================
D3 = mod(K, 3,
    SUB='本番 大問3（適語選択 5問：when・現在完了の否定・答えの文の doesn\'t・不規則動詞の過去形・as ～ as）と同じ型',
    BSUB='大問3 全5問。時間のめやす 5分',
    A=[
        ('問1', '接続詞 when ＋ 主語 ＋ 動詞「～のとき」', [
            ('I lived in Osaka (　　) I was a child.' + c4('during', 'for', 'when', 'if', cols=2), 3),
            ('Please call me (　　) you get home.' + c4('when', 'during', 'for', 'among', cols=2), 3)],
         [('③ when', '<p>後ろは I was a child（主語＋動詞）→ when。during のあとは名詞だけ。</p>'),
          ('① when', '<p>「家に着いたら電話して」→ when ＋ 主語 ＋ 動詞。</p>')],
         '後ろが〈主語 ＋ 動詞〉→ when・while・if、名詞だけ → during・for'),
        ('問2', '現在完了の否定 haven\'t／hasn\'t ＋ 過去分詞 ～ yet', [
            ('I (　　) my homework yet.' + c4('didn\'t finish', 'haven\'t finished', 'am not finishing', 'won\'t finish', cols=2), 3),
            ('The bus (　　) yet. We are still waiting.' + c4('hasn\'t come', 'doesn\'t come', 'didn\'t come', 'won\'t come', cols=2), 3)],
         [('② haven\'t finished', '<p>yet（まだ）は現在完了の否定と使う。</p>'), ('① hasn\'t come', '<p>bus は3人称単数 → hasn\'t ＋ 過去分詞 come。</p>')],
         'yet・already・just があれば現在完了。主語が3人称単数なら has'),
        ('問3', '答えの文の do／does（くり返しをさける）', [
            ('A: Do you have a pet?　B: Yes, I do, but my brother (　　).' + c4('don\'t', 'doesn\'t', 'isn\'t', 'aren\'t', cols=2), 3),
            ('A: Can you swim?　B: Yes, but my sisters (　　).' + c4('can\'t', 'don\'t', 'doesn\'t', 'aren\'t', cols=2), 3)],
         [('② doesn\'t', '<p>my brother doesn\'t（have a pet）。brother は3人称単数。</p>'), ('① can\'t', '<p>質問が can → 答えも can\'t（swim）。</p>')],
         '質問の動詞（do・does・can・is）に合わせて答える。主語が he・she・my brother なら does'),
        ('問4', '不規則動詞の過去形', [
            ('I (　　) my cup this morning.' + c4('break', 'broken', 'broke', 'breaking', cols=2), 3),
            ('She (　　) a letter to her friend last night.' + c4('writes', 'wrote', 'written', 'writing', cols=2), 3)],
         [('③ broke', '<p>this morning（過去）→ break の過去形 broke。broken は過去分詞。</p>'), ('② wrote', '<p>last night → write の過去形 wrote。</p>')],
         'break-broke-broken、write-wrote-written、take-took-taken は形をセットで覚える'),
        ('問5', 'as ～ as …「…と同じくらい～」', [
            ('My bag is as big (　　) yours.' + c4('as', 'than', 'like', 'to', cols=2), 3),
            ('Ken is not as tall (　　) his father.' + c4('than', 'as', 'to', 'for', cols=2), 3)],
         [('① as', '<p>as big <b>as</b> ～「～と同じくらい大きい」。</p>'), ('② as', '<p>not as ～ as …「…ほど～でない」。than は比較級（taller）のあと。</p>')],
         'as ～ as の2つ目も as。than は -er・more のあとだけ'),
    ],
    B=[
        (Q3 + '<br>My father was a soccer player (　　) he was young.' + c4('during', 'for', 'when', 'if'), 3, 'when ＋ 主語 ＋ 動詞', '③',
         [('後ろは主語＋動詞', '<p>he was young（主語＋動詞）→ <b class="r">when</b>「若いころ」。during・for のあとは名詞。</p>')], ['if だと「もし若ければ」で合わない']),
        (Q3 + '<br>My sister (　　) her lunch yet, so she is hungry.' + c4('didn\'t eat', 'hasn\'t eaten', 'isn\'t eating', 'won\'t eat', cols=2), 3, '現在完了の否定', '②',
         [('yet がヒント', '<p>yet（まだ）→ 現在完了の否定 <b class="r">hasn\'t eaten</b>（sister は3人称単数なので has）。</p>')], ['eat の過去分詞は eaten']),
        (Q3 + '<br>A: Does your father drink coffee?　B: No, he (　　). He likes tea.' + c4('isn\'t', 'doesn\'t', 'don\'t', 'didn\'t', cols=2), 3, '答えの文の does', '②',
         [('質問は Does', '<p>Does ～? には <b class="r">doesn\'t</b> で答える（he は3人称単数・現在）。</p>')], ['isn\'t は be 動詞の文のとき']),
        (Q3 + '<br>Tom (　　) a lot of pictures in Kyoto last week.' + c4('takes', 'taken', 'taking', 'took', cols=2), 3, '不規則動詞の過去形', '④',
         [('last week は過去', '<p>take の過去形 <b class="r">took</b>。taken は過去分詞（have taken・was taken）。</p>')], ['taken を過去形とまちがえない']),
        (Q3 + '<br>This question is as easy (　　) that one.' + c4('as', 'than', 'like', 'so', cols=2), 3, 'as ～ as', '①',
         [('as ～ as', '<p>as easy <b class="r">as</b> ～「～と同じくらいかんたん」。</p>')], ['than は easier のあと']),
    ])

# ============================ 大問4 ============================
P4 = [
    ('There was once a young rabbit named Rolo. He was smaller than his brothers, and they often laughed at him. Rolo wanted to be famous. One day, he said to his mother, "I\'m going to the big forest to see the Lion King." His mother said, "' + u('(1 are　2 go　3 to　4 too　5 small　6 you) there alone.', '㋐') + ' Please be kind to everyone you meet." But Rolo did not listen to her and left home.',
     'むかし、ロロという若いウサギがいた。彼は兄弟より小さく、兄弟たちはよく彼を笑った。ロロは有名になりたかった。ある日、彼は母に「大きな森へライオンの王さまに会いに行く」と言った。母は言った。「㋐あなたは小さすぎて、そこへ一人で行くことはできないわ。会う人みんなにやさしくしてね。」しかしロロは母の言うことを聞かず、家を出た。'),
    ('First, he met a turtle lying on its back. "Oh, Rolo, please help me by (　㋑　) me over," the turtle cried. "No!" Rolo said. "I\'m going to see the Lion King. I don\'t have time for that."',
     'まず、彼はあおむけになっているカメに会った。「ああ、ロロ、ぼくを（㋑ひっくり返して）助けてくれないか」とカメはさけんだ。「いやだ！」とロロは言った。「ライオンの王さまに会いに行くんだ。そんなことをしている時間はない。」'),
    ('Then he met a small bird. Its nest was on the ground. "Oh, Rolo, please put my nest back on the branch," the bird cried. "No!" Rolo said. "I don\'t have time for ' + u('that', '㋒') + '."',
     '次に、彼は小鳥に会った。巣が地面に落ちていた。「ああ、ロロ、わたしの巣を枝にもどしてちょうだい」と小鳥はさけんだ。「いやだ！」とロロは言った。「㋒そんなことをしている時間はない。」'),
    ('Next, he met a bee in a spider\'s web. "Oh, Rolo, please take me out of this web, or I won\'t be able to (　㋓　)," the bee cried. "No!" Rolo said, and he went on.',
     'その次に、彼はクモの巣にかかったハチに会った。「ああ、ロロ、この巣から出してくれないか。そうしないと（㋓飛べ）ないんだ」とハチはさけんだ。「いやだ！」とロロは言って、先へ進んだ。'),
    ('In the big forest, a hungry fox saw Rolo and ran after him. Rolo ran and ran. "Turtle, bird, bee, please help me!" he cried. But they answered, "You didn\'t help us when we were in trouble." (　㋔　) The hole was too small for the fox, so it went away.',
     '大きな森で、おなかをすかせたキツネがロロを見つけて追いかけた。ロロは走りに走った。「カメさん、鳥さん、ハチさん、助けて！」と彼はさけんだ。しかし彼らは「わたしたちが困っていたとき、あなたは助けてくれなかった」と答えた。（㋔ロロは木の下の小さな穴に飛びこんだ。）穴はキツネには小さすぎたので、キツネは去っていった。'),
    ('Rolo went home and said sorry to his mother. After that, he always gave ' + u('a helping hand', '㋕') + ' to others. Now, everyone in the forest calls him "the kind rabbit."',
     'ロロは家に帰り、母にあやまった。それから、彼はいつもほかの人に㋕手助けをした。今では、森のみんなが彼を「やさしいウサギ」と呼んでいる。'),
]
N4 = [('lie on its back', 'あおむけになる'), ('turn ～ over', '～をひっくり返す'), ('nest', '巣'), ('branch', '枝'), ('spider\'s web', 'クモの巣'), ('hole', '穴')]

D4 = mod(K, 4,
    SUB='本番 大問4（物語文：並べかえ too ～ to・前置詞のあとの ～ing・that が指す内容・空所の動詞・空所の文・下線部の説明・一致しないもの）と同じ型',
    BSUB='大問4 全7問。時間のめやす 12分',
    A=[
        ('問1', '並べかえ（too ～ to …「～すぎて…できない」）', [
            ('「このかばんは重すぎて私には運べない」<br>This bag (1 heavy　2 is　3 to　4 too　5 carry) for me.　3番目と5番目は？', 4),
            ('「彼は疲れすぎて歩けなかった」<br>(1 he　2 tired　3 to　4 too　5 was　6 walk).　3番目と5番目は？', 4)],
         [('3番目 1 heavy／5番目 5 carry', '<p>This bag is(2) too(4) <b>heavy</b>(1) to(3) <b>carry</b>(5) for me.</p>'),
          ('3番目 4 too／5番目 3 to', '<p>He(1) was(5) <b>too</b>(4) tired(2) <b>to</b>(3) walk(6).</p>')],
         '〈主語 ＋ be ＋ too ＋ 形容詞 ＋ to ＋ 動詞の原形〉'),
        ('問2', '前置詞（by・for・without）のあとは ～ing', [
            ('Thank you for (　　) me.' + c4('help', 'helped', 'helping', 'to help', cols=2), 3),
            ('He left without (　　) goodbye.' + c4('say', 'said', 'to say', 'saying', cols=2), 3)],
         [('③ helping', '<p>for（前置詞）のあとは動名詞 helping。</p>'), ('④ saying', '<p>without（前置詞）のあと → saying。</p>')],
         'by ～ing「～することによって」、without ～ing「～しないで」、for ～ing'),
        ('問3', 'that が指すもの（直前のたのみごと・できごと）', [
            ('"Can you clean the room?" "Sorry, I\'m busy. I can\'t do <u>that</u> now."<br>that は？' + c4('部屋をそうじすること', 'いそがしいこと', '部屋を見ること', '寝ること', cols=2), 3),
            ('My friend said, "Let\'s study together." I liked <u>that</u> idea.<br>that idea は？' + c4('いっしょに遊ぶ', 'いっしょに勉強する', 'ひとりで勉強する', '図書館に行く', cols=2), 3)],
         [('①', '<p>直前のたのみ clean the room ＝ 部屋をそうじすること。</p>'), ('②', '<p>Let\'s study together ＝ いっしょに勉強しよう。</p>')],
         'that は直前の発言・できごと。日本語の選択肢は「だれが・何を」まで合っているか確認'),
        ('問4', '空所の動詞は「主語に合う動作」', [
            ('Please open the window, or the bird won\'t be able to (　　) away.' + c4('swim', 'fly', 'run', 'walk', cols=2), 3),
            ('The fish was in a small cup. It couldn\'t (　　).' + c4('fly', 'swim', 'sing', 'climb', cols=2), 3)],
         [('② fly', '<p>鳥が窓から → fly away（飛んでいく）。</p>'), ('② swim', '<p>魚が小さなカップで → 泳げない swim。</p>')],
         'だれ（何）の話かを確かめて、その生き物・ものがすることを選ぶ'),
        ('問5', '空所の文は「前と後ろの両方」に合うもの', [
            ('It started to rain. (　　) So I didn\'t get wet.' + c4('I had an umbrella.', 'I forgot my umbrella.', cols=1), 3),
            ('The dog ran after the cat. (　　) The dog couldn\'t climb, so it stopped.' + c4('The cat climbed a tree.', 'The cat jumped into the river.', cols=1), 3)],
         [('①', '<p>ぬれなかった → かさを持っていた。</p>'), ('①', '<p>犬は「登れない」から止まった → ネコは木に登った。</p>')],
         '空所の後ろの文の「理由」になる文を選ぶ'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P4), N4)],
    BPRE_ANS=[ptr(P4, N4)],
    B=[
        ('下線部㋐の（　　）内の語を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。<br>「あなたは小さすぎて、そこへ一人で行くことはできないわ。」' + c4('5－3', '4－2', '4－3', '6－5'), 4, '並べかえ（too ～ to …）', '③',
         [('英語の順に', '<p><b>You</b>(6) <b>are</b>(1) <b>too</b>(4) <b>small</b>(5) <b>to</b>(3) <b>go</b>(2) there alone.</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">too（4）</b>、5番目 <b class="r">to（3）</b> → 4－3。</p>')], ['too と to をまちがえない（too ＝ ～すぎる、to ＝ 不定詞）']),
        ('本文中の空欄（　㋑　）に入る最も適当なものを選びなさい。' + c4('turn', 'turned', 'turning', 'to turn'), 3, '前置詞のあとの ～ing', '③',
         [('by のあと', '<p>help me <b>by</b> ( ) me over「ぼくをひっくり返すことで助けて」→ 前置詞 by のあとは <b class="r">turning</b>。</p>')], ['by to turn は×']),
        ('下線部㋒が指す内容として最も適当なものを選びなさい。' + c4('カメをひっくり返すこと', 'ハチをクモの巣から出すこと', 'ライオンの王さまに会うこと', '小鳥の巣を枝にもどすこと', cols=2), 3, 'that が指す内容', '④',
         [('直前のたのみ', '<p>please <b>put my nest back on the branch</b>「巣を枝にもどして」→ <b class="r">④</b>。</p>')], ['① はカメの場面のたのみ']),
        ('本文中の空欄（　㋓　）に入る最も適当なものを選びなさい。' + c4('fly', 'swim', 'run', 'walk'), 3, '空所の動詞', '①',
         [('だれのことば？', '<p>the bee（ハチ）がクモの巣にかかっている → 出られないと<b class="r">飛べない</b> fly。</p>')], ['主語を確かめる（ハチ）']),
        ('本文中の空欄（　㋔　）に入る最も適当なものを選びなさい。' + c4('Rolo climbed a tall tree.', 'Rolo swam across a river.', 'Rolo asked the fox to be his friend.', 'Rolo jumped into a small hole under a tree.', cols=1), 3, '空所の文', '④',
         [('後ろの文', '<p><b>The hole</b> was too small for the fox（穴はキツネには小さすぎた）→ the hole の前に「穴に入った」文が必要 → <b class="r">④</b>。</p>')], ['the hole（その穴）は前に一度出てきた穴のこと']),
        ('下線部㋕ a helping hand の説明として最も適当なものを選びなさい。' + c4('手のけが', '手助け', 'はくしゅ', 'あくしゅ'), 3, '下線部の説明', '②',
         [('文の流れ', '<p>母にあやまった → いつもほかの人に（　）をした → 「やさしいウサギ」と呼ばれる → <b class="r">手助け</b>。</p>')], ['hand（手）だけを見て決めない']),
        ('本文の内容と<b>一致しないもの</b>を1つ選びなさい。' + c4('Rolo listened carefully to his mother before he left home.', 'Rolo was smaller than his brothers.', 'A fox ran after Rolo in the big forest.', 'Rolo said sorry to his mother after he went home.', cols=1), 3, '一致しないもの', '①',
         [('1つずつ本文と比べる', ox([('①', '家を出る前に母の言うことをよく聞いた', '×', 'Rolo did not listen to her'), ('②', '兄弟より小さかった', '○', 'smaller than his brothers'), ('③', 'キツネに追いかけられた', '○', 'a hungry fox … ran after him'), ('④', '家に帰って母にあやまった', '○', 'said sorry to his mother')]))], ['not（～しなかった）を見落とさない']),
    ])

# ============================ 大問5 ============================
P5 = [
    ('The problem of food loss has become more serious in recent years. Food loss means food that can still be eaten but is thrown away. Bread, rice, and vegetables are (　㋐　) in garbage bags at shops, restaurants, and homes every day.',
     '食品ロスの問題は近年より深刻になっている。食品ロスとは、まだ食べられるのに捨てられる食べ物のことだ。パン、米、野菜が毎日、店やレストランや家庭のごみ袋の中で（㋐見つけられる）。'),
    ('In Japan, about half of the food loss comes from homes. One reason is that people buy too much food. It is (　㋑　) for people to buy food on sale and forget about it in the refrigerator. Shops also throw away food when the date on the package is getting close. A few years ago, some convenience stores ' + u('decided to stop throwing away', '㋒') + ' rice balls and started selling them at lower prices before the date.',
     '日本では、食品ロスの約半分が家庭から出ている。理由の一つは、人々が食べ物を買いすぎることだ。人々が安売りの食べ物を買って、冷蔵庫の中で忘れてしまうのは（㋑よくある）ことだ。店も、包装の日付が近づくと食べ物を捨てる。数年前、いくつかのコンビニは、おにぎりを㋒捨てるのをやめることにし、日付の前に安い値段で売りはじめた。'),
    (u('To reduce', '㋓') + ' food loss, we have to know where it comes from. Some cities are using apps that tell people about food that shops cannot sell. People can buy this food at a low price. Some schools also teach children how to use leftover food in cooking.',
     '食品ロスを㋓減らすために、私たちはそれがどこから出ているかを知らなければならない。いくつかの市は、店が売れない食べ物を人々に知らせるアプリを使っている。人々はその食べ物を安い値段で買える。子どもたちに残った食べ物を料理に使う方法を教えている学校もある。'),
    ('Some researchers say that by 2050 there will be (　A　) in the world than (　B　), so we will need more food. We can\'t waste food anymore. ' + u('We also (1 to　2 we　3 have　4 need　5 buy　6 only the food)', '㋔') + ' and eat it before it goes bad.',
     '2050年までに世界には（A もっと多くの人）が（B 今日）よりいることになり、もっと多くの食べ物が必要になると言う研究者もいる。私たちはもう食べ物をむだにできない。㋔また、私たちは必要な食べ物だけを買い、悪くなる前に食べなければならない。'),
]
N5 = [('food loss', '食品ロス'), ('on sale', '安売りの'), ('refrigerator', '冷蔵庫'), ('leftover', '残りものの'), ('waste', 'むだにする')]

D5 = mod(K, 5,
    SUB='本番 大問5（説明文：受け身の過去分詞・It is ～ for 人 to …・下線部の意味・不定詞の用法・A と B の組み合わせ・並べかえ・内容一致）と同じ型',
    BSUB='大問5 全7問。時間のめやす 12分',
    A=[
        ('問1', '受け身 be ＋ 過去分詞（found・seen・used）', [
            ('Many stars can be (　　) from this hill.' + c4('see', 'saw', 'seen', 'seeing', cols=2), 3),
            ('This room is (　　) for meetings.' + c4('use', 'used', 'using', 'to use', cols=2), 3)],
         [('③ seen', '<p>can be ＋ 過去分詞「～されることができる（見られる）」。</p>'), ('② used', '<p>is used「使われる」。</p>')],
         'be 動詞のあとで「～される」なら過去分詞'),
        ('問2', 'It is ～ for 人 to …「人が…するのは～だ」', [
            ('It is (　　) for me to get up at five. I always feel sleepy.' + c4('easy', 'difficult', 'fun', 'common', cols=2), 3),
            ('In Japan, it is (　　) for people to take off their shoes at home. Everyone does it.' + c4('common', 'strange', 'impossible', 'difficult', cols=2), 3)],
         [('② difficult', '<p>いつも眠い → 5時に起きるのは「むずかしい」。</p>'), ('① common', '<p>みんながする → 「ふつう・よくある」common。</p>')],
         'あとの文（いつも～・みんな～）が、空所の形容詞のヒント'),
        ('問3', 'decide to stop ～ing「～するのをやめることにする」', [
            ('My father <u>decided to stop smoking</u>. の意味は？' + c4('たばこを始めた', 'たばこをやめることにした', 'たばこを考えた', 'たばこを買った', cols=2), 3),
            ('The shop <u>stopped selling</u> plastic bags. の意味は？' + c4('レジ袋を売るのをやめた', 'レジ袋を売りはじめた', 'レジ袋を売るために止まった', 'レジ袋を買った', cols=2), 3)],
         [('②', '<p>decide to ～「～することに決める」＋ stop ～ing「～するのをやめる」。</p>'), ('①', '<p>stop ～ing ＝ ～するのをやめる。</p>')],
         'stop ～ing ＝ ～するのをやめる、start ～ing ＝ ～しはじめる'),
        ('問4', '不定詞の副詞的用法「～するために」', [
            ('<u>To win</u> the game, we practiced hard. と同じ用法は？' + c4('I want <u>to win</u>.', 'He went to Canada <u>to study</u> English.', 'I have a lot of things <u>to do</u>.', 'It is fun <u>to play</u> soccer.', cols=1), 3),
            ('She saved money <u>to buy</u> a guitar. と同じ用法は？' + c4('My dream is <u>to be</u> a singer.', 'Is there anything <u>to eat</u>?', 'I got up early <u>to make</u> lunch.', 'It is hard <u>to learn</u> Chinese.', cols=1), 3)],
         [('②', '<p>To win the game ＝「試合に勝つために」（目的）。② to study「勉強するために」。</p>'), ('③', '<p>to buy ＝「買うために」。③ to make「作るために」。</p>')],
         '文の最初の To ～, は「～するために」のことが多い。It is ～ to … は名詞的'),
        ('問5', '並べかえ（have to ＋ 動詞 ＋ 名詞 ＋ 主語 ＋ 動詞）', [
            ('「私たちは自分たちが使う水を大切にしなければならない」<br>We (1 save　2 have　3 use　4 the water　5 to　6 we).　3番目と5番目は？', 4),
            ('「あなたは自分が好きな本を読むべきだ」<br>You (1 read　2 like　3 should　4 the books　5 you).　3番目と5番目は？', 4)],
         [('3番目 1 save／5番目 6 we', '<p>We have(2) to(5) <b>save</b>(1) the water(4) <b>we</b>(6) use(3).</p>'), ('3番目 4 the books／5番目 2 like', '<p>You should(3) read(1) <b>the books</b>(4) you(5) <b>like</b>(2).</p>')],
         '「自分たちが使う水」＝ the water ＋ we use（名詞のうしろに〈主語 ＋ 動詞〉）'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P5), N5)],
    BPRE_ANS=[ptr(P5, N5)],
    B=[
        ('本文中の空欄（　㋐　）に入る最も適当なものを選びなさい。' + c4('find', 'finding', 'found', 'to find'), 3, '受け身', '③',
         [('are のあと', '<p>Bread, rice, and vegetables <b>are</b> ( ) in garbage bags「ごみ袋の中で<b>見つけられる</b>」→ 受け身 are <b class="r">found</b>。</p>')], ['パンが「見つける」のではない']),
        ('本文中の空欄（　㋑　）に入る最も適当なものを選びなさい。' + c4('common', 'difficult', 'impossible', 'necessary'), 3, 'It is ～ for 人 to …', '①',
         [('文の流れ', '<p>One reason is that people buy too much food.（買いすぎが理由の一つ）→ 安売りを買って忘れるのは「<b class="r">よくある</b>」こと。</p>')], ['② ④ だと「むずかしい・必要だ」で理由にならない']),
        ('下線部㋒が表す意味として最も適当なものを選びなさい。' + c4('捨てはじめた', '捨てるのをやめることにした', '捨てるかどうか考えた', '捨てる場所を決めた', cols=2), 3, '下線部の意味', '②',
         [('decided to stop ～ing', '<p>decide to ～「～することに決める」＋ stop throwing away「捨てるのをやめる」→ <b class="r">捨てるのをやめることにした</b>。そのあとに「安く売りはじめた」が続く。</p>')], ['stop to ～ と stop ～ing はちがう']),
        ('下線部㋓ To reduce と同じ用法の不定詞を含む文を選びなさい。' + c4('I need something <u>to write</u> with.', 'It is important <u>to sleep</u> well.', 'Her dream is <u>to be</u> a nurse.', 'He ran to the station <u>to catch</u> the last train.', cols=1), 3, '不定詞の用法', '④',
         [('㋓の用法', '<p><b>To reduce</b> food loss, we have to know …「食品ロスを<b>減らすために</b>」→ 副詞的用法（目的）。</p>'),
          ('同じ形', '<p>④ to catch「乗る<b>ために</b>」。①形容詞的 ②名詞的（It is ～ to …）③名詞的。</p>')], ['② It is important to ～ は「～すること」']),
        ('本文中の空欄（　A　）・（　B　）に入る語（句）の組み合わせとして最も適当なものを選びなさい。' + c4('A：more people ― B：today', 'A：fewer people ― B：today', 'A：more food ― B：people', 'A：less food ― B：today', cols=2), 3, 'A と B の組み合わせ', '①',
         [('あとの文', '<p>so we will need <b>more food</b>（だからもっと食べ物が必要になる）→ 理由は「今日より<b class="r">人がふえる</b>」→ more people than today。</p>')], ['② fewer（より少ない）だと食べ物はいらなくなる']),
        ('下線部㋔の（　　）内の語（句）を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。<br>「また、私たちは必要な食べ物だけを買い、悪くなる前に食べなければならない」' + c4('1－6', '5－2', '5－6', '6－4'), 4, '並べかえ（have to ～）', '②',
         [('英語の順に', '<p>We also <b>have</b>(3) <b>to</b>(1) <b>buy</b>(5) <b>only the food</b>(6) <b>we</b>(2) <b>need</b>(4) and eat it …</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">buy（5）</b>、5番目 <b class="r">we（2）</b> → 5－2。</p>')], ['「必要な食べ物」＝ the food we need（名詞のうしろに主語＋動詞）']),
        ('本文の内容と一致するものを選びなさい。' + c4('日本の食品ロスはすべて店から出ている。', 'コンビニはおにぎりを日付の前に高く売るようになった。', '売れない食べ物を知らせるアプリを使う市がある。', '学校では食べ物を捨てる方法を教えている。', cols=1), 3, '内容一致', '③',
         [('1つずつ本文と比べる', ox([('①', 'すべて店から', '×', 'about half … comes from homes'), ('②', '高く売る', '×', 'at lower prices（安く）'), ('③', 'アプリを使う市がある', '○', 'Some cities are using apps'), ('④', '捨てる方法を教える', '×', 'how to use leftover food（使う方法）')]))], ['日本語の選択肢も、本文の英語と1語ずつくらべる']),
    ])
