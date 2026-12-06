# -*- coding: utf-8 -*-
"""見本：東京成徳大深谷 2026年度 英語 大問1 類題プリント（長文読解・案内文つき）
python3 e2026_1.py out.pdf   （解答・解説は英語くわしい解説 r6 の部品 core.py を使う）"""
from rcommon import *

# ======================= 問題 =======================
TOP = ('<div class="rtop"><div><div class="t1">東京成徳大深谷 2026年度　英語　大問1</div><div class="t2">類題プリント　長文読解（案内文つき）</div></div>'
       '<table class="rec"><tr><th></th><th>A</th><th>B</th><th>C</th></tr><tr><th>1回目</th><td></td><td></td><td></td></tr><tr><th>2回目</th><td></td><td></td><td></td></tr></table></div>'
       '<div class="use">過去問の大問1を解き、くわしい解説を読んでから使おう。<b>A → B → C</b> の順に解き、答え合わせは最後の「解答・解説」で。Bは本番と同じ長さ・同じ8問です。</div>'
       '<div class="kb"><b class="h">この大問の型</b>　①熟語の前置詞（famous for など） ②下線部の理由は because のあと ③「だれが」は主語 ④案内の「してよい／いけない」 '
       '⑤年れいの条件で料金計算 ⑥⑦空所は案内のルールで決める ⑧何周年は「来年」に注意</div>')

A = (lv('A', 'A', '型の確認', '目標 8分')
     + qq('A1', '（　）に入る語を下から選びなさい。同じ語を何度使ってもよい。<span class="small">［ for ／ to ／ as ］</span><br>'
          '<span class="en">(a) Nagano is famous (　　) its apples.　(b) This song is known (　　) everyone in Japan.　(c) Mt. Fuji is known (　　) the highest mountain in Japan.</span>', False)
     + '<div style="display:flex;gap:3mm;margin:-1mm 0 1.6mm 3mm;font-size:10pt">(a) ＿＿＿＿　(b) ＿＿＿＿　(c) ＿＿＿＿</div>'
     + qq('A2', '次の料金表を見て、Ken（14歳）・父・妹（9歳）・弟（3歳）の4人の入場料の合計を答えなさい。'
          '<div class="notice" style="margin:1mm 0"><span class="en">Tickets: Adults (13 and older) 800 yen / Children (4 to 12) 400 yen / Children under 4: free</span></div>')
     + qq('A3', '2027年に、博物館のガイドが次のように言いました。（　）に入る語を選びなさい。<br>'
          '<span class="en">"Our museum opened in 1998. Next year we will celebrate our (　　) anniversary."</span>'
          + chs('ア 29th', 'イ 30th', 'ウ 31st', 'エ 40th'))
     + qq('A4', '図書館の案内を読んで、<b>してよいこと</b>を1つ選びなさい。<br>'
          '<span class="en">1 Food and drinks are not allowed. 2 You may use your phone in the lobby only. 3 Do not take magazines out of the library.</span>'
          + chs('ア ロビーで飲み物を飲む', 'イ ロビーでスマホを使う', 'ウ 閲覧室でスマホを使う', 'エ 雑誌を家に借りる')))

PASS = ('<div class="ex">'
 '<p>There is a beautiful lake called Midori Lake in Nagano. Since the swan park by the lake opened in 1976, it has been known ( ① ) its white swans. '
 'Every winter, about 2,000 swans fly to the lake from Russia. <u>These birds are special</u> because they travel more than 4,000 kilometers to come back to the same lake every year. '
 'The park has no cages, so visitors can watch the birds in their natural home.</p>'
 '<p>One Sunday in January 2025, a family from Australia visited the park. Jack Brown read about the park in a travel magazine, and he asked his wife Mia to go there with their two daughters, Lily, twelve, and Ruby, five. '
 'At the gate, they found a notice in English.</p>'
 '<div class="notice"><div class="nt">Midori Lake Swan Park　Rules</div>'
 '1 Stay behind the yellow line by the water.<br>'
 '2 Do not give bread or other food to the swans. You can buy special swan food at the shop and put it in the feeding box.<br>'
 '3 You can take pictures, but please do not use a flash.<br>'
 '4 Bicycles and pets are not allowed in the park.'
 '<table><tr><th>Tickets</th><th>1 to 9 people</th><th>Groups (10 people or more)</th></tr>'
 '<tr><td>Adults (16 and older)</td><td>600 yen</td><td>500 yen</td></tr>'
 '<tr><td>Children (6 to 15)</td><td>300 yen</td><td>250 yen</td></tr>'
 '<tr><td>Children under 6</td><td colspan="2" style="text-align:center">free</td></tr></table></div>'
 '<p>The family walked along the lake and saw hundreds of swans swimming together. They enjoyed ( ② ) for an hour. '
 'Ruby said, "I have some bread in my bag. Can I give it to the swans?" Jack answered, "( ③ )."</p>'
 '<p>Before they left, Lily found a poster in the shop. "Next year the park will have a special event to celebrate its ( ④ ) anniversary," she read.</p>'
 '<p>Through this trip, the family learned that the swans need a clean and quiet lake to come back every year. They promised to visit the park again next winter.</p>'
 '<div class="small" style="color:#555">〔注〕swan 白鳥　cage おり　notice 案内　feeding box えさ箱　flash （カメラの）フラッシュ</div></div>')

QB = (qq('(1)', '( ① ) に入る語を選びなさい。' + chs('ア for', 'イ to', 'ウ as', 'エ by'))
 + qq('(2)', '下線部 These birds are special の理由として正しいものを選びなさい。<br>ア 公園におりがなく、近くで自由に見られるから。　イ ロシアから毎年2,000羽もの白鳥が来るから。<br>ウ 4,000キロ以上を旅して、毎年同じ湖にもどってくるから。　エ 白い白鳥の中に灰色の白鳥がまじっているから。')
 + qq('(3)', '最初にこの公園のことを知って、行こうと言ったのはだれですか。' + chs('ア Jack', 'イ Mia', 'ウ Lily', 'エ Ruby'))
 + qq('(4)', '公園でしてよいことを1つ選びなさい。<br>ア 店で買った白鳥用のえさを、えさ箱に入れる。　イ フラッシュを使って白鳥の写真をとる。<br>ウ 黄色い線をこえて、水の近くで白鳥を見る。　エ 自転車で湖のまわりを回る。')
 + qq('(5)', 'ブラウンさん一家4人の入場料は全部でいくらでしたか。' + chs('ア 1,200円', 'イ 1,500円', 'ウ 1,800円', 'エ 2,100円'))
 + qq('(6)', '( ② ) に入るものを選びなさい。' + chs('<span class="en">ア feeding the swans with bread</span>', '<span class="en">イ watching the swans</span>') + chs('<span class="en">ウ riding bicycles around the lake</span>', '<span class="en">エ swimming with the swans</span>'))
 + qq('(7)', '( ③ ) に入るものを選びなさい。' + chs('<span class="en">ア Sure, they love bread</span>', '<span class="en">イ No, you can\'t. Let\'s buy swan food at the shop</span>') + chs('<span class="en">ウ Yes, give them all of it</span>', '<span class="en">エ No, I have already given them some</span>'))
 + qq('(8)', '( ④ ) に入るものを選びなさい。' + chs('ア 49th', 'イ 50th', 'ウ 51st', 'エ 60th')))

B = lv('B', 'B', '本番と同じ形', '目標 15分（本番の大問1と同じ長さ・同じ8問）') + PASS + QB

C = (lv('C', 'C', 'ちょっと上', '目標 6分') +
     qq('C1', 'Bの案内を使って答えなさい。中学2年生（14歳）30人と先生（大人）2人がいっしょにこの公園に行くと、入場料は全部でいくらですか。')
     + qq('C2', 'Bの本文を読んで、次の質問に<b>英語</b>で答えなさい。<br><span class="en">What did the Brown family learn through the trip?</span>', False)
     + '<div style="border-bottom:1pt solid #333;height:9mm;margin:0 3mm 1mm"></div><div style="border-bottom:1pt solid #333;height:9mm;margin:0 3mm 2mm"></div>')

# ======================= 解答・解説 =======================
ANS_A = ('<div class="ansh">解答・解説（全部解いてから見よう）</div>'
 + ak('A1', '(a) for　(b) to　(c) as', 'be famous for ～ ＝「～で有名だ」。be known <b>to</b> ～ ＝「（人）に知られている」、be known <b>as</b> ～ ＝「～として知られている」、be known <b>for</b> ～ ＝「～で知られている」。<b>後ろが「人」なら to、「何者か」なら as、「理由・特ちょう」なら for。</b>')
 + ak('A2', '2,000円', 'Ken は14歳 → 13 and older なので<b>大人 800円</b>。父 800円。妹9歳 → 4 to 12 なので 400円。弟3歳 → under 4 なので 0円。<br>800 ＋ 800 ＋ 400 ＋ 0 ＝ <b>2,000円</b>　<span class="r">まちがえやすい：</span>Ken を子どもにしない。')
 + ak('A3', 'イ　30th', '話しているのは2027年。Next year ＝ <b>2028年</b>。2028 − 1998 ＝ 30 → 30th。<span class="r">まちがえやすい：</span>2027 − 1998 ＝ 29 で止めない。')
 + ak('A4', 'イ', '1 飲食は<b>だめ</b>（not allowed）。2 スマホは<b>ロビーでだけ</b>使ってよい（may ～ only）。3 雑誌は持ち出さない。→ してよいのはイだけ。'))

ASKB = asklist([(1, "( ① ) known（　）its white swans", "known とセットの前置詞"), (2, "These birds are special の理由", "下線部のすぐ後ろの because"),
    (3, "最初に知って、行こうと言ったのはだれ", "read about（読んだ）と asked（たのんだ）の主語"), (4, "公園でしてよいこと", "Rules 1〜4 の You can"),
    (5, "一家4人の入場料", "4人の年れい ＋ 料金表"), (6, "( ② ) 楽しんだこと", "Rules でしてよいこと"),
    (7, "( ③ ) Can I give it to the swans? への答え", "Rules 2（えさ）"), (8, "( ④ ) 何周年", "1976年・2025年・Next year")])
WB = words([("be known for ～", "ノウン", "～で知られている"), ("swan", "スワン", "白鳥"), ("travel", "トラヴェル", "旅をする"), ("kilometer", "キロミター", "キロメートル"),
    ("cage", "ケイジ", "おり"), ("natural", "ナチュラル", "自然の"), ("magazine", "マガズィーン", "雑誌"), ("notice", "ノウティス", "案内・お知らせ"),
    ("behind ～", "ビハインド", "～のうしろに"), ("allow", "アラウ", "許す"), ("celebrate", "セレブレイト", "祝う"), ("anniversary", "アニヴァーサリィ", "～周年記念"),
    ("promise", "プロミス", "約束する"), ("quiet", "クワイエット", "静かな")])
PB = passage("本文（みどり湖スワンパーク）",
 para("第1段落：白鳥で知られる公園") +
 sl("There is a beautiful lake / called Midori Lake / in Nagano.", "美しい湖があります / みどり湖と呼ばれる / 長野に。") +
 sl("[[8:Since the swan park by the lake opened in 1976]], / it has been [[1:known ( ① ) its white swans]].", "湖のそばのスワンパークが1976年に開いてから / 白い白鳥（で）知られています。") +
 sl("Every winter, / about 2,000 swans fly to the lake / from Russia.", "毎年冬に / 約2,000羽の白鳥が湖に飛んできます / ロシアから。") +
 sl("<u>These birds are special</u> / [[2:because they travel more than 4,000 kilometers]] / [[2:to come back to the same lake every year]].", "これらの鳥は特別です / なぜなら4,000キロ以上旅をするからです / 毎年同じ湖にもどってくるために。") +
 sl("The park has no cages, / so visitors can watch the birds / in their natural home.", "公園にはおりがありません / だから客は鳥を見られます / 自然のすみかで。") +
 para("第2段落：オーストラリアから来たブラウン一家") +
 sl("One Sunday in [[8:January 2025]], / a family from Australia / visited the park.", "2025年1月のある日曜日、 / オーストラリアから来た家族が / 公園を訪れました。") +
 sl("[[3:Jack Brown read about the park]] / in a travel magazine, / [[3:and he asked]] his wife Mia / to go there / with their two daughters, / [[5:Lily, twelve, and Ruby, five]].",
    "ジャック・ブラウンは公園のことを読み / 旅行雑誌で / そして妻のミアにたのみました / そこに行こうと / 2人の娘といっしょに / 12歳のリリーと5歳のルビー。") +
 sl("At the gate, / they found a notice in English.", "入り口で / 英語の案内を見つけました。") +
 mk('<table class="ox" style="margin:0.8mm 0 1mm"><tr><th colspan="2">Rules（きまり）</th></tr>'
    '<tr><td class="sym">1</td><td><span class="en">Stay behind the yellow line by the water.</span><br><span class="small">水辺の黄色い線のうしろにいる。</span></td></tr>'
    '<tr><td class="sym">2</td><td><span class="en">[[7:Do not give bread or other food to the swans.]] [[4:You can buy special swan food at the shop and put it in the feeding box.]]</span><br><span class="small">白鳥にパンや食べ物をあげない。<b>店で白鳥用のえさを買って、えさ箱に入れることはできる</b>。</span></td></tr>'
    '<tr><td class="sym">3</td><td><span class="en">[[6:You can take pictures]], but please do not use a flash.</span><br><span class="small">写真はとれるが、フラッシュは使わない。</span></td></tr>'
    '<tr><td class="sym">4</td><td><span class="en">Bicycles and pets are not allowed in the park.</span><br><span class="small">自転車とペットは公園に入れない。</span></td></tr></table>'
    '<table class="ox" style="margin:0.4mm 0 1mm"><tr><th>Tickets</th><th>1〜9人</th><th>団体（10人以上）</th></tr>'
    '<tr><td>[[5:Adults (16 and older)]]　大人（16歳以上）</td><td>[[5:600 yen]]</td><td>500 yen</td></tr>'
    '<tr><td>[[5:Children (6 to 15)]]　子ども（6〜15歳）</td><td>[[5:300 yen]]</td><td>250 yen</td></tr>'
    '<tr><td>[[5:Children under 6]]　6歳未満</td><td colspan="2">[[5:free（無料）]]</td></tr></table>') +
 para("第3段落：白鳥を見て楽しむ") +
 sl("The family walked along the lake / and [[6:saw hundreds of swans swimming together]].", "一家は湖にそって歩き / 何百羽もの白鳥がいっしょに泳いでいるのを見ました。") +
 sl("They enjoyed [[6:( ② )]] / for an hour.", "彼らは（②）を楽しみました / 1時間。") +
 sl("Ruby said, / \"I have some bread in my bag. / [[7:Can I give it to the swans?]]\"", "ルビーは言いました / 「かばんにパンがあるの。 / 白鳥にあげてもいい？」") +
 sl("Jack answered, / \"[[7:( ③ )]].\"", "ジャックは答えました / 「（③）」") +
 para("第4段落：ポスター") +
 sl("Before they left, / Lily found a poster in the shop.", "帰る前に / リリーは店でポスターを見つけました。") +
 sl("\"[[8:Next year]] the park will have a special event / to celebrate its [[8:( ④ ) anniversary]],\" / she read.", "「来年、公園は特別なイベントを開きます / （④）周年を祝うために」と / 彼女は読みました。") +
 para("第5段落：学んだこと") +
 sl("Through this trip, / the family learned / that the swans need a clean and quiet lake / to come back every year.", "この旅を通して / 一家は学びました / 白鳥にはきれいで静かな湖が必要だと / 毎年もどってくるために。") +
 sl("They promised / to visit the park again / next winter.", "彼らは約束しました / また公園に来ることを / 次の冬に。"))

def card(n, ttl, ask, lk, a, oxr, ms, extra=''):
    return qcard(n, f"({n})", "", ttl, askline(ask) + lk + extra + ans(a) + (ox(oxr) if oxr else '') + miss(ms))

QS = [
 card(1, "( ① ) known とセットの前置詞", "known のあとに「何で知られているか（特ちょう）」が来るときの前置詞。",
      link(1, [("known ( ① ) its white swans", "白い白鳥（で）知られている", "be known for ～", "～で知られている")]), "ア　for",
      [("ア", "for　～で（特ちょう）", "○", "○", "be known for ～"), ("イ", "to　（人）に", "×", "be known to 人", "後ろが人のとき"), ("ウ", "as　～として", "×", "be known as ～", "後ろが「何者か」のとき"), ("エ", "by　～によって", "×", "ない", "")],
      "known を見て受け身の by を選ばない。後ろが「特ちょう」なら for。"),
 card(2, "下線部の理由は because のあと", "白鳥が特別な理由。下線部のすぐ後ろの because を読む。",
      link(2, [("特別な理由", "なぜ special？", "because they travel more than 4,000 kilometers to come back to the same lake every year", "4,000キロ以上旅をして毎年同じ湖にもどってくるから")]), "ウ",
      [("ア", "おりがない", "×", "一部", "本文にあるが、special の理由ではない"), ("イ", "2,000羽も来る", "×", "一部", "数の話。because のあとではない"), ("ウ", "4,000キロ旅して同じ湖に", "○", "○", "because they travel …"), ("エ", "灰色の白鳥がまじる", "×", "ない", "本文に出てこない")],
      "本文にある内容（ア・イ）でも、「理由」として書かれていなければ×。because のあとだけを見る。"),
 card(3, "「だれが」は動詞の主語", "公園のことを<b>読んで知り</b>、行こうと<b>たのんだ</b>人。",
      link(3, [("知って、行こうと言った", "だれ？", "Jack Brown read about the park … and he asked his wife Mia", "ジャックが読んで、妻のミアにたのんだ")]), "ア　Jack",
      [("ア", "Jack（父）", "○", "○", "Jack Brown read … he asked"), ("イ", "Mia（母）", "×", "人", "asked his wife Mia ＝ たのまれた人"), ("ウ", "Lily（12歳）", "×", "人", "連れて行かれた娘"), ("エ", "Ruby（5歳）", "×", "人", "連れて行かれた娘")],
      "asked のすぐ後ろの Mia を選ばない。ask 人 to ～ ＝「人に～するようたのむ」。"),
 card(4, "Rules を「よい」と「だめ」に分ける", "公園で<b>してよいこと</b>。You can ～ の文をさがす。",
      link(4, [("してよいこと", "", "You can buy special swan food at the shop and put it in the feeding box.", "店で白鳥用のえさを買い、えさ箱に入れられる")]), "ア",
      [("ア", "白鳥用のえさをえさ箱に", "○", "○", "Rules 2 You can buy … put it in the feeding box"), ("イ", "フラッシュで写真", "×", "逆", "Rules 3 do not use a flash"), ("ウ", "黄色い線をこえる", "×", "逆", "Rules 1 Stay behind the yellow line"), ("エ", "自転車で回る", "×", "逆", "Rules 4 Bicycles … not allowed")],
      "「えさ」と聞いて全部だめと思わない。パンはだめ、<b>白鳥用のえさをえさ箱に</b>ならよい。"),
 card(5, "年れいの条件で1人ずつ料金を決める", "4人それぞれの料金を、料金表の<b>年れいの条件</b>で決めて合計。",
      link(5, [("一家4人", "だれが何歳？", "Jack … his wife Mia … Lily, twelve, and Ruby, five", "大人2人・12歳・5歳"), ("料金の条件", "", "Adults (16 and older) / Children (6 to 15) / under 6 free", "16歳以上／6〜15歳／6歳未満は無料")]), "イ　1,500円",
      [("ア", "1,200円", "×", "子どもを数えていない", "600 ＋ 600 だけ"), ("イ", "1,500円", "○", "○", "600 ＋ 600 ＋ 300 ＋ 0"), ("ウ", "1,800円", "×", "ルビーを数えた", "5歳は6歳未満で無料"), ("エ", "2,100円", "×", "リリーを大人にした", "12歳は6〜15歳")],
      "ルビー（5歳）を300円にしない。under 6 ＝ 6歳未満 → 無料。",
      steps(["4人なので団体（10人以上）ではなく<b>1〜9人</b>の料金。", "ジャック 600円、ミア 600円、リリー（12歳）300円、ルビー（5歳）0円。", "600 ＋ 600 ＋ 300 ＋ 0 ＝ <b>1,500円</b>"], cap="計算のしかた")),
 card(6, "( ② ) 楽しんだことは Rules で決める", "一家が1時間楽しんだこと。公園では Rules でしてよいことしかできない。",
      link(6, [("They enjoyed ( ② )", "（②）を楽しんだ", "saw hundreds of swans swimming together", "何百羽もの白鳥が泳ぐのを見た")]), "イ　watching the swans",
      [("ア", "パンで白鳥にえさやり", "×", "逆", "Rules 2 Do not give bread"), ("イ", "白鳥を見ること", "○", "○", "saw hundreds of swans …"), ("ウ", "自転車で湖を回る", "×", "逆", "Rules 4"), ("エ", "白鳥と泳ぐ", "×", "逆", "Rules 1 Stay behind the yellow line")],
      "直前の saw（見た）が一番のヒント。Rules に反するものは消す。"),
 card(7, "( ③ ) Can I ～? への答えを Rules で決める", "「パンを白鳥にあげてもいい？」へのお父さんの答え。",
      link(7, [("Can I give it to the swans?", "パンをあげてもいい？", "Do not give bread or other food to the swans.", "白鳥にパンをあげない（Rules 2）")]), "イ",
      [("ア", "いいよ、パンが大好きだから", "×", "逆", "Rules 2 で禁止"), ("イ", "だめ。店で白鳥のえさを買おう", "○", "○", "Rules 2 の前半と後半の両方に合う"), ("ウ", "うん、全部あげて", "×", "逆", "Rules 2 で禁止"), ("エ", "いや、もうあげたよ", "×", "逆", "あげたことになり Rules に反する")],
      "No で始まればよい、とエを選ばない。エは「もうあげた」＝ルール違反。"),
 card(8, "( ④ ) 何周年は「来年」を足す", "開園からイベントの年までが何年か。",
      link(8, [("開園した年", "", "opened in 1976", "1976年"), ("今の年", "", "January 2025", "2025年"), ("イベントの年", "", "Next year", "来年 ＝ 2026年")]), "イ　50th",
      [("ア", "49周年", "×", "今の年で計算", "2025 − 1976 ＝ 49"), ("イ", "50周年", "○", "○", "2026 − 1976 ＝ 50"), ("ウ", "51周年", "×", "計算が合わない", ""), ("エ", "60周年", "×", "計算が合わない", "")],
      "2025 − 1976 ＝ 49 で止めない。Next year なので 2026年で計算する。"),
]

ANS_C = (ak('C1', '8,500円', '32人 → <b>10人以上なので団体料金</b>。14歳は 6 to 15 → 子ども 250円、先生は大人 500円。<br>250 × 30 ＝ 7,500　　500 × 2 ＝ 1,000　　7,500 ＋ 1,000 ＝ <b>8,500円</b><br><span class="r">まちがえやすい：</span>1〜9人の料金（300円・600円）で計算すると 10,200円になる。人数の条件も必ず見る。')
 + ak('C2', 'They learned that the swans need a clean and quiet lake.', '質問は What did … learn（何を学んだか）。第5段落 the family learned that ～ の that 以下をそのまま使い、主語を They にする。<br>'
      '<span class="r">まちがえやすい：</span>the family → They に、learned はそのまま過去形で書く。（to come back every year をつけてもよい）'))

if __name__ == '__main__':
  body = TOP + A + '<div class="newpage"></div>' + B + C + '<div class="newpage"></div>' + ANS_A + '<div class="newpage"></div>' + ASKB + WB + PB + ''.join(QS) + ANS_C
  render(body, sys.argv[1], "東京成徳大深谷 2026年度 英語 大問1 類題プリント")
