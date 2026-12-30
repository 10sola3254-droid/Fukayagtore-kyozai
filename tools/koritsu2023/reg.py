import json,re,os,shutil,subprocess,glob
P='/home/claude/fukayagtore-kyozai/';G=P+'public/';M=G+'materials.json'
shutil.copytree(G+'drill/img/2023g',G+'drill/img/2023s',dirs_exist_ok=True)
L=open(M,encoding='utf8').read().split('\n')
assert not any('2023入試/' in x for x in L)
K='公立入試対策';R=[]
for t in('過去問','類題プリント（大問別）'):
    for s in '数学 英語 国語 理科 社会'.split(): R.append({'教科':K,'フォルダ':f'2023入試/{t}/{s}'})
def add(fo,u,t,url): 
    assert os.path.exists(G+url),url
    R.append({'教科':K,'フォルダ':'2023入試/'+fo,'単元':'2023年 公立高校入試'+u,'細かい単元':t,'URL':url})
GA,SE='（学力検査問題）','（学校選択問題）'
def kako(s,b,u,ka,te=None,yo=None,li=None):
    f='過去問/'+s;m=f'materials/nyushi-2023-{b}-'
    add(f,u,'問題',m+'mondai.pdf')
    if yo: add(f,u,f'読み方マップ（長文は設問が先・読む順番と読む所に色 {yo}）',m+'yomikata.pdf')
    if li: add(f,u,'リスニング台本（音声・和訳・根拠マーカー・ヒントつき）',li)
    add(f,u,ka,m+'kaisetsu.pdf')
    if te: add(f,u,te,m+'teinei.pdf')
kako('数学','sugaku',GA,'くわしい解説（ステップごとに図で見せる解説・答案の書き方つき 大問1〜4）','とてもていねいな解説（はじめての人向け・1行ずつ表と図で 大問1〜4）')
kako('数学','sugaku-sentaku',SE,'くわしい解説（大問1〜5・ステップごとの図解つき）','とてもていねいな解説（はじめての人向け・1行ずつ表と図で 大問1〜5）')
kako('英語','eigo',GA,'くわしい解説（大問1〜5・聞かれていること・スラッシュ訳・根拠を色でつなぐ・選択肢の○×）','とてもていねいな解説（英語が苦手な人向け・読む所だけ1語ずつ意味つき 大問1〜5）','大問3〜5','listen/nyushi-2023-eigo.html')
kako('英語','eigo-sentaku',SE,'くわしい解説（大問1〜4・聞かれていること・スラッシュ訳・根拠を色でつなぐ・選択肢の○×）','とてもていねいな解説（英語が苦手な人向け・読む所だけ1語ずつ意味つき 大問1〜4）','大問2・3','listen/nyushi-2023-sentaku-listening.html')
kako('国語','kokugo',GA,'くわしい解説（大問1〜4・本文の根拠を原寸で・古文は1文ずつ現代語訳）',None,'大問1・3・4')
kako('理科','rika',GA,'くわしい解説（聞かれていること・図で見る・答え・ステップ・関連する語句 大問1〜5）','とてもていねいな解説（くわしい解説でもわからない人向け・図とステップで1つずつ 大問1〜5）')
kako('社会','shakai',GA,'社会過去問 くわしい解説（図に書きこみ版：1問1ページ・吹き出し・計算つき 大問1〜6）')
AB='（A 型の確認・B 本番と同じ形）'
T={('数学','sugaku',' 数学 類題プリント'):['大問1 計算・小問集合（A 型の確認16型×2問・B 本番と同じ形16問）','大問2 作図・文字式の説明'+AB,'大問3 数の性質'+AB,'大問4 空間図形（直方体と動く点）'+AB],
('数学','sugaku-sentaku',' 数学《学校選択問題》 類題プリント'):['大問1 小問集合（A 型の確認10型×2問・B 本番と同じ形10問）','大問2 作図・証明'+AB,'大問3 数の性質'+AB,'大問4 関数'+AB,'大問5 空間図形（直方体と動く点）'+AB],
('英語','eigo',' 英語 類題プリント'):[None,'大問2 日本語のメモ → 英語メール（さそい・断る返信）'+AB,'大問3 外国の行事の発表（文の挿入・並べかえ）'+AB,'大問4 行き先を決める話し合い（指示語・表の計算・並べかえ・内容一致）'+AB,'大問5 ALT のスピーチ（ぬき出し・できごとの順番・3文以上の英作文）'+AB],
('英語','eigo-sentaku',' 英語《学校選択問題》 類題プリント'):[None,'大問2 行き先を決める話し合い（並べかえ・表の計算・英問英答・会話の空欄）'+AB,'大問3 長文 ものの歴史と文化（英問英答・語形変化・文の補充・まとめ文）'+AB,'大問4 自由英作文（どちらがよいか＋理由 40〜50語）'+AB],
('国語','kokugo',' 国語 類題プリント'):['大問1 小説（心情・気づいたこと・理由・表現）'+AB,'大問2 漢字・主語・俳句の季節・インタビュー'+AB,'大問3 論説文（説明・理由・記述・まとめの空欄）'+AB,'大問4 古文（だれの動作か・現代仮名遣い・内容）'+AB,'大問5 作文（資料を読んで考えを書く）'+AB],
('理科','rika',' 理科 類題プリント'):['大問1 小問集合'+AB,'大問2 天気図・海風・偏西風'+AB,'大問3 エンドウの遺伝'+AB,'大問4 酸化銅の還元'+AB,'大問5 光の反射・凸レンズ'+AB],
('社会','shakai',' 社会 類題プリント'):['大問1 世界地理'+AB,'大問2 日本地理'+AB,'大問3 歴史 古代〜近世'+AB,'大問4 歴史 近現代'+AB,'大問5 公民'+AB,'大問6 三分野総合'+AB]}
for (s,b,u),v in T.items():
    for i,t in enumerate(v,1):
        if t: add('類題プリント（大問別）/'+s,u,t,f'materials/nyushi-2023-{b}-ruidai-{i}.pdf')
        else: assert not os.path.exists(G+f'materials/nyushi-2023-{b}-ruidai-{i}.pdf')
at=max(i for i,x in enumerate(L) if '"フォルダ": "2024入試/' in x)+1
if not L[at-1].rstrip().endswith(','): L[at-1]+=','
L[at:at]=['  '+json.dumps(r,ensure_ascii=False)+',' for r in R]
# 裏技集
E={'koritsu-yuurika':['学力 大問1⑸'],'koritsu-chokusen':['選択 大問4⑵②'],'koritsu-taiseki':['選択 大問5⑵'],'rika-hiku':['大問4 問4⑴'],'rika-hanbun':['大問1 問4'],'rika-tani':['大問1 問7'],'rika-hi':['大問4 問4⑵']}
old=[]
for t,q in E.items():
    i=[i for i,x in enumerate(L) if re.search(r'kakomon-urawaza-'+t+r'(-r\d+)?\.pdf',x)];assert len(i)==1,(t,i);i=i[0]
    r=json.loads(L[i].strip().rstrip(','));o=r['URL'];m=re.search(r'-r(\d+)\.pdf',o);u=f'materials/kakomon-urawaza-{t}-r{int(m[1])+1 if m else 2}.pdf'
    r['出題'].append(['2023年度',q]);n=sum(len(b) for _,b in r['出題']);r['細かい単元']=re.sub(r'過去問\d+問',f'過去問{n}問',r['細かい単元']);r['URL']=u
    shutil.copy(f'/home/claude/w/u_kakomon-urawaza-{t}.pdf',G+u);os.remove(G+o);old.append(o);L[i]='  '+json.dumps(r,ensure_ascii=False)+(',' if L[i].rstrip().endswith(',') else '')
i=max(i for i,x in enumerate(L) if '"見出し": "理科の裏技"' in x)
b={'教科':K,'フォルダ':'裏技集','単元':'過去問で使える裏技','見出し':'理科の裏技','むずかしさ':'超簡単','細かい単元':'覚えておくと計算がいらない（凸レンズ・北極星）（過去問1問）','出題':[['2023年度',['大問5 問3']]],'URL':'materials/kakomon-urawaza-rika-kimari.pdf'}
shutil.copy('/home/claude/w/u_kakomon-urawaza-rika-kimari.pdf',G+b['URL']);L.insert(i+1,'  '+json.dumps(b,ensure_ascii=False)+',')
s='\n'.join(L);s=re.sub(r',(\s*\])\s*$',r'\1\n',s);json.loads(s);open(M,'w',encoding='utf8').write(s)
f=G+'app.js';s=open(f,encoding='utf8').read()
for a,b in(('"2024": "drill/eigo.html?y=2024" };','"2024": "drill/eigo.html?y=2024", "2023": "drill/eigo.html?y=2023" };'),('（年度のフォルダがない 2021〜2023 は、行を足す）','（年度のフォルダがない 2021・2022 は、行を足す）'),('年度のフォルダがない 2023〜2021 の行','年度のフォルダがない 2022・2021 の行')):
    assert s.count(a)==1,a;s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s);print(len(R),old)
