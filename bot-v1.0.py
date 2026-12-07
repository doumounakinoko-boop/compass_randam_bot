import os
import random
import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

EXCLUDED_ROLE_NAME = "サブ垢"

# やぎシミュ（compas-deck）のキャラ選択欄から取得したキャラクター一覧
HEROES = [
    "十文字アタリ",
    "ジャスティス ハンコック",
    "リリカ",
    "双挽乃保",
    "桜華忠臣",
    "ジャンヌ ダルク",
    "マルコス'55",
    "ルチアーノ",
    "Voidoll",
    "深川まとい",
    "ソル=バッドガイ",
    "ディズィー",
    "グスタフ ハイドリヒ",
    "ニコラ テスラ",
    "初音 ミク",
    "ヴィオレッタ ノワール",
    "コクリコット ブランシュ",
    "リュウ",
    "春麗",
    "マリア=S=レオンブルク",
    "アダム=ユーリエフ",
    "サーティーン",
    "かけだし勇者",
    "エミリア",
    "レム",
    "カイ=キスク",
    "メグメグ",
    "鏡音 リン",
    "鏡音 レン",
    "イスタカ",
    "ザック&レイチェル",
    "輝龍院きらら",
    "モノクマ",
    "ポロロッチョ",
    "アクア",
    "めぐみん",
    "ソーン=ユーリエフ",
    "リヴァイ",
    "デビルミント鬼龍 デルミン",
    "トマス",
    "猫宮ひなた",
    "岡部 倫太郎",
    "零夜",
    "セイバーオルタ",
    "ギルガメッシュ",
    "ルルカ",
    "ピエール77世",
    "佐藤四郎兵衛忠信",
    "アイズ・ヴァレンシュタイン",
    "狐ヶ咲 甘色",
    "ノクティス",
    "ニーズヘッグ",
    "中島 敦",
    "芥川 龍之介",
    "ゲームバズーカガール",
    "ライザリン・シュタウト",
    "青春 アリス",
    "ジョーカー",
    "イグニス=ウィル=ウィスプ",
    "アインズ・ウール・ゴウン",
    "糸廻 輪廻",
    "キリト",
    "アスナ",
    "Bugdoll",
    "ステリア・ララ・シルワ",
    "ラム",
    "2B",
    "ラヴィ・シュシュマルシュ",
    "リムル=テンペスト",
    "アル・ダハブ＝アルカティア",
    "御坂美琴",
    "アクセラレータ",
    "ぶれいずどらごん",
    "ベル・クラネル",
    "ロキシー・ミグルディア",
    "某＜なにがし＞",
    "ロックマン.EXE&光熱斗",
    "クー・シー",
    "デンジ",
    "パワー",
    "アミスター=バランディン",
    "シノン",
    "ターニャ・デグレチャフ",
    "鬼ヶ式 うら",
    "コラプス",
    "ボンドルド",
    "みりぽゆ",
    "ゴン=フリークス",
    "キルア=ゾルディック",
    "チーちゃん",
    "上条当麻",
    "ーペルリニエ",
    "シャドウ",
    "ポプ子&ピピ美",
    "メルーニャ・ランチェルナ",
    "セイバー",
    "アーチャー",
    "ランサー",
    "ファースト",
    "レゼ",
    "シャルル・リヒター",
    "一姫",
    "エドワード・エルリック",
    "オクトバリ・ニャル・タココ",
]

UR_CARDS = [
    "究極系ノーガード戦法",
    "ぶじゅつかの超速加速",
    "楽団長 ドルケストル",
    "-蒼王宮- 恩寵天使 ソーン=ユーリエフ",
    "対消滅ロングレンジライフルHum-Buster",
    "名門サッカー部 イナズマシュート",
    "魂を司る聖天使 ガブリエル",
    "妖炎参謀 月夜叉",
    "UMEEEEEE!!! ㌍伝道 通信教育カラァーテェ",
    "機航師弾 フルーク・ツォイク",
    "荒れ狂う天空王 ぶれいずどらごん",
    "祭りの真打ち！打ち上げ花火",
    "おかあさん だーいすき",
    "戦略の灯/ 国防長官フレイ",
    "闘魂！注入！受け継がれし魂 ゲームバズーカ",
    "連合宇宙軍 強襲制圧型 装甲多脚戦車",
    "祭りの目玉！ドラゴン花火",
    "どこにでもいけるドア",
    "極悪！最低！悪人派遣会社社長 ベリバッド",
    "せかいをまもる！守護星の女神",
    "【天罰の熾天使】†ファースト†",
    "妖軍一統 ゲネラール",
    "連合宇宙軍 シールドブレイカー",
    "恒星間転送装置 Tele-Pass",
    "反導砲 カノーネ・ファイエル",
    "おとうさん あそんであそんでー",
    "ミナ&ルナ&レナのバーゲンセール戦争",
    "ハイカラ盟友忍者 -壬生咲みみみ-",
    "∗絢爛ノ美∗ ボラ＆アルヒコ＆アペイロン",
    "-蒼王宮- 聖歌連隊 ミローディア",
    "【デルミン】デビルミント始龍",
    "合体攻撃！ドリーム☆エンジェルズアロー",
    "UMEEEEEE!!! ㌍覇王 プニャトフスキ一族",
    "¦¦¦狐ヶ咲¦¦¦ 祓三姉妹 夢色¦桃色",
    "戦陣の灯/ VDN-93 強襲揚陸艦 ユグドラシル",
    "不思議の王子様「白馬の晴斗くん」",
    "蜘蛛縫組 Ж 三代目組長 蜘蛛縫 正太郎",
    "失われし呪物¦蛇神アペプ",
    "学園の王者 生徒会執行部",
    "オールレンジアタック",
    "迅雷の科学者 アバカン",
    "連合宇宙軍 サテライトキャノン",
    "全員集合！魔法少女リリカ☆ルルカ",
    "狂愛の次女 ヴァルヴァラ",
    "紅薔薇の暗殺術 クルエルダー",
    "チーちゃんのウワキオシオキ狙撃",
    "創霊の加護 タイオワ",
    "∗真実ノ美∗ ジョバンニ",
    "【デルミン】デビルミント鬼龍パパミン",
    "絶夢の魔女 リベレーション★ルルカ",
    "¦¦¦狸ヶ原¦¦¦ 破戒怨士 喰色",
    "‡滅国の城‡ 双生王 レヴィ・シュシュマルシュ",
    "‡滅国の城‡ 偽らざる鮮血の玉座",
    "失われし血族¦カティーア大盗賊団",
    "とある家庭用メカの反乱",
    "運命の女神 エボリューション☆リリカ",
    "革命の旗",
    "深淵より湧き上がるシャドウ",
    "ドリーム☆マジカルスクエア",
    "全天首都防壁 Hum-Sphere LLIK",
    "銀河防衛ロボ Unidoll-2525",
    "祭りの粋！オトコの手筒花火",
    "モノリス Hum-Unknown",
    "神技官 アンジュ・ソレイユ",
    "独災者 アングリフ・ギフト",
    "忘愛の長女 アレクサンドラ",
    "楽団姫 ディーバ",
    "紅薔薇の副団長 アミスター",
    "-蒼王宮-氷冠女王イデア=N=ユランブルク",
    "ガルガルのピカピカデコ戦車",
    "雷霊の加護 ワキンヤン",
    "ライバル狂刃忍者 -幽々院ゆらら-",
    "-蒼王宮- 終焉禁獣 グラナート",
    "背に負いし亡き妻の加護",
    "#夜光犯罪特区 #きてるちゃんライヴ",
    "#夜光犯罪特区 #終夜の俺様賛美会",
    "不思議の支配者「ハートの女王さま」",
    "蜘蛛縫組 Ж 面従相談役 千切 常影",
    "//*#イレギュラー 戦闘摂理偽装システム#*//",
    "//*#イレギュラードールズ#*//(N同効果or引き直し)",
    "‡焼亡の森‡ 溺愛弟 ルー・メルク・シルワ",
    "‡焼亡の森‡ 奴隷狩り密売団 ケルマト",
    "せかいをはかい！恐怖の大魔王",
    "【鋼の錬金術師FA】エルリック兄弟(ワキンヤンorショックウェーブ)",
    "【鋼の錬金術師FA】賢者の石(ベータorパパミン)",
    "【鋼の錬金術師FA】お父様と人造人間(朝露or家系)",
    "【雀魂】金と緋に浮かぶ(カノ系)",
    "【雀魂】一姫当千(ウィズorドリエン)",
    "【雀魂】夏の誘い(オカンorマジスク)",
    "【チェンソーマン】チェンソーマン(キャラに合ってないバゲ系)",
    "【チェンソーマン】レゼ(イプシロンorサテキャ)",
    "【Fate/strange Fake】To The City(ノガド系)",
    "【Fate/strange Fake】慢心無き戦(フルーク系)",
    "【Fate/strange Fake】造られし命達(生徒会系)",
    "【Fate/strange Fake】時計塔の師弟(みみみ系)",
    "【ポプテピピック】POP TEAM EPIC(ミローディア系)",
    "【ポプテピピック】万全のポプ子(桃鍋or秘めたる)",
    "【ポプテピピック】たたかないで…(ドルケ系)",
    "【陰実】HIGHEST(周カノ系)",
    "【陰実】偽りの中の戯れ(サテキャ)",
    "【陰実】七陰の頭脳(みみみ系)",
    "【禁書目録】聖人と天才(フルーク系)",
    "【禁書目録】未元物質（ダークマター）(ぶじゅつか)",
    "【HUNTER×HUNTER】旅立ちと仲間たち(サテキャ)",
    "【HUNTER×HUNTER】ゾルディック家(周バゲ)",
    "【HUNTER×HUNTER】奇術師 ヒソカ(きてる)",
    "【HUNTER×HUNTER】決意と覚悟の拳(カノ系)",
    "【メイドインアビス】火葬砲(レグor生徒会系)",
    "【メイドインアビス】黎明卿(エボリリ)",
    "【メイドインアビス】ナナチ＆ミーティ(花火)",
    "【幼女戦記】ラインの悪魔(始龍)",
    "【幼女戦記】反撃の狼煙(引き直し)",
    "【幼女戦記】神の恩寵(サムライソードor秘めたる)",
    "【チェンソーマン】マキマ(生徒会系)",
    "【チェンソーマン】早川アキ(カノ系)",
    "【チェンソーマン】公安対魔特異4課(花火)",
    "【チェンソーマン】犬とチェンソー(ネフェルピトー)",
    "【ロックマンエグゼ】ショックウェーブ(デカオorフルーク系)",
    "【ロックマンエグゼ】ダブルストリーム(全天系)",
    "【ロックマンエグゼ】アースブレイカー(周カノ)",
    "【無職転生】夕暮れのひと時(いのちをかいふく！かけだし僧侶)",
    "【無職転生】すれ違う物語(レンジ系)",
    "【無職転生】無慈悲なる邂逅(マジスク系)",
    "【ダンまち】聖火の女神と宴(始龍)",
    "【ダンまち】恥じらいの疾風(引き直し)",
    "【超電磁砲】常盤台の超電磁砲(レールガン)(アバカン系)",
    "【超電磁砲】超能力者(レベル5)の第一位(周バゲ)",
    "【超電磁砲】とある少女たちの物語(SR同効果orみみみ)",
    "【超電磁砲】幻想殺し(イマジンブレイカー)(ブレドラ系)",
    "【転スラ】転生したらスライムだった件(妻)",
    "【転スラ】集う者達(ヴァルヴァラ系)",
    "【転スラ】受け継がれる想い(シャドウorアングリフ)",
    "【NieR:Automata】戦いの始まり(バゲ)",
    "【NieR:Automata】静寂の時(始龍)",
    "【NieR:Automata】交錯する運命(カノ系)",
    "【SAO】朝露の少女と(家系)",
    "【SAO】氷の狙撃手(クルエル)",
    "【SAO】妖精たちの国にて(失われし血族¦カティーア大盗賊団)",
    "【SAO】旅路の果て(ゆらら系)",
    "【オーバーロード】不死者の王 アインズ(フルーク系)",
    "【オーバーロード】守護者統括 アルベド(みみみ)",
    "【オーバーロード】英雄モモン&美姫ナーベ(万全or秘めたる)",
    "【ペルソナ5】TAKE YOUR HEART(黒子orテレパス)",
    "【ペルソナ5】運命の囚われ(妻)",
    "【ペルソナ5】心の怪盗団(レンジ)",
    "【ライザのアトリエ2】いざ！冒険の旅へ！(オカン)",
    "【ライザのアトリエ2】夏だ！海だ！水着だ！(【アイウォントアウト】ジャック・オーorパパミン)",
    "【ライザのアトリエ2】ひと夏の思い出(ドルケ)",
    "【文スト】武装探偵社(SR同効果)",
    "【文スト】ありふれた日常の幸せ(SR同効果orみみみ)",
    "【文スト】理想という病を愛す(始龍)",
    "【文スト】双つの黒(妻)",
    "【FFXV】輝かしき未来へ(サムライソードor秘めたる)",
    "【FFXV】彼の者の物語(アバカン)",
    "【FFXV】父子の絆(月夜叉)",
    "【ダンまち】ソード・オラトリア(SR同効果)",
    "【ダンまち】眷族の物語(ファミリア・ミィス)(花火)",
    "【ダンまち】至福の一時(ノガド)",
    "【千本桜】初音未來(ベガorミカサor引き直し)",
    "【超歌舞伎】転生なしたる白狐(ディーバ系)",
    "【超歌舞伎】今昔饗宴千本桜(ユニド系)",
    "【Fate/stay night [HF]】舞い散る桜(SR同効果orみみみ)",
    "【Fate/stay night [HF]】lost butterfly(全天)",
    "【Fate/stay night [HF]】狂戦士の咆哮(ゲネラール)",
    "【Fate/stay night [HF]】激辛麻婆豆腐(マジスク)",
    "【STEINS;GATE】黄昏の憩い(ユニド)",
    "【STEINS;GATE】未来を司る女神作戦(ブレドラ)",
    "【STEINS;GATE】時間跳躍の協力者(SR同効果)",
    "【最高にハイ!!!エナドリ】猫宮ひなた(アンジュ)",
    "【ワンショットワンキル】猫宮ひなた(イナシューorアサシン)",
    "【火遊びフラッシュバン】猫宮ひなた(SR同効果)",
    "【進撃の巨人】 小さな刃(SR同効果)",
    "【進撃の巨人】 超大型巨人襲来(SR同効果)",
    "【進撃の巨人】 娘々ストレッチ(みみみ)",
    "【爆裂アークウィザード】めぐみん(カノ)",
    "【慈愛の貧乏リッチー】ウィズ(ドリエン)",
    "【駄女神’s】アクア＆めぐみん＆ダクネスゴミ(ディーバ)",
    "【風呂上がりの休息】アクア＆めぐみん(花火)",
    "【超高校級の希望】苗木 誠(イデア)",
    "【超高校級の幸運】狛枝 凪斗(周カノ)",
    "【超高校級のゲーマー】七海 千秋(SR同効果)",
    "【愉悦の一閃】アイザック(フルーク)",
    "【ルナティック・アイズ】レイチェル(シルブレ)",
    "【イカれた約束】ザック＆レイ(ノガド)",
    "【熱狂する双演】鏡音リン&鏡音レン(ヴァルヴァラ)",
    "【夢超える共演】初音ミク&鏡音リンレン(ミローディア)",
    "【画竜点睛】梅喧(ばいけん)(バゲ)",
    "【口寄せ・大型神陣】アンサー(ドラ花)",
    "【リゼロ】ゼロから始まる異世界生活(ガブリエル)",
    "【リゼロ】絶望という病(カノ)",
    "【リゼロ】ひとときの団欒(ドルケ)",
    "【リゼロ】間断なき結束(レンジ)",
    "【ラッシュ＆ブレイズ】ケン(生徒会)",
    "【魂屠る闇】ネカリ(喰色)",
    "【拳を極めし者】豪鬼(ゆらら)",
    "【最終最凶】ベガ(ミカサ)",
    "【空駆ける歌姫】初音 ミク(スカイウォーカー系)",
    "【号令する歌姫】初音 ミク(号令系)",
    "【祝福する歌姫】初音 ミク(SR同効果)",
    "【ライジング・フォース】カイ(アバカン)",
    "【ライディーン】シン(フルーク)",
    "【マグナムウェディング】エルフェルト(チーちゃん)",
    "【アニモエスティンギ】ラムレザル(生徒会)",
    "【アイウォントアウト】ジャック・オー(パパミン)",
    "【アイアンメイデン】ミリア(SR同効果)",
    "【我羨惚(がせんこつ)】紗夢(じゃむ)ゴミ(ブレドラ)",
    "ギアメーカー(ガブリエル)",
    "【#コンパス2.0】アニメ キービジュアル",
    "Dr.ワイリー(引き直し)",
    "ビーム(引き直し)",
    "琳琅(りんらん)(引き直し)",
    "ジェスター・カルトゥーレ(引き直し)",
    "ポプ子＆ピピ美(引き直し)",
    "ロイ・マスタング(引き直し)",
    "呪詛包帯",
    "蜘蛛縫組 Ж 組本部 裁縫会合室(フレ/ンダ)",
    "ピースメーカー(SR同効果)",
    "ドスブラック★シスコンブラザー(おにいちゃん ぎゅーってして)",
    "クイーン(SR同効果)",
    "奏愛の三女 エレオノーラ",
    "化学部の放課後ジッケンタイム(F.A.N.G)",
    "紅薔薇の不壊盾 イノセンテ(SR同効果)",
    "ベアトリス(【進撃の巨人】 アルミン)",
    "戦慄の灯/ AGBW-3990N ヘイムダル(アウラ・ベラ・フィオーラ)",
]


def draw_loadout() -> tuple[str, list[str]]:
    """ヒーロー1体とURデッキ4枚をランダム抽選する"""
    hero = random.choice(HEROES)
    deck = random.sample(UR_CARDS, k=4)
    return hero, deck


def build_compass_embed(display_name: str) -> discord.Embed | None:
    """ヒーローとURデッキ（4枚）を抽選してEmbedを作成する。カード不足時はNone。"""
    if len(UR_CARDS) < 4:
        return None

    hero, deck = draw_loadout()

    embed = discord.Embed(
        title="🎲 ＃コンパス ランダム抽選（URデッキ）",
        color=discord.Color.gold(),
    )
    embed.add_field(name="ヒーロー", value=f"**{hero}**", inline=False)

    deck_lines = "\n".join(f"{idx}. {card}" for idx, card in enumerate(deck, start=1))
    embed.add_field(name="URデッキ（4枚）", value=deck_lines, inline=False)
    embed.set_footer(text=f"抽選者: {display_name}")
    return embed


def has_excluded_role(member: discord.abc.User) -> bool:
    """対象ユーザーに「サブ垢」ロールが付与されているか判定する"""
    if not isinstance(member, discord.Member):
        return False
    return any(role.name == EXCLUDED_ROLE_NAME for role in member.roles)


class TeamSessionState:
    """1つのチーム（REDまたはBLUE）の候補枠と、誰がどの枠を選んでいるかを保持する状態"""

    def __init__(
        self,
        team_label: str,
        color: discord.Color,
        members: list[discord.Member],
        loadouts: list[tuple[str, list[str]]],
        spectator_ids: set[int] | None = None,
    ):
        self.team_label = team_label
        self.color = color
        self.members = members
        self.allowed_ids = {m.id for m in members}
        self.spectator_ids = spectator_ids or set()
        self.loadouts = loadouts  # 各枠の (hero, deck)
        # slot_index (0始まり) -> {user_id: display_name}
        self.slot_picks: dict[int, dict[int, str]] = {
            i: {} for i in range(len(loadouts))
        }

    def can_view(self, user: discord.abc.User) -> bool:
        """該当チームメンバー、観戦枠、または「サブ垢」ロール所持者であれば閲覧・更新可"""
        return (
            user.id in self.allowed_ids
            or user.id in self.spectator_ids
            or has_excluded_role(user)
        )

    def can_pick(self, user: discord.abc.User) -> bool:
        """枠の選択・解除操作は該当チームメンバーまたは「サブ垢」ロール所持者が可"""
        return user.id in self.allowed_ids or has_excluded_role(user)

    def pick_slot(self, slot_index: int, user: discord.abc.User) -> None:
        """
        パターンA（自由選択）: 他の枠に選んでいた場合はそちらから外し、
        指定した枠にユーザーを追加する（同じ枠をもう一度押しても維持）。
        """
        display_name = getattr(user, "display_name", None) or user.name
        for idx in self.slot_picks:
            self.slot_picks[idx].pop(user.id, None)
        self.slot_picks[slot_index][user.id] = display_name

    def clear_pick(self, user_id: int) -> bool:
        """ユーザーの選択を解除する。解除できた場合True。"""
        removed = False
        for idx in self.slot_picks:
            if self.slot_picks[idx].pop(user_id, None) is not None:
                removed = True
        return removed

    def format_current_picks_summary(self) -> str:
        """現在の選択状況一覧をテキスト化する"""
        lines = []
        for idx in range(len(self.loadouts)):
            hero, _ = self.loadouts[idx]
            pickers = list(self.slot_picks[idx].values())
            pick_text = "、".join(pickers) if pickers else "未定"
            lines.append(f"• **枠{idx + 1}（{hero}）**：{pick_text}")
        return "\n".join(lines)

    def build_embed(self) -> discord.Embed:
        """候補キャラ・デッキ一覧と現在の選択状況を含んだEmbedを生成する"""
        embed = discord.Embed(
            title=f"{self.team_label} 候補キャラ＆URデッキ",
            description=(
                "チームメンバーと相談して、下の **「枠〇を使う」** ボタンで使う枠を選んでください！\n"
                f"（自由選択：チームメンバー・【{EXCLUDED_ROLE_NAME}】が操作可／観戦も閲覧・更新可）"
            ),
            color=self.color,
        )
        embed.add_field(
            name="📋 現在の選択状況",
            value=self.format_current_picks_summary(),
            inline=False,
        )
        for idx, (hero, deck) in enumerate(self.loadouts, start=1):
            pickers = list(self.slot_picks[idx - 1].values())
            status_suffix = f" [使用予定: {', '.join(pickers)}]" if pickers else ""
            deck_text = "\n".join(f"{i}. {card}" for i, card in enumerate(deck, start=1))
            embed.add_field(
                name=f"枠{idx}：{hero}{status_suffix}",
                value=deck_text,
                inline=False,
            )
        return embed


class TeamSlotSelectView(discord.ui.View):
    """自チーム画面に表示される「枠〇を使う」「選択解除」「更新」ボタン群"""

    def __init__(self, state: TeamSessionState):
        super().__init__(timeout=3600)
        self.state = state

        for idx in range(len(state.loadouts)):
            btn = discord.ui.Button(
                label=f"枠{idx + 1}を使う",
                style=discord.ButtonStyle.secondary,
                row=0,
            )
            btn.callback = self._make_slot_callback(idx)
            self.add_item(btn)

        clear_btn = discord.ui.Button(
            label="選択解除",
            style=discord.ButtonStyle.danger,
            row=1,
        )
        clear_btn.callback = self._clear_callback
        self.add_item(clear_btn)

        refresh_btn = discord.ui.Button(
            label="更新",
            style=discord.ButtonStyle.success,
            row=1,
        )
        refresh_btn.callback = self._refresh_callback
        self.add_item(refresh_btn)

    def _make_slot_callback(self, slot_index: int):
        async def callback(interaction: discord.Interaction):
            if not self.state.can_pick(interaction.user):
                await interaction.response.send_message(
                    f"⚠️ **{self.state.team_label}** のメンバー（または「{EXCLUDED_ROLE_NAME}」）のみ枠を選択できます。",
                    ephemeral=True,
                )
                return

            self.state.pick_slot(slot_index, interaction.user)
            await interaction.response.edit_message(
                embed=self.state.build_embed(),
                view=self,
            )

        return callback

    async def _clear_callback(self, interaction: discord.Interaction):
        if not self.state.can_pick(interaction.user):
            await interaction.response.send_message(
                f"⚠️ **{self.state.team_label}** のメンバー（または「{EXCLUDED_ROLE_NAME}」）のみ選択を解除できます。",
                ephemeral=True,
            )
            return

        self.state.clear_pick(interaction.user.id)
        await interaction.response.edit_message(
            embed=self.state.build_embed(),
            view=self,
        )

    async def _refresh_callback(self, interaction: discord.Interaction):
        if not self.state.can_view(interaction.user):
            await interaction.response.send_message(
                f"⚠️ **{self.state.team_label}** の閲覧対象ではないため更新できません。",
                ephemeral=True,
            )
            return

        await interaction.response.edit_message(
            embed=self.state.build_embed(),
            view=self,
        )


class TeamStrategyView(discord.ui.View):
    """全体メッセージに付く「RED / BLUEのキャラ・デッキを見る」ボタンUI"""

    def __init__(
        self,
        red_state: TeamSessionState,
        blue_state: TeamSessionState,
    ):
        super().__init__(timeout=3600)
        self.red_state = red_state
        self.blue_state = blue_state

    @discord.ui.button(label="🔴 REDチームのキャラ・デッキを見る", style=discord.ButtonStyle.danger)
    async def view_red(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not self.red_state.can_view(interaction.user):
            await interaction.response.send_message(
                "⚠️ あなたは **REDチーム** のメンバーではないため閲覧できません。",
                ephemeral=True,
            )
            return
        slot_view = TeamSlotSelectView(self.red_state)
        await interaction.response.send_message(
            embed=self.red_state.build_embed(),
            view=slot_view,
            ephemeral=True,
        )

    @discord.ui.button(label="🔵 BLUEチームのキャラ・デッキを見る", style=discord.ButtonStyle.primary)
    async def view_blue(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not self.blue_state.can_view(interaction.user):
            await interaction.response.send_message(
                "⚠️ あなたは **BLUEチーム** のメンバーではないため閲覧できません。",
                ephemeral=True,
            )
            return
        slot_view = TeamSlotSelectView(self.blue_state)
        await interaction.response.send_message(
            embed=self.blue_state.build_embed(),
            view=slot_view,
            ephemeral=True,
        )


def create_team_match_payload(
    vc: discord.VoiceChannel,
    requester_name: str,
) -> tuple[discord.Embed | None, TeamStrategyView | None, str | None]:
    """
    通話メンバーから「サブ垢」ロール以外を抽出し、
    公開用のチーム分けEmbedと、自チーム専用ボタンViewを生成する。
    """
    if len(UR_CARDS) < 4:
        return None, None, "⚠️ 抽選用URカードが4枚未満のためデッキを組めません。"

    eligible = [
        m for m in vc.members
        if not m.bot and not has_excluded_role(m)
    ]

    if len(eligible) < 2:
        return (
            None,
            None,
            f"⚠️ チーム分けには「{EXCLUDED_ROLE_NAME}」以外の通話メンバーが2人以上必要です"
            f"（現在: {len(eligible)}人 / 通話全体: {len([m for m in vc.members if not m.bot])}人）。",
        )

    shuffled = eligible.copy()
    random.shuffle(shuffled)

    if len(shuffled) >= 6:
        team_size = 3
    elif len(shuffled) >= 4:
        team_size = 2
    else:
        team_size = 1

    red_team = shuffled[:team_size]
    blue_team = shuffled[team_size : team_size * 2]
    spectators = shuffled[team_size * 2 :]
    spectator_ids = {m.id for m in spectators}

    red_loadouts = [draw_loadout() for _ in red_team]
    blue_loadouts = [draw_loadout() for _ in blue_team]

    red_state = TeamSessionState(
        "🔴 REDチーム", discord.Color.red(), red_team, red_loadouts, spectator_ids=spectator_ids
    )
    blue_state = TeamSessionState(
        "🔵 BLUEチーム", discord.Color.blue(), blue_team, blue_loadouts, spectator_ids=spectator_ids
    )

    summary_embed = discord.Embed(
        title=f"⚔️ ＃コンパス {team_size}on{team_size} チーム分け結果",
        description=(
            f"対象通話: **{vc.name}**（抽選対象: {len(eligible)}人 / 「{EXCLUDED_ROLE_NAME}」除外済み）\n"
            f"下のボタンを押すと、各チームの候補キャラとURデッキが表示されます（観戦・「{EXCLUDED_ROLE_NAME}」も閲覧可）。"
        ),
        color=discord.Color.blurple(),
    )
    summary_embed.add_field(
        name=f"🔴 REDチーム（{len(red_team)}人）",
        value="\n".join(f"• {m.display_name}" for m in red_team),
        inline=True,
    )
    summary_embed.add_field(
        name=f"🔵 BLUEチーム（{len(blue_team)}人）",
        value="\n".join(f"• {m.display_name}" for m in blue_team),
        inline=True,
    )
    if spectators:
        summary_embed.add_field(
            name=f"👀 観戦（{len(spectators)}人）",
            value="\n".join(f"• {m.display_name}" for m in spectators),
            inline=False,
        )
    summary_embed.set_footer(text=f"実行者: {requester_name}")

    view = TeamStrategyView(red_state, blue_state)
    return summary_embed, view, None


async def execute_team_match(
    interaction: discord.Interaction,
    target_user: discord.Member | discord.User | None = None,
):
    """スラッシュコマンド・アプリコマンド共通のチーム分け処理"""
    if interaction.guild is None:
        await interaction.response.send_message(
            "⚠️ サーバー内のテキストチャンネルから実行してください。",
            ephemeral=True,
        )
        return

    anchor_member: discord.Member | None = None
    if isinstance(target_user, discord.Member) and target_user.voice and target_user.voice.channel:
        anchor_member = target_user
    elif isinstance(interaction.user, discord.Member) and interaction.user.voice and interaction.user.voice.channel:
        anchor_member = interaction.user

    if anchor_member is None or anchor_member.voice is None or not isinstance(anchor_member.voice.channel, discord.VoiceChannel):
        await interaction.response.send_message(
            "⚠️ 通話（ボイスチャンネル）に参加している状態で実行するか、通話中のメンバーを対象に指定してください。",
            ephemeral=True,
        )
        return

    vc = anchor_member.voice.channel
    summary_embed, view, error_msg = create_team_match_payload(vc, interaction.user.display_name)
    if error_msg or summary_embed is None or view is None:
        await interaction.response.send_message(
            error_msg or "⚠️ チーム分けに失敗しました。",
            ephemeral=True,
        )
        return

    await interaction.response.send_message(embed=summary_embed, view=view)


class CompassBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True  # テキストコマンド「/dice」の読み取りに必要
        intents.members = True          # 通話参加者のロール（「サブ垢」）判定に必要
        intents.voice_states = True     # 通話（ボイスチャンネル）参加メンバーの取得に必要
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()


client = CompassBot()


@client.event
async def on_ready():
    print(f"ログイン完了: {client.user}")


@client.event
async def on_message(message: discord.Message):
    """テキストコマンド「/dice」で抽選し、元のコマンドメッセージを削除する"""
    if message.author.bot:
        return

    if message.content.strip() == "/dice":
        if message.guild is not None:
            try:
                await message.delete()
            except (discord.Forbidden, discord.NotFound):
                pass

        embed = build_compass_embed(message.author.display_name)
        if embed is None:
            await message.channel.send("⚠️ 抽選用URカードが4枚未満のためデッキを組めません。")
            return

        await message.channel.send(embed=embed)


@client.tree.command(
    name="dice",
    description="#コンパスのヒーローとURデッキ4枚をランダム抽選します（自分にだけ表示）",
)
async def dice_slash(interaction: discord.Interaction):
    """スラッシュコマンド「/dice」で抽選する（本人のみ表示）"""
    embed = build_compass_embed(interaction.user.display_name)
    if embed is None:
        await interaction.response.send_message(
            "⚠️ 抽選用URカードが4枚未満のためデッキを組めません。",
            ephemeral=True,
        )
        return

    await interaction.response.send_message(embed=embed, ephemeral=True)


@client.tree.context_menu(name="コンパス抽選")
async def compass_user_app(interaction: discord.Interaction, user: discord.User):
    """ユーザーメニュー（アプリ）から実行できる抽選コマンド（本人のみ表示）"""
    embed = build_compass_embed(interaction.user.display_name)
    if embed is None:
        await interaction.response.send_message(
            "⚠️ 抽選用URカードが4枚未満のためデッキを組めません。",
            ephemeral=True,
        )
        return

    await interaction.response.send_message(embed=embed, ephemeral=True)


@client.tree.command(
    name="team",
    description="通話メンバー（「サブ垢」以外）をチーム分けし、各チームのキャラ＆デッキ確認ボタンを出します",
)
async def team_slash(interaction: discord.Interaction):
    """スラッシュコマンド「/team」"""
    await execute_team_match(interaction)


@client.tree.context_menu(name="3on3チーム分け")
async def team_user_app(interaction: discord.Interaction, user: discord.User):
    """ユーザーメニュー（アプリ）から実行できるチーム分け"""
    await execute_team_match(interaction, target_user=user)


if TOKEN:
    client.run(TOKEN)
else:
    raise RuntimeError("DISCORD_TOKEN が設定されていません。")
