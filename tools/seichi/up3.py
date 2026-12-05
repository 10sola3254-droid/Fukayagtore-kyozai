# -*- coding: utf-8 -*-
"""正智深谷 英語・国語を「新プロンプト形式」（r3）にする変換と組版。
1問ごとに：見出しの帯 → 聞かれていること → 問題 → 答え → この問題で使う型 → 最初の一手の理由
→ ステップ（各ステップに専用の図。そのステップで新しく出たものを赤・緑で強調）→ 関連する語句・間違えやすい！
データ（e年_回.py / k年_回.py）はそのまま使い、型・最初の一手・ステップ図をここで足す。
特定の問題だけ手で直すときは over3.py の OVER[(ファイル名, 大問id, 問番号)] に書く。
"""
import re, html, os
from weasyprint import HTML
import seigen
from seigen import mk, CSS

CSS3 = CSS + r"""
.qband { background: #1F4E79; color: #fff; font-weight: bold; font-size: 10.5pt; padding: 1mm 2.5mm; border-radius: 1mm; margin-bottom: 1.4mm; }
.kata3 { border: 1.2pt solid #1F4E79; background: #f2f6fb; border-radius: 1mm; padding: 1mm 2mm; margin-top: 1.4mm; font-size: 9.3pt; }
.kata3 .cap { display: inline-block; background: #1F4E79; color: #fff; font-size: 8pt; font-weight: bold; padding: 0 1.6mm; border-radius: 0.8mm; margin-bottom: 0.6mm; }
.first3 { border-left: 3pt solid #C07000; padding: 0.6mm 2mm; margin-top: 1.4mm; font-size: 9.3pt; }
.first3 b { color: #C07000; margin-right: 1.5mm; }
.memo { color: #2E7D32; font-size: 8pt; margin-left: 1.5mm; }
.why { color: #2E7D32; font-size: 8.8pt; }
.fgcap { font-size: 7.5pt; color: #2E7D32; font-weight: bold; text-align: left; margin-bottom: 0.4mm; }
.box3 .q3 { color: #aaa; font-size: 12pt; text-align: center; }
.box3 > div.new { border: 1.6pt solid #C00000; background: #fff8f8; }
.card.dim { border-color: #bbb; background: #fafafa; color: #333; }
table.t tr.new td { background: #fff6b3; }
.newtag { display: inline-block; background: #C00000; color: #fff; font-size: 6.8pt; padding: 0 1mm; border-radius: 0.6mm; margin-left: 1mm; }
"""

COPY3 = ("※入試問題の著作権は、出題者および各原著作者に帰属します。"
         "解説・類題・図解・構成の著作権は学習空間　深谷上柴教室に帰属します。")

def plain(s):
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("[[", "").replace("]]", "").replace("{{", "").replace("}}", "")
    return html.unescape(s).strip()

# ------------------------------------------------------------------ 図の段階表示
def _strip_marks(f):
    f = f.replace('class="mk"', 'class=""').replace("class='mk'", "class=''")
    f = _q(f)
    f = re.sub(r'<td class="o">[^<]*</td>', '<td class="x">？</td>', f)
    f = re.sub(r'<td class="x">[^<？]*</td>', '<td class="x">？</td>', f)
    f = f.replace('card on', 'card').replace(' on"', '"')
    return f

def _q(f):
    return re.sub(r'<span class="r">.*?</span>', '<span style="color:#aaa">？</span>', f)

def _hide_answer(f):
    f = _q(f)
    f = re.sub(r'<td class="o">[^<]*</td>', '<td class="x">？</td>', f)
    f = f.replace('card on', 'card')
    return f

def _box3_stage(f, k):
    """box3（聞かれていること｜本文の根拠｜答え）を k 個目まで見せる。k 個目を赤わく"""
    m = re.match(r'(<div class="box3">)(.*)(</div>)$', f.strip(), re.S)
    if not m:
        return None
    inner = m.group(2)
    cells = re.findall(r'<div>(<b>.*?</b>.*?)</div>(?=<div>|$)', inner, re.S)
    if len(cells) != 3:
        return None
    out = ""
    for i, c in enumerate(cells):
        head = re.match(r'<b>(.*?)</b>', c).group(1)
        body = c[c.index("</b>") + 4:]
        if i >= k:
            body = '<span style="color:#aaa">？</span>'
        new = i == k - 1
        st = "border:1.6pt solid #C00000;background:#fff8f8" if new else "border:0.8pt solid #1F4E79"
        out += (f'<div style="{st};border-radius:1mm;padding:0.6mm 1.6mm;text-align:left;font-size:8.8pt">'
                f'<b style="color:#1F4E79;font-size:7.8pt">{head}</b>{"<span class=newtag>NEW</span>" if new and k > 1 else ""}<br>{body}</div>')
        if i < 2:
            out += '<div class="arrow" style="text-align:center;line-height:1">↓</div>'
    return out


def _flow_stage(f, k, total):
    parts = re.split(r'(?=<div class="card c\d" style="display:block)', f)
    head, items = parts[0], parts[1:]
    if len(items) < 2:
        return None
    n = max(1, round(len(items) * k / total))
    out = head
    for i, it in enumerate(items[:n]):
        it = re.sub(r'<div class="arrow"[^>]*>↓</div>$', "", it) if i == n - 1 else it
        if i < n - 1 or k < total:
            it = it.replace('<span class="r">', '<span>')
        if i == n - 1 and k > 1:
            it = it.replace('class="card c', 'class="card on c', 1)
        out += it
    if n < len(items):
        out += '<div class="arrow" style="text-align:center">↓</div><div class="card dim" style="display:block;margin:0.6mm 0;text-align:center;color:#aaa">？</div>'
    return out

def stage_fig(fig, k, total):
    """k=1..total。1：形だけ（印なし） 中間：根拠（黄色マーカー・×）まで 最後：答え（赤）まで"""
    if not fig:
        return ""
    f = mk(fig) if ("[[" in fig or "{{" in fig) else fig
    if 'class="box3"' in f:
        kk = 1 if k == 1 else (3 if k == total else 2)
        r = _box3_stage(f, kk)
        if r:
            return r
    if 'style="display:block' in f and f.count('class="card') >= 2 and "<table" not in f:
        r = _flow_stage(f, k, total)
        if r:
            return r
    if k == total:
        return f
    if k == 1:
        f = _strip_marks(f)
        if "<table" not in f:
            f = re.sub(r'class="card c\d', 'class="card dim', f).replace('class="card "', 'class="card dim"')
        return f
    return _hide_answer(f)

# ------------------------------------------------------------------ 型・最初の一手
def classify(subj, d, q):
    t = d["title"]; s = plain(q["ttl"] + " " + q["ask"])
    if subj == "e":
        if "アクセント" in t: return "accent"
        if "強く読む語" in t: return "stress"
        if "発音" in t: return "hatsuon"
        if "適語" in t: return "tekigo"
        if "書きかえ" in t: return "kakikae"
        if "会話" in t and "長文" not in t: return "kaiwa"
        if "並べかえ" in t: return "narabe"
        if re.search(r"一致しない|当てはまらない|適切でない|合わない", s): return "naiyo_x"
        if re.search(r"一致|合うもの|内容", s) and not re.search(r"指す|さす|下線", s): return "naiyo"
        if "タイトル" in s: return "title"
        if re.search(r"入れる位置|入る位置", s): return "sounyu"
        if re.search(r"並べかえ|順番|順に", s): return "junban"
        if re.search(r"指す|さす|指示|の内容|省略", plain(q["ttl"])) or re.search(r"^(this|these|it|they|him|do that|such)", plain(q["ttl"])): return "shiji"
        if re.search(r"空欄|（　）|\(　\)|共通の語|省略", s): return "kuuran"
        if re.search(r"理由|なぜ|目的", s): return "riyu"
        if re.search(r"意味", s): return "imi"
        if re.search(r"\d{4}年|\d+日|会う日|出会った日|前日|後に知った|何時|復帰した年", s): return "suuji"
        return "chou"
    # 国語（まず小見出し ttl で決め、決まらなければ設問文も見る）
    kobun = "古文" in t
    tt = plain(q["ttl"])
    for src in (tt, s):
        r = _kclass(src, kobun, t)
        if r:
            return r
    return "kogo" if kobun else "iikae"

def _kclass(s, kobun, t):
    if "和歌" in s and "作者" not in s or "返歌" in s or "連歌" in s or "掛詞" in s: return "waka"
    if re.search(r"作者|文学史|作品|冒頭|成立|編者|百人一首", s): return "bungakushi"
    if "かなづかい" in s: return "kanazukai"
    if "異名" in s: return "kogo"
    if "読み" in s: return "yomi"
    if re.search(r"漢字|画数", s): return "kanji"
    if re.search(r"接続語|つなぎ", s): return "setsuzoku"
    if re.search(r"空欄|に入る", s): return "kuuran"
    if re.search(r"文の位置|入る位置|入れる位置", s): return "sounyu"
    if re.search(r"四字熟語|慣用句|ことわざ|類義語|対義語|カタカナ語", s): return "goi"
    if "敬語" in s or "謙譲" in s: return "keigo"
    if re.search(r"活用|品詞|識別|「に」|「だ」|「まで」|助動詞|形容詞|形容動詞|呼応|擬態語|擬音", s): return "bunpo"
    if "俳句" in s: return "haiku"
    if "話し合い" in s: return "hanashiai"
    if re.search(r"間違っている|誤っている|適当でない|適さない|あてはまらない|当てはまらない|正しくない", s): return "naiyo_x"
    if kobun:
        if re.search(r"だれ|主語|主人公|人物", s): return "shugo"
        if re.search(r"理由|なぜ", s): return "riyu"
        if re.search(r"内容|特色|合う|一致", s): return "naiyo"
        return None
    if re.search(r"指示|「それ」|「こうした|「そんな|「その", s): return "shiji"
    if re.search(r"理由|なぜ", s): return "riyu"
    if re.search(r"心情|気持ち|気配", s): return "shinjo"
    if re.search(r"語句の意味|」の意味", s): return "goku"
    if re.search(r"特色|特徴|表現技法|表現", s): return "hyougen"
    if re.search(r"内容|合うもの|趣旨|筆者の考え|会話", s): return "naiyo"
    return None

K = {
 # ---------- 英語
 "hatsuon": (["見出し語を声に出して、下線部の音を決める", "選択肢の下線部だけを1つずつ読み比べる", "つづりではなく「音」が同じものを選ぶ"],
             "見出し語の下線部の音", "基準の音が決まれば、あとは比べるだけで選べるから"),
 "accent": (["語を音節（母音のかたまり）に区切る", "いちばん強く読む位置に印をつける", "同じ位置のもの・ちがう位置のものを分ける"],
            "それぞれの語の音節の数", "音節に区切ると強く読む位置を比べやすいから"),
 "stress": (["質問（または前の文）で何を聞いているかを見る", "答えの中で「新しい情報」の語に印をつける", "その語を強く読むと決める"],
            "相手の質問", "答えの中心（新しい情報）をいちばん強く読むから"),
 "tekigo": (["空所の前後の語（主語・時を表す語・前置詞）に印をつける", "使う文法「{ttl}」の形を思い出す", "選んだ語を入れて全文を訳し、意味が通るか確かめる"],
            "空所のすぐ前と後ろの語", "文の形を決める手がかりが空所のとなりにあるから"),
 "kakikae": (["上の文の意味をつかむ", "「{ttl}」の決まった形に当てはめる", "下の文を訳して、上の文と同じ意味か確かめる"],
             "上の文と下の文でちがう部分", "ちがう部分がわかれば、使う文法が決まるから"),
 "kaiwa": (["空所のすぐ後ろの相手の返事を読む", "その返事に合う質問・発言を選ぶ", "前から通して読み、会話の流れを確かめる"],
           "空所のすぐ後ろの相手の言葉", "相手の返事が、空所で何と言ったかの手がかりになるから"),
 "narabe": (["日本文から主語と動詞を決める", "決まった形（熟語・文法）で語のかたまりを作る", "並べた英文を1語ずつ数えて、聞かれた順番の語を確かめる"],
            "日本文の「〜は」「〜する」にあたる語", "英語の文は主語＋動詞から並べると決めやすいから"),
 "shiji": (["下線部の語（it・this・they など）に印をつける", "下線部の前の文から、同じ内容を探す", "下線部に入れかえて読み、意味が通るか確かめる"],
           "下線部の直前の文", "指示語や言いかえは、前に出てきた内容をさすから"),
 "kuuran": (["空欄の前と後ろの文を読む", "前後のつながり（同じ内容・反対・理由・例）を決める", "選んだ語句を入れて読み、流れが自然か確かめる"],
            "空欄の前と後ろの文", "空欄には、前後をつなぐ内容が入るから"),
 "sounyu": (["入れる文のキーワード（代名詞・つなぎの語）に印をつける", "そのキーワードが受ける内容を本文で探す", "入れて読み、前後がつながるか確かめる"],
            "入れる文の中の代名詞やつなぎの語", "それが何を受けているかで、入る場所が決まるから"),
 "junban": (["それぞれの文の最初の語（つなぎの語・代名詞）に印をつける", "前の文と話がつながる順に並べる", "通して読んで、話の流れを確かめる"],
            "それぞれの文の最初の語", "つなぎの語や代名詞が、前の文とのつながりを教えてくれるから"),
 "naiyo": (["選択肢のキーワード（人名・数字・場所）に印をつける", "本文で同じキーワードの文を探して照らす", "1つずつ○×をつけ、本文と合うものを選ぶ"],
           "選択肢のキーワード", "キーワードがわかると、本文の照らす場所がすぐ見つかるから"),
 "naiyo_x": (["「合わない（当てはまらない）もの」を選ぶ問題だと印をつける", "選択肢のキーワードで本文の場所を探して照らす", "1つずつ○×をつけ、×のものを選ぶ"],
             "設問の「一致しない・当てはまらない」の言葉", "合うものを選ぶまちがいを防ぐため、最初に確認するから"),
 "title": (["各段落の話題を一言でつかむ", "何度も出てくる語（テーマ）を探す", "全体をまとめている選択肢を選ぶ"],
           "何度も出てくる語", "タイトルは文章全体のテーマを表すから"),
 "riyu": (["下線部の前後で because・so・to 〜（目的）を探す", "理由を表す文に印をつける", "「〜だから」と日本語にして選択肢と比べる"],
          "下線部の前後の文", "理由は下線部のすぐ近くに書かれていることが多いから"),
 "imi": (["下線部の前後の文を読む", "前後の内容から意味を考える", "選択肢と入れかえて、意味が通るか確かめる"],
         "下線部の前後の文", "語の意味は、文の流れ（文脈）で決まるから"),
 "suuji": (["設問の年・日付・数字に印をつける", "本文で同じ年・数字を探す", "その前後の出来事と選択肢を照らす"],
           "設問の年や数字", "数字は本文の中で探しやすい目印になるから"),
 "chou": (["設問のキーワードに印をつける", "本文で同じ語句（言いかえ）を探す", "根拠の文と選択肢を比べる"],
          "設問のキーワード", "キーワードと同じ語句の近くに答えの根拠があるから"),
 # ---------- 国語
 "kanji": (["傍線部のカタカナを、本文の意味から漢字にする", "選択肢の熟語を1つずつ漢字にする", "同じ字（同じ意味）のものを選ぶ"],
           "傍線部をふくむ熟語の意味", "意味がわかれば、漢字が1つに決まるから"),
 "yomi": (["それぞれの漢字の読みを声に出す", "音読み・訓読みを確かめる", "まちがっている（合っている）ものを選ぶ"],
          "それぞれの熟語の読み", "読みを1つずつ確かめると、まちがいが見つかるから"),
 "goku": (["辞書の意味を思い出す", "本文の場面に当てはめる", "選択肢と入れかえて、意味が通るか確かめる"],
          "傍線部の語句がある文", "語句の意味は、本文の場面に合うものを選ぶから"),
 "setsuzoku": (["空欄の前と後ろの内容を短くまとめる", "2つの関係（反対・言いかえ・例・理由）を決める", "関係に合うつなぎの語を入れて読む"],
               "空欄の前と後ろの文", "つなぎの語は、前後の関係で決まるから"),
 "kuuran": (["空欄の前と後ろの文を読む", "本文の似た表現・対になる語を探す", "入れて読み、意味が通るか確かめる"],
            "空欄の前と後ろの文", "空欄の答えは、前後の内容や本文の似た表現が手がかりになるから"),
 "shiji": (["指示語に印をつける", "直前の文・段落から、さしている内容を探す", "指示語のところに入れかえて読み、意味が通るか確かめる"],
           "指示語の直前の文", "指示語は前に出てきた内容をさすから"),
 "riyu": (["傍線部の前後で「から・ので・ため」を探す", "理由が書かれた部分に印をつける", "「〜から」の形にして選択肢と比べる"],
          "傍線部の前後の文", "理由は傍線部のすぐ近くに書かれていることが多いから"),
 "shinjo": (["その場面の出来事に印をつける", "「出来事 → 気持ち → 行動・表情」の順に読む", "気持ちが変わったところと選択肢を比べる"],
            "傍線部の前の出来事", "気持ちは出来事がきっかけで生まれるから"),
 "iikae": (["傍線部をいくつかの部分に分ける", "それぞれを本文の別の言い方と結ぶ", "全部の部分がそろっている選択肢を選ぶ"],
           "傍線部の前後の文", "傍線部の説明は、近くで別の言い方に言いかえられているから"),
 "naiyo": (["選択肢を短く区切る", "本文の同じ話題の場所と1つずつ照らす", "○×をつけて、本文と合うものを選ぶ"],
           "選択肢のキーワード", "キーワードで本文の照らす場所が見つかるから"),
 "naiyo_x": (["「誤っている（適当でない）もの」を選ぶ問題だと印をつける", "選択肢を1つずつ本文と照らす", "○×をつけて、×のものを選ぶ"],
             "設問の「誤っている・適当でない」の言葉", "合うものを選ぶまちがいを防ぐため、最初に確認するから"),
 "hyougen": (["本文の表現の特ちょう（たとえ・会話・くり返し・文の長さ）に印をつける", "選択肢の表現技法の名前と本文を照らす", "○×をつけて選ぶ"],
             "本文の書き方（会話・たとえ・視点）", "表現の特色は、本文の書き方そのものから確かめるから"),
 "kanazukai": (["語頭以外の「は・ひ・ふ・へ・ほ」→「わ・い・う・え・お」", "「ゐ・ゑ・を」→「い・え・お」", "「au・iu・eu」の音は「ô・yû・yô」に直す"],
               "傍線部のかなの中の「は行」や「ゐ・ゑ・を」", "歴史的かなづかいは決まりどおりに直せるから"),
 "waka": (["和歌を5・7・5・7・7に区切る", "掛詞・たとえ（何を何にたとえたか）に印をつける", "よまれた場面と気持ちを結ぶ"],
          "和歌がよまれた場面（前の文）", "和歌の気持ちは、その場面とつながっているから"),
 "shugo": (["登場人物を書き出す", "主語が変わりやすい「て・ば」の前後に印をつける", "敬語や動作から、だれのことかを決める"],
           "傍線部の前の動作", "古文は主語が省かれるので、動作からだれかを決めるから"),
 "sounyu": (["入れる文の最初の語（指示語・つなぎの語）に印をつける", "その語が受ける内容を本文で探す", "入れて読み、前後がつながるか確かめる"],
            "入れる文の最初の語", "指示語やつなぎの語が、前の文とのつながりを教えてくれるから"),
 "kogo": (["古語の意味を思い出す", "傍線部の前後を現代語にする", "場面に合う選択肢を選ぶ"],
          "傍線部の前後の文", "古語の意味は、場面に合うものを選ぶから"),
 "bungakushi": (["作者・作品・時代を表にする", "同じ時代・ジャンルでまとめて覚える", "選択肢を1つずつ表と照らす"],
                "作品名・作者名", "作品と作者・時代を結べば、選択肢を比べられるから"),
 "goi": (["四字熟語・慣用句・ことわざの意味を思い出す", "例文の場面に当てはめる", "漢字や使い方が正しいかを確かめる"],
         "問われている言葉の意味", "意味がわかれば、使い方が合うかを判断できるから"),
 "bunpo": (["文を文節・単語に区切る", "見分ける語の前後（つながり方）を調べる", "言いかえテストで確かめる"],
           "見分ける語のすぐ前の語", "前の語の形で、品詞や意味が決まるから"),
 "keigo": (["だれの動作かを決める", "尊敬語（相手の動作）・謙譲語（自分の動作）に分ける", "正しい敬語に入れかえて確かめる"],
           "その動作をする人", "相手の動作か自分の動作かで、使う敬語が決まるから"),
 "haiku": (["季語と切れ字（や・かな・けり）に印をつける", "季節と場面（何が見えるか）を決める", "作者の気持ち・感動の中心を読む"],
           "季語と切れ字", "季語で季節が、切れ字で感動の中心がわかるから"),
 "hanashiai": (["それぞれの話し合いの形の特ちょうを表にする", "問題の説明と特ちょうを照らす", "合うものを選ぶ"],
               "説明の中のキーワード", "形ごとの特ちょうと照らせば選べるから"),
}

S1 = {  # 最初の（足した）ステップの見出しと説明
 "e": ("聞かれていることと手がかりを確かめる", "問題の中の手がかりに印をつける。"),
 "k": ("聞かれていることと本文の場所を確かめる", "問題の中の手がかり（傍線部・空欄）に印をつける。"),
}

def ask_short(q, n=44):
    a = plain(q["ask"]).rstrip("。")
    return a if len(a) <= n else a[:n] + "…"

def first_move(cat, q):
    k, look, why = K[cat][0], K[cat][1], K[cat][2]
    return f"聞かれているのは「{ask_short(q)}」。まず{look}を見る。→ なぜなら、{why}。"

def kata_list(cat, q):
    ttl = plain(q["ttl"])
    return [x.replace("{ttl}", ttl) for x in K[cat][0]]

def _split_step(s):
    s = s.strip()
    m = re.match(r"(.+?)(?:。|：)(.*)$", s)
    s = re.sub(r"^→\s*", "", s)
    m = re.match(r"(.+?)(?:。|：)(.*)$", s)
    t = plain(m.group(1) if m else s)
    if len(t) < 5:
        t = plain(s).rstrip("。")
    if len(t) > 26:
        t = t[:26] + "…"
    return t

def _lines(s):
    out = []
    for p in re.split(r"(?<=。)", s):
        p = p.strip()
        if p:
            out.append(p)
    return out

def make_steps(subj, cat, q):
    fig = q["fig"]; steps = list(q["steps"])
    total = len(steps) + 1
    st = []
    t1, b1 = S1[subj]
    st.append((t1, [f'見るところ：{K[cat][1]}<span class="memo">← 最初の一手</span>',
                    f'やること：{kata_list(cat, q)[0]}<span class="memo">← 型の①</span>'], 1))
    for j, s in enumerate(steps, 2):
        lines = _lines(s)
        if j == total:
            lines.append(f'<span class="why">確かめ：答え「{q["ans"]}」を問題に当てはめて、意味が通るか読み直す。</span>')
        elif j == 2 and len(steps) >= 2:
            lines.append(f'<span class="why">なぜ？：{K[cat][2]}。</span>')
        st.append((_split_step(s), lines, j))
    if len(steps) == 1:
        # 根拠を見つける段階が抜けないよう、中間のステップを1つ足す
        st.insert(1, ("手がかりから答えの根拠を見つける", [f'{kata_list(cat, q)[1]}。<span class="memo">← 根拠に印</span>',
                      f'<span class="why">なぜ？：{K[cat][2]}。</span>'], 1.5))
        total = 3
        st = [(t, b, i) for i, (t, b, _) in enumerate(st, 1)]
    out = []
    for t, b, k in st:
        f = stage_fig(fig, int(k), total)
        lab = "図：まず形だけ" if k == 1 else ("図：答えが決まる" if k == total else "図：根拠に印")
        out.append((t, b, f'<div class="fgcap">{lab}</div>{f}'))
    return out

# ------------------------------------------------------------------ 組版
def stcard(i, t, body, fig):
    body = "".join(f'<div style="margin:0.5mm 0">{mk(x)}</div>' for x in body)
    return (f'<div class="stc"><div class="h"><span class="sc">ステップ{i}</span>{mk(t)}</div>'
            f'<div class="b"><div class="tx">{body}</div><div class="fg w">{fig}</div></div></div>')

def qblock3(q, chip, did):
    kata = "".join(f'<div>{"①②③④⑤"[i]} {mk(x)}</div>' for i, x in enumerate(q["kata3"]))
    terms = "<br>".join(mk(t) for t in q.get("terms", []))
    miss = "<br>".join(mk(t) for t in q.get("miss", []))
    cards = "".join(stcard(i + 1, *st) for i, st in enumerate(q["ss3"]))
    return f'''<div class="qblock" style="break-inside:auto">
<div style="break-inside:avoid"><div class="qband">{chip}｜{did}{q["no"]}｜{plain(q["ttl"])}</div>
<div class="ask"><b class="l">聞かれていること</b>{mk(q["ask"])}</div>
<div class="prob"><span class="l">問題</span>{mk(q["prob"])}</div>
<div class="ansbox"><span class="c">答え</span><span class="a">{mk(q["ans"])}</span></div>
<div class="kata3"><span class="cap">この問題で使う型</span>{kata}</div>
<div class="first3"><b>最初の一手の理由</b>{mk(q["first3"])}</div></div>
{cards}
<div class="row2" style="break-inside:avoid"><div class="terms"><span class="cap">関連する語句</span><br>{terms}</div><div style="display:table-cell;width:2mm"></div>
<div class="miss"><span class="cap">間違えやすい！</span><br>{miss}</div></div>
</div>'''

def prep(modname, mod):
    try:
        from over3 import OVER
    except ImportError:
        OVER = {}
    subj = modname[0]
    for d in mod.DAIMON:
        for q in d["qs"]:
            cat = classify(subj, d, q)
            o = OVER.get((modname, d["id"], q["no"]), {})
            cat = o.get("cat", cat)
            q["cat3"] = cat
            q["kata3"] = o.get("kata", kata_list(cat, q))
            q["first3"] = o.get("first", first_move(cat, q))
            q["ss3"] = o.get("ss", make_steps(subj, cat, q))

def page(chip, title, right, body):
    return f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{CSS3}</style></head>
<body><div class="hdr"><span class="r">{right}</span><span class="chip">{chip}</span><span class="t">{title}</span></div>
{body}</body></html>'''

LEAD3 = ("1問ごとに「答え → この問題で使う型 → 最初の一手の理由 → ステップ（どのステップにも図）」の順にのせています。"
         "図では、そのステップで新しく出てきたものを<span class='r'>赤</span>や<span class='g'>緑</span>で示しています。")

def _did(d):
    i = d["id"]
    return (i.replace("大問", "大問") + " ") if i.startswith("大問") else f"大問{i} "

def build_kaisetsu3(meta, daimon, out):
    t = f'{meta["year"]}年度 正智深谷 {meta["kai"]} {meta["subj"]} くわしい解説'
    body = f'<h1>{t}</h1><div class="lead">{meta["lead"]}<br>{LEAD3}</div>'
    if meta.get("anslist"):
        body += meta["anslist"]
    for d in daimon:
        body += f'<div class="dai">{d["id"]}　{d["title"]}</div>'
        body += d.get("intro", "") + d.get("passage", "")
        for q in d["qs"]:
            body += qblock3(q, meta["chip"], _did(d))
    body += f'<div class="note">{COPY3}</div>'
    HTML(string=page(meta["chip"], t, "くわしい解説", body), base_url=meta.get("base", ".")).write_pdf(out)

def build_tokinaoshi3(meta, d, out):
    t = f'{meta["year"]}年度 正智深谷 {meta["kai"]} {meta["subj"]} 解き直し {d["id"]}'
    body = f'<h1>{t}　{d["title"]}</h1><div class="lead">{meta["lead2"]}<br>{LEAD3}</div>'
    body += d.get("intro", "") + d.get("passage", "")
    for k, q in enumerate(d["qs"], 1):
        body += qblock3(q, meta["chip"], _did(d))
        if q.get("prac"):
            body += seigen.pracblock(q, k)
    body += f'<div class="note">{COPY3}</div>'
    HTML(string=page(meta["chip"], t, "例題・練習", body), base_url=meta.get("base", ".")).write_pdf(out)
