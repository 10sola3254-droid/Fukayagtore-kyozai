# -*- coding: utf-8 -*-
from common import *

ASK4 = asklist([
    (1, "a book of plain paper or paper with lines, for writing on", "本 ＋ 書くための紙"),
    (2, "the 11th month of the year, between October and December", "11番目の月"),
    (3, "the main meal of the day, eaten in the middle of the day or the evening", "1日の主な食事"),
    (4, "a game played on a table by two or four players …", "テーブルの上 ＋ 2人か4人"),
])
W4 = words([("plain", "プレイン", "無地の"), ("line", "ライン", "線"), ("write on ～", "ライト アン", "～に書く"),
            ("month", "マンス", "月"), ("between A and B", "ビトウィーン", "AとBの間"), ("main", "メイン", "主な"),
            ("meal", "ミール", "食事"), ("player", "プレイア", "選手"), ("across a net", "アクロース", "ネットごしに")])

def Q(n, defn, chs, ask, head, rows, a, mi=""):
    return qcard(n, f"({n})", "", ask[0],
      prob("次の説明文が表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>" + en(defn) + cho(*chs)) +
      askline(ask[1]) + tbl(head, rows) + ans(a) + (miss(mi) if mi else ""))

q1 = Q(1, "a book of plain paper or paper with lines, for writing on", ("ア dictionary", "イ note", "ウ notebook", "エ textbook"),
       ("「本の形」「無地や線の紙」「書くため」", "<b>本</b>の形で、<b>無地か線のある紙</b>で、<b>書くため</b>のもの。"),
       ("選択肢", "本の形（a book）", "書くための白い紙・線の紙"),
       [("ア dictionary（辞書）", "○", "× 読むもの"), ("イ note（メモ）", "× 1枚", "○"), (">ウ notebook（ノート）", "○", "○"), ("エ textbook（教科書）", "○", "× 読むもの")],
       "ウ　notebook", "日本語の「ノート」は英語で notebook。note は「メモ・短い手紙」。")
q2 = Q(2, "the 11th month of the year, between October and December", ("ア August", "イ July", "ウ November", "エ September"),
       ("「11番目の月」「10月と12月の間」", "1年の<b>11番目</b>の月で、<b>10月と12月の間</b>。"),
       ("選択肢", "何月", "10月と12月の間"),
       [("ア August", "8月", "×"), ("イ July", "7月", "×"), (">ウ November", "11月", "○"), ("エ September", "9月", "×")],
       "ウ　November", "11th ＝ eleventh（11番目の）。October ＝ 10月、December ＝ 12月。")
q3 = Q(3, "the main meal of the day, eaten in the middle of the day or the evening", ("ア breakfast", "イ dinner", "ウ lunch", "エ supper"),
       ("「1日の主な食事」「昼か夜」", "1日の<b>主な（いちばんしっかりした）食事</b>で、<b>昼か夜</b>に食べるもの。"),
       ("選択肢", "1日の主な食事（main meal）", "昼または夜に食べる"),
       [("ア breakfast（朝食）", "×", "× 朝"), (">イ dinner（1日の主な食事）", "○", "○ 昼でも夜でも"), ("ウ lunch（昼食）", "× 軽い食事", "昼だけ"), ("エ supper（軽い夕食）", "×", "夜だけ")],
       "イ　dinner", "dinner は1日でいちばんしっかり食べる食事。ふつうは夕食だが、昼に食べることもある。")
q4 = Q(4, "a game played on a table by two or four players who hit a plastic ball to each other across a net", ("ア soccer", "イ table tennis", "ウ tennis", "エ volleyball"),
       ("「テーブルの上」「2人か4人」「ネットごし」", "<b>テーブルの上</b>で、<b>2人か4人</b>が、<b>ネットごし</b>にプラスチックのボールを打ち合うゲーム。"),
       ("選択肢", "テーブルの上", "2人か4人", "ネットごしに打ち合う"),
       [("ア soccer", "×", "×", "×"), (">イ table tennis（卓球）", "○", "○", "○"), ("ウ tennis", "×", "○", "○"), ("エ volleyball", "×", "×", "○")],
       "イ　table tennis", "テニスも2人か4人でネットごしに打つが、テーブルの上ではない。")

D4 = dict(n=4, title="単語の説明（定義）", pt="", head=ASK4 + W4 + INTRO4, qs=[q1, q2, q3, q4])
