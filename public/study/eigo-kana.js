/* 英単語の読み（カタカナ）— 暗記チェッカーで、答えを出したときに選択肢の発音を出すため（先生の指示：2026-12-17）
   単語・熟語のデータに kana があればそれを使い、ないとき（文法の選択肢など）はこの表で1語ずつ読む。 */
window.EIGO_KANA = {
  "a": "ア", "an": "アン", "the": "ザ", "i": "アイ", "you": "ユー", "he": "ヒー", "she": "シー", "it": "イット", "we": "ウィー", "they": "ゼイ",
  "me": "ミー", "him": "ヒム", "her": "ハー", "us": "アス", "them": "ゼム", "my": "マイ", "your": "ユア", "his": "ヒズ", "its": "イッツ", "our": "アワー", "their": "ゼア",
  "mine": "マイン", "yours": "ユアズ", "hers": "ハーズ", "ours": "アワーズ", "theirs": "ゼアズ", "you're": "ユア", "it's": "イッツ", "i'm": "アイム",
  "is": "イズ", "am": "アム", "are": "アー", "was": "ワズ", "were": "ワー", "be": "ビー", "been": "ビーン", "being": "ビーイング",
  "isn't": "イズント", "aren't": "アーント", "wasn't": "ワズント", "weren't": "ワーント", "don't": "ドウント", "doesn't": "ダズント", "didn't": "ディドゥント",
  "can't": "キャント", "mustn't": "マスント", "won't": "ウォウント", "haven't": "ハヴント", "hasn't": "ハズント",
  "do": "ドゥー", "does": "ダズ", "did": "ディド", "doing": "ドゥーイング", "done": "ダン",
  "have": "ハヴ", "has": "ハズ", "had": "ハド", "having": "ハヴィング",
  "will": "ウィル", "would": "ウッド", "can": "キャン", "could": "クッド", "must": "マスト", "musts": "マスツ", "should": "シュッド", "shall": "シャル", "may": "メイ",
  "to": "トゥー", "too": "トゥー", "so": "ソウ", "very": "ヴェリ", "enough": "イナフ", "much": "マッチ", "many": "メニ", "more": "モア", "most": "モウスト",
  "no": "ノウ", "not": "ナット", "any": "エニ", "some": "サム", "nothing": "ナスィング", "something": "サムスィング", "all": "オール", "both": "ボウス",
  "each": "イーチ", "either": "イーザー", "every": "エヴリ", "one": "ワン", "yes": "イエス", "sure": "シュア",
  "and": "アンド", "or": "オア", "but": "バット", "because": "ビコーズ", "if": "イフ", "when": "ウェン", "than": "ザン",
  "what": "ワット", "which": "ウィッチ", "who": "フー", "where": "ウェア", "how": "ハウ", "why": "ワイ", "whose": "フーズ",
  "at": "アット", "in": "イン", "on": "オン", "for": "フォー", "of": "オヴ", "by": "バイ", "with": "ウィズ", "from": "フラム", "into": "イントゥー",
  "about": "アバウト", "after": "アフター", "before": "ビフォー", "since": "スィンス", "ago": "アゴウ", "until": "アンティル", "during": "デュアリング",
  "yet": "イェット", "already": "オールレディ", "just": "ジャスト", "still": "スティル", "well": "ウェル", "soon": "スーン", "often": "オーフン", "long": "ローング",
  "good": "グッド", "goodly": "グッドリ", "better": "ベター", "best": "ベスト", "big": "ビッグ", "bigger": "ビガー", "biggest": "ビゲスト",
  "easy": "イーズィ", "easier": "イーズィアー", "easiest": "イーズィエスト", "cold": "コウルド", "hot": "ハット", "kind": "カインド", "kinds": "カインズ", "type": "タイプ", "sort": "ソート",
  "way": "ウェイ", "road": "ロウド", "street": "ストリート", "care": "ケア", "drink": "ドゥリンク", "top": "タップ", "day": "デイ", "days": "デイズ", "years": "イヤーズ",
  "four": "フォー", "two": "トゥー", "three": "スリー",
  "live": "リヴ", "lives": "リヴズ", "love": "ラヴ", "loved": "ラヴド", "loves": "ラヴズ", "loving": "ラヴィング",
  "sit": "スィット", "sits": "スィッツ", "sat": "サット", "sitting": "スィティング",
  "play": "プレイ", "plays": "プレイズ", "played": "プレイド", "playing": "プレイイング",
  "paint": "ペイント", "paints": "ペインツ", "painted": "ペインティド", "painting": "ペインティング",
  "rain": "レイン", "rains": "レインズ", "rained": "レインド",
  "pass": "パス", "take": "テイク", "give": "ギヴ", "look": "ルック", "help": "ヘルプ", "watch": "ワッチ",
  "speak": "スピーク", "speaks": "スピークス", "spoke": "スポウク", "spoken": "スポウクン", "speaking": "スピーキング",
  "go": "ゴウ", "goes": "ゴウズ", "went": "ウェント", "gone": "ゴーン", "going": "ゴウイング",
  "study": "スタディ", "studies": "スタディズ", "studied": "スタディド", "studying": "スタディイング",
  "move": "ムーヴ", "moves": "ムーヴズ", "moved": "ムーヴド", "moving": "ムーヴィング",
  "feel": "フィール", "feels": "フィールズ", "felt": "フェルト", "feeling": "フィーリング",
  "make": "メイク", "makes": "メイクス", "made": "メイド", "making": "メイキング",
  "learn": "ラーン", "learns": "ラーンズ", "learned": "ラーンド", "learning": "ラーニング",
  "surprise": "サプライズ", "surprises": "サプライズィズ", "surprised": "サプライズド", "surprising": "サプライズィング",
  "write": "ライト", "written": "リトゥン", "writing": "ライティング", "read": "リード", "reads": "リーズ", "run": "ラン", "running": "ラニング", "ran": "ラン", "runs": "ランズ",
  "watched": "ワッチト", "watches": "ワッチズ", "watching": "ワッチング", "start": "スタート", "starts": "スターツ", "started": "スターティド", "starting": "スターティング"
};
window.eigoKana = function (en, kana) {
  if (kana) return kana;
  var D = window.EIGO_KANA || {};
  var ws = String(en || "").replace(/<[^>]+>/g, "").replace(/[～〜~（）()]/g, " ").split(/[\s,.?!;:]+/).filter(Boolean);
  if (!ws.length) return "";
  var out = [];
  for (var i = 0; i < ws.length; i++) {
    var k = D[ws[i].toLowerCase()];
    if (!k) return "";      // わからない語があれば出さない（まちがった読みを出さない）
    out.push(k);
  }
  return out.join(" ");
};
