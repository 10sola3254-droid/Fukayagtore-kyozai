import sys; sys.path.insert(0,'/home/claude/fukayagtore-kyozai/tools/smartwork/src')
import ekana
from rui import *
S='英語'; MISS=set(); WD=set()
LX={'Saturdays':'*サ*タデイズ','Shizuoka':'シズオカ','changed':'*チェ*インジド','expected':'イクス*ペ*クティッド','flier':'フ*ラ*イアー','forget':'ファ*ゲ*ット','internet':'*イ*ンターネット','listened':'*リ*スンド','posters':'*ポ*ウスターズ','worried':'*ワ*ーリード','together':'トゥ*ゲ*ザー','OK':'オウ*ケ*イ','U.K.':'ユー*ケ*イ','p.m.':'ピー*エ*ム','A':'エイ','B':'ビー','C':'スィー'}
def K(s):
    """英語の1語ずつに発音カタカナ（タグ・記号・日本語はそのまま）"""
    def w(m):
        WD.add(m.group(0))
        k=LX.get(m.group(0)) or ekana.kana(m.group(0))
        if not k: MISS.add(m.group(0)); return m.group(0)
        return '<ruby>%s<rt>%s</rt></ruby>'%(m.group(0),re.sub(r'\*(.+?)\*',r'<b>\1</b>',k))
    return ''.join(t if t.startswith('<') else re.sub(r"U\.K\.|p\.m\.|[A-Za-z][A-Za-z'’\-]*",w,t) for t in re.split(r'(<[^>]+>)',s))
def psg(t,sub={}):
    """'en // ja' を1行ずつ。空行＝段落。'名前:' で話し手。→（問題用, 解説用）"""
    q=a=''
    for para in t.strip().split('\n\n'):
        E=[];sp='';al=''
        def fl():
            nonlocal q,a,E,al
            if E:
                q+='<p>%s%s</p>'%('<b>%s</b>　'%sp if sp else '',' '.join(E)); a+='<div class="sl para">%s%s</div>'%('<b class="sp1">%s</b>'%sp if sp else '',al)
            E=[];al=''
        for l in para.split('\n'):
            m=re.match(r'([A-Z][a-z]+): ',l)
            if m: fl(); sp=m.group(1); l=l[m.end():]
            en,ja=l.split(' // '); E.append(en); x=en
            for k,v in sub.items(): x=x.replace(k,v)
            al+='<span>%s<i>%s</i></span>'%(K(x),ja)
        fl()
    q=re.sub(r'<span class="m">(.*?)</span>',r'\1',q); q=re.sub(r'<b class="r">(.*?)</b>',r'\1',q)
    return '<div class="ps">%s</div>'%q,a
R=lambda s:'<b class="r">%s</b>'%s
HD='<div class="k0">英語の上＝発音、下＝日本語。赤＝答えの言葉、黄色＝答えの根拠。</div>'
def blk(*a): return '<div class="fl">'+''.join('<span>%s</span>'%x for x in a)+'</div>'
BL='<span class="box">　%s　</span>'
# ================= 大問1 リスニング（学力・選択 共通）
def ico(k):
    f=F(120,92)
    if k in 'AD': f.raw('<ellipse cx="42" cy="34" rx="17" ry="21" fill="#fff" stroke="#222" stroke-width="2"/><path d="M42,55V80" stroke="#222" stroke-width="5"/><path d="M30,24H54M28,34H56M30,44H54M34,16V52M42,13V55M50,16V52" stroke="#888" stroke-width=".7"/><circle cx="84" cy="52" r="7" fill="#d7e64a" stroke="#222"/>')
    if k=='D': f.raw('<path d="M70,8l-6,14M88,6l-6,14M106,10l-6,14M100,40l-6,14M112,60l-6,14" stroke="#1a5fd0" stroke-width="2"/>')
    if k=='B': f.raw('<path d="M8,44L38,18L68,44V80H8Z" fill="#fff6e0" stroke="#222" stroke-width="1.6"/><rect x="30" y="56" width="16" height="24" fill="#d9b48a" stroke="#222"/><circle cx="92" cy="40" r="13" fill="#fde7d3" stroke="#222"/><path d="M79,38Q80,24 92,25Q104,24 105,38Q92,30 79,38" fill="#ccc" stroke="#222"/><circle cx="92" cy="23" r="6" fill="#ccc" stroke="#222"/><path d="M87,41h.1M97,41h.1" stroke="#222" stroke-width="3" stroke-linecap="round"/><path d="M88,46q4,3 8,0" fill="none" stroke="#222"/><path d="M78,82Q80,56 92,56Q104,56 106,82Z" fill="#cfe0f4" stroke="#222"/>')
    if k=='C': f.raw('<rect x="22" y="22" width="76" height="46" rx="4" fill="#dcefff" stroke="#222" stroke-width="2"/><path d="M60,68V80M40,80H80" stroke="#222" stroke-width="2.4"/><circle cx="60" cy="45" r="12" fill="none" stroke="#222"/><path d="M56,38L67,45L56,52Z" fill="#222"/>')
    return '<div style="text-align:center"><b>%s</b>%s</div>'%(k,f.svg(33))
_,A1=psg('''Girl: Ken, what did you do last Sunday? // ケン、この前の日曜日は何をしたの？
Ken: I wanted to play tennis, // テニスをしたかったんだけど
but it <b class="r">rained</b>. // 雨が降ったんだ。
So I <span class="m">visited my grandmother</span>. // だから祖母をたずねたよ。''')
_,A1q=psg('What did Ken do last Sunday? // ケンはこの前の日曜日に何をした？')
_,A2=psg('''Mai is at a park. // マイは公園にいます。
A boy is trying to take a picture of <b class="r">himself</b> and his dog. // 男の子が、自分とイヌの写真をとろうとしています。
<span class="m">Mai wants to help him.</span> // マイは手伝いたいと思っています。
What will Mai say to the boy? // マイは男の子に何と言う？''')
_,A3=psg('''During the winter vacation, // 冬休みの間に
I <span class="m">went to Hokkaido</span> with my family. // 家族と北海道に行きました。
We went skiing and ate ramen. // スキーに行って、ラーメンを食べました。
But <span class="m">the snow festival was the <b class="r">best</b></span> for me. // でも、わたしには雪まつりがいちばんでした。''')
_,A3q=psg('''Question 1: Where did Emi go during the winter vacation? // 質問1：エミは冬休みにどこへ行った？
Question 2: What did Emi enjoy the most? // 質問2：エミがいちばん楽しんだのは何？''')
AU='<div class="k0">🔊 直前講習ページの音声「%s」を聞く。2回くり返して流れます。</div>'
for key in ('eg1',):
 sheet(key,S,'英語　大問1　リスニング',[
Q('類題1',AU%'類題1'+'会話と質問を聞いて、答えに合う絵を A〜D の中から一つ選び、その記号を書きなさい。<div style="display:flex;gap:10px;margin-top:4px">%s</div>'%''.join(ico(k) for k in 'ABCD'),'B（おばあさんをたずねた）',['放送の前に、絵を見る。A テニス、B おばあさんの家、C テレビ、D 雨の中のテニス。','wanted to play（したかった）→ but it rained（でも雨）。テニスはしていない。','So（だから）のあとが、本当にしたこと。visited my grandmother。',],hint='but（でも）と So（だから）のあとを、よく聞く。',typ='会話を聞いて、絵を選ぶ',sp=4,prea='<b>放送された英文（類題1）</b>'+A1+A1q,miss='tennis が聞こえても A を選ばない。「したかった」だけ。'),
Q('類題2',AU%'類題2'+'場面と質問を聞いて、最も適切なせりふを A〜D の中から一つ選び、その記号を書きなさい。<div class="en">A　Can you take my picture?<br>B　Shall I take your picture?<br>C　You can\'t take pictures here.<br>D　Please show me your picture.</div>','B　'+K('Shall I take your picture?'),['マイは手伝いたい（wants to help）。だから「わたしが〜しましょうか？」。','Shall I 〜? ＝ 申し出る言い方。B「あなたの写真をとりましょうか？」','A は「わたしの写真をとってくれますか？」。とる人が逆。','C は「ここで写真をとってはいけません」、D は「あなたの写真を見せて」。'],hint='「だれが」「だれの」写真をとるのかを考える。',typ='場面に合うせりふを選ぶ',sp=4,prea='<b>放送された英文（類題2）</b>'+A2,miss='my picture と your picture を取りちがえない。',figa=tbl([['言い方','意味'],['Shall I 〜?','（わたしが）しましょうか'],['Can you 〜?','してくれますか']])),
Q('類題3',AU%'類題3'+'Emi のスピーチと2つの質問を聞いて、最も適切なものを A〜D の中から一つずつ選び、その記号を書きなさい。<div class="en">(1)　A　To Hokkaido.　　B　To Okinawa.　　C　To Kyoto.　　D　To Nagano.<br>(2)　A　Skiing.　　B　Eating ramen.　　C　The snow festival.　　D　Staying at home.</div>','(1) A　　(2) C',['(1) went to Hokkaido（北海道に行った）→ A。','(2) スキー、ラーメン、雪まつりの3つが出てくる。','the best for me（わたしにはいちばん）と言ったのは、the snow festival → C。'],hint='(2) は「いちばん（the most）」。best が聞こえた所が答え。',typ='スピーチを聞いて、質問に答える',sp=4,prea='<b>放送された英文（類題3）</b>'+A3+A3q,miss='先に出てくる skiing を選ばない。But（でも）のあとが大切。'),
Q('書き取り','類題1〜3 の音声をもう一度聞いて、（　）に入る語を書きなさい。<div class="en">(1)　I wanted to play tennis, but it （　　　　　　　　）.　　［類題1］<br>(2)　A boy is trying to take a picture of （　　　　　　　　） and his dog.　　［類題2］<br>(3)　But the snow festival was the （　　　　　　　　） for me.　　［類題3］</div>','(1) '+K('rained')+'　(2) '+K('himself')+'　(3) '+K('best'),['(1) rain（雨が降る）の過去形。ed をつける。','(2) himself ＝ 彼自身。「自分とイヌの写真」。','(3) good − better − best。the best ＝ いちばんよい。'],hint='(1) は過去のこと。(3) は「いちばん」。',typ='聞こえた語を書く',sp=8),
])
# ================= 学力 大問2
SB={'( A )':R('November'),'( B )':R('made'),'( C )':R("don't have to"),'( D )':R('meet in')}
q2,a2=psg('''Hello, Mr. Smith. // こんにちは、スミス先生。
Our town is going to have a festival on ( A ) 23. // わたしたちの町で、11月23日にお祭りがあります。
Can you join us? // 参加してくれませんか？
We will sell cakes ( B ) by students. // 生徒が作ったケーキを売ります。
You ( C ) bring your lunch // 昼食を持ってくる必要はありません
because there are many food shops. // 食べ物の店がたくさんあるからです。
Let's ( D ) front of the station at 9:30. // 9時30分に駅の前で会いましょう。
If you have any questions, // もし質問があれば
please send me an e-mail. // メールを送ってください。''',SB)
memo='<div class="bx"><b>＜日本語のメモ＞　町のふれあい祭り</b><br>・日にち：11月23日　　・生徒が作ったケーキを売る<br>・食べ物の店がたくさんあるので、昼食を持ってくる必要はない<br>・9時30分に、駅の前で会う</div>'
sheet('eg2',S,'英語　大問2　メール（適語選択・英作文）',[
Q('問1','〔Haruto のメール〕の A 〜 D にあてはまる最も適切なものを、それぞれア〜エの中から一つずつ選び、その記号を書きなさい。<div class="en">A　ア　September　　イ　October　　ウ　November　　エ　December<br>B　ア　make　　イ　making　　ウ　made　　エ　makes<br>C　ア　must not　　イ　don\'t have to　　ウ　can\'t　　エ　have to<br>D　ア　meet in　　イ　meet at　　ウ　meeting in　　エ　met in</div>','A ウ　B ウ　C イ　D ア',['A　11月 ＝ November。','B　「生徒によって作られたケーキ」。された側なので、過去分詞 made。','C　「〜する必要はない」＝ don\'t have to 〜。','D　Let\'s のあとは動詞の原形。「〜の前」は in front of。'],hint='メモの同じ場所を見て、英語にする。',typ='メモに合う語を選ぶ',sp=12,miss='C の must not は「〜してはいけない」。意味がちがう。',figa=tbl([['英語','意味'],["don't have to",'しなくてよい'],['must not','してはいけない']])),
Q('問2','お祭りのあと、Haruto は Mr. Smith にお礼のメールを書きます。次の〔条件〕に従って、英文を書きなさい。<div class="bx">〔条件〕<br>① 1文目は、Thank you very much for に続けて、「わたしたちのお祭りに来てくださり、ありがとうございました。」となるように書く。<br>② 2文目以降は、【語群】の中の語を<b>1語のみ</b>使って、来年もまた来てもらえるような内容を書く。<br>【語群】　hope　／　want　／　happy</div>','（例）'+K('Thank you very much for coming to our festival. We hope you will come again next year.'),['① for のあとは、動詞の ing 形。for coming to our festival。','② hope を使う：We hope you will come again next year.','want を使う：We want you to come again next year.','happy を使う：We will be happy if you come again next year.'],hint='「また来年」＝ again next year。',typ='お礼の文を書く（2文以上）',sp=36,miss='if の文の中は、未来のことでも現在形。× if you will come'),
],intro=memo+'<div class="bx"><b>〔Haruto のメール〕</b>'+q2+'</div>',introa=memo+HD+a2)
# ================= 学力 大問3
q3,a3=psg('''Do you like green tea? // 緑茶は好きですか？
I have a picture of a tea field. // わたしは茶畑の写真を持っています。
I took it when I went to Shizuoka last spring. // この前の春、静岡に行ったときにとりました。

<span class="m">I visited my grandparents on May 1,</span> // 5月1日に祖父母をたずね
<span class="m">and stayed at their house until May 7.</span> // 5月7日まで家に泊まりました。
【 A 】 My grandfather has a tea field, // 祖父は茶畑を持っていて
and he gets up early every day. // 毎日早起きをします。
When I arrived at the house, // わたしが家に着いたとき
〔ア of　イ he　ウ cup　エ me　オ gave　カ a〕 green tea. // 彼はわたしに1杯の緑茶をくれました。
He said, // 彼は言いました
<span class="m">"Green tea and black tea are made from the same leaves."</span> // 「緑茶と紅茶は同じ葉から作られるんだよ」
I didn't know <u>① that</u> until then. // それまで、そのことを知りませんでした。

The next day, // 次の日
we picked tea leaves together. // わたしたちはいっしょに茶葉をつみました。
【 B 】 It was hard, but it was fun. // 大変でしたが、楽しかったです。
My grandmother said to me, // 祖母がわたしに言いました
"Tea leaves picked in May are very good." // 「5月につんだ茶葉は、とてもおいしいよ」
I learned that tea is important to people there. // お茶は、そこの人々にとって大切なのだと学びました。

When I drink green tea, // 緑茶を飲むとき
I ( ② ) the beautiful tea field in Shizuoka. // わたしは静岡の美しい茶畑をいつも思い出します。
【 C 】 Next time, I want to work with my grandparents <span class="m">in that season</span>. // 今度は、その季節に祖父母といっしょに働きたいです。''',{'〔ア of　イ he　ウ cup　エ me　オ gave　カ a〕':R('he gave me a cup of'),'( ② )':R('always remember')})
sheet('eg3',S,'英語　大問3　スピーチの読み取り',[
Q('問1','本文中の【 A 】〜【 C 】のいずれかに、<b>I hear people there pick tea leaves in fall, too.</b>（そこの人々は、秋にも茶葉をつむそうです。）という1文を補います。どこに補うのが最も適切ですか。A〜C の中から一つ選び、その記号を書きなさい。','C',['入れる文に in fall（秋に）がある。','【 C 】のすぐあとに in that season（その季節に）がある。','「その季節」＝ 秋。前に「秋」が出ていないと、何の季節かわからない。だから C。'],hint='「その季節（that season）」は、どの季節のこと？',typ='1文を入れる場所',sp=8,miss='【 B 】も茶葉をつむ話。でも、すぐあとの It は「茶葉をつむこと（5月）」を指す。'),
Q('問2','〔　〕内のすべての語を、本文の流れに合うように正しい順序に並べかえて、〔　〕内の<b>2番目</b>と<b>4番目</b>にくる語の記号を書きなさい。','2番目 オ　　4番目 カ',['「彼は わたしに 1杯の緑茶を くれた」。','give ＋ 人 ＋ もの：he gave me ……','1杯の緑茶 ＝ a cup of green tea。','he → gave → me → a → cup → of'],hint='he（主語）→ gave（動詞）→ だれに → 何を',typ='並べかえ',sp=18,figa=blk('he','<b class="r">gave</b>','me','<b class="r">a</b>','cup','of')),
Q('問3','下線部 ① that が指す内容として最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','イ',['that は、ふつう前に出た内容を指す。','すぐ前の祖父の言葉：Green tea and black tea are made from the same leaves.','「緑茶と紅茶は同じ葉から作られる」→ イ。','ウ は、あとの段落で祖母が言ったこと。'],['祖父が毎日早起きをすること。','緑茶と紅茶は、同じ葉から作られること。','5月につんだ茶葉は、とてもおいしいこと。','静岡には茶畑がたくさんあること。'],hint='すぐ前の " " の中を読む。',typ='指す内容',sp=8,cols=1),
Q('問4','本文中の ( ② ) にあてはまる最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','イ　'+K('always remember'),['「緑茶を飲むとき、茶畑を（　）」。','楽しい思い出 → いつも思い出す。','ア「よく忘れる」、ウ「知らない」は意味が逆。エ「さがすのをやめる」は合わない。'],['often forget','always remember',"don't know",'stop looking for'],hint='緑茶を飲む → 何が起こる？',typ='語句を選ぶ',sp=8,cols=2),
Q('問5','本文の内容と合うものを、次のア〜エの中から一つ選び、その記号を書きなさい。','イ',['ア　「秋に写真をとった」→ 春にとった。×','イ　5月1日から7日まで ＝ 約1週間。○','ウ　「祖母が、同じ葉から作られると言った」→ 言ったのは祖父。×','エ　「1人で茶葉をつんだ」→ together（いっしょに）。×'],['The speaker took the picture of the tea field in fall.',"The speaker stayed at the grandparents' house for about one week.",'The grandmother said that green tea and black tea are made from the same leaves.','The speaker picked tea leaves alone.'],hint='日付は計算して、「約1週間」と言いかえる。',typ='内容と合うもの',sp=8,cols=1),
],intro='次は、中学生の Yuki が英語の授業で行ったスピーチです。'+q3,introa=HD+a3)
# ================= 学力 大問4
p1,b1=psg('''Emma: This winter, I want to do a volunteer job. // この冬、ボランティアの仕事をしたいの。
Why don't we do it together? // いっしょにしない？
Kota: Sounds fun. // 楽しそう。
I want to do something with children. // ぼくは子どもと何かをしたいな。
Yui: I like books, // わたしは本が好きだから
so I want to do something for our city library. // 市の図書館のために何かしたい。
Emma: ( A ) // それはすごくいい考えね。
<span class="m">I often go to the library, too.</span> // わたしもよく図書館に行くの。
Kota: But I have a piano lesson every Sunday, // でも、ぼくは毎週日曜日にピアノのレッスンがあるから
so I can only work on Saturdays. // 土曜日しか働けないんだ。''',{'( A )':R("That's a great idea.")})
fl4='<div class="bx"><b>Aoba City Library　Volunteers for Junior High School Students</b>'+tbl([['Job','Day','Time'],['Reading picture books','Saturday','10:00 − 11:00'],['Making posters','Saturday','13:00 − 15:00'],['Cleaning the shelves','Sunday','15:00 − 16:30']])+'<div class="en">① If you want to join, please <span class="box">B</span>. They will send your name to the library.<br>② You can join two jobs.<br>③ You don\'t have to come every week.</div></div>'
p2,b2=psg('''Yui: Look at this flier. // このチラシを見て。
It says <span class="m">we can apply at our school</span>. // 学校で申し込めると書いてあるよ。
Kota: I'll read picture books to children. // ぼくは子どもに絵本を読むよ。
Emma: I'll make posters. // わたしはポスターを作る。
How about you, Yui? // ユイは？
Yui: I'll make posters with you. // わたしもいっしょにポスターを作る。
After the job, // 仕事のあとで
I 〔ア how　イ like　ウ to　エ would　オ know〕 you felt, Kota. // コウタがどう感じたかを知りたいな。
Kota: OK. I'll make a speech in English class. // いいよ。英語の授業でスピーチをするよ。''',{'〔ア how　イ like　ウ to　エ would　オ know〕':R('would like to know how')})
p3,b3=psg('''I read picture books to children at the library. // 図書館で子どもたちに絵本を読みました。
At first, I was very nervous and I read too fast. // 最初はとても緊張して、読むのが速すぎました。
Then, <span class="m">a little girl said to me</span>, // そのとき、小さな女の子がわたしに言いました
<span class="m">"Please read more slowly."</span> // 「もっとゆっくり読んで」
<span class="m">I was glad because she told me that.</span> // 言ってくれて、うれしかったです。
After that, // そのあと
the children listened to me with big smiles. // 子どもたちは、にこにこして聞いてくれました。
I learned that we can get better // もっとうまくなれると学びました
when we listen to other people. // ほかの人の言うことを聞くと。''')
b3=b3.replace('<rt>リード</rt>','<rt>レッド</rt>',2); assert b3.count('レッド')==2
p4,b4=psg('''Yui: Your speech was great, Kota. // すばらしいスピーチだったよ、コウタ。
<span class="m">What was the most difficult part</span> of the job? // 仕事でいちばんむずかしかったことは何？
Kota: Well..., <span class="m">choosing books</span>. // ええと…、本を選ぶことかな。
The children were three to six years old, // 子どもたちは3〜6さいだったから
<span class="m">so I had to choose books that every child could enjoy</span>. // どの子も楽しめる本を選ばなければならなかったんだ。
Emma: I see. My little sister doesn't like long stories. // そうね。妹は長い話が好きじゃないの。
Kota: Right. So I asked the people at the library, // そうだね。だから図書館の人に聞いたら
and they showed me some good books. // いい本を見せてくれたよ。''')
sheet('eg4',S,'英語　大問4　会話文・チラシ・スピーチ',[
Q('問1','〔1〕の ( A ) にあてはまる最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','イ　'+K("That's a great idea."),['ユイ「図書館のために何かしたい」。','エマは、あとで I often go to the library, too.（わたしも）と言っている → 賛成。','賛成の言葉は イ。'],["I don't agree.","That's a great idea.","I'm sorry to hear that.",'I have no idea.'],hint='空欄のすぐあとの too（〜も）に注目。',typ='会話に合う言葉',sp=8,cols=2,pre='<b>〔1〕Emma、Kota、Yui が話しています。</b>'+p1,prea='<b>〔1〕</b>'+HD+b1),
Q('問2','チラシの <span class="box">B</span> にあてはまる最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','ウ　'+K('tell your teachers'),['会話に we can apply at our school（学校で申し込める）とある。','They will send your name to the library.（その人たちが、名前を図書館に送る）。','They ＝ 先生たち。だから「先生に伝えてください」。'],['visit the library','call the library','tell your teachers','send an e-mail to the library'],hint='申し込む場所は、図書館？　学校？',typ='チラシの空欄',sp=8,cols=2,pre='<b>〔2〕3人は、市の図書館のチラシを見ています。</b>'+fl4+p2,prea='<b>〔2〕</b>'+b2),
Q('問3','〔2〕の〔　〕内のすべての語を正しい順序に並べかえて、〔　〕内の<b>2番目</b>と<b>4番目</b>にくる語の記号を書きなさい。','2番目 イ　　4番目 オ',['would like to 〜 ＝ 〜したい（ていねいな言い方）。','know how you felt ＝ あなたがどう感じたかを知る。','would → like → to → know → how'],hint='would like to 〜 の形を先に作る。',typ='並べかえ',sp=16,figa=blk('would','<b class="r">like</b>','to','<b class="r">know</b>','how'),miss='how のあとは「主語＋動詞」。how did you feel にしない。'),
Q('問4','チラシに書かれている内容と合うものを、次のア〜エの中から一つ選び、その記号を書きなさい。<br><span class="en">The flier says that</span>','エ',['ア　すべての仕事が午前に始まる → 午前は1つだけ。×','イ　2つの仕事に参加できない → ② できる。×','ウ　毎週来なければならない → ③ 来なくてよい。×','エ　日曜日に参加できる仕事がある → 本だなのそうじ。○'],['all of the jobs start in the morning.','you cannot join two jobs.','you have to come to the library every week.','there is a job you can join on Sunday.'],hint='表と ①〜③ を、1つずつ照らす。',typ='チラシの内容',sp=8,cols=1),
Q('問5','〔3〕の Kota のスピーチの内容と合うものを、次のア〜エの中から一つ選び、その記号を書きなさい。','ア',['ア　女の子が教えてくれて、うれしかった。○','イ　はじめからゆっくり読んだ → 最初は速すぎた。×','ウ　絵本を書くと決めた → 書いていない。×','エ　最後まで聞いてくれなかった → にこにこして聞いた。×'],['Kota was glad because a girl told him how to read better.','Kota read the books slowly from the beginning.','Kota decided to write a picture book for children.',"The children didn't listen to Kota until the end."],hint='I was glad because …… の文をさがす。',typ='スピーチの内容',sp=8,cols=1,pre='<b>〔3〕Kota が英語の授業でスピーチをしました。</b>'+p3,prea='<b>〔3〕</b>'+b3),
Q('問6','〔4〕の会話で、Kota が、仕事でいちばんむずかしかったと言っていることを、次のア〜エの中から一つ選び、その記号を書きなさい。','イ',['質問：What was the most difficult part 〜?','すぐあとの答え：choosing books（本を選ぶこと）。','every child could enjoy ＝ どの子も楽しめる → イ。','ウ の「長い話」は、エマの妹の話。'],['子どもたちに、静かに聞いてもらうこと。','どの子も楽しめる本を選ぶこと。','長い話を最後まで読むこと。','図書館の人に、本の場所を聞くこと。'],hint='the most difficult のすぐあとを読む。',typ='いちばんむずかしかったこと',sp=8,cols=1,pre='<b>〔4〕授業のあと、3人が話しています。</b>'+p4,prea='<b>〔4〕</b>'+b4),
Q('問7','次は、後日の Kota と Emma の会話です。自然な会話になるように、（　）に適切な<b>3語以上</b>の英語を書きなさい。<div class="bx en"><b>Emma</b>　I\'m going to visit Kyoto with my family next month.<br><b>Kota</b>　That\'s nice! Have you been to Kyoto before?<br><b>Emma</b>　No. I\'m excited because （　　　　　　　　　　　　） been there before.</div>',K('I have never'),['「行ったことある？」→ No。「一度も行ったことがない」と言いたい。','been は be の過去分詞 → have ＋ 過去分詞。','「一度も〜ない」＝ never。I have never been there before.'],hint='have been to 〜（行ったことがある）に「ない」を入れる。',typ='3語以上の英語',sp=16,miss="I don't been は×。been の前は have。"),
])
# ================= 学力 大問5
q5,a5=psg('''Hi, how are you? // こんにちは、元気？
There is a food festival in our town on October 5. // 10月5日に、わたしたちの町でフードフェスティバルがあるよ。
It is held every year // それは毎年行われるよ
<span class="m">on the first Sunday in October</span>. // 10月の最初の日曜日に。
People can enjoy food from many countries. // いろいろな国の食べ物を楽しめるよ。
This year, 25 shops will come to the festival. // 今年は25店が来るよ。
<span class="m">That is the largest number since the festival started.</span> // それは、始まって以来いちばん多い数なの。
Of course, // もちろん
a lot of Japanese food can ( ① ) there, too. // そこでは、日本の食べ物もたくさん食べられるよ。
I want to go there with you. // あなたといっしょに行きたいな。
I have never eaten takoyaki, // わたしはたこ焼きを食べたことがないから
so I want to try it. // 食べてみたいの。

By the way, // ところで
I am interested in Japan. // わたしは日本に興味があるの。
Please tell me the place // 場所を教えて
which you like the best in your town. // あなたの町で、あなたがいちばん好きな場所を。''',{'( ① )':R('be eaten')})
sheet('eg5',S,'英語　大問5　メール（読み取り・英作文）',[
Q('問1','本文中の ( ① ) にあてはまる最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','エ　'+K('be eaten'),['主語は a lot of Japanese food（日本の食べ物）。','食べ物は「食べられる」側 → 受け身 be ＋ 過去分詞。','can のあとは原形なので、can be eaten。'],['eat','ate','be eating','be eaten'],hint='食べ物は「食べる」側？「食べられる」側？',typ='助動詞＋受け身',sp=12,figa=blk('can','<b class="r">be</b>','<b class="r">eaten</b>')),
Q('問2','本文の内容と合うものを、次のア〜エの中から一つ選び、その記号を書きなさい。','イ',['ア　毎年10月5日 → 毎年「10月の最初の日曜日」。5日は今年だけ。×','イ　25店は、始まってからいちばん多い数 → 今までに25店が来たことはない。○','ウ　食べたことがない（never）。×','エ　書いていない。×'],['フードフェスティバルは、毎年10月5日に行われる。','フードフェスティバルに、これまで25店が来たことはない。','Lucy は、たこ焼きを何度も食べたことがある。','Lucy は、フードフェスティバルで料理を作る。'],hint='the largest number since 〜 ＝ 始まって以来いちばん多い。',typ='内容と合うもの',sp=8,cols=1),
Q('問3','あなたは Lucy に返事のメールを書きます。次の〔条件〕に従って、<span class="box">A</span> に3文以上の英文を書きなさい。<div class="bx en">Hi, Lucy. Thank you for your e-mail.<br><span class="box">　　A　　</span><br>See you!</div><div class="bx">〔条件〕<br>① 1文目は、あなたの町であなたがいちばん好きな場所について、The place に続けて書く。<br>② 2文目以降は、①について具体的に、<b>2文以上</b>で書く。</div>','（例）'+K('The place which I like the best in my town is the library. There are a lot of books there. I often study there with my friends.'),['① 本文の the place which you like the best in your town を使う。you → I、your → my に変える。','The place which I like the best in my town ＋ is ＋ 場所。','② 1つめ：何があるか。There are a lot of 〜 there.','② 2つめ：そこで何をするか。I often 〜 there with my friends.'],hint='1文目は、本文の終わりの文をほとんどそのまま使える。',typ='返事のメール（3文以上）',sp=40,miss='1文目の is を忘れやすい。長い主語のあとに is。',figa=tbl([['場所','使える文'],['the park','We can enjoy playing soccer there.'],['the river','The river is very beautiful.'],['the station','There are many shops there.']])),
],intro='次は、Lucy があなたに送ったメールです。'+q5,introa=HD+a5)
# ================= 選択 大問2
def bar():
    D=[('Listen to English songs',30,45,60),('Watch English movies',50,40,35),('Read English books',15,20,10),('Use English apps',25,35,40)]
    f=F(400,190);f.raw('<path d="M34,14V150H392" fill="none" stroke="#222"/>')
    for v in range(0,71,10): y=150-v*1.9; f.raw('<path d="M34,%.1fH392" stroke="#ddd" stroke-width=".7"/><text x="29" y="%.1f" font-size="9" text-anchor="end">%d</text>'%(y,y+3,v))
    for i,(n,*v) in enumerate(D):
        for j,(z,c) in enumerate(zip(v,('#222','#fff','#9a9a9a'))):
            x=44+i*88+j*22; f.raw('<rect x="%d" y="%.1f" width="19" height="%.1f" fill="%s" stroke="#222"/><text x="%.1f" y="%.1f" font-size="9" text-anchor="middle">%d</text>'%(x,150-z*1.9,z*1.9,c,x+9.5,147-z*1.9,z))
        a,b=n.rsplit(' ',1); f.raw('<text x="%d" y="162" font-size="9.5" text-anchor="middle">%s</text><text x="%d" y="173" font-size="9.5" text-anchor="middle">%s</text>'%(76+i*88,a,76+i*88,b))
    for j,(n,c) in enumerate((('Sakura','#222'),('Midori','#fff'),('Hikari','#9a9a9a'))): f.raw('<rect x="%d" y="180" width="9" height="8" fill="%s" stroke="#222"/><text x="%d" y="188" font-size="10">%s</text>'%(110+j*80,c,123+j*80,n))
    f.raw('<text x="34" y="9" font-size="9">（％）</text>'); return f.svg(112)
s1,c1=psg('''Mei: I often study English by watching movies at home, // 家でよく映画を見て英語を勉強しているんだけど
but yesterday my father told me // きのう父に言われたの
that I was watching them too much. // 見すぎだよって。
Leo: Maybe he is worried // たぶん心配しているんだよ
because <span class="m">you go to bed late after watching movies</span>. // 映画を見たあと、寝るのがおそいから。
But my parents often watch movies with me, // でも、ぼくの両親はよくいっしょに映画を見るし
and <span class="m">they don't say anything about it</span>. // それについて何も言わないよ。
So I don't really understand ( ① ). // だから、なぜお父さんがそんなに心配するのか、よくわからないな。
Jun: I can understand his feelings. // ぼくはお父さんの気持ちがわかるよ。
Our teacher says // 先生が言っているよ
〔ア for　イ is　ウ to　エ it　オ us　カ important〕 sleep well. // よく眠ることは、わたしたちにとって大切だって。
Leo: I see. // なるほど。
What are other good ways to study English? // 英語を勉強する、ほかのよい方法は何だろう？
Jun: Let's find out about it. // 調べてみよう。''',{'( ① )':R('why he is so worried'),'〔ア for　イ is　ウ to　エ it　オ us　カ important〕':R('it is important for us to')})
s2,c2=psg('''Leo: I found a graph. // グラフを見つけたよ。
It shows the results of asking students in three schools, // 3つの学校の生徒にたずねた結果だよ
"How do you study English at home?" // 「家でどうやって英語を勉強しますか？」と。
Mei: In every school, // どの学校でも
more than 30% of the students watch English movies. // 30％をこえる生徒が英語の映画を見ているね。
Jun: Look at Hikari. // ヒカリ中学校を見て。
Watching English movies 〔ア as　イ popular　ウ is　エ listening　オ as　カ not〕 to English songs. // 英語の映画を見ることは、英語の歌を聞くことほど人気がないね。
Mei: Our teacher told us // 先生がわたしたちに言っていたよ
that <span class="m">listening to songs is a good way to study English</span> // 歌を聞くのは英語を勉強するよい方法だって
<span class="m">because we can learn words and sounds together</span>. // 言葉と音をいっしょに学べるから。
Leo: Yes, I remember. // うん、覚えているよ。
But <span class="m">some songs are too fast</span>, // でも、速すぎる歌もあるから
so it is not ( ② ) to understand every word. // すべての言葉がわかるのは、かんたんではないね。
I think we need to listen to them many times. // 何回も聞く必要があると思うよ。''',{'〔ア as　イ popular　ウ is　エ listening　オ as　カ not〕':R('is not as popular as listening'),'( ② )':R('easy')})
s3,c3=psg('''Mei: I've found another graph about our school, Sakura. // わたしたちのサクラ中学校についての、別のグラフを見つけたよ。
It shows how long students study English at home in a day. // 生徒が1日に家でどのくらい英語を勉強するかを示しているの。
Jun: As I expected, // 予想どおり
many students study for less than one hour. // 多くの生徒は、1時間より短いね。
Leo: 15% of the students study for one hour or more. // 15％の生徒は、1時間以上勉強しているよ。
That's great. // すごいね。
Jun: <span class="m">I've heard that studying a little every day</span> // 毎日少しずつ勉強するほうが
<span class="m">is better than studying for a long time once a week</span>. // 週に1回長く勉強するよりよいと聞いたことがあるよ。
Mei: I think so, too. // わたしもそう思う。''')
s4,c4=psg('''Jun: I've learned many ways to study English. // 英語を勉強する方法をたくさん学んだよ。
These graphs tell us the ( ③ ) of using English every day. // これらのグラフは、毎日英語を使うことの大切さを教えてくれるね。
Leo: I often watch movies, // ぼくはよく映画を見るけど
but I'll try listening to songs, too. // 歌を聞くこともやってみるよ。
Mei: I'll go to bed earlier. // わたしは、もっと早く寝るね。
Studying is important, // 勉強は大切だけど
but sleeping well is also important. // よく眠ることも大切だから。''',{'( ③ )':R('importance')})
T2=tbl([['How long?','0 min','1〜29 min','30〜59 min','60 min or more'],['Sakura（％）','10','35','40','15']])
NT='<div class="k0">（練習用に作成した資料）</div>'
sheet('es2',S,'英語（学校選択）　大問2　会話文・グラフ',[
Q('問1','〔1〕の ( ① ) にあてはまる最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','ウ　'+K('why he is so worried'),['レオの両親は、映画について何も言わない。','だから So（だから）「なぜそんなに心配するのか」がわからない。','疑問詞のあとは「主語＋動詞」：why he is 〜。'],['how he watches movies','who is so worried','why he is so worried','when he goes to bed'],hint='So（だから）の前の文が、わからない理由。',typ='会話に合う語句',sp=8,cols=2,pre='<b>〔1〕Mei、Leo、Jun が放課後に話しています。</b>'+s1,prea='<b>〔1〕</b>'+HD+c1),
Q('問2','〔1〕の〔　〕内のすべての語を正しい順序に並べかえて、〔　〕内の<b>3番目</b>と<b>5番目</b>にくる語の記号を書きなさい。','3番目 カ　　5番目 オ',['It is … for 人 to 〜 ＝「人が〜することは…だ」。','it → is → important → for → us → to → sleep well','「わたしたちにとって、よく眠ることは大切だ」'],hint='It is 〜 for 人 to …… の形。',typ='並べかえ',sp=16,figa=blk('it','is','<b class="r">important</b>','for','<b class="r">us</b>','to')),
Q('問3','グラフの内容に合うように、〔2〕の〔　〕内のすべての語を並べかえて、〔　〕内の<b>2番目</b>と<b>4番目</b>にくる語の記号を書きなさい。','2番目 カ　　4番目 イ',['ヒカリ中：映画 35％、歌 60％。映画のほうが少ない。','not as 〜 as … ＝「…ほど〜ではない」。','is → not → as → popular → as → listening'],hint='ヒカリ中は、映画と歌のどちらが多い？',typ='グラフに合う並べかえ',sp=16,figa=blk('is','<b class="r">not</b>','as','<b class="r">popular</b>','as','listening'),miss='as 〜 as（同じくらい）と、not as 〜 as（〜ほどではない）を区別する。',cols=2,pre='<b>〔2〕次の日、グラフを見ながら話しています。</b><div>'+bar()+'</div>'+NT+s2,prea='<b>〔2〕</b>'+c2),
Q('問4','〔2〕の ( ② ) にあてはまる最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','ア　'+K('easy'),['「速すぎる歌もある」→ 全部わかるのは「かんたんではない」。','前に not がある。not ＋ easy ＝ かんたんではない。','difficult を選ぶと「むずかしくない」になり、逆の意味。'],['easy','difficult','wrong','late'],hint='前に not があることに注意。',typ='語を選ぶ',sp=8),
Q('問5','〔3〕の会話とグラフの内容と合うものを、次のア〜エの中から一つ選び、その記号を書きなさい。','ウ',['ア　グラフを作った（made）→ 見つけた（found）。×','イ　1時間以上は 15％。20％より少ない。×','ウ　I\'ve heard（聞いたことがある）＝ そう考える人がいる。○','エ　「毎日1時間以上しなければならない」とは言っていない。×'],['Mei made a graph about how long students in Sakura study English.','More than 20% of the students in Sakura study English for one hour or more.','Jun says that some people think studying a little every day is a good way.','Leo thinks every student must study English for more than one hour every day.'],hint='数字の文は、表でたしかめる。',typ='会話・グラフの内容',sp=8,cols=1,pre='<b>〔3〕Mei が、別のグラフを見せています。</b><div>'+T2+'</div>'+NT+s3,prea='<b>〔3〕</b>'+c3),
Q('問6','〔4〕の ( ③ ) にあてはまる最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','イ　'+K('importance'),['the ( ③ ) of 〜 ＝「〜の（　）」。the と of の間には、名詞が入る。','名詞は importance（大切さ）だけ。','ア・エ は形容詞、ウ は副詞。'],['important','importance','importantly','more important'],hint='the 〜 of の間に入る品詞は？',typ='品詞で選ぶ',sp=8,cols=2,pre='<b>〔4〕話し合いの続きです。</b>'+s4,prea='<b>〔4〕</b>'+c4),
Q('問7','〔1〕〜〔4〕の会話の内容と合うように、(1)、(2) の英語に続く最も適切なものを、それぞれア〜エの中から一つずつ選び、その記号を書きなさい。<div class="en">(1)　Leo thinks that Mei\'s father may be worried because<br>　ア　Mei doesn\'t study other subjects.　　イ　Mei doesn\'t go to bed early.<br>　ウ　movies are very expensive.　　エ　Mei watches movies with Leo.<br>(2)　According to their teacher,<br>　ア　watching movies is better than listening to songs.<br>　イ　students can learn both words and sounds from songs.<br>　ウ　students should sing English songs at school every day.<br>　エ　some songs are too fast for students.</div>','(1) イ　　(2) イ',['(1) 〔1〕のレオ：you go to bed late（寝るのがおそい）→ doesn\'t go to bed early。','(2) 〔2〕のメイ：Our teacher told us …… words and sounds together → both words and sounds。','(2) の エ は、先生ではなくレオの言葉。'],hint='「だれが言ったか」を本文でさがす。',typ='内容に合う英文を完成させる',sp=8,miss='late（おそい）→ not early（早くない）のように、言いかえてある。'),
Q('問8','次は、後日の Mei と Leo の会話です。自然な会話になるように、（　）に適切な<b>3語以上</b>の英語を書きなさい。<div class="bx en"><b>Leo</b>　Let\'s sing English songs together at the school festival.<br><b>Mei</b>　Great! We should practice every day.<br><b>Leo</b>　Of course. I\'m looking （　　　　　　　　　　　　　） English songs with you.</div>',K('forward to singing'),['look forward to 〜 ＝「〜を楽しみに待つ」。','to のあとは ing 形：singing。','I\'m looking forward to singing English songs with you.'],hint='look で始まる「楽しみにする」の形。',typ='3語以上の英語',sp=16,miss='× forward to sing。この to のあとは ing 形。'),
])
# ================= 選択 大問3
q6,a6=psg('''Hello, my name is Paul Green. // こんにちは、ポール・グリーンです。
I was a teacher in the U.K. for six years. // わたしは6年間、イギリスで教師をしていました。
I taught many students every day. // 毎日たくさんの生徒を教えていました。
I was busy, but I loved my job. // 忙しかったですが、仕事が大好きでした。

One day, I saw a TV program // ある日、テレビ番組を見ました
about children in a small village in Africa. // アフリカの小さな村の子どもたちについての。
They wanted to study, but they had no school. // 彼らは勉強したかったのですが、学校がありませんでした。
【 ① 】 // 彼らは先生と、大きな木の下にすわっていました。
<span class="m">Under the tree</span>, they studied for only one hour a day. // その木の下で、1日に1時間だけ勉強していました。
I was sad to see them. // それを見て悲しくなりました。
The teacher in the program said, // 番組の先生は言いました
"Children can change the world if they can study. // 「子どもは、勉強できれば世界を変えられます。
We need more teachers." // もっと先生が必要です」

The program had a strong impact on me. // その番組は、わたしに強い衝撃をあたえました。
【 ② 】 // 子どもたちとその先生の言葉が、忘れられませんでした。
<span class="m">So I looked for more information</span> on the internet. // だから、インターネットでもっと情報をさがしました。
In some villages, // ある村では
children can't study because they don't have ( A ) books. // 十分な本がないので、子どもが勉強できません。
In other villages, there are not ( A ) teachers. // ほかの村では、十分な先生がいません。
<span class="m">After I learned these things, I decided to go to the village.</span> // これらのことを知ったあと、その村に行くことを決めました。

Six months later, I began to work there. // 6か月後、そこで働き始めました。
<span class="m">There was a lot of work to do.</span> // することがたくさんありました。
Many children were learning English for the first time, // 多くの子どもは、はじめて英語を学んでいたので
so I 〔ア possible　イ as　ウ spoke　エ as　オ slowly〕. // できるだけゆっくり話しました。
When I began to work there, // そこで働き始めたとき
I thought the children were not happy. // 子どもたちは幸せではないと思っていました。
【 ③ 】 // 幸せになるには、多くのものが必要だと思っていました。
<span class="m">However, soon my feelings changed.</span> // しかし、すぐに気持ちが変わりました。

One day, I said to a boy, // ある日、男の子に言いました
"I'm sorry. We don't have good desks." // 「ごめんね。いい机がないね」
He said, "We were not ( B ) before, // 彼は言いました「前は運がよくなかったけど
but now we are ( B ) <span class="m">because you came here</span>. // 今は運がいいよ。先生が来てくれたから。
I want to be a teacher like you." // ぼくは先生のような先生になりたい」
On another day, a girl said, // 別の日、女の子が言いました
<span class="m">"I want to be a doctor</span> // 「わたしは医者になりたいの
because many people in my village are sick. // 村に病気の人がたくさんいるから。
<span class="m">So I study hard every day."</span> // だから毎日一生けん命勉強しているの」
They were smiling. <u>I was very moved.</u> // 彼らは笑顔でした。わたしはとても感動しました。
<span class="m">They didn't have many things,</span> // 彼らは多くのものを持っていませんでしたが
<span class="m">but they were studying hard for their dreams.</span> // 夢のために一生けん命勉強していました。

I went to the village to teach, // わたしは教えるために村に行きました
but I learned an important thing from the children. // でも、子どもたちから大切なことを学びました。
<span class="m">Having a dream gives us power.</span> // 夢を持つことは、わたしたちに力をくれます。
What is your dream? // あなたの夢は何ですか？''',{'【 ① 】':'【①】'+R('They were sitting under a big tree with their teacher.'),'【 ② 】':'【②】'+R('I could not forget the children and the words of the teacher.'),'【 ③ 】':'【③】'+R('I thought they needed many things to be happy.'),'( A )':R('enough'),'( B )':R('lucky'),'〔ア possible　イ as　ウ spoke　エ as　オ slowly〕':R('spoke as slowly as possible')})
sheet('es3',S,'英語（学校選択）　大問3　スピーチの読み取り',[
Q('問1','本文中の【 ① 】〜【 ③ 】にあてはまる最も適切な文を、次のア〜カの中から一つずつ選び、その記号を書きなさい。なお、同じ記号を2度以上使うことはありません。','①　オ　　②　ア　　③　エ',['①　すぐあとに Under the tree（その木の下で）。前に「木」が出てくる オ。','②　すぐあとに So I looked for more information。調べた理由になる ア。','③　すぐあとに However, my feelings changed。変わる前の考え エ。','イ・ウ・カ は、本文の内容と合わない。'],['I could not forget the children and the words of the teacher.','They had new desks and many computers.',"I didn't want to watch TV any more.",'I thought they needed many things to be happy.','They were sitting under a big tree with their teacher.','They were taught by many good teachers.'],hint='空欄のすぐあとの言葉（the tree、So、However）を見る。',typ='文を入れる',sp=8,cols=1),
Q('問2','本文中の ( A )、( B ) にそれぞれ共通してあてはまる最も適切な語を、次のア〜カの中から一つずつ選び、その記号を書きなさい。','A　イ '+K('enough')+'　　B　エ '+K('lucky'),['A　本も先生も「足りない」。not enough ＝ 十分ではない。','B　「先生が来てくれたから、今は（　）」。よいことなので、運がいい。','どちらも、2か所に入れて意味が通るかを確かめる。'],['easy','enough','famous','lucky','angry','lonely'],hint='2か所のどちらにも合う語を選ぶ。',typ='共通する語',sp=8,cols=3),
Q('問3','〔　〕内のすべての語を、本文の流れに合うように正しい順序に並べかえて、〔　〕内の<b>1番目</b>と<b>3番目</b>にくる語の記号を書きなさい。','1番目 ウ　　3番目 オ',['as 〜 as possible ＝「できるだけ〜」。','spoke → as → slowly → as → possible','「できるだけゆっくり話した」'],hint='「できるだけ〜」の形を思い出す。',typ='並べかえ',sp=16,figa=blk('<b class="r">spoke</b>','as','<b class="r">slowly</b>','as','possible'),miss='as slowly as I could も同じ意味。'),
Q('問4','下線部 I was very moved. とありますが、そのように感じた理由として最も適切なものを、次のア〜エの中から一つ選び、その記号を書きなさい。','ウ',['すぐあとの文が理由。','多くのものを持っていない → でも、夢のために一生けん命勉強していた。','これをまとめたのが ウ。','イ の「子どもたち全員が医者」は、言いすぎ。'],['村にいい机がなく、子どもたちが悲しんでいたから。','村の子どもたち全員が、医者になろうとしていたから。','ものが少なくても、子どもたちが夢のために一生けん命勉強していたから。','子どもたちが、イギリスの学校に行くことになったから。'],hint='下線のすぐあとの2文を読む。',typ='理由',sp=8,cols=1),
Q('問5','本文の内容に関する次の質問に、英語で答えなさい。<br><span class="en">Why does the girl study hard every day?</span>',K('Because she wants to be a doctor.'),['女の子の言葉：I want to be a doctor …. So I study hard every day.','So（だから）の前が理由。','Why の質問には Because で答える。I want → she wants に変える。'],hint='So I study hard のすぐ前を見る。',typ='英語の質問に答える',sp=18,miss='× Because I want …　女の子のことなので she wants。'),
Q('問6','本文の内容と合う文の組み合わせとして最も適切なものを、次のア〜カの中から一つ選び、その記号を書きなさい。<div class="bx en">(a)　Paul got more information before he decided to go to the village.<br>(b)　There was not much work to do when Paul began to work in the village.<br>(c)　Paul thinks that people can get power by having a dream.<br>(d)　Paul has worked as a teacher in the U.K. for six years, and he is still there.</div>','イ　(a)(c)',['(a)　調べてから、行くと決めた。○','(b)　a lot of work（たくさんの仕事）。×','(c)　Having a dream gives us power.　○','(d)　「今もイギリスにいる」×。was a teacher（過去）。'],['(a)(b)','(a)(c)','(a)(d)','(b)(c)','(b)(d)','(c)(d)'],hint='(a)〜(d) に、先に○×をつける。',typ='内容と合う組み合わせ',sp=8,cols=3),
],intro='次は、Paul Green さんが、日本の中学生に向けて行ったスピーチです。（練習用に作成した文章）'+q6,introa=HD+a6)
# ================= 選択 大問4
q7,a7=psg('''Plastic waste is a big problem around the world. // プラスチックごみは、世界中で大きな問題です。
A lot of plastic goes into the sea, // たくさんのプラスチックが海に入り
and sea animals are suffering from it. // 海の動物が苦しんでいます。
For example, some of them eat plastic by mistake. // たとえば、まちがってプラスチックを食べる動物もいます。
There are many things that we can do about this problem, // この問題について、できることはたくさんあり
and we should do something. // わたしたちは何かするべきです。
<u>What do you think about this idea?</u> // この考えについて、どう思いますか？''')
q8,a8=psg('''Many junior high school students use smartphones every day. // 多くの中学生が、毎日スマートフォンを使います。
Some of them use smartphones for a long time at night. // 夜に長い時間使う人もいます。
Some people say // こう言う人がいます
that junior high school students should stop using smartphones after 9 p.m. // 中学生は、夜9時以降にスマートフォンを使うのをやめるべきだと。
<u>What do you think about this idea?</u> // この考えについて、どう思いますか？''')
m1='I agree with this idea. We can do something to solve this problem. For example, we should use our own bags when we go shopping. Also, we should not buy plastic bottles so often. If all people try to do such little things, we will not throw away so much plastic.'
m2='I agree with this idea. I have two reasons. First, using smartphones at night is bad for our eyes. Second, we can sleep well if we stop using them early. If we sleep well, we can study hard at school the next day. So we should stop using smartphones after 9 p.m.'
cnt=lambda s:len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'.]*",s.replace('p.m.','pm')))
print('words',cnt(m1),cnt(m2))
tp=lambda *r:tbl([['文','書くこと']]+[list(x) for x in r]).replace('<td>','<td style="text-align:left">')
sheet('es4',S,'英語（学校選択）　大問4　自由英作文',[
Q('練習1','次の英文を読んで、下線部の質問に対するあなたの考えを、その理由が伝わるように、<b>40語以上50語程度</b>の英語で書きなさい。<div class="bx">'+q7+'</div>','（例・%d語）'%cnt(m1)+K(m1),['まず、賛成か反対かを決める。できることを例に出しやすいのは「賛成」。','下の型に、できることを2つ入れる。','should のあとは動詞の原形。If の文の中は現在形。','書いたら語数を数える。記号は数えない。'],hint='I agree with this idea. で始める。',typ='環境問題（できることを2つ）',sp=66,prea='<b>問題の英文（練習1）</b>'+a7,figa='',miss='× I agree this idea.　○ I agree with this idea.'),
Q('練習2','次の英文を読んで、下線部の質問に対するあなたの考えを、その理由が伝わるように、<b>40語以上50語程度</b>の英語で書きなさい。<div class="bx">'+q8+'</div>','（例・%d語）'%cnt(m2)+K(m2),['賛成か反対か → 理由は2つ、の順で書く。','理由1 First, …　理由2 Second, …　と番号をつけると、読みやすい。','理由の例：目に悪い／よく眠れる／勉強の時間が増える。','反対のときは I don\'t agree with this idea. で始める。例：友だちと宿題の話ができる。'],hint='First, …… Second, …… の形で理由を2つ書く。',typ='賛成・反対（理由を2つ）',sp=66,prea='<b>問題の英文（練習2）</b>'+a8,miss='同じ理由を2回書かない。ちがう理由を2つ出す。'),
],intro='',introa='<b>この型に入れれば、40語をこえる</b>'+tp(['1','I agree with this idea.（賛成です）'],['2','We can do something to solve this problem. ／ I have two reasons.'],['3','For example, we should 〜. ／ First, 〜.'],['4','Also, we should 〜. ／ Second, 〜.'],['5','If all people try to do such little things, 〜. ／ So we should 〜.']))
print('全単語',' '.join('%s=%s'%(a,LX.get(a) or ekana.kana(a)) for a in sorted(WD)))
save('eng'); print('読みなし',sorted(MISS))
