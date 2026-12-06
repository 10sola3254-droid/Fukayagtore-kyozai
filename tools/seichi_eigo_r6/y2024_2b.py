# -*- coding: utf-8 -*-
# 2024年度 正智深谷 第2回 英語　大問F〜H（長文）
from sg import *

# ---------------- 大問F 太平洋ゴミベルト ----------------
F_PASS = passage("本文（太平洋ゴミベルト）",
 para("第1段落：太平洋ゴミベルトとは") +
 sl("<u>The Great Pacific Garbage Patch</u> / is a collection of trash / [[1:in the North Pacific Ocean.]]", "太平洋ゴミベルトは / ゴミが集まったものだ / 北太平洋の。") +
 sl("It is formed by garbage from underwater / [[1:picked up by the ocean current and wind.]]", "それは海中からのゴミでできている / 海流と風に運ばれた。") +
 sl("[[1:The garbage gathers almost directly]] / [[1:in the center of the ocean.]]", "ゴミはほぼ直接集まる / 海の中心に。") +
 sl("[[1:There are garbage patches like this]] / [[1:in various parts of the world,]] / [[1:but the Great Pacific Garbage Patch is the largest.]]", "このようなゴミベルトがある / 世界のいろいろな所に、 / でも太平洋ゴミベルトが一番大きい。") +
 sl("[[1:It is about four times the size of Japan.]]", "それは日本の約4倍の大きさだ。") +
 para("第2段落：ゴミの中身") +
 sl("According to <u>Scientific Reports</u>, / [[2:about 50% of the 80,000 tons of garbage]] / [[2:is fishing nets and other equipment.]]", "サイエンティフィック・リポーツによると、 / 8万トンのゴミの約50％は / 漁網やほかの道具だ。") +
 sl("[[2:The rest is a huge mass of plastic]] / [[2:measuring 5 cm or more.]]", "残りは大量のプラスチックだ / 5cm以上の大きさの。") +
 sl("[[2:The fishing equipment is believed to come]] / [[2:from sunken boats and tsunamis.]]", "漁の道具は来たと考えられている / 沈んだ船や津波から。") +
 sl("In fact, / [[2:some garbage from the tsunami / that hit Japan in 2011]] / has been found in the Great Pacific Garbage Patch.", "実際、 / 津波のゴミの一部が / 2011年に日本をおそった / 太平洋ゴミベルトで見つかっている。") +
 sl("[[2:The majority of the plastic garbage]] / [[2:is plastic bottles and other items]] / [[2:thrown away on beaches and in rivers.]]", "プラスチックゴミの大部分は / ペットボトルやほかの物だ / 海岸や川に捨てられた。") +
 para("第3段落：プラスチックの害") +
 sl("Of <u>all the garbage in the ocean</u>, / plastic is especially harmful / to living things.", "海のすべてのゴミの中で、 / プラスチックは特に有害だ / 生き物にとって。") +
 sl("[[3:If plastic enters the body of a seabird,]] / [[3:it will damage the bird's stomach]] / [[3:and other inner parts.]]", "プラスチックが海鳥の体に入ると、 / 鳥の胃を傷つける / そしてほかの内臓を。") +
 sl("One study found / that in 1960 / about 5% of seabirds had plastic / in their bodies, / but today that number is about 90%.", "ある研究でわかった / 1960年には / 海鳥の約5％がプラスチックを持っていた / 体の中に、 / でも今その数は約90％だと。") +
 sl("And by 2050, / almost 100% of seabirds / will have plastic in their bodies.", "そして2050年までに、 / ほぼ100％の海鳥が / 体にプラスチックを持つだろう。") +
 sl("There are also large amounts of invisible trash / in the ocean / — <u>microplastics</u>.", "また大量の見えないゴミもある / 海には / — マイクロプラスチックだ。") +
 sl("[[4:These are plastics / that have been broken down / to even smaller sizes / by waves and sunlight.]]", "これはプラスチックだ / くだかれた / さらに小さく / 波や日光によって。") +
 sl("Regardless of the size, / [[4:the properties of plastic will not change]] / [[4:even after hundreds of years.]]", "大きさに関係なく、 / プラスチックの性質は変わらない / 何百年たっても。") +
 sl("[[4:Not only is plastic dangerous by itself,]] / [[4:but it also absorbs mercury]] / [[4:and other harmful substances.]]", "プラスチックはそれ自体が危険なだけでなく、 / 水銀も吸収する / そしてほかの有害な物質も。") +
 sl("[[4:Ocean animals that take in microplastics]] / [[4:may have harmful effects]] / [[4:on humans and other parts of the ecosystem.]]", "マイクロプラスチックを取りこんだ海の動物は / 有害な影響をあたえるかもしれない / 人間や生態系のほかの部分に。") +
 para("第4段落：私たちにできること") +
 sl("[[6:Environmental organizations are now making efforts]] / [[6:to clean up fishing equipment and large pieces of plastic.]]", "環境団体は今努力している / 漁の道具や大きなプラスチックを片づけるために。") +
 sl("However, / <u>it is almost impossible / to clean up the microplastics in the water</u>.", "しかし、 / ほとんど不可能だ / 水中のマイクロプラスチックを片づけるのは。") +
 sl("[[5:Microplastics are so small]] / [[5:that if you try to remove them,]] / [[5:you will also remove the plankton.]]", "マイクロプラスチックはとても小さいので / 取り除こうとすると、 / プランクトンも取り除いてしまう。") +
 sl("[[6:The worldwide volume of plastic production]] / [[6:has nearly quadrupled]] / in the last twenty years / and will continue to grow / at the same rate.", "世界のプラスチックの生産量は / ほぼ4倍になった / この20年で / そして増え続けるだろう / 同じ割合で。") +
 sl("Therefore, / experts think / that there will be more and more garbage / in the ocean.", "だから、 / 専門家は考えている / ゴミはますます増えると / 海の中で。") +
 sl("What we should do is simple.", "私たちがすべきことは簡単だ。") +
 sl("We should continue to clean up the large garbage / [[6:and never throw trash into the ocean or rivers.]]", "大きなゴミを片づけ続け / 海や川に決してゴミを捨てないことだ。") +
 sl("[[6:And we must try to consume as few things as possible]] / [[6:so we do not produce garbage.]]", "そしてできるだけ物を使わないようにしなければならない / ゴミを出さないように。") +
 note("〔注〕garbage・trash ゴミ／current 海流／equipment 道具／sunken 沈んだ／harmful 有害な／invisible 目に見えない／property 性質／absorb 吸収する／mercury 水銀／substance 物質／ecosystem 生態系／quadruple 4倍になる／consume 消費する"))

F = Dai("F", "長文読解（説明文：海のゴミ）",
 asklist([(1, "下線部(ア) 太平洋ゴミベルト：当てはまらないもの", "directly（直接）"),
          (2, "下線部(イ) レポートの内容：当てはまらないもの", "プラスチックゴミの大半は？"),
          (3, "下線部(ウ) 海のゴミの説明", "海鳥・5％・90％・100％"),
          (4, "下線部(エ) マイクロプラスチック：当てはまらないもの", "性質は変わる？"),
          (5, "下線部(オ) 片づけが不可能な理由", "so 〜 that …"),
          (6, "本文に合うもの", "最後の段落")]) +
 words([("garbage / trash", "ガーベジ / トラッシュ", "ゴミ"), ("collection", "コレクション", "集まり"), ("ocean current", "カレント", "海流"),
        ("gather", "ギャザ", "集まる"), ("directly", "ディレクトリ", "直接に"), ("according to ～", "アコーディング", "～によると"),
        ("equipment", "イクウィップメント", "道具"), ("majority", "マジョリティ", "大部分"), ("harmful", "ハームフル", "有害な"),
        ("damage", "ダメッジ", "傷つける"), ("invisible", "インヴィズィブル", "目に見えない"), ("property", "プロパティ", "性質"),
        ("absorb", "アブゾーブ", "吸収する"), ("organization", "オーガニゼイション", "団体"), ("remove", "リムーヴ", "取り除く"),
        ("production", "プロダクション", "生産"), ("expert", "エクスパート", "専門家"), ("consume", "コンシューム", "消費する")]) + F_PASS,
 [
 R(1, "太平洋ゴミベルト：当てはまらないもの",
   "下線部(ア)「太平洋ゴミベルト」の説明として<b>当てはまらないもの</b>を選びなさい。" + CH("① 北太平洋の海流や風によってゴミが集まった地帯である", "② 太平洋の中心に間接的にゴミが集まった地帯である", "③ 世界のあちこちに似たようなゴミが集まった地帯がある", "④ 世界で最も大きく日本の約4倍の面積のゴミ地帯である"),
   "本文と<b>合わない</b>もの。第1段落を1文ずつ照らす。",
   link(1, [("間接的に集まった", "選択肢②", "The garbage gathers almost directly in the center of the ocean.", "ゴミはほぼ<b>直接</b>海の中心に集まる", "⇔", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "海流や風で集まった", "○", "○", "picked up by the ocean current and wind"),
          ("②", "中心に<b>間接的に</b>集まった", "×", "逆", "almost directly（ほぼ直接）"),
          ("③", "世界のあちこちに似た地帯", "○", "○", "in various parts of the world"),
          ("④", "最大・日本の約4倍", "○", "○", "the largest・four times the size of Japan")],
   "directly（直接）⇔ indirectly（間接）。<b>1語のちがい</b>を見のがさない。", pick="②"),
 R(2, "レポートの内容：当てはまらないもの",
   "下線部(イ)「サイエンティフィック・リポーツ」の内容として<b>当てはまらないもの</b>を選びなさい。" + CH("① ゴミの総量のうち、約50%は漁業用の網や道具で残りは5cm以上のプラスチックである", "② ゴミの中には沈没した船や2011年に日本を襲った津波に由来する漁業用の道具も含まれる", "③ ゴミの大半はお店で配布されるプラスチック製のレジ袋や、家庭用の大きなゴミ袋である", "④ プラスチックゴミの大半は、ペットボトルや海や川で捨てられたプラスチックゴミである"),
   "本文と<b>合わない</b>もの。第2段落。",
   link(2, [("大半はレジ袋・ゴミ袋", "選択肢③", "The majority of the plastic garbage is plastic bottles and other items thrown away on beaches and in rivers.", "プラスチックゴミの大部分は、ペットボトルや海岸・川に捨てられた物", "⇔", "選択肢の言葉", "本文の言葉")]),
   "③", [("①", "約50%が漁網・道具、残りは5cm以上のプラ", "○", "○", "about 50% … The rest …"),
          ("②", "沈没船・2011年の津波から", "○", "○", "sunken boats and tsunamis"),
          ("③", "大半はレジ袋・ゴミ袋", "×", "ない", "レジ袋・ゴミ袋の話はない"),
          ("④", "大半はペットボトルや捨てられたプラ", "○", "○", "plastic bottles … thrown away")],
   "④と③はどちらも「大半は〜」。本文の物（ペットボトル）と合うのは④だけ。", pick="③"),
 R(3, "海のゴミの説明",
   "下線部(ウ)「海のゴミ」の説明として最も適切なものを選びなさい。" + CH("① プラスチックは、生き物、特に水鳥の体内に入ったとしてもあまり害にならない", "② プラスチックが水鳥の体内に入ると、胃や他の内臓に損害を与える可能性がある", "③ 1960年の研究によると、水鳥の約90%の体内にプラスチックが残っていた", "④ 現在、ほぼ100%、水鳥の体内にはプラスチックが蓄積していることが分かった"),
   "第3段落と合うもの。数字と年をセットで確かめる。",
   link(3, [("胃や内臓に損害", "選択肢②", "If plastic enters the body of a seabird, it will damage the bird's stomach and other inner parts.", "海鳥の体に入ると、胃やほかの内臓を傷つける", "＝", "選択肢の言葉", "本文の言葉")]) +
   tbl(["年", "体にプラスチックがある海鳥"], [["1960年", "約5%"], ["今", "約90%"], ["2050年（予想）", "ほぼ100%"]]),
   "②", [("①", "あまり害にならない", "×", "逆", "especially harmful（特に有害）"),
          ("②", "胃や内臓に損害", "○", "○", "damage the bird's stomach"),
          ("③", "1960年に約90%", "×", "時", "1960年は5%。90%は今"),
          ("④", "現在ほぼ100%", "×", "時", "100%は2050年の予想")],
   "数字の問題は<b>表にする</b>と、年と数字の取りちがえが防げる。"),
 R(4, "マイクロプラスチック：当てはまらないもの",
   "下線部(エ)「マイクロプラスチック」の説明として<b>当てはまらないもの</b>を選びなさい。" + CH("① 目に見えない程で、波や日光によってより小さくなったものである", "② 特性として、何百年か後に少しずつ変化していくものである", "③ 危険であるだけでなく、水銀や他の有害物質を吸収するものである", "④ 海の生物が吸収して、人間や生態系に悪影響を与える可能性がある"),
   "本文と<b>合わない</b>もの。",
   link(4, [("何百年か後に変化していく", "選択肢②", "the properties of plastic will not change even after hundreds of years", "プラスチックの性質は何百年たっても<b>変わらない</b>", "⇔", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "波や日光で小さくなった", "○", "○", "broken down … by waves and sunlight"),
          ("②", "何百年後に変化する", "×", "逆", "will not change"),
          ("③", "水銀などを吸収", "○", "○", "absorbs mercury"),
          ("④", "人間や生態系に悪影響", "○", "○", "harmful effects on humans")],
   "not（〜ない）を落とすと意味が逆になる。<b>否定の語</b>に印をつけて読む。", pick="②"),
 R(5, "片づけが不可能な理由",
   "下線部(オ)「水中のマイクロプラスチックを片づけるのはほぼ不可能である」の理由として最も適切なものを選びなさい。" + CH("① プラスチックの国内生産量がますます増え、除去しきれない可能性があるから", "② もっと他にできることがたくさんあると専門家たちが指摘する可能性があるから", "③ 経済的発展のためにゴミは仕方ないものであり、減らせない可能性があるから", "④ あまりに小さいので、水中のプランクトンごと除去してしまう可能性があるから"),
   "片づけが不可能な理由。すぐ後ろの文。",
   link(5, [("理由", "", "Microplastics are so small that if you try to remove them, you will also remove the plankton.", "とても小さいので、取り除こうとするとプランクトンも取り除いてしまう", "＝", "問題の言葉", "次の文")]),
   "④", [("①", "国内生産量が増える", "×", "一部", "本文は<b>世界</b>の生産量。理由でもない"),
          ("②", "ほかにできることがある", "×", "ない", ""),
          ("③", "経済発展のため仕方ない", "×", "ない", ""),
          ("④", "小さすぎてプランクトンごと取ってしまう", "○", "○", "so small that … remove the plankton")],
   bub_="so 〜 that … ＝「とても〜<b>なので</b>…」。理由の合図。"),
 R(6, "本文に合うもの",
   "本文の内容に合うものとして最も適切なものを選びなさい。" + CH("① 様々な環境団体がゴミ問題に取り組んでおり、一定の成果を残している", "② 我々はゴミを海や川に捨てず、ゴミを出さないように努力すべきである", "③ 世界的な努力もむなしく、ゴミの量は年々増え続ける傾向にあるようだ", "④ 各国々がゴミの分別をしっかりと行い、資源の有効活用をすべきである"),
   "本文と合うもの。最後の段落。",
   link(6, [("ゴミを捨てず、出さないように", "選択肢②", "never throw trash into the ocean or rivers … consume as few things as possible so we do not produce garbage", "海や川に捨てない／ゴミを出さないよう物を使わない", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "環境団体が成果を残している", "×", "ない", "努力している（making efforts）だけ"),
          ("②", "捨てず、出さないよう努力", "○", "○", "What we should do is simple."),
          ("③", "努力もむなしく増え続ける", "×", "一部", "増えるのは生産量。「むなしく」はない"),
          ("④", "分別・資源の有効活用", "×", "ない", "")],
   "①の「成果を残している」、③の「努力もむなしく」のように、本文に<b>ない言葉が足されている</b>ものは×。"),
 ])

# ---------------- 大問G 地下鉄のヒーロー ----------------
G_PASS = passage("本文（地下鉄のヒーロー）",
 para("場面1：ふつうの午後") +
 sl("It was a normal January afternoon / in New York / for Wesley Autry.", "1月のふつうの午後だった / ニューヨークの / ウェズリー・オートリーにとって。") +
 sl("Wesley had just picked up / his two daughters, aged 4 and 6, / and was taking them home / before heading to work himself.", "ウェズリーはちょうど迎えに行ったところだった / 4歳と6歳の2人の娘を、 / そして家に連れて帰るところだった / 自分が仕事に向かう前に。") +
 para("場面2：線路に落ちた学生") +
 sl("<u>As the three of them waited / for the subway train to arrive</u>, / [[1:a young college student / standing near the tracks / suddenly began to shake,]] / [[1:then he fell to the floor.]]", "3人が待っていると / 地下鉄の電車が来るのを、 / 若い大学生が / 線路の近くに立っていた / 突然ふるえだし、 / それから床に倒れた。") +
 sl("[[1:Wesley and two other women / tried to help the young man,]] / but after a few moments / the student seemed to recover.", "ウェズリーとほかの2人の女性が / その若者を助けようとした、 / でも少しすると / 学生は回復したようだった。") +
 sl("[[1:Shakily, he stood up, / then suddenly fell over backward]] / — right onto the train tracks.", "よろよろと彼は立ち上がり、 / それから突然うしろに倒れた / — まさに線路の上に。") +
 para("場面3：ウェズリーの行動") +
 sl("Knowing the train was coming soon, / <u>Wesley acted quickly</u>.", "電車がすぐ来るとわかって、 / ウェズリーはすばやく行動した。") +
 sl("[[2:He asked one of the women / to watch his daughters, / and jumped down onto the tracks.]]", "彼は女性の1人に頼んで / 娘たちを見ていてもらい、 / 線路に飛び降りた。") +
 sl("[[2:Wesley had hoped to lift the student / back onto the platform,]] / but the man was confused and weak.", "ウェズリーは学生を持ち上げたかった / ホームに戻すために、 / でもその男性は混乱していて弱っていた。") +
 sl("Then, / Wesley felt the rush of air / and he heard the sound of a train.", "そのとき、 / ウェズリーは突風を感じ / 電車の音を聞いた。") +
 sl("Looking up, / he saw the bright lights / coming quickly toward them. / He was out of time.", "見上げると、 / 明るい光が見えた / すごい速さで向かってくる。 / 時間がなかった。") +
 sl("Wesley did the only thing he could do.", "ウェズリーはできるただ1つのことをした。") +
 sl("Quickly, / [[2:he pushed the student / into the low space between the tracks,]] / and then lay on top of him.", "すばやく、 / 彼は学生を押しこんだ / 線路の間の低いすき間に、 / そしてその上に横たわった。") +
 sl("[[2:Wesley held the student's arms and legs down]] / [[2:so he could not move,]] / and said, / “Sir, please don't move! / If you move, / one of us is going to die!”", "ウェズリーは学生の腕と足を押さえつけた / 動けないように、 / そして言った、 / 「お願いだから動かないで！ / 動いたら、 / どちらかが死んでしまう！」") +
 para("場面4：電車が通りすぎて") +
 sl("Unable to stop, / the train ran right over top of the two men, / its brakes making a terrible noise.", "止まれずに、 / 電車は2人の真上を走りぬけた、 / ブレーキがひどい音を立てて。") +
 sl("People on the platform / shut their eyes in horror.", "ホームの人々は / こわくて目を閉じた。") +
 sl("When the cars finally came to a stop, / there was silence.", "車両がやっと止まると、 / 静まりかえった。") +
 sl("Then, / [[3:a voice came up from beneath the train:]] / [[3:“We're OK down here!”]]", "そのとき、 / 電車の下から声がした。 / 「こっちは大丈夫だ！」") +
 sl("<u>The crowd on the subway platform / burst into cheers.</u>", "地下鉄のホームの人々は / どっと歓声をあげた。") +
 sl("“I've got two daughters up there,” / continued Wesley. / “Let them know their daddy's OK!”", "「上に2人の娘がいるんだ」と / ウェズリーは続けた。 / 「パパは大丈夫だと伝えてくれ！」") +
 para("場面5：その後") +
 sl("In the days and weeks to come, / <u>Wesley was showered with praise</u>.", "それから何日も何週間も、 / ウェズリーはたくさんほめられた。") +
 sl("[[4:Donald Trump offered Wesley / a check for $10,000;]] / [[4:Wesley's family was given free rides / for a year on the subway,]] / [[4:and a one-week trip to Disney World;]]", "ドナルド・トランプはウェズリーに贈った / 1万ドルの小切手を。 / ウェズリーの家族は無料で乗れるようになった / 1年間地下鉄に、 / そして1週間のディズニーワールド旅行も。") +
 sl("and the school / that the young student had been attending / [[4:offered to teach Wesley's daughters for free.]]", "そして学校は / その若い学生が通っていた / ウェズリーの娘たちを無料で教えると申し出た。") +
 sl("But <u>on that day</u> / — after dusting himself off / and seeing the young man safely / in the care of hospital staff — / [[5:Wesley simply headed off to work.]]", "でもその日は / — ほこりをはらい / 若者が無事に / 病院の人に世話されるのを見とどけたあと — / ウェズリーはただ仕事に向かった。") +
 sl("[[5:He was happy / to have done the right thing.]]", "彼はうれしかった / 正しいことをして。") +
 note("〔注〕subway 地下鉄／track 線路／recover 回復する／shakily よろよろと／platform ホーム／rush of air 突風／beneath 〜の下に／burst into cheers 歓声をあげる／praise 称賛／check 小切手"))

G = Dai("G", "長文読解（実話：地下鉄のヒーロー）",
 asklist([(1, "下線部(ア) そのとき起こったこと：当てはまらないもの", "ウェズリーは降りるところだった？"),
          (2, "下線部(イ) ウェズリーの行動：当てはまらないもの", "どこに押しこんだ？"),
          (3, "下線部(ウ) 歓声の理由", "We're OK down here!"),
          (4, "下線部(エ) 称賛の結果：当てはまらないもの", "無料で教わるのはだれ？"),
          (5, "下線部(オ) その日のウェズリーの気持ち", "the right thing")]) +
 words([("pick up ～", "ピック アップ", "～を迎えに行く"), ("head to ～", "ヘッド", "～へ向かう"), ("subway", "サブウェイ", "地下鉄"),
        ("track", "トラック", "線路"), ("shake", "シェイク", "ふるえる"), ("recover", "リカヴァ", "回復する"),
        ("backward", "バックワド", "うしろへ"), ("lift", "リフト", "持ち上げる"), ("platform", "プラットフォーム", "ホーム"),
        ("confused", "コンフューズド", "混乱した"), ("push", "プッシュ", "押す"), ("hold ～ down", "ホウルド ダウン", "～を押さえつける"),
        ("in horror", "ホラ", "こわくて"), ("beneath", "ビニース", "～の下に"), ("burst into cheers", "バースト", "どっと歓声をあげる"),
        ("praise", "プレイズ", "称賛"), ("for free", "フォー フリー", "無料で"), ("the right thing", "ライト", "正しいこと")]) + G_PASS,
 [
 R(1, "そのとき起こったこと：当てはまらないもの",
   "下線部(ア)について、その時に起こったこととして<b>当てはまらないもの</b>を選びなさい。" + CH("① 線路の近くにいた若い大学生が突然震えだし、床に倒れた", "② Wesley と2人の女性たちは若い大学生を助けようとした", "③ 若い大学生はよろよろと立っていたが、突然後ろに倒れた", "④ Wesley と若い大学生はまさに線路上に降りるところだった"),
   "電車を待っている間に起きたことと<b>合わない</b>もの。",
   link(1, [("2人が線路に降りるところ", "選択肢④", "fell over backward — right onto the train tracks", "（学生が）うしろに倒れた — 線路の上に", "⇔", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "ふるえだし床に倒れた", "○", "○", "began to shake … fell to the floor"),
          ("②", "ウェズリーと2人の女性が助けようとした", "○", "○", "tried to help"),
          ("③", "よろよろ立ち、うしろに倒れた", "○", "○", "Shakily … fell over backward"),
          ("④", "2人で線路に降りるところ", "×", "ない", "学生は<b>倒れて</b>落ちた。降りようとはしていない")],
   "right onto the tracks の right は「右」ではなく「<b>まさに</b>」。", pick="④"),
 R(2, "ウェズリーの行動：当てはまらないもの",
   "下線部(イ)について、その行動として<b>当てはまらないもの</b>を選びなさい。" + CH("① 2人の娘たちを一人の女性に預けて線路上に飛び降りた", "② 線路上に転倒した若い大学生をホーム上に戻そうとした", "③ 若い大学生の腕や足を線路上で動かないよう押さえつけた", "④ ホームと線路の間の狭い場所に若い大学生を押し込めた"),
   "ウェズリーがしたことと<b>合わない</b>もの。",
   link(2, [("ホームと線路の間", "選択肢④", "pushed the student into the low space between the tracks", "<b>線路と線路の間</b>の低いすき間に押しこんだ", "⇔", "選択肢の言葉", "本文の言葉")]) +
   flow("娘を女性に預ける", "線路に飛び降りる", "ホームに戻そうとする（できない）", "<b>線路の間</b>に押しこみ上に横たわる"),
   "④", [("①", "娘を預けて飛び降りた", "○", "○", "asked one of the women to watch his daughters"),
          ("②", "ホームに戻そうとした", "○", "○", "hoped to lift the student back onto the platform"),
          ("③", "腕や足を押さえつけた", "○", "○", "held … arms and legs down"),
          ("④", "<b>ホームと線路</b>の間に押しこんだ", "×", "一部", "between the tracks（線路の間）")],
   "between the tracks（tracks は複数）＝<b>線路と線路の間</b>。ホームは出てこない。", pick="④"),
 R(3, "歓声の理由",
   "下線部(ウ)について、その理由として最も適切なものを選びなさい。" + CH("① Wesley と女性たちが助かったから", "② Wesley と娘たちが助かったから", "③ Wesley と彼の友人が助かったから", "④ Wesley と若い大学生が助かったから"),
   "ホームの人々が歓声をあげた理由。直前の文。",
   link(3, [("歓声の理由", "", "a voice came up from beneath the train: “We're OK down here!”", "電車の下から「こっちは大丈夫だ！」", "→", "問題の言葉", "直前の文")]),
   "④", [("①", "女性たちが助かった", "×", "人", "女性たちはホームにいた"),
          ("②", "娘たちが助かった", "×", "人", "娘たちはホームにいた"),
          ("③", "友人が助かった", "×", "人", "学生は知らない人"),
          ("④", "ウェズリーと大学生が助かった", "○", "○", "電車の下の2人（We）")],
   bub_="We ＝ 電車の下にいた<b>2人</b>（ウェズリーと学生）。"),
 R(4, "称賛の結果：当てはまらないもの",
   "下線部(エ)について、その結果として<b>当てはまらないもの</b>を選びなさい。" + CH("① Wesley は称賛を浴び、Donald Trump に1万ドルの小切手を提示された", "② Wesley の家族は1年間、無料で地下鉄に乗ることができるようになった", "③ Wesley の家族は1週間、ディズニーワールドへ旅行できることになった", "④ Wesley は大学生のおかげで、無償で大学教育を受けられることになった"),
   "ほめられた結果と<b>合わない</b>もの。",
   link(4, [("ウェズリーが無償で大学教育", "選択肢④", "the school … offered to teach Wesley's daughters for free", "学校はウェズリーの<b>娘たち</b>を無料で教えると申し出た", "⇔", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "1万ドルの小切手", "○", "○", "a check for $10,000"),
          ("②", "1年間地下鉄が無料", "○", "○", "free rides for a year"),
          ("③", "1週間のディズニーワールド", "○", "○", "a one-week trip"),
          ("④", "ウェズリーが無償で大学教育", "×", "人", "教わるのは娘たち")],
   "「<b>だれが</b>」を確かめる。Wesley's daughters（ウェズリーの娘たち）。", pick="④"),
 R(5, "その日の気持ち",
   "下線部(オ)について、この日の Wesley の心情として最も適切なものを選びなさい。" + CH("① 無事に帰宅することができて、ほっとした気持ち", "② 予想しないことが起こって、驚きで一杯の気持ち", "③ これからの生活を考えると、わくわくした気持ち", "④ 正しいと思うことをして、晴れ晴れとした気持ち"),
   "その日、ウェズリーはどんな気持ちだったか。",
   link(5, [("正しいことをして晴れ晴れ", "選択肢④", "He was happy to have done the right thing.", "正しいことをしてうれしかった", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "無事に帰宅してほっとした", "×", "ない", "家ではなく仕事に向かった"),
          ("②", "驚きで一杯", "×", "ない", ""),
          ("③", "これからの生活にわくわく", "×", "ない", "ほうびの話は後の日"),
          ("④", "正しいことをして晴れ晴れ", "○", "○", "happy to have done the right thing")],
   "simply headed off to work（ただ仕事に向かった）＝ 特別なことをしたと<b>いばらない</b>人がら。"),
 ])

# ---------------- 大問H クリスマスの人形 ----------------
H_PASS = passage("本文（クリスマスの人形）",
 para("場面1：クリスマス前日のデパート") +
 sl("<u>On the last day before Christmas</u>, / I hurried to the department store / to buy the gifts / I hadn't managed to buy earlier.", "クリスマスの前の最後の日、 / 私はデパートへ急いだ / 贈り物を買うために / それまでに買えなかった。") +
 sl("When I saw all the people there, / I thought / “[[1:This is going to take forever.]]", "そこにいる人の多さを見て、 / 私は思った / 「これはいつまでもかかりそうだ。") +
 sl("There's always too much to do / at Christmas time.", "いつもすることが多すぎる / クリスマスの時期は。") +
 sl("It's difficult to find a place / to park the car.", "場所を見つけるのが大変だ / 車を止める。") +
 sl("All the stores are crowded / and [[1:I have to wait in line forever]] / to pay for my things.", "どの店も混んでいて / いつまでも列に並ばなければならない / 買う物の代金をはらうのに。") +
 sl("I wish I could just go to sleep / and wake up / when Christmas is over.”", "ただ眠って / 目を覚ませたらいいのに / クリスマスが終わったときに。」") +
 para("場面2：人形をだいた男の子") +
 sl("While looking at toys for my kids, / I noticed a small boy / pressing a doll against his chest.", "子どもへのおもちゃを見ていると、 / 小さな男の子に気づいた / 人形を胸にだきしめている。") +
 sl("He kept touching the doll's hair / and looking sad.", "彼は人形の髪をさわり続け / 悲しそうだった。") +
 sl("I didn't have time / to worry about him though, / so I carried on with my shopping.", "時間はなかった / でも彼のことを気にする、 / だから買い物を続けた。") +
 sl("When I went back to the toy section, / the little boy was still holding the doll.", "おもちゃ売り場に戻ると、 / 男の子はまだ人形を持っていた。") +
 sl("Finally, / I walked over to him / and asked / why he wanted the doll so much.", "とうとう、 / 私は彼のところへ行き / たずねた / なぜそんなに人形がほしいのか。") +
 sl("He said, / “My little sister Kelly / loved this doll / and wanted it for Christmas.", "彼は言った、 / 「妹のケリーは / この人形が大好きで / クリスマスにほしがっていたの。") +
 sl("She was so sure / that Santa Claus would take it to her.”", "妹は信じていたんだ / サンタさんが持ってきてくれるって。」") +
 sl("I replied / that maybe Santa Claus would bring it to her / after all, / and not to worry.", "私は答えた / たぶんサンタさんは持ってきてくれるよ / 結局は、 / 心配しないで、と。") +
 sl("But he said sadly, / “<u>No. Santa Claus can't take it to her / where she is now.</u>”", "でも彼は悲しそうに言った、 / 「ううん。サンタさんは持っていけないよ / 妹が今いる所には。」") +
 para("場面3：ママも行ってしまう") +
 sl("His eyes were so sad / as he said, / “[[2:Kelly is gone.]] / [[3:Daddy says that Mommy is also going soon,]] / so I thought / that she could take the doll with her.”", "彼の目はとても悲しそうだった / 言ったとき、 / 「ケリーは死んじゃった。 / パパが、ママももうすぐ行っちゃうって言うんだ、 / だから思ったの / ママが人形を持っていけるって。」") +
 sl("<u>My heart nearly stopped.</u>", "私の心臓は止まりそうだった。") +
 sl("The boy looked up at me / and said, / “I told Daddy / to tell Mommy not to go yet.", "男の子は私を見上げて / 言った、 / 「パパに言ったんだ / ママにまだ行かないでって伝えてと。") +
 sl("I want her to wait / until I get back from the store.”", "ママに待っててほしいんだ / ぼくがお店から帰るまで。」") +
 sl("Then he showed me / a very nice picture of himself laughing / and said, / “I also want Mommy / to take this picture with her / so she won't forget me.", "それから彼は私に見せた / 自分が笑っているとてもすてきな写真を / そして言った、 / 「ママにも / この写真を持っていってほしいんだ / ぼくのことを忘れないように。") +
 sl("[[4:But, the store clerk says / I don't have enough money / to buy this.]]”", "でも、店員さんが言うんだ / お金が足りないって / これを買うのに。」") +
 sl("Then he looked at the doll again.", "それから彼はまた人形を見た。") +
 para("場面4：お金を足す") +
 sl("<u>I quickly reached for my wallet / and took out a few bills.</u>", "私はすばやく財布に手をのばし / お札を何枚か取り出した。") +
 sl("I said, / “Let's check again. / Maybe you do have enough money.”", "私は言った、 / 「もう一度確かめよう。 / もしかしたら足りているかもよ。」") +
 sl("[[4:I added some of my money to his / without him seeing]] / and we counted it.", "私は自分のお金をいくらか彼のお金に足した / 彼に見られないように / そして2人で数えた。") +
 sl("[[4:There was enough for the doll,]] / and even some extra.", "人形の分は十分あった、 / そして少し余るほど。") +
 sl("He said, / “I have enough!”", "彼は言った、 / 「足りた！」") +
 sl("Then he looked at me / and added, / “I also wanted to have enough money / to buy a white rose for my Mommy, / and now I can! / You know, / my Mommy loves white roses.”", "それから私を見て / 付け足した、 / 「お金がほしかったんだ / ママに白いバラを買う、 / それも買える！ / あのね、 / ママは白いバラが大好きなんだ。」") +
 para("場面5：新聞の記事") +
 sl("<u>Two days after I met the little boy</u>, / I read in the newspaper / [[5:that a drunk driver had hit a car]] / [[5:carrying a young woman and a little girl.]]", "男の子に会って2日後、 / 私は新聞で読んだ / 酒に酔った運転手が車にぶつかったと / 若い女性と小さな女の子を乗せた。") +
 sl("[[5:The little girl had died right away,]] / [[5:and the mother had passed away a few days later.]]", "女の子はすぐに亡くなり、 / 母親は数日後に亡くなった。") +
 sl("I thought / they must surely have been / the little boy's mother and sister.", "私は思った / きっと〜だったにちがいない / あの男の子の母親と妹。") +
 sl("And, / the newspaper said / the mother's funeral would be held / the next day.", "そして、 / 新聞にはあった / 母親の葬儀が行われると / 次の日に。") +
 sl("[[6:I couldn't stop myself / from buying a bunch of white roses]] / [[6:and going to the funeral home]] / where the body of the young woman was lying.", "私はがまんできなかった / 白いバラの花束を買うことを / そして葬儀場へ行くことを / 若い女性のなきがらが横たわっている。") +
 para("場面6：葬儀場で") +
 sl("Arriving at the funeral home, / the young woman was holding / a beautiful white rose in her hand / with the picture of the little boy and the doll / placed on her chest.", "葬儀場に着くと、 / 若い女性はにぎっていた / 美しい白いバラを手に / 男の子の写真と人形が / 胸の上に置かれていた。") +
 sl("The little boy was sitting in the front row, / crying and crying.", "男の子は一番前の列に座り、 / 泣き続けていた。") +
 sl("It broke my heart / to see him feeling so sad.", "胸が張りさけそうだった / 彼がとても悲しんでいるのを見て。") +
 sl("I left the place crying, / feeling that my life had been changed.", "私は泣きながらそこを出た、 / 自分の人生が変わったと感じながら。") +
 note("〔注〕manage to 〜 なんとか〜する／forever いつまでも／crowded 混んでいる／press 押しつける／carry on with 〜 〜を続ける／bill お札／drunk driver 酒に酔った運転手／pass away 亡くなる／funeral 葬儀"))

H = Dai("H", "長文読解（物語：クリスマスの人形）",
 asklist([(1, "下線部(ア) この日の説明", "This is going to take forever"),
          (2, "下線部(イ) サンタが持っていけない理由", "Kelly is gone"),
          (3, "下線部(ウ) 心臓が止まりそうだった理由", "Mommy is also going soon"),
          (4, "下線部(エ) 財布を出した目的", "直前の「お金が足りない」"),
          (5, "下線部(オ) 2日後に知ったこと", "drunk driver"),
          (6, "本文に合うもの", "葬儀場の場面")]) +
 words([("hurry", "ハーリ", "急ぐ"), ("manage to ～", "マネッジ", "なんとか～する"), ("forever", "フォレヴァ", "いつまでも"),
        ("crowded", "クラウディッド", "混んでいる"), ("wait in line", "ライン", "列に並ぶ"), ("notice", "ノウティス", "気づく"),
        ("doll", "ダル", "人形"), ("chest", "チェスト", "胸"), ("carry on with ～", "キャリ", "～を続ける"),
        ("be gone", "ゴーン", "いなくなる・亡くなる"), ("clerk", "クラーク", "店員"), ("wallet", "ワレット", "財布"),
        ("bill", "ビル", "お札"), ("add", "アッド", "足す"), ("drunk", "ドランク", "酒に酔った"),
        ("pass away", "パス アウェイ", "亡くなる"), ("funeral", "フューネラル", "葬儀"), ("a bunch of ～", "バンチ", "～の花束")]) + H_PASS,
 [
 R(1, "下線部(ア)　この日の説明",
   "下線部(ア)について、この日の説明として最も適切なものを選びなさい。" + CH("① 贈り物を買うのにかなりの時間がかかる", "② やるべきことをするのにデパートが良い", "③ 車を止めるのに大きな駐車場が便利である", "④ 自分の物を買うのに大金を払う必要がある"),
   "クリスマス前日のデパートのようす。",
   link(1, [("かなりの時間がかかる", "選択肢①", "This is going to take forever. … I have to wait in line forever", "いつまでもかかりそう／いつまでも列に並ぶ", "＝", "選択肢の言葉", "本文の言葉")]),
   "①", [("①", "贈り物を買うのに時間がかかる", "○", "○", "take forever"),
          ("②", "デパートが良い", "×", "ない", ""),
          ("③", "大きな駐車場が便利", "×", "逆", "止める場所を見つけるのが大変"),
          ("④", "大金をはらう必要", "×", "ない", "お金の話ではなく時間の話")],
   "forever（いつまでも）＝ とても<b>時間がかかる</b>という大げさな言い方。"),
 R(2, "下線部(イ)　サンタが持っていけない理由",
   "下線部(イ)について、その理由として最も適切なものを選びなさい。" + CH("① Kelly は引っ越してしまったから", "② Kelly は遊びに行ってしまったから", "③ Kelly は死んでしまっていたから", "④ Kelly は出かけてしまっていたから"),
   "「サンタさんは妹が<b>今いる所</b>には持っていけない」理由。",
   link(2, [("where she is now", "妹が今いる所", "Kelly is gone. … Mommy is also going soon", "ケリーは行ってしまった（亡くなった）／ママももうすぐ行く", "＝", "問題の言葉", "次の文")]),
   "③", [("①", "引っ越した", "×", "話に合わない", "引っ越しならサンタは届けられる"),
          ("②", "遊びに行った", "×", "話に合わない", ""),
          ("③", "死んでしまっていた", "○", "○", "Kelly is gone・あとの新聞記事"),
          ("④", "出かけていた", "×", "話に合わない", "")],
   bub_="is gone ＝「いなくなった」→ この話では<b>亡くなった</b>こと。あとの新聞記事（女の子はすぐに亡くなった）でわかる。"),
 R(3, "下線部(ウ)　心臓が止まりそうだった理由",
   "下線部(ウ)について、その理由として最も適切なものを選びなさい。" + CH("① 母親も死にそうだと聞いたから", "② 自分の心臓が弱くなっていたから", "③ 父親に驚かされてしまったから", "④ 少年が遠くに行ってしまったから"),
   "「私の心臓は止まりそうだった」理由。直前の男の子の言葉。",
   link(3, [("心臓が止まりそう", "とてもおどろいた", "Daddy says that Mommy is also going soon", "パパが、ママももうすぐ行ってしまうと言う", "→", "問題の言葉", "直前の文")]),
   "①", [("①", "母親も死にそうだと聞いた", "○", "○", "Mommy is also going soon"),
          ("②", "自分の心臓が弱い", "×", "ない", "たとえの表現"),
          ("③", "父親に驚かされた", "×", "人", "父親とは会っていない"),
          ("④", "少年が遠くへ行った", "×", "ない", "")],
   "My heart nearly stopped. は本当に心臓が止まるのではなく、<b>ショックを受けた</b>というたとえ。"),
 R(4, "下線部(エ)　財布を出した目的",
   "下線部(エ)について、その目的として最も適切なものを選びなさい。" + CH("① 贈り物を買うお金を母親にあげるため", "② 人形を買うお金を少年にあげるため", "③ 白いバラを買うお金を妹にあげるため", "④ 写真を買うお金を父親にあげるため"),
   "「私」が財布からお札を出した目的。",
   link(4, [("目的", "", "the store clerk says I don't have enough money to buy this … Then he looked at the doll", "お金が足りない … 人形を見た", "→", "問題の言葉", "直前"),
            ("結果", "", "I added some of my money to his … There was enough for the doll", "自分のお金を足した … 人形の分が足りた", "＝", "問題の言葉", "直後")]),
   "②", [("①", "母親にあげる", "×", "人", "母親とは会っていない"),
          ("②", "人形を買うお金を少年に", "○", "○", "enough for the doll"),
          ("③", "白いバラを妹に", "×", "人", "白いバラはママ用・お金は少年に"),
          ("④", "写真を父親に", "×", "ない", "写真はもう持っている")],
   "this（これ）＝ 人形。直後に Then he looked at <b>the doll</b> again."),
 R(5, "下線部(オ)　2日後に知ったこと",
   "下線部(オ)について、2日後に知ったこととして最も適切なものを選びなさい。" + CH("① 母親が運転する車が事故を起こして、小さな女の子がケガをしたこと", "② 飲酒運転の車が原因となり、若い女性と小さな女の子が亡くなったこと", "③ 父親の運転する車が、若い女性が運転する車と接触してしまったこと", "④ 父親は妹を乗せて車の運転をしたが、母親が運転する車と衝突したこと"),
   "新聞で読んだこと。",
   link(5, [("飲酒運転で女性と女の子が亡くなった", "選択肢②", "a drunk driver had hit a car … The little girl had died … the mother had passed away", "酒に酔った運転手がぶつかった … 女の子も母親も亡くなった", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "母親の車が事故・女の子はケガ", "×", "逆", "ぶつけたのは酔った運転手・女の子は亡くなった"),
          ("②", "飲酒運転で女性と女の子が亡くなった", "○", "○", "drunk driver・died・passed away"),
          ("③", "父親の車が接触", "×", "人", "父親は出てこない"),
          ("④", "父親が妹を乗せていた", "×", "人", "")],
   "pass away ＝ die（亡くなる）のていねいな言い方。"),
 R(6, "本文に合うもの",
   "本文の内容に合うものとして最も適切なものを選びなさい。" + CH("① 著者は女の子が手に白いバラを握っている光景を葬儀場で見た", "② 著者は泣き崩れる少年の母親を目で追いながら葬儀場を去った", "③ 著者は最前列に座って泣いている父親の姿を葬儀場で見かけた", "④ 著者は一束の白いバラを持って少年の母親の葬儀場に向かった"),
   "本文と合うもの。最後の2つの場面。",
   link(6, [("白いバラを持って葬儀場へ", "選択肢④", "buying a bunch of white roses and going to the funeral home", "白いバラの花束を買って葬儀場へ行った", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "<b>女の子</b>が白いバラを握る", "×", "人", "握っていたのは若い女性（母親）"),
          ("②", "泣く<b>母親</b>を見ながら去った", "×", "人", "泣いていたのは少年"),
          ("③", "最前列で泣く<b>父親</b>", "×", "人", "最前列は少年"),
          ("④", "白いバラを持って葬儀場へ", "○", "○", "a bunch of white roses")],
   "①②③は<b>人を入れかえた</b>引っかけ。「だれが」を本文で確かめる。"),
 ])
