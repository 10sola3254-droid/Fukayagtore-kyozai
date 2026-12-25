"""社会（歴史）の「目で見てわかる」図の部品と、やさしい解説の形（2026-12-24 先生の指示：文字は少なく、図・イラストで。アイデア50）。
 ruler(年)            … 時代のものさし（いつ）
 tree(言葉, [札…])    … 言葉カード＋キーワードの札（なに）。人物は人のアイコン
 efh・cph・tlh        … 流れ・くらべる・年表（HTML なので、ふりがなが付く）
 amap(文)             … 文に出てくる場所・国から、日本地図／世界地図を自動で作る（どこ）
 auto(t)              … 1問ぶんの図を自動で組む（ものさし＋カード＋地図＋ごろ合わせ）
 item                 … やさしい解説の1問（rk.item の代わり。解答らんに番号がならぶ問は2列のカード）"""
import re, html
import rk, sr, sg, wm as W_
from rk import T, MODE
from rg import *
RT = sr.RT
ERA = [('縄文', 'じょうもん', -11000, -400), ('弥生', 'やよい', -400, 250), ('古墳', 'こふん', 250, 593), ('飛鳥', 'あすか', 593, 710), ('奈良', 'なら', 710, 794), ('平安', 'へいあん', 794, 1185), ('鎌倉', 'かまくら', 1185, 1333), ('室町', 'むろまち', 1333, 1573),
       ('安土桃山', 'あづちももやま', 1573, 1603), ('江戸', 'えど', 1603, 1868), ('明治', 'めいじ', 1868, 1912), ('大正', 'たいしょう', 1912, 1926), ('昭和', 'しょうわ', 1926, 1989), ('平成', 'へいせい', 1989, 2019), ('令和', 'れいわ', 2019, 2045)]
def eidx(y): return next((i for i, e in enumerate(ERA) if y < e[3]), len(ERA) - 1)
def year(s):
    """文から年をさがす → (はじめ, 終わり, 札の字)。なければ None"""
    s = re.sub(r'<.*?>|\*\*|\[\[|\]\]', '', s or '')
    m = re.search(r'(\d{3,4})年から(\d{3,4})年', s)
    if m: return int(m[1]), int(m[2]), f'{m[1]}〜{m[2]}年'
    m = re.search(r'(紀元前)?(\d{3,4})(?:〜(\d{1,4}))?年(?!間|前|後|ごと|以上|ほど|の間)', s)
    if m:
        a = int(m[2]); b = m[3]
        if b: b = int(m[2][:len(m[2]) - len(b)] + b) if len(b) < len(m[2]) else int(b)
        if m[1]: return -a, None, f'紀元前{a}年'
        return a, b, f'{a}〜{m[3]}年' if b else f'{a}年'
    m = re.search(r'(紀元前)?(\d{1,2})世紀(の?(前半|後半|半ば|中ごろ|初め|はじめ|末|終わり|初頭))?', s)
    if m and not m[1]:
        c = int(m[2]); k = m[4] or ''; a, b = dict(前半=(0, 50), 後半=(50, 100), 半ば=(35, 65), 中ごろ=(35, 65), 初め=(0, 25), はじめ=(0, 25), 初頭=(0, 25), 末=(80, 100), 終わり=(80, 100)).get(k, (0, 100))
        return (c - 1) * 100 + a, (c - 1) * 100 + b, f'{c}世紀{k}'
    return None
def ruler(y0, y1=None, lab=None, n=7, w=60, soft=False):
    """時代のものさし。その年に ▼、その時代を黄色に。soft＝「このころ」（年がはっきりしない）"""
    j = eidx(y0); st = max(0, min(j - n // 2, len(ERA) - n)); Wd = n * w; o = ''
    def X(y):
        k = eidx(y); s, e = ERA[k][2], ERA[k][3]; f = min(max((y - s) / (e - s), 0), 1)
        if k == 0: f = min(max((y + 2400) / 2000, .1), 1)
        return min(max((k - st + f) * w, 0), Wd)
    for i in range(n):
        nm_, yo, s, e = ERA[st + i]; on = st + i == j; x = i * w
        o += f'<rect x="{x}" y="26" width="{w}" height="27" fill="{FY if on else "#EEF4FB"}" stroke="{NAV}" stroke-width="{1.6 if on else .8}"/>' + tx(x + w / 2, 32.5, yo, 6.3 if len(yo) < 8 else 5.2, '#555') + tx(x + w / 2, 44, nm_, 12.5 if len(nm_) < 4 else 11, RED if on else NAV, b=True)
    if st > 0: o += tx(-7, 40, '◀', 9, GRY)
    if st + n < len(ERA): o += tx(Wd + 7, 40, '▶', 9, GRY)
    s, e = ERA[j][2], ERA[j][3]; xs = (j - st) * w
    if j > 0: o += tx(xs, 60, s, 8.5, '#555')
    if j < len(ERA) - 1: o += tx(xs + w, 60, e, 8.5, '#555')
    x0 = X(y0); x1 = X(y1) if y1 else x0; cx = (x0 + x1) / 2; c = (y0 - 1) // 100 + 1; lab = lab or f'{y0}年'; sub = f'（{c}世紀）' if y0 > 0 and '世紀' not in lab and not soft else ''
    if soft: o += f'<rect x="{x0 - 3:.1f}" y="22" width="{max(x1 - x0, 0) + 6:.1f}" height="4" rx="2" fill="{ORG}"/>'
    elif y1 and x1 - x0 > 5: o += f'<rect x="{x0:.1f}" y="19.5" width="{x1 - x0:.1f}" height="5" rx="2" fill="{RED}"/>' + dt((x0, 22), RED, 3.2) + dt((x1, 22), RED, 3.2)
    else: o += f'<path d="M{cx - 6:.1f},15 L{cx + 6:.1f},15 L{cx:.1f},25.5 Z" fill="{RED}"/>'
    tw = len(lab) * 9.6 + len(sub) * 8.2; lx = min(max(cx, tw / 2 - 8), Wd - tw / 2 + 8)
    o += f'<text x="{lx:.1f}" y="7" text-anchor="middle" dominant-baseline="central" font-size="13" font-weight="bold" fill="{ORG if soft else RED}">{lab}<tspan font-size="9.5" fill="#555" font-weight="normal">{sub}</tspan></text>'
    return f'<svg class="hzr" viewBox="-14 -2 {Wd + 28} 68" width="{Wd + 28}" height="68" font-family="BIZ UDPGothic">{o}</svg>'
# ---------------- アイコン
ICON = [(r'奴隷|解放', '⛓️'), (r'戦争|戦い|の乱$|の変$|事変|出兵|合戦|の役$|空襲|大戦|軍|侵略|攻め|徴兵|兵', '⚔️'), (r'条約|協定|同盟|協商|議定書|修好|講和', '🤝'), (r'宣言|憲法|法度|式目|章典|綱領|建白書|勅語|の詔|御触書|定書|[^方寸]法$|令$|法典|法案|禁止', '📜'),
        (r'一揆|運動|騒動|打ちこわし|ストライキ|争議|デモ|団結|組合|水平社|青鞜社', '✊'), (r'革命|維新|改革|改新|近代化|欧化|デモクラシー|民主化', '🔄'), (r'選挙|投票|参政権|有権者', '🗳️'), (r'学校|教育|学制|寺子屋|藩校|大学', '🏫'),
        (r'キリスト|宣教|イエズス|プロテスタント|カトリック|バテレン|絵踏|教会|十字', '✝️'), (r'イスラム|ムハンマド|コーラン', '🕌'), (r'神道|神社|鳥居', '⛩️'), (r'寺|仏|宗$|禅|念仏|題目|僧|浄土|法華', '🛕'),
        (r'鉄道|蒸気機関車|汽車', '🚂'), (r'工場|工業|製糸|紡績|製鉄|産業|財閥|資本|機械|蒸気機関|生産', '🏭'), (r'貿易|輸出|輸入|船|航路|来航|開国|鎖国|港|航海|朱印|勘合', '🚢'), (r'銀|金貨|小判|貨幣|銭|株|恐慌|景気|インフレ|物価|賠償金|円$|お金|関税|財政|国債|借金', '💰'),
        (r'税|年貢|地租|石高|検地|米|租$|農|百姓|小作|地主|新田|二毛作|肥料|田畑|凶作|ききん', '🌾'), (r'城|城下町|天守', '🏯'), (r'幕府|政府|内閣|議会|国会|院$|省$|朝廷|政党|藩|県|府|奉行|探題|執権|老中|大老|摂政|関白|管領|守護|地頭|政治|政$|政権|自治|会議|連盟|連合|国際', '🏛️'),
        (r'文化|絵|浮世絵|文学|物語|俳|和歌|連歌|能|狂言|歌舞伎|茶の湯|建築|造$|水墨画|小説|雑誌|新聞|ラジオ|映画|芸術|作品|像$|堂$|閣$', '🎨'), (r'学問|蘭学|国学|儒学|朱子学|思想|啓蒙|学$|主義', '📚'), (r'鉄砲|火薬|大砲|黒船|原子爆弾|原爆', '💥'),
        (r'身分|武士|侍|大名|御家人|旗本|士族|華族|平民|公家|貴族|町人|商人|職人|株仲間|座$|市$|問屋|町衆|惣', '👥'), (r'平和|降伏|終戦|独立|自由|人権|平等', '🕊️'), (r'領土|植民地|併合|割譲|半島|島$|占領|支配|満州|国境', '🗺️'), (r'国$|帝国$|王国$|アメリカ|イギリス|フランス|ドイツ|ロシア|ソ連|中国|インド|朝鮮|韓国', '🌏'), (r'時代$|世紀', '🕰️'), (r'土器|石器|青銅器|鉄器|はにわ|土偶|銅鐸|銅鏡|須恵器|古墳|貝塚|遺跡|住居|倉庫|文字', '🏺'), (r'稲|茶$|綿|糸|織物|香辛料|作物', '🌱'), (r'街道|航路|海道|道$|路$|飛脚|郵便|電信|電話', '🛤️'), (r'景気|好況|不況|上昇|物価', '📈')]
OPT = dict(ruler=True, geo=False, world=True)      # 地理：ruler=False（時代のものさしを出さない）、geo=True（国・地形を全部さがす）
ICON_G = [(r'山脈|山地|高原|高地|山$|火山|造山帯', '⛰️'), (r'川$|河$|湖$|滝', '🏞️'), (r'海流', '🌊'), (r'風$|ハリケーン|台風|サイクロン', '🌬️'), (r'海$|湾$|洋$|海峡|運河', '🌊'), (r'半島|島$|諸島|さんご礁', '🏝️'), (r'砂漠|乾燥|サヘル|オアシス', '🏜️'),
          (r'気候|気温|降水|雨季|乾季|白夜|温暖|冷帯|寒帯|熱帯$|温帯', '🌡️'), (r'雨林|森林|タイガ|針葉樹|マングローブ|アマゾン', '🌳'), (r'言語|語$|公用語', '🗣️'), (r'教$|宗教|教徒', '🛐'), (r'民族|人口|移民|難民|先住民|ヒスパニック|アボリジニ|マオリ|イヌイット|メスチソ|奴隷', '👥'),
          (r'EU|ＥＵ|EC|ヨーロッパ連合|ユーロ|共通通貨|関税|APEC|ASEAN|USMCA|AU$|アフリカ連合|連合$|国際', '🤝'), (r'都市|首都|スラム|郊外|ニュータウン|シリコンバレー|サンベルト', '🏙️'), (r'石油|原油|天然ガス|石炭|鉄鉱石|鉱産|鉱山|レアメタル|ダイヤモンド|金$|銅$|ボーキサイト|資源|パイプライン|露天', '⛏️'),
          (r'酪農|放牧|牧畜|遊牧|牧場|羊|牛|豚|肉|フィードロット', '🐄'), (r'小麦|米$|とうもろこし|大豆|オリーブ|ぶどう|カカオ|コーヒー|茶$|綿花|さとうきび|バナナ|天然ゴム|油やし|農業|栽培|作物|プランテーション|適地適作|混合|焼畑|モノカルチャー|穀物|農場|かんがい|センターピボット', '🌾'),
          (r'観光|リゾート|バカンス|世界遺産|エコツーリズム', '🏖️'), (r'航空機|飛行機|空港|ユーロスター|鉄道|高速|自動車|交通|パスポート|国境', '🚄'), (r'再生可能|風力|太陽光|バイオ|環境|酸性雨|温暖化|持続可能|リサイクル|砂漠化|開発', '♻️'),
          (r'工業|工場|ICT|ＩＣＴ|先端技術|ハイテク|企業|産業|多国籍|経済|格差|GDP|所得|賃金|フェアトレード|援助|NGO|植民地', '🏭'), (r'文化|ヒップホップ|ジャズ|スポーツ|料理|祭|カーニバル|多文化', '🎭')]
def icon(term, why=''):
    if term in JPA or term in JPP or term in W_.WP or re.search(r'[都道府県]$', term): return '📍'
    R_ = (ICON_G + ICON) if OPT['geo'] else ICON
    for r, e in R_:
        if re.search(r, term): return e
    b = ' '.join(re.findall(r'\*\*(.+?)\*\*', why))
    for r, e in ICON:
        if re.search(r, b): return e
    return '🔑'
ROLE = r'(天皇|上皇|法皇|皇帝|国王|女王|将軍|執権|大老|老中|管領|関白|摂政|太政大臣|首相|総理大臣|大統領|外務大臣|外相|大臣|総統|主席|書記長|指導者|思想家|学者|医者|医師|僧|宣教師|使節|武将|大名|藩主|藩士|浪人|軍人|政治家|作家|小説家|詩人|歌人|俳人|画家|絵師|商人|探検家|航海者|農民|公家|貴族|女性|人物|首席|豪族|棟梁|守護大名|戦国大名|革命家|科学者|発明家|技術者|教育者|実業家|弁護士|記者|議員|元老|総裁|党首|皇子|皇后|国学者|蘭学者|天文学者|測量家|役者|作者|建築家)'
NOTP = r'戦争|条約|の乱|の変|事変|宣言|憲法|革命|幕府|政府|内閣|運動|一揆|貿易|文化|時代|主義|法$|令$|制$|会$|党$|国$|社$|式目|法度|同盟|改革|政治|政策|維新|出兵|騒動|事件|戦い|体制|制度|会議|連盟|銀行|工場|鉄道|新聞|学校|寺$|城$|教$|船$|図$|絵$|紙$|金$|銀$|米$|布$|糸$|料$|権$|税$|地$|院$|省$|藩$|県$|市$|町$|村$|[０-９0-9]|^.$'
PERSON = {}     # 言葉 → 役。下の表にない人は、説明の文から自動でさがす（まちがいは NOPERSON に足す）
for _l in """
将軍 源頼朝 源実朝 足利尊氏 足利義満 足利義政 足利義昭 徳川家康 徳川秀忠 徳川家光 徳川綱吉 徳川吉宗 徳川慶喜 徳川家茂
執権 北条時政 北条義時 北条泰時 北条時宗
武将 源義経 源義朝 源義仲 平清盛 平将門 藤原純友 織田信長 豊臣秀吉 武田信玄 上杉謙信 今川義元 明智光秀 石田三成 楠木正成 新田義貞 山名持豊 細川勝元 毛利元就 伊達政宗 武田勝頼 北条早雲 シャクシャイン 天草四郎 コシャマイン 李舜臣 大友宗麟
天皇 推古天皇 天智天皇 天武天皇 持統天皇 聖武天皇 桓武天皇 後鳥羽上皇 後白河上皇 後白河天皇 白河上皇 後醍醐天皇 明治天皇 中大兄皇子 後三条天皇 光明天皇 昭和天皇 大正天皇
政治家 聖徳太子 蘇我馬子 蘇我入鹿 中臣鎌足 藤原道長 藤原頼通 菅原道真 小野妹子 北条政子 坂上田村麻呂 新井白石 田沼意次 松平定信 水野忠邦 井伊直弼 阿部正弘 大久保利通 西郷隆盛 木戸孝允 岩倉具視 板垣退助 大隈重信 伊藤博文 井上馨 陸奥宗光 小村寿太郎 山県有朋 桂太郎 西園寺公望 原敬 加藤高明 犬養毅 浜口雄幸 高橋是清 近衛文麿 東条英機 吉田茂 尾崎行雄 田中正造 黒田清隆 後藤象二郎 江藤新平 大塩平八郎 勝海舟 榎本武揚
志士 坂本龍馬 吉田松陰 高杉晋作 中岡慎太郎
大統領 リンカン ワシントン ウィルソン ルーズベルト ローズベルト フランクリン・ルーズベルト セオドア・ルーズベルト トルーマン
外国の人 ペリー ハリス ナポレオン クロムウェル ビスマルク レーニン スターリン ヒトラー ムッソリーニ チャーチル ガンディー 孫文 袁世凱 蔣介石 毛沢東 洪秀全 フビライ・ハン フビライ チンギス・ハン 李成桂 ラクスマン レザノフ マッカーサー エリザベス1世 ルイ14世 ルイ16世 ピョートル1世 始皇帝 卑弥呼 尚巴志 溥儀 安重根 ビゴー シーボルト モース クラーク フェノロサ
探検家 コロンブス バスコ・ダ・ガマ マゼラン マルコ・ポーロ 間宮林蔵 最上徳内 近藤重蔵
宣教師 ザビエル フランシスコ・ザビエル
思想家 ロック モンテスキュー ルソー マルクス エンゲルス ルター カルバン 孔子 福沢諭吉 中江兆民 吉野作造 美濃部達吉 幸徳秋水 内村鑑三 新渡戸稲造 平塚らいてう 市川房枝 津田梅子 植木枝盛 河上肇
宗教を開いた人 シャカ イエス ムハンマド 釈迦
僧 鑑真 行基 最澄 空海 法然 親鸞 一遍 日蓮 栄西 道元 蓮如 雪舟 兼好法師 鴨長明 重源
学者 本居宣長 杉田玄白 前野良沢 伊能忠敬 高野長英 渡辺崋山 緒方洪庵 平賀源内 関孝和 北里柴三郎 野口英世 志賀潔 高峰譲吉 鈴木梅太郎 長岡半太郎 湯川秀樹 林羅山 賀茂真淵 塙保己一 ニュートン ワット ガリレイ コペルニクス エジソン ダーウィン
作家 紫式部 清少納言 紀貫之 井原西鶴 近松門左衛門 松尾芭蕉 与謝蕪村 小林一茶 十返舎一九 曲亭馬琴 滝沢馬琴 夏目漱石 森鷗外 樋口一葉 与謝野晶子 石川啄木 正岡子規 島崎藤村 芥川龍之介 志賀直哉 武者小路実篤 谷崎潤一郎 小林多喜二 二葉亭四迷 坪内逍遙 観阿弥 世阿弥 柿本人麻呂 山上憶良 大伴家持 宮沢賢治 川端康成
芸術家 運慶 快慶 狩野永徳 千利休 出雲の阿国 菱川師宣 尾形光琳 俵屋宗達 葛飾北斎 歌川広重 喜多川歌麿 東洲斎写楽 鈴木春信 岡倉天心 黒田清輝 横山大観 滝廉太郎 高村光雲 山田耕筰 レオナルド・ダ・ビンチ ミケランジェロ 円山応挙
実業家 渋沢栄一 岩崎弥太郎 豊田佐吉 三井高利 紀伊国屋文左衛門
""".strip().split('\n'):
    _r, *_n = _l.split()
    for _x in _n: PERSON[_x] = _r
NOPERSON = set('征夷大将軍 将軍 執権 老中 大老 関白 摂政 管領 守護 地頭 御家人 天皇 上皇 皇帝 国王 首相 大統領 大名 武士 百姓 町人 農民 公家 貴族 藩士 浪人 旗本 譜代大名 外様大名 親藩 戦国大名 守護大名 宣教師 奉公 御恩 僧 総理大臣 元老 士族 華族 平民 地主 小作人 資本家 労働者 移民 奴隷 朝鮮通信使 遣唐使 遣隋使 岩倉使節団 天正遣欧使節 悪党 倭寇 足軽 町衆 惣 座 馬借 問 土倉 酒屋 女性 人物 有権者 成金 新婦人協会 青鞜社'.split())
def role(term, why):
    """人物なら役の名前（将軍・大統領…）。人物でなければ None"""
    t = re.sub('（.*?）|［.*?］', '', term)
    if t in NOPERSON or re.search(NOTP, t) or len(t) > 12 or len(t) < 2: return None
    if t in PERSON: return PERSON[t]
    f = re.sub(r'\*\*', '', why or '').split('。')[0]
    m = re.search(ROLE + r'(?=[。、・（）]|$|で、|として|となり|になり|だった|になった|の一人)', f) or re.search(r'(' + ROLE[1:-1] + r')$', f) or (re.search(ROLE, f) if re.search(r'した人|の人。|人物', why or '') else None)
    if not m: return None
    PERSON[t] = m[1] if m[1] not in ('人物', '女性') else '人物'; return PERSON[t]
def avatar(z=1.0):
    return f'<svg class="hav" viewBox="0 0 44 44" width="{44 * z:.0f}" height="{44 * z:.0f}"><circle cx="22" cy="22" r="21" fill="#CBE3F7" stroke="{NAV}" stroke-width="1.5"/><circle cx="22" cy="17" r="8" fill="{NAV}"/><path d="M6.5,39 Q8,26 22,26 Q36,26 37.5,39 Q30,43 22,43 Q14,43 6.5,39 Z" fill="{NAV}"/></svg>'
EM = lambda e, s=26: f'<span class="em" style="font-size:{s}px">{e}</span>'
def tree(term, chips, ic=None, rl=None, root_cls=''):
    """言葉カード（左）と、キーワードの札（右）"""
    head = (avatar() + (f'<i class="rl">{RT(rl)}</i>' if rl and rl != '人物' else '')) if rl else EM(ic or '🔑')
    r = f'<div class="hr {root_cls}">{head}<b>{RT(T(term))}</b></div>'
    if not chips: return f'<div class="ht">{r}</div>'
    return f'<div class="ht">{r}<div class="hb{" one" if len(chips) == 1 else ""}">' + ''.join(f'<span>{RT(T(c))}</span>' for c in chips) + '</div></div>'
def efh(*w, hl=None, z=1.0):
    """流れ図（HTML）。'🌋|火山灰\\nがつもる' を ➜ でつなぐ。hl＝赤くするコマ（なければ最後）"""
    hl = [hl] if isinstance(hl, int) else (hl if hl is not None else [len(w) - 1]); o = ''
    for i, s in enumerate(w):
        e, t = s.split('|', 1) if '|' in s else ('', s)
        o += '<div class="hfu">' + ('<span class="ha">➜</span>' if i else '') + f'<div class="hfb{" on" if i in hl else ""}">{EM(e, 24) if e else ""}<div>{RT(T(t)).replace(chr(10), "<br>")}</div></div></div>'
    return f'<div class="hf" data-wide>{o}</div>'
def cph(*cols, hl=0, mid_='⇔'):
    """2つ（3つ）をくらべる（HTML）。cols＝(題, 行, 行…)…。hl＝1,2,3 番目を赤く"""
    bx = lambda t, on: f'<div class="hcb{" on" if on else ""}"><b>{RT(T(t[0]))}</b>' + ''.join(f'<div>{RT(T(x))}</div>' for x in t[1:]) + '</div>'
    if len(cols) > 3: return f'<div class="hc" data-wide style="display:grid;grid-template-columns:repeat({(len(cols) + 1) // 2 if len(cols) < 7 else 3},auto);gap:4px">' + ''.join(bx(c, hl == k + 1) for k, c in enumerate(cols)) + '</div>'      # 4つ以上は2段に
    return '<div class="hc" data-wide>' + f'<span class="hm_">{mid_ if len(cols) == 2 else ""}</span>'.join(bx(c, hl == k + 1) for k, c in enumerate(cols)) + '</div>'
def tlh(s, hl=''):
    """年表（HTML・たて）。'1868 明治維新|1871 廃藩置県'。hl＝赤くする言葉"""
    o = ''
    for t in s.split('|'):
        y, x = t.split(' ', 1); on = bool(hl) and hl in x; o += f'<div class="htr{" on" if on else ""}"><i>{y}</i><u></u><span>{RT(T(x))}</span></div>'
    return f'<div class="htl">{o}</div>'
def chips(*c, lab='使う言葉', out='文にする'):
    """記述問題：使う言葉カード ＋ … → 文にする"""
    return '<div class="hk" data-wide><i>' + lab + '</i>' + '<em>＋</em>'.join(f'<span>{RT(T(x))}</span>' for x in c) + f'<span class="ha">➜</span><b>✍️ {out}</b></div>'
def goro(y, s):
    return f'<div class="hgo"><i>ごろ合わせ</i><b>{y}</b><span>{RT(T(s))}</span></div>'
GORO = {}
for l in '''
1185 鎌倉幕府|守護|地頭|壇ノ浦 :: いい箱（1185）作ろう 鎌倉幕府
1192 征夷大将軍|頼朝 :: いい国（1192）作ろう 頼朝将軍
1221 承久の乱 :: 人に不意（1221）打ち 承久の乱
1232 御成敗式目|貞永式目 :: 一文に（1232）まとめた 御成敗式目
1333 鎌倉幕府.*(ほろ|滅)|建武 :: 一味さんざん（1333）鎌倉幕府
1338 足利尊氏|室町幕府 :: いざ都（1338）へ 足利尊氏
1392 南北朝 :: いざ国（1392）まとめる 南北朝
1404 勘合 :: 意志を読み（1404）とる 勘合貿易
1467 応仁の乱 :: 人の世むな（1467）し 応仁の乱
1492 コロンブス :: 意欲に（1492）もえる コロンブス
1517 ルター|宗教改革 :: 以後いな（1517）めない 宗教改革
1543 鉄砲 :: 以後予算（1543）がふえる 鉄砲伝来
1549 キリスト教|ザビエル :: 以後よく（1549）広まる キリスト教
1573 室町幕府.*(ほろ|滅) :: 以後涙（1573）の 室町幕府
1582 本能寺 :: いちごパンツ（1582）の 本能寺
1590 全国統一|天下統一 :: 一国を（1590）まとめた 豊臣秀吉
1603 江戸幕府|征夷大将軍 :: ヒーローおっさん（1603）徳川家康
1615 武家諸法度|大阪夏の陣 :: 広い御殿（1615）で 武家諸法度
1641 出島|鎖国 :: 色よい（1641）返事は オランダだけ
1716 享保 :: いいな色（1716）いろ 享保の改革
1837 大塩 :: 人はみな（1837）おこる 大塩の乱
1841 天保 :: 人はよい（1841）こと 天保の改革
1853 ペリー|黒船|浦賀 :: いやでござ（1853）んす ペリーさん
1867 大政奉還 :: 一夜むな（1867）しく 大政奉還
1868 明治維新|戊辰|五箇条 :: 一つやろうや（1868）明治維新
1871 廃藩置県 :: 藩とは言わない（1871）県と言う
1873 地租改正|徴兵令 :: いやな見（1873）本だ 地租と徴兵
1874 民撰議院 :: いやなし（1874）くみを 変える建白書
1877 西南戦争 :: いやな内（1877）乱 西南戦争
1889 大日本帝国憲法 :: いち早く（1889）作った 帝国憲法
1894 日清戦争|領事裁判権|治外法権 :: 一発急所（1894）に 日清戦争
1902 日英同盟 :: 日暮れに（1902）結ぶ 日英同盟
1904 日露戦争 :: 行くわよ（1904）日露戦争
1911 関税自主権|辛亥革命 :: 行く人々（1911）自主権回復
1914 第一次世界大戦 :: 行く人死（1914）んだ 第一次世界大戦
1917 ロシア革命 :: 得意な（1917）レーニン ロシア革命
1919 ベルサイユ|三・一|五・四 :: 行く行く（1919）パリへ 講和会議
1920 国際連盟 :: 遠くに輪（1920）を広げる 国際連盟
1925 普通選挙|治安維持法 :: 行くよ ニコ（1925）ニコ 普通選挙
1929 世界恐慌 :: 行くに苦（1929）しむ 世界恐慌
1931 満州事変 :: いくさ（193）のはじめ（1）満州事変
1932 五・一五 :: いくさに（1932）向かう 五・一五
1933 国際連盟.*脱退|ヒトラー|ナチ :: 行くさっさ（1933）と 連盟脱退
1936 二・二六 :: ひどくさむ（1936）い 二・二六
1937 日中戦争 :: いくさな（1937）がびく 日中戦争
1938 国家総動員 :: いくさは（1938）総動員
1939 第二次世界大戦 :: いくさく（1939）るしい 第二次世界大戦
1941 太平洋戦争|真珠湾 :: 行くよ一（1941）気に 真珠湾
1945 ポツダム|原子爆弾|国際連合|終戦 :: 行くよ ご（1945）めんと 終戦へ
1946 日本国憲法 :: 行くよ ろ（1946）くに 新憲法
1951 サンフランシスコ|日米安全保障 :: 行くよ こい（1951）と サンフランシスコ
'''.strip().split('\n'):
    a, b = l.split(' :: '); y, r = a.split(' ', 1); GORO.setdefault(int(y), []).append((r, b))
def gofind(y, text):
    for r, s in GORO.get(y, ()):
        if re.search(r, text): return goro(y, s)
    return ''
# ---------------- 地図（どこ）
sg.pl('''
浦賀 139.72,35.25 e
下田 138.95,34.68 w
函館 140.73,41.77 e
長崎 129.87,32.75 w
平戸 129.55,33.37 n
鹿児島 130.55,31.6 e
種子島 130.98,30.6 e
奈良 135.83,34.68 e
鎌倉 139.55,35.32 w
江戸 139.75,35.68 e
東京 139.75,35.68 e
堺 135.48,34.57 w
博多 130.4,33.6 n
横浜 139.64,35.44 w
新潟 139.05,37.92 n
下関 130.94,33.96 n
壇ノ浦 130.96,33.97 s
平泉 141.11,39.0 e
安土 136.14,35.15 e
関ヶ原 136.47,35.37 n
長篠 137.56,34.92 s
桶狭間 136.97,35.05 s
島原 130.37,32.79 e
天草 130.2,32.45 s
日光 139.6,36.75 n
石見銀山 132.44,35.11 n
佐渡金山 138.37,38.02 n
富岡製糸場 138.89,36.26 n
八幡製鉄所 130.8,33.87 n
足尾銅山 139.45,36.64 n
松前 140.11,41.43 w
対馬 129.3,34.4 n
水戸 140.47,36.37 e
会津 139.93,37.5 w
萩 131.4,34.41 n
大宰府 130.52,33.52 s
隠岐 133.1,36.2 n
吉野 135.86,34.37 s
屋島 134.1,34.36 n
富山 137.21,36.7 n
札幌 141.35,43.06 e
広島 132.45,34.4 n
名古屋 136.9,35.18 s
''')
JPA = {'出島': '長崎', '五稜郭': '函館', '平安京': '京都', '平城京': '奈良', '兵庫': '神戸', '博多湾': '博多', '富岡': '富岡製糸場', '八幡': '八幡製鉄所', '足尾': '足尾銅山', '石見': '石見銀山', '佐渡': '佐渡金山', '浦賀': '浦賀', '下田': '下田', '函館': '函館', '長崎': '長崎', '平戸': '平戸', '種子島': '種子島', '鎌倉': '鎌倉',
       '堺': '堺', '博多': '博多', '横浜': '横浜', '新潟': '新潟', '下関': '下関', '壇ノ浦': '壇ノ浦', '平泉': '平泉', '安土': '安土', '関ヶ原': '関ヶ原', '長篠': '長篠', '桶狭間': '桶狭間', '島原': '島原', '天草': '天草', '日光': '日光', '松前': '松前', '対馬': '対馬', '水戸': '水戸', '会津': '会津', '萩': '萩', '大宰府': '大宰府', '隠岐': '隠岐', '吉野': '吉野', '神戸': '神戸', '鹿児島': '鹿児島', '大阪': '大阪', '大坂': '大阪', '京都': '京都', '奈良': '奈良', '江戸': '江戸', '東京': '東京', '札幌': '札幌', '広島': '広島', '富山': '富山', '名古屋': '名古屋'}
JPP = {'薩摩': '鹿児島', '長州': '山口', '土佐': '高知', '肥前': '佐賀', '蝦夷地': '北海道', '北海道': '北海道'}
LOOSE = set('大阪 大坂 京都 奈良 江戸 東京 鎌倉 広島 長崎 北海道'.split())       # よく出るので、答え・太字にあるときだけ地図にする
CTRY = '清 中国 朝鮮 韓国 台湾 ロシア ソ連 イギリス フランス ドイツ プロイセン イタリア スペイン ポルトガル オランダ アメリカ インド オスマン帝国 トルコ モンゴル ベトナム オーストリア ポーランド エジプト メキシコ ブラジル フィリピン インドネシア タイ スイス ベルギー ギリシャ'.split()
def _find(s, key):
    """文の中の場所：(日本の場所[], 県[], 国[], 世界の都市[])"""
    s = re.sub(r'<.*?>', '', s); jp = []; pf = []; ct = []; ci = []
    for k, v in JPA.items():
        if k in s and v not in jp and not (k in LOOSE and not key) and not re.search(k + '(時代|幕府|地方|府|県|市|湾|条約|城|の陣)', s.replace('大阪城', '').replace('江戸城', '')): jp.append(v)
    for k, v in JPP.items():
        if k in s and v not in pf and not (k in LOOSE and not key): pf.append(v)
    for k in CTRY:
        if k == '清':
            if re.search(r'(?<![一-龥])清(?![一-龥])|日清|清国|清朝', s): ct.append(k)
        elif k == '中国':
            if re.search(r'中国(?!地方|山地|・四国|四国)', s) and '清' not in ct: ct.append(k)
        elif k == 'タイ':
            if re.search(r'(?<![ァ-ヶー])タイ(?![ァ-ヶー])', s): ct.append(k)
        elif k == 'インド':
            if re.search(r'インド(?!ネシア|シナ)', s): ct.append(k)
        elif k in s and not (k == 'トルコ' and 'オスマン帝国' in ct) and not (k == 'ドイツ' and False): ct.append(k)
    if OPT['geo']:
        ct = [k for k in sorted(W_.NM, key=len, reverse=True) if k in s and k not in ('日本', '元', '明', '宋', '唐', '隋', '漢', '秦', '清', '朝鮮', '高麗', '新羅', 'ソ連', 'シャム') and not (k == 'インド' and 'インドネシア' in s and 'インド' not in s.replace('インドネシア', '')) and not (k == 'タイ' and not re.search(r'(?<![ァ-ヶー])タイ(?![ァ-ヶー])', s))]
        ct = [k for k in ct if not any(k != o and k in o for o in ct)]; jp = []; pf = []
    for k in W_.WP:
        if k in s and k not in ('広島', '長崎', '台湾') and not (k == 'ハワイ' and '真珠湾' in s): ci.append(k)
    return jp, pf, ct, ci
def amap(key, text, half=False):
    """答え・太字（key）→ なければ文ぜんたい（text）から、地図を1つ作る。なければ ''"""
    if not OPT['world']: return ''      # 日本の地理：「中国山地」などから世界地図を作らない（地図は辞書の mp: で決める）
    for s, strict in ((key, True), (text, False)):
        jp, pf, ct, ci = _find(s, strict)
        if not strict: jp = []; pf = []
        if jp or pf:
            try: return sg.mp(' '.join(jp[:3]), ' '.join(pf[:3]), W=132 if half else 170, names_all=False)
            except Exception: pass
        if (ct or ci) and len(ct) <= 3 and len(ci) <= 3:
            sub = '日本' if ('日本' in text or '幕府' in text) and len(ct) + len(ci) <= 2 else ''
            try: return W_.wm(' '.join(ct), pins=' '.join(ci), sub=sub, W=150 if half else 200, H=96 if half else 112)
            except Exception: pass
    return ''
# ---------------- 1問ぶんの図を自動で組む
SYM = re.compile(r'^[ア-ンＡ-ＺA-Za-zⅠ-Ⅹ①-⑳0-9０-９、・,，\s→XYZ：:（）()]+$')
def bolds(s, n=3, skip=()):
    o = []
    for b in re.findall(r'\*\*(.+?)\*\*', s or ''):
        b = b.strip()
        if b and b not in o and len(re.sub('<.*?>', '', b)) <= 16 and b not in skip and not re.fullmatch(r'\d{3,4}(〜\d+)?年', b): o.append(b)
    return o[:n]
def sent(s, n=3):
    """文を短い行に（。で分ける）"""
    L = [x.strip() for x in re.split(r'(?<=。)|\n', s or '') if x.strip() and not re.fullmatch(r'\**\d{3,4}(〜\d+)?年\**。?', x.strip())]
    return '\n'.join(L[:n])
def auto(t, half=False, yr=None, lite=False):
    """t＝1問（rk の dict）。ものさし → カード／図 → 地図 → ごろ合わせ"""
    a = t['a']; w = t['w'] or ''; e = t['e'] or ''; text = w + ' ' + e; plain_a = re.sub('（.*?）|［.*?］', '', a).strip()
    y = (year(a) or year(w) or yr) if OPT['ruler'] else None; top = ''
    if y: top = ruler(y[0], y[1], y[2], n=5 if half else 7, w=58 if half else 62, soft=len(y) > 3)
    W_.DEF[:] = [150, 100] if half else [200, 118]
    try: f = rk.g_(t['f'])
    finally: W_.DEF[:] = [250, None]
    m0 = ''
    if f.startswith('<svg') and 'DDEEFA' in f and f.count('<svg') == 1: m0, f = f, ''      # 図が地図だけ → 言葉カードも付ける
    long_ = a.startswith('（例）') or len(plain_a) > 24; sym = bool(SYM.match(plain_a)) and not re.search('[ァ-ヶ]{3}', plain_a)
    if not f:
        B = bolds(w, 3 if half else 4, skip=(plain_a,))
        if a.startswith('（例）'):
            f = chips(*B) if B else ''
        elif sym or len(plain_a) > 14 or '　' in plain_a:
            f = tree('ポイント', B, '💡') if B else ''
        else:
            rl = role(plain_a, w); f = tree(plain_a, B, icon(plain_a, w), rl)
    key = plain_a + ' ' + ' '.join(re.findall(r'\*\*(.+?)\*\*', w)); m = m0 if m0 else '' if ('<svg' in f and ('DDEEFA' in f)) else amap(key, re.sub(r'\*\*', '', w if not (sym or long_) else w.split('。')[0]), half)
    g = gofind(y[0], a + w) if y and len(y) == 3 and not lite else ''
    if lite and not f and not m and not (y and len(y) == 3): return ''      # くわしい解説：カードも地図も年もなければ、図なし
    body = f'<div class="hvm">{f}{m}</div>' if f or m else ''
    if not body:      # 太字も場所もない問：文を「→」「＝」で分けて流れ図に。分けられなければ「ポイント」の札だけ
        P = [x.strip('。 ') for x in re.split('→|＝|。', re.sub(r'\*\*', '', w)) if x.strip('。 ')]
        body = '<div class="hvm">' + (efh(*P[:4]) if 2 <= len(P) <= 4 and all(len(x) <= 16 for x in P) else tree('ポイント', [], '💡')) + '</div>'
    return f'<div class="hv{" hh" if half else ""}" data-wide>{top}{body}{g}</div>'
def dyear(d):
    """大問の「このころ」：年のわかる問が2つ以上あり、150年より短い間にまとまっているとき"""
    Y = [y[0] for y in (year(t['a']) or year(t['w']) for t in d['I']) if y]
    if len(Y) < 2 or max(Y) - min(Y) > 150: return None
    Y.sort(); m = Y[len(Y) // 2]; return (min(Y), max(Y) if max(Y) > min(Y) else None, 'このころ', 1)
_item = rk.item
def item(u, d, n, k):
    t = d['I'][k]
    if t['st']: return _item(u, d, n, k)
    if '_y' not in d: d['_y'] = dyear(d)
    if not MODE['ez']:      # くわしい解説：図のない問にも、小さい図（ものさし・カード・地図）を右に付ける
        f0 = t['f']; tt = dict(t); t['f'] = lambda: auto(tt, half=True, yr=d['_y'] if not f0 else None, lite=True)
        try: return _item(u, d, n, k)
        finally: t['f'] = f0
    col = d['col'] or {'A': 1, 'B': 2, 'C': 3}.get(d['n'][0], (n - 1) % 3 + 1); src = u['src'][t['p'] - 1]
    if '_x' not in d: X_ = sorted(i_['x'] for i_ in d['I']); d['_x'] = X_[len(X_) // 2]
    inside = False if d.get('nocrop') else t['q'] or ((d['xl'] or d['x']) - 30 <= t['x'] <= d['xr'] + 4 and abs(t['x'] - d['_x']) < 34 and not re.match('地図|年表|まとめ|まず', d['n']) and not d.get('card'))
    hd = f'<div class="q ez {"" if inside or d.get("nocrop") else "hcd "}d{col}" data-d="{n}" data-c="{t["c"]}" data-n="{t["l"] or d["n"]}">'; h = hd + rk.badge(d, n, t)
    if inside: h += f'<div class="rq">{rk.crop(src, *t["q"], 590) if t["q"] else rk.crop(src, (t["xl"] or t["x"] - 8), t["y"] - 11, t["xr"] or d["xr"], rk.ybot(u, d, k), 590)}</div>'
    wide = inside or d.get('nocrop'); fig = auto(t, half=not wide, yr=d['_y']); tx_ = RT(rk.lns(sent(t['e'] or t['w'], 3 if wide else 2)))
    h += rk.km(0, '図で見てみよう', fig, tx_) if fig else f'<div class="km wd"><div class="kb"><div class="kt">{tx_}</div></div></div>'
    lb = t['l'].replace('答え', ''); h += f'<div class="an"><i>{lb}{"の" if lb else ""}答え</i><span>{RT(T(t["a"]))}</span></div>'
    if t['tip'] or d['tip']: h += f'<div class="hm"><b>ひとことまとめ</b>{RT(T(t["tip"] or d["tip"]))}</div>'
    return h + '</div>'
def render_pair(html_):
    """となり合う .hcd（カード）を2つずつ .hq.hg にまとめる"""
    P = re.split(r'(?=<div class="q ez hcd )', html_); o = ''; buf = []
    def flush():
        nonlocal o, buf
        for i in range(0, len(buf), 2): o += '<div class="hq hg">' + ''.join(buf[i:i + 2]) + '</div>'
        buf = []
    for p in P:
        if p.startswith('<div class="q ez hcd '):
            # カードの終わり（このカードの </div> まで）を切り出す
            dpt = 0; end = None
            for m in re.finditer(r'<div\b|</div>', p):
                dpt += 1 if m[0] != '</div>' else -1
                if dpt == 0: end = m.end(); break
            buf.append(p[:end]); rest = p[end:]
            if rest.strip(): flush(); o += rest
        else: flush(); o += p
    flush(); return o
CSS = '''
.em{font-family:"Noto Color Emoji";line-height:1.15;display:block}
.hv{display:flex;flex-direction:column;align-items:center;gap:4px}.hvm{display:flex;align-items:center;justify-content:center;gap:14px;flex-wrap:wrap}.hv.hh .hvm{gap:6px}
svg.hzr{max-width:100%;height:auto;display:block}
.ht{display:flex;align-items:center}.hr{border:2px solid #1F4E79;border-radius:11px;background:#EEF4FB;padding:3px 10px 4px;text-align:center;font-size:15.5px;line-height:1.75;min-width:74px;max-width:190px;display:flex;flex-direction:column;align-items:center}
.hr b{color:#1F4E79;word-break:keep-all;overflow-wrap:anywhere}.hr .rl{font-style:normal;font-size:10.5px;background:#1F4E79;color:#fff;border-radius:8px;padding:0 7px;line-height:1.75;margin:-7px 0 0;position:relative}.hav{display:block}
.hb{display:flex;flex-direction:column;gap:5px;padding-left:20px;margin-left:10px;position:relative}.hb::before{content:"";position:absolute;left:0;top:14px;bottom:14px;border-left:2.2px solid #E07000}.hb::after{content:"";position:absolute;left:-10px;top:50%;width:10px;border-top:2.2px solid #E07000}
.hb span{position:relative;border:1.6px solid #C00000;background:#FFF6B3;border-radius:13px;padding:0 10px;font-weight:bold;color:#C00000;font-size:14px;line-height:1.9;max-width:230px;text-align:center}.hb span::before{content:"";position:absolute;left:-21.5px;top:50%;width:20px;border-top:2.2px solid #E07000}
.hb.one::before{display:none}.hv.hh .hb span{max-width:150px;font-size:13.5px}.hv.hh .hr{max-width:140px;font-size:14.5px}.hv.hh .hvm>.ht{flex:0 1 auto;min-width:0}.hv.hh .hvm>.ht:not(:only-child) .hb span{max-width:100px;padding:0 6px}.hv.hh .hvm>.ht:not(:only-child) .hr{max-width:118px;min-width:60px;padding:3px 5px 4px}.hv.hh .hvm>.ht:not(:only-child) .hb{padding-left:14px;margin-left:7px}.hv.hh .hvm>.ht:not(:only-child) .hb span::before{left:-15.5px;width:14px}.hv.hh .hvm>.ht:not(:only-child) .hb::after{left:-7px;width:7px}.hv.hh .hvm:has(.hf,.hc,.htl,.hk){flex-wrap:wrap}.hv.hh svg.hzr{height:58px;width:auto}
.hf{display:flex;align-items:stretch;justify-content:center;gap:3px;flex-wrap:wrap}.hfu{display:flex;align-items:stretch;gap:3px}.hv.hh .hfb{font-size:12.5px;padding:1px 5px 2px;max-width:112px}.hv.hh .hfb .em{font-size:20px!important}.hv.hh .ha{font-size:14px}.hfb{border:1.4px solid #1F4E79;background:#EEF4FB;border-radius:9px;padding:2px 8px 3px;text-align:center;font-size:13.5px;line-height:1.8;display:flex;flex-direction:column;justify-content:center;max-width:170px}
.hfb.on{border:2px solid #C00000;background:#FFF6B3;color:#C00000;font-weight:bold}.ha{align-self:center;color:#E07000;font-size:17px;font-weight:bold;padding:0 1px}
.hc{display:flex;align-items:stretch;justify-content:center;gap:6px}.hcb{border:1.4px solid #1F4E79;border-radius:9px;background:#fff;font-size:13.5px;line-height:1.85;text-align:center;overflow:hidden;min-width:110px;max-width:230px}.hcb b{display:block;background:#1F4E79;color:#fff;padding:0 8px}.hcb div{padding:0 8px;border-top:1px dotted #9ab}
.hcb.on{border:2px solid #C00000}.hcb.on b{background:#C00000}.hcb.on div{background:#FFF6B3}.hm_{align-self:center;font-weight:bold;color:#E07000;font-size:17px}.hcb rt,.hr .rl rt{color:#fff}
.htl{display:inline-flex;flex-direction:column;text-align:left;font-size:13.5px;line-height:1.8}.htr{display:flex;align-items:center;gap:6px}.htr i{font-style:normal;font-weight:bold;color:#1F4E79;min-width:38px;text-align:right}.htr u{width:9px;height:9px;border-radius:50%;background:#1F4E79;flex:0 0 auto;position:relative}
.htr u::after{content:"";position:absolute;left:3.2px;top:9px;height:17px;border-left:2.6px solid #1F4E79}.htr:last-child u::after{display:none}.htr.on{color:#C00000;font-weight:bold}.htr.on i{color:#C00000}.htr.on u{background:#C00000;box-shadow:0 0 0 2.5px #FFD84D}
.hk{display:flex;align-items:center;justify-content:center;gap:5px;flex-wrap:wrap;font-size:14px}.hk i{font-style:normal;font-size:11.5px;background:#2E7D32;color:#fff;border-radius:4px;padding:0 7px;line-height:1.7}.hk span:not(.ha){border:1.6px solid #2E7D32;background:#F1FAF1;border-radius:6px;padding:0 9px;font-weight:bold;color:#1b5e20;line-height:1.9}
.hk em{font-style:normal;color:#2E7D32;font-weight:bold}.hk b{border:1.6px solid #C00000;border-radius:6px;padding:0 8px;color:#C00000;line-height:1.9;background:#fff}
.hgo{display:flex;align-items:center;gap:7px;border:1.4px dashed #7B2D8E;border-radius:8px;background:#FBF6FD;padding:0 9px;font-size:13.5px;line-height:1.9;margin-top:1px}.hgo i{font-style:normal;font-size:10.5px;background:#7B2D8E;color:#fff;border-radius:4px;padding:0 6px;line-height:1.6;white-space:nowrap}.hgo b{color:#7B2D8E;font-size:15px}
.hq.hg{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:none;gap:6px;align-items:stretch;margin-bottom:6px}.hq.hg>.q{margin-bottom:0;min-width:0;display:flex;flex-direction:column;grid-row:auto;grid-template-rows:none}.hq.hg .pb{flex-wrap:nowrap;justify-content:flex-start}.hq.hg .pb .tx{flex:0 1 auto}.hq.hg>.q>.km{flex:1 1 auto}.hq.hg>.q>.end{display:none}
.q.ez.hcd .hc{gap:4px;width:100%}.q.ez.hcd .hc:has(.hcb:nth-child(3)) .hcb,.q.ez.hcd .hc:has(.hcb:nth-of-type(3)) .hcb{min-width:0;flex:1 1 0;font-size:12px;line-height:1.6}.q.ez.hcd .hc:has(.hcb:nth-of-type(3)) .hcb b,.q.ez.hcd .hc:has(.hcb:nth-of-type(3)) .hcb div{padding:0 3px}.q.ez.hcd{padding:4px 6px 3px}.q.ez .km:has(.hv)>.kh{display:none}.q.ez .km:has(.hv){margin-bottom:4px}.q.ez.hcd .kb{padding:4px 5px}.q.ez.hcd .kt{font-size:13.5px}.q.ez.hcd .an{font-size:16.5px!important}.q.ez.hcd>.rp{min-height:26px}.q.ez.hcd .kf svg.fig{zoom:1}
.km.wd .kt .ln{justify-content:flex-start}
'''

CSS += '.q.ri .rf .hv{zoom:.86}.q.ri .rf{max-width:50%}.q.ri .rf .hv .hvm{flex-wrap:wrap}'
