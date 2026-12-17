"""文法の選択肢などに出る英単語の発音（カタカナ）。暗記チェッカーの答えの画面で使う。
足りない語は build.py が「⚠ 発音なし」と出すので、ここに足す。"""
import re

KANA = {
    "a": "ア", "able": "エイブル", "above": "アバヴ", "accident": "アクスィデント", "actions": "アクションズ",
    "after": "アフター", "all": "オール", "also": "オールソウ", "am": "アム", "among": "アマング", "and": "アンド",
    "any": "エニ", "anything": "エニスィング", "are": "アー", "as": "アズ", "asked": "アスクト", "at": "アット",
    "bad": "バッド", "be": "ビー", "because": "ビコーズ", "been": "ビーン", "before": "ビフォー", "believe": "ビリーヴ",
    "beside": "ビサイド", "best": "ベスト", "better": "ベター", "between": "ビトウィーン", "borrow": "バロウ",
    "both": "ボウス", "but": "バット", "by": "バイ", "call": "コール", "called": "コールド", "calls": "コールズ",
    "can": "キャン", "ceremony": "セレモウニ", "close": "クロウズ", "closed": "クロウズド", "closing": "クロウズィング",
    "college": "カレッジ", "cook": "クック", "cooked": "クックト", "cooker": "クッカー", "cooks": "クックス",
    "could": "クッド", "cups": "カップス", "dance": "ダンス", "danced": "ダンスト", "dancing": "ダンスィング",
    "dark": "ダーク", "did": "ディッド", "different": "ディファレント", "do": "ドゥー", "does": "ダズ",
    "don't": "ドウント", "drew": "ドゥルー", "drove": "ドゥロウヴ", "during": "デュアリング", "each": "イーチ",
    "either": "イーザー", "every": "エヴリ", "expensive": "イクスペンスィヴ", "famous": "フェイマス", "far": "ファー",
    "for": "フォー", "forward": "フォーワード", "from": "フラム", "glad": "グラッド", "glasses": "グラスィズ",
    "going": "ゴウイング", "good": "グッド", "goods": "グッズ", "group": "グループ", "had": "ハッド", "has": "ハズ",
    "have": "ハヴ", "her": "ハー", "his": "ヒズ", "hot": "ハット", "hotter": "ハター", "hottest": "ハテスト",
    "how": "ハウ", "however": "ハウエヴァー", "i": "アイ", "if": "イフ", "in": "イン", "ing": "イング",
    "invite": "インヴァイト", "is": "イズ", "it": "イット", "just": "ジャスト", "keep": "キープ", "kind": "カインド",
    "large": "ラージ", "live": "リヴ", "lived": "リヴド", "living": "リヴィング", "long": "ロング", "look": "ルック",
    "made": "メイド", "make": "メイク", "making": "メイキング", "many": "メニ", "may": "メイ", "me": "ミー",
    "member": "メンバー", "might": "マイト", "mine": "マイン", "more": "モー", "most": "モウスト", "much": "マッチ",
    "must": "マスト", "my": "マイ", "neither": "ニーザー", "never": "ネヴァー", "not": "ナット", "number": "ナンバー",
    "of": "アヴ", "on": "オン", "or": "オー", "other": "アザー", "over": "オウヴァー", "play": "プレイ",
    "played": "プレイド", "playing": "プレイイング", "plays": "プレイズ", "said": "セッド", "same": "セイム",
    "saw": "ソー", "school": "スクール", "see": "スィー", "seeing": "スィーイング", "shall": "シャル",
    "since": "スィンス", "so": "ソウ", "something": "サムスィング", "soon": "スーン", "speak": "スピーク",
    "speaker": "スピーカー", "speaking": "スピーキング", "speaks": "スピークス", "spend": "スペンド",
    "spoke": "スポウク", "spoken": "スポウクン", "start": "スタート", "started": "スターティッド",
    "starting": "スターティング", "stayed": "ステイド", "straight": "ストゥレイト", "studied": "スタディド",
    "study": "スタディ", "studying": "スタディイング", "sunny": "サニ", "talk": "トーク", "talked": "トークト",
    "talking": "トーキング", "talks": "トークス", "tell": "テル", "than": "ザン", "that": "ザット", "the": "ザ",
    "their": "ゼア", "to": "トゥー", "told": "トウルド", "too": "トゥー", "took": "トゥック", "until": "アンティル",
    "up": "アップ", "usually": "ユージュアリ", "very": "ヴェリ", "visited": "ヴィズィティッド",
    "volunteer": "ヴァランティア", "wake": "ウェイク", "want": "ワント", "was": "ワズ", "watch": "ワッチ",
    "watches": "ワッチズ", "watching": "ワッチング", "well": "ウェル", "were": "ワー", "what": "ワット",
    "when": "ウェン", "where": "ウェア", "which": "ウィッチ", "while": "ワイル", "who": "フー", "whom": "フーム",
    "whose": "フーズ", "why": "ワイ", "will": "ウィル", "win": "ウィン", "with": "ウィズ", "work": "ワーク",
    "worked": "ワークト", "working": "ワーキング", "works": "ワークス", "worse": "ワース", "would": "ウッド",
    "write": "ライト", "writes": "ライツ", "written": "リトゥン", "wrote": "ロウト", "you": "ユー", "your": "ユア",
}


def kana_of(text, extra=None):
    """英語の部分だけカタカナにする（日本語・記号はそのまま）。英語がなければ ""。
    足りない語は (結果, [足りない語]) の2つめに入る。"""
    t = re.sub(r"<[^>]+>", "", text)
    if not re.search(r"[A-Za-z]", t):
        return "", []
    miss = []

    def rep(m):
        w = m.group(0).lower()
        k = (extra or {}).get(w) or KANA.get(w)
        if not k:
            miss.append(w)
            return m.group(0)
        return k
    out = re.sub(r"[A-Za-z']+", rep, t)
    out = re.sub(r"\s+", "・", out.strip()) if not re.search(r"[^\x00-\x7f・ァ-ヴー]", out) else out
    return out, miss
