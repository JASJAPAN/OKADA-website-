#!/usr/bin/env python3
"""GATTO NERO 鹿児島天文館店 サイトの組み立て。
python3 src/gattonero/build.py で dist/gattonero/（公開用・複数ページ）を作る。
--preview <フォルダ> を付けると、確認用の1ファイル版もそこに作る。
文言・価格・店舗情報はこのファイルの上半分、見た目は site.css。毎日の日記は diary.py（決まりは DIARY_GUIDE.md）。"""
import json, os, re, shutil, html, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from diary import DIARY as _DIARY_ALL
TODAY = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)).strftime("%Y-%m-%d")
DIARY = [d for d in _DIARY_ALL if d["date"] <= TODAY]   # 未来の日付の記事は出さない
def jdate(d):
    y, m, dd = map(int, d.split("-")); return f"{y}年{m}月{dd}日"

SITE_URL = "https://gattonero-kagoshima.jp"   # 仮。ドメイン取得後にここだけ直す
NAME = "秘密の隠れ家イタリアン GATTO NERO（ガットネーロ）鹿児島天文館店"
SHORT = "GATTO NERO 鹿児島天文館店"
TEL = "099-294-9151"; TEL_LINK = "tel:0992949151"
ZIP = "892-0843"; ADDR = "鹿児島県鹿児島市千日町9-25 パークサイド天文館2F"
INSTA = "https://www.instagram.com/gattonero.kagoshima"
CHECKED = "2026年11月"

COURSES = [  # 出どころ：ホットペッパー掲載（2026年11月）。税込
 dict(id="koneko", name="子ねこコース", tag="日〜木限定", price=3500, s="46%",
      body="選べるピッツァとハンバーグが付いた全9品に、2時間の飲み放題。平日の女子会や、仕事帰りのごほうびに。",
      tags=["全9品","2時間飲み放題","2名さまから","日〜木曜"], extra="祝前日と12/26〜1/3は＋500円"),
 dict(id="kuroneko", name="黒ねこコース", tag="", price=4000, s="62%",
      body="選べるピッツァと特製ハンバーグの全10品に、2時間の飲み放題。曜日を選ばず使える、まんなかのコースです。",
      tags=["全10品","2時間飲み放題","2名さまから"], extra="金・土・祝前日と12/26〜1/3は＋500円"),
 dict(id="gattonero", name="GATTO NEROコース", tag="1日4組限定", price=4500, s="80%",
      body="選べるピッツァに、黒毛和牛と雲丹の「ユッケ風うにく」が付く全12品と、2時間の飲み放題。店の名前をつけた、いちばん人気のコースです。",
      tags=["全12品","2時間飲み放題","2名さまから","1日4組"], extra="金・土・祝前日と12/26〜1/3は＋500円"),
 dict(id="anniversary", name="アニバーサリーコース", tag="デザートプレート付", price=4500, s="80%",
      body="誕生日や記念日のための全10品。2時間のプレミアム飲み放題と、メッセージ入りのデザートプレートが付きます。",
      tags=["全10品","2時間プレミアム飲み放題","デザートプレート","2名さまから"], extra="金・土・祝前日と12/26〜1/3は＋500円"),
 dict(id="premium", name="Premiumコース", tag="3時間飲み放題", price=5500, s="100%",
      body="選べるピッツァに黒毛和牛、魚料理、ユッケ風うにくなど全11品。飲み放題は3時間。ゆっくり話したい夜に。",
      tags=["全11品","3時間飲み放題","2名さまから"], extra="金・土・祝前日と12/26〜1/3は＋500円"),
]
XMAS = [("12/1〜12/23","全7品（お料理のみ）",8000),("12/1〜12/23","全7品＋2時間スパークリング飲み放題＋ホールケーキ",10000),("12/24・12/25","全7品＋2時間スパークリング飲み放題＋ホールケーキ",11000)]

MENU = [  # 出どころ：グランドメニュー（2025年11月更新版）の税込価格
 ("大人のプレミアムメニュー","Premium",[("黒毛和牛×雲丹 うにく",1738),("朝獲れ鮮魚とアサリのアクアパッツァ",1848)],"希少な食材を使うため、それぞれ1日4食までのご用意です。"),
 ("ピッツァ","Pizza",[("ナポリのマルゲリータ",1848),("照り焼きチキンのマヨピッツァ",2178),("激辛！アラビアータのピッツァ",2178),("4種のチーズピッツァ",2288)],"ハーフサイズ（1,100円〜）、2種類を半分ずつの「ハーフ＆ハーフ」もできます。"),
 ("パスタ","Pasta",[("粗挽きソーセージのナポリタン",1078),("本格粗挽きミートパスタ",1188),("太陽のトマトクリーム",1188),("濃厚！カルボナーラ",1298),("ボンゴレの濃厚明太クリームパスタ",1408),("ジェノベーゼパスタ",1408),("ウニクリームパスタ",2508)],"トッピング：温玉・バケット 各110円"),
 ("リボンパスタ","Ribbon Pasta",[("キノコボロネーゼ",1188),("トマトクリーム",1188),("キノコとサーモン",1408)],""),
 ("ハンバーグ","Hamburger Steak",[("特製デミグラスハンバーグ",1188),("ボロネーゼソースのハンバーグ",1298),("たっぷりキノコクリームのハンバーグ",1408),("カルボソースのハンバーグ",1408)],""),
 ("オムライス","Omelette Rice",[("王道！完熟トマトのふわとろオムライス",858),("鉄板！ふわとろ卵のデミグラスオムライス",858),("濃厚カルボ風オムライス",858),("キノコクリームのふわとろオムライス",968)],""),
 ("アンティパスト","Antipasto",[("枝豆（塩ゆで／ペペロン風）",528),("アンチョビキャベツ",528),("トマトスライス",528),("カプレーゼ",748),("チーズ豆腐",968),("いくらのせごちそうポテトサラダ",968)],""),
 ("サラダ","Salad",[("ガットネーロのシーザーサラダ",858),("サーモンのカルパッチョ",1518),("季節フルーツとブッラータのカプレーゼ",1518)],""),
 ("アヒージョ","Ajillo",[("海老とキノコのアヒージョ",1408),("あつあつソーセージのアヒージョ",1408),("カマンベールチーズのアヒージョ",1518)],""),
 ("逸品","Speciality",[("ガーリックトースト（4枚）",638),("ピザトースト（4枚）",638),("えびときのこのトースト（4枚）",748),("スパイシー鴨スライス",748),("月見 de ふわっとつくね",748),("ソーセージの盛り合わせ",968),("若鶏のカリっと岩塩焼き",968),("照り焼きチキン",1078)],""),
 ("揚げもの","Fried",[("サクサク！ポテトフライ",748),("セクシー唐揚げ",748),("プリプリの海老マヨ",1078),("サーモンの親子レアカツ",1078)],""),
 ("デザート","Dessert",[("生バニラアイス",528),("レアチーズケーキ",638),("ベルギー産のフォンダンショコラ",748),("ガットネーロの濃厚ティラミス",748)],""),
]
DRINKS = [
 ("フルーツジャー","Fruit Jar",[("生カシスオレンジ",803),("生カシスレモンスパークリング",803),("生ファジーネーブル",803),("生ピーチレモンスパークリング",803)],"皮ごと搾ったオレンジやレモンを瓶に詰めた、果実たっぷりのカクテル。"),
 ("モクテル（ノンアルコール）","Mocktails",[("オレンジジャー",693),("オレンジトニック",693),("ロシアンハート",693),("コーラオレンジ",693),("ライムトニック",693),("ライムソーダ",693)],"お酒を飲まない方も、いっしょに乾杯できます。"),
 ("ビール・ハイボール","Beer / Highball",[("サントリー生ビール",704),("角ハイボール",638),("知多 風香るハイボール",792),("翠ジンソーダ",605)],""),
 ("ワイン・果実酒・焼酎","Wine / Shochu",[("グラスワイン 赤・白",693),("濃厚黒梅酒",660),("三岳（屋久島）",660),("黒伊佐錦",550)],"ボトルワインは店内のワインリストをご覧ください。"),
 ("サワー・ソフトドリンク","Sour / Soft",[("各種サワー",605),("フリーチョイスカクテル",627),("ソフトドリンク各種",418),("コーラフロート",616)],""),
]

FAQ = [
 ("GATTO NERO（ガットネーロ）はどこにありますか？", f"鹿児島市千日町9-25 パークサイド天文館の2階です。市電「天文館通」電停から歩いて約4分。センテラス天文館を抜けて銀座通りに入り、1分ほど歩いた右手、黒猫の看板のある階段をのぼってください。"),
 ("営業時間と定休日を教えてください。", "月〜木曜・日曜・祝日は17:00〜翌1:00（ラストオーダー23:00）、金・土曜と祝前日は17:00〜翌2:00（ラストオーダー翌0:00）です。定休日は不定休です。"),
 ("個室はありますか？", "あります。2名用のカップルシートが5室、4名個室が3室、5名個室が1室、7名個室が2室。総席数は45席です。"),
 ("デートで使えるふたり用の席はありますか？", "横ならびで座る2名用の個室「カップルシート」が5室あります。席数が限られるため、ご予約のときに「カップルシート希望」とお伝えください。"),
 ("何名まで入れますか？貸切はできますか？", "4名個室を2室つなげると最大10名さま、貸切は最大45名さままでご利用いただけます。人数が決まったらお電話でご相談ください。"),
 ("誕生日や記念日のお祝いはできますか？", "メッセージ入りのデザートプレートが付く「アニバーサリーコース」（4,500円・全10品・2時間プレミアム飲み放題）があります。単品でのご利用でも、プレートのご用意ができます。ご予約のときにメッセージの内容をお知らせください。"),
 ("コースはいくらからですか？", "飲み放題付きで3,500円（子ねこコース・日〜木限定）から。黒ねこ4,000円、GATTO NERO 4,500円、アニバーサリー4,500円、Premium 5,500円（すべて税込・2名さまから）。金・土・祝前日と年末年始は各＋500円です。"),
 ("コースを頼まず、単品だけでも利用できますか？", "できます。お席だけのご予約も受け付けています。ピッツァ、パスタ、オムライス、ハンバーグなどを一皿からどうぞ。"),
 ("名物は何ですか？", "黒毛和牛に雲丹をのせた「うにく」（1,738円・1日4食限定）、ナポリのマルゲリータをはじめとするピッツァ、果物を瓶に詰めたフルーツジャーのカクテルです。"),
 ("お酒が飲めなくても楽しめますか？", "ノンアルコールのモクテルが6種類（各693円）、ソフトドリンクもそろえています。"),
 ("予約はどうすればいいですか？", f"お電話（{TEL}）で承ります。営業時間は17:00からです。"),
 ("支払い方法は？", "現金のほか、クレジットカード（VISA・Mastercard・JCB・American Express・Diners・Discover）、交通系ICなどの電子マネー（Suica・WAON・nanaco・iD・QUICPay ほか）、PayPayが使えます。"),
 ("駐車場はありますか？", "専用の駐車場はありません。近くのコインパーキングをご利用ください。"),
 ("Wi-Fiはありますか？", "店内でWi-Fiをお使いいただけます。"),
]

CAT = '''<svg viewBox="0 0 130 160" aria-hidden="true"><path class="tail" d="M92 146c26 2 34-24 16-40" fill="none" stroke="#0c0806" stroke-width="10" stroke-linecap="round"/><path fill="#0c0806" d="M30 152c-10-38-4-70 18-82-10-10-10-26-2-34l-2-22 14 14c5-2 11-2 16 0l14-14-2 22c8 8 8 24-2 34 22 12 28 44 18 82z"/><path d="M48 70q17 9 34 0" fill="none" stroke="#b9757d" stroke-width="4.5" stroke-linecap="round"/><circle cx="65" cy="78" r="3.4" fill="#c8a872"/><ellipse cx="56" cy="50" rx="3.6" ry="4.6" fill="#c8a872"/><ellipse cx="74" cy="50" rx="3.6" ry="4.6" fill="#c8a872"/></svg>'''
CAT_FLAT = '<svg viewBox="0 0 130 160" aria-hidden="true"><path d="M92 146c26 2 34-24 16-40" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round"/><path fill="currentColor" d="M30 152c-10-38-4-70 18-82-10-10-10-26-2-34l-2-22 14 14c5-2 11-2 16 0l14-14-2 22c8 8 8 24-2 34 22 12 28 44 18 82z"/><path d="M48 70q17 9 34 0" fill="none" stroke="#b9757d" stroke-width="5" stroke-linecap="round"/></svg>'

def yen(n): return f"{n:,}"
def img(name, alt, w, h, lazy=True):
    return f'<img src="{{a}}img/{name}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}"' + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + '>'
def ch_head(no, latin, title):
    return f'<header class="ch-head"><span class="ch-no">{no}</span><span class="latin">{latin}</span><h2>{title}</h2></header>'
def course_cards(items):
    out = ['<ul class="courses">']
    for c in items:
        tag = f'<small>{c["tag"]}</small>' if c["tag"] else ""
        tags = "".join(f"<li>{t}</li>" for t in c["tags"])
        out.append(f'<li class="course" id="c-{c["id"]}"><span class="ico" style="--s:{c["s"]}">{CAT_FLAT}</span><h3>{c["name"]}{tag}</h3><span class="price"><span class="num">{yen(c["price"])}</span><small>円（税込）</small></span><p>{c["body"]}</p><ul class="tags" style="grid-column:2/4">{tags}</ul><p class="note">{c["extra"]}</p></li>')
    out.append("</ul>"); return "".join(out)
def board(groups):
    out = ['<div class="board">']
    for jp, en, items, sub in groups:
        lis = "".join(f'<li><span>{n}</span><i></i><span class="num">{yen(p)}円</span></li>' for n, p in items)
        out.append(f'<section><h2>{jp}<span class="latin">{en}</span></h2><ul>{lis}</ul>' + (f'<p class="sub">{sub}</p>' if sub else "") + "</section>")
    out.append("</div>"); return "".join(out)
def faq_html(items):
    return '<dl class="faq">' + "".join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in items) + "</dl>"
INFO = f'''<table class="info"><tbody>
<tr><th scope="row">店名</th><td>{NAME}</td></tr>
<tr><th scope="row">住所</th><td>〒{ZIP} {ADDR}</td></tr>
<tr><th scope="row">電話</th><td><a href="{TEL_LINK}">{TEL}</a></td></tr>
<tr><th scope="row">営業時間</th><td>月〜木・日・祝日　17:00〜翌1:00（L.O. 23:00）<br>金・土・祝前日　17:00〜翌2:00（L.O. 翌0:00）<br><span class="note">混み合う日はお席を2時間制とさせていただくことがあります。</span></td></tr>
<tr><th scope="row">定休日</th><td>不定休</td></tr>
<tr><th scope="row">アクセス</th><td>鹿児島市電「天文館通」電停から徒歩約4分</td></tr>
<tr><th scope="row">席</th><td>45席（カップルシート5室／4名個室3室／5名個室1室／7名個室2室）、貸切は最大45名さま</td></tr>
<tr><th scope="row">お支払い</th><td>現金、クレジットカード（VISA・Mastercard・JCB・AMEX・Diners・Discover）、電子マネー（交通系IC・WAON・nanaco・iD・QUICPay）、PayPay</td></tr>
<tr><th scope="row">駐車場</th><td>なし（近くのコインパーキングをご利用ください）</td></tr>
<tr><th scope="row">Wi-Fi</th><td>あり</td></tr>
<tr><th scope="row">Instagram</th><td><a href="{INSTA}" rel="noopener">@gattonero.kagoshima</a></td></tr>
</tbody></table>'''
RESERVE = f'''<section class="reserve"><div class="wrap"><p class="latin">Reservation</p><h2>ご予約・お問い合わせ</h2><p>お席やコース、お祝いのご相談はお電話で。17:00から承ります。</p><a class="big" href="{TEL_LINK}">{TEL}</a><p class="note">カップルシートや個室のご希望は、ご予約のときにお申しつけください。</p></div></section>'''

# ---------- ページ ----------
P = {}
P[""] = dict(title=f"{SHORT}｜天文館の個室イタリアン・カップルシート", nav="",
 desc="鹿児島・天文館の銀座通り、階段をのぼった2階にあるイタリアン。2名用カップルシート5室と個室がならぶ隠れ家。デートや大人の女子会、誕生日に、ピッツァ、パスタ、黒毛和牛×雲丹の「うにく」を。飲み放題付きコースは3,500円から。市電 天文館通から徒歩約4分。",
 body=f'''
<section class="hero"><div class="wrap">
 <p class="hero-v" aria-hidden="true">路地の二階に、<br><em>黒猫</em>の隠れ家。</p>
 <div class="hero-copy"><p class="latin">Italian &amp; private rooms, Tenmonkan</p>
  <h1><span class="sr">路地の二階に、黒猫の隠れ家。</span><span class="name" style="display:block">Gatto <i>Nero</i></span><span class="sub"><span>秘密の隠れ家イタリアン</span> <span>ガットネーロ</span> <span>鹿児島天文館店</span></span></h1>
  <p style="margin-top:28px">天文館・銀座通り。黒猫の看板を見つけたら、階段をのぼってください。灯りを落とした小部屋で、ワインとピッツァ、それから長いおしゃべりを。</p></div>
 <figure class="window"><div class="arch">{img("room-b","ランプが灯る塗り壁の個室。木のテーブルをクッションが囲む",1100,1100,False)}</div><span class="sill"></span><span class="cat">{CAT}</span></figure>
 <ul class="facts" style="grid-column:1/-1">
  <li><span>場所</span><b><span>市電 天文館通から</span> <span>徒歩約4分</span></b></li>
  <li><span>営業</span><b><span>17:00〜翌1:00</span> <span style="font-size:11.5px;opacity:.75">金土祝前は翌2:00</span></b></li>
  <li><span>席</span><b><span>カップルシート5室</span> <span>個室6室</span></b></li>
  <li><span>コース</span><b><span>飲み放題付</span> <span>3,500円〜</span></b></li>
 </ul>
</div></section>

<section class="ch room"><div class="wrap two">
 <div>{ch_head("第一話","The Hideaway","階段の先は、<br>絵本のなか。")}
  <p class="lead">GATTO NERO は、イタリア語で「黒猫」。にぎやかな天文館の通りから階段をのぼると、でこぼこの塗り壁と木の小部屋が奥へ奥へと続いています。</p>
  <p style="margin-top:14px">どの部屋にもランプがひとつ。クッションにもたれて、となりの人の声だけが聞こえる距離で過ごせます。店内の飾りつけは季節ごとに替わるので、来るたびに少しちがう景色です。</p>
  <a class="more" href="{{u:rooms}}">個室とカップルシートを見る</a></div>
 <figure class="arch-ph">{img("room-a","壁のランプに照らされた4名用の個室",1100,1100)}</figure>
</div></section>

<section class="ch alley"><div class="wrap">
 {ch_head("第二話","Private Rooms","ふたりの席と、<br>みんなの部屋。")}
 <p class="lead">席はほとんどが個室です。デートにも、大人の女子会にも、人数に合う部屋をえらんでください。</p>
 <ul class="seats" style="color:var(--ink)">
  <li><span class="n">2<small>名</small></span><b>カップルシート</b><span>横ならびで座る、ふたり用の個室。5室</span></li>
  <li><span class="n">4<small>名</small></span><b>4名個室</b><span>3室。2室つなげると最大10名さま</span></li>
  <li><span class="n">5–7<small>名</small></span><b>グループ個室</b><span>5名個室が1室、7名個室が2室</span></li>
  <li><span class="n">45<small>名</small></span><b>貸切</b><span>お店まるごと、最大45名さままで</span></li>
 </ul>
 <a class="more" href="{{u:rooms}}">席のくわしい案内</a>
</div></section>

<section class="ch woody"><div class="wrap">
 {ch_head("第三話","La Cucina","黒猫の、ごちそう。")}
 <ul class="dishes">
  <li class="dish"><div class="ph">{img("uniku","黒毛和牛に雲丹をのせた「うにく」",1000,464)}</div><h3>黒毛和牛×雲丹「うにく」</h3><span class="p num">1,738円</span><p>黒毛和牛に雲丹をのせたひと皿。1日4食だけのご用意です。GATTO NEROコースとPremiumコースにも入っています。</p></li>
  <li class="dish"><div class="ph">{img("pizza","モッツァレラとバジルのマルゲリータ",1200,906)}</div><h3>ナポリのマルゲリータ</h3><span class="p num">1,848円</span><p>ピッツァは4種類。ハーフサイズや、2種類を半分ずつのハーフ＆ハーフもできます。コースでは好きな一枚を選べます。</p></li>
  <li class="dish"><div class="ph">{img("pasta","刻み海苔をのせた明太クリームパスタ",1000,782)}</div><h3>パスタとリボンパスタ</h3><span class="p num">1,078円〜</span><p>ボンゴレの濃厚明太クリーム、カルボナーラ、ウニクリーム。蝶のかたちのリボンパスタもあります。</p></li>
 </ul>
 <a class="more" href="{{u:menu}}">お品書きをすべて見る</a>
 <p class="note" style="margin-top:14px">価格は税込。写真は盛りつけの一例です。</p>
</div></section>

<section class="ch room"><div class="wrap">
 {ch_head("第四話","Course","子ねこから、<br>Premiumまで。")}
 <p class="lead" style="margin-bottom:30px">コースはすべて飲み放題付き、2名さまから。猫が大きくなるほど、品数と時間がふえていきます。</p>
 {course_cards(COURSES)}
 <a class="more" href="{{u:course}}">コースのくわしい案内・クリスマスコース</a>
</div></section>

<section class="ch alley"><div class="wrap two flip">
 <figure class="round-ph">{img("plate","チョコレートで「お誕生日おめでとう」と描いたデザートプレート",1100,1100)}</figure>
 <div>{ch_head("第五話","Anniversary","お祝いの夜は、<br>ひと皿のてがみを。")}
  <p class="lead">誕生日や記念日には、メッセージを描いたデザートプレートをお出しします。</p>
  <p style="margin-top:14px">アニバーサリーコースなら、全10品と2時間のプレミアム飲み放題にプレートが付いて4,500円。ふたりならカップルシート、みんなで祝うなら個室で。</p>
  <a class="more" href="{{u:anniversary}}">誕生日・記念日の案内</a></div>
</div></section>

<div class="paws" aria-hidden="true"></div>
<section class="ch alley"><div class="wrap">
 {ch_head("案内","Questions","よくあるご質問")}
 {faq_html(FAQ[:8])}
 <a class="more" href="{{u:access}}">アクセスとご質問をすべて見る</a>
</div></section>

<section class="ch room"><div class="wrap two">
 <div>{ch_head("地図","Access","黒猫の看板が、<br>目じるしです。")}
  <ol class="steps"><li>市電「天文館通」電停で降りる</li><li>センテラス天文館をまっすぐ抜けて、銀座通りへ</li><li>銀座通りを1分ほど歩くと、右手に黒猫の看板</li><li>階段をのぼって2階へ</li></ol>
  <a class="more" href="{{u:access}}">アクセスをくわしく</a></div>
 <div>{INFO}</div>
</div></section>
''')

P["rooms"] = dict(title=f"個室・カップルシート｜{SHORT}", nav="席", h1="個室とカップルシート", latin="Private Rooms",
 desc="GATTO NERO 鹿児島天文館店の席の案内。横ならびで座る2名用カップルシートが5室、4名個室3室、5名個室1室、7名個室2室。2室つなげて最大10名、貸切は最大45名まで。天文館でデート・女子会・少人数の集まりに。",
 lead="総席数45席。ふたり用のカップルシートから7名の個室まで、塗り壁と木で仕切った小部屋がならびます。",
 body=f'''
<section class="ch room"><div class="wrap two">
 <div>{ch_head("二名","Couple Seat","カップルシート")}
  <p class="lead">横ならびで座る、ふたりだけの個室。5室あります。</p>
  <p style="margin-top:14px">向かい合うより、少し近い距離。デートや記念日、仲のいい友だちとの夜に。数に限りがあるため、ご予約のときに「カップルシート希望」とお伝えください。</p></div>
 <figure class="arch-ph">{img("couple","横ならびで座る2名用のカップルシート",1100,1100,False)}</figure>
</div></section>
<section class="ch alley"><div class="wrap two flip">
 <figure class="arch-ph">{img("room-c","クッションを置いた4名用の個室",1100,1103)}</figure>
 <div>{ch_head("四名","Room for Four","4名個室")}
  <p class="lead">3室。女子会や、2組でのごはんにちょうどいい広さです。</p>
  <p style="margin-top:14px">2室をつなげると、最大10名さままでの会にも使えます。人数が決まったらお電話でご相談ください。</p></div>
</div></section>
<section class="ch room"><div class="wrap">
 {ch_head("一覧","Seats","席の一覧")}
 <ul class="seats">
  <li><span class="n">5<small>室</small></span><b>カップルシート</b><span>2名さま用の個室</span></li>
  <li><span class="n">3<small>室</small></span><b>4名個室</b><span>2室連結で最大10名さま</span></li>
  <li><span class="n">1<small>室</small></span><b>5名個室</b><span>少人数の集まりに</span></li>
  <li><span class="n">2<small>室</small></span><b>7名個室</b><span>歓送迎会や誕生日会に</span></li>
 </ul>
 <p style="margin-top:28px">お店まるごとの貸切は最大45名さままで。店内でWi-Fiが使えます。混み合う日はお席を2時間制とさせていただくことがあります。</p>
 <a class="more" href="{{u:course}}">コースを見る</a>
</div></section>''')

P["course"] = dict(title=f"コース（飲み放題付 3,500円〜）｜{SHORT}", nav="コース", h1="コース", latin="Course",
 desc="GATTO NERO 鹿児島天文館店のコース一覧。子ねこ3,500円、黒ねこ4,000円、GATTO NERO 4,500円、アニバーサリー4,500円、Premium 5,500円（税込・飲み放題付・2名から）。12月はクリスマスコースも。",
 lead=f"すべて飲み放題付き、2名さまから。価格は税込です（{CHECKED}現在）。",
 body=f'''
<section class="ch room"><div class="wrap">
 {ch_head("五種","Course","定番のコース")}
 {course_cards(COURSES)}
 <p class="note" style="margin-top:18px">金・土・祝前日と12/26〜1/3は各コース＋500円（子ねこコースは祝前日と12/26〜1/3）。GATTO NEROコースは1日4組限定です。献立は仕入れにより替わることがあります。</p>
</div></section>
<section class="ch woody"><div class="wrap two">
 <div>{ch_head("十二月","Natale","クリスマスコース")}
  <p class="lead">前菜の盛り合わせから牛頬肉の赤ワイン煮込みまで、全7品。2名さまから、前日までのご予約で。</p>
  <table class="info" style="margin-top:18px"><tbody>{"".join(f'<tr><th scope="row">{d}</th><td>{n}<br><b class="num" style="font-size:20px">{yen(p)}円</b>（税込）</td></tr>' for d,n,p in XMAS)}</tbody></table></div>
 <figure class="arch-ph">{img("lamp-table","ランプの下にピッツァやパスタがならんだテーブル",960,1180)}</figure>
</div></section>
<section class="ch alley"><div class="wrap two flip">
 <figure class="arch-ph" style="aspect-ratio:1">{img("course-table","タリアータ、マルゲリータ、明太クリームパスタ、うにくがならぶコースの一例",1400,1400)}</figure>
 <div>{ch_head("単品","A la carte","コースなしでも。")}
  <p class="lead">お席だけのご予約もできます。</p><p style="margin-top:14px">ピッツァ一枚とフルーツジャーで軽く。二軒目に、デザートとワインだけ。使いかたは自由です。</p>
  <a class="more" href="{{u:menu}}">お品書きを見る</a></div>
</div></section>''')

P["menu"] = dict(title=f"お品書き（ピッツァ・パスタ・うにく）｜{SHORT}", nav="お品書き", h1="お品書き", latin="Menu",
 desc="GATTO NERO 鹿児島天文館店のメニューと価格。黒毛和牛×雲丹「うにく」1,738円、ナポリのマルゲリータ1,848円、パスタ1,078円〜、オムライス858円〜、フルーツジャー803円、モクテル693円（税込）。",
 lead=f"価格はすべて税込です（{CHECKED}現在）。仕入れにより内容が替わることがあります。",
 body=f'''
<section class="ch room"><div class="wrap">{ch_head("料理","Food","お料理")}{board(MENU)}</div></section>
<section class="ch woody"><div class="wrap two">
 <div>{ch_head("名物","Signature","うにく")}<p class="lead">黒毛和牛に雲丹をのせた、GATTO NEROの名物。</p><p style="margin-top:14px">単品は1,738円、1日4食限定。たしかに食べたい日は、うにくが入るGATTO NEROコースかPremiumコースをどうぞ。</p></div>
 <figure class="arch-ph" style="aspect-ratio:16/10;border-radius:200px 200px 12px 12px">{img("uniku","白い器に盛った黒毛和牛と雲丹の「うにく」",1000,464)}</figure>
</div></section>
<section class="ch room"><div class="wrap">{ch_head("飲物","Drink","お飲みもの")}{board(DRINKS)}
 <p class="note">泡のドームをのせた「シャボン玉カクテル」など、季節のカクテルは店内のメニューでご案内しています。</p></div></section>''')

P["anniversary"] = dict(title=f"誕生日・記念日（デザートプレート）｜{SHORT}", nav="お祝い", h1="誕生日・記念日", latin="Anniversary",
 desc="天文館で誕生日・記念日のお祝いなら GATTO NERO。メッセージ入りデザートプレート付きのアニバーサリーコースは全10品＋2時間プレミアム飲み放題で4,500円（税込）。2名用カップルシートや個室でお祝いできます。",
 lead="メッセージを描いたデザートプレートと、ふたりきりの個室。お祝いの段取りはお電話でご相談ください。",
 body=f'''
<section class="ch room"><div class="wrap two">
 <div>{ch_head("一皿","Dessert Plate","デザートプレート")}
  <p class="lead">チョコレートで、お名前やメッセージを描きます。</p>
  <p style="margin-top:14px">ご予約のときに、描きたい言葉をお知らせください。お出しするタイミングも、当日こっそりスタッフに合図していただければ合わせます。</p>
  <ol class="steps"><li>お電話で日時・人数と「お祝い」とお伝えください</li><li>プレートに描くメッセージを決める</li><li>当日、お席でスタッフにタイミングの合図を</li></ol></div>
 <figure class="round-ph" style="border-color:var(--wood)">{img("plate","チョコレートで「お誕生日おめでとう」と描いたデザートプレート",1100,1100,False)}</figure>
</div></section>
<section class="ch alley"><div class="wrap">
 {ch_head("献立","Course","アニバーサリーコース")}
 <div style="color:var(--ink)">{course_cards([c for c in COURSES if c["id"]=="anniversary"])}</div>
 <p style="margin-top:22px">ほかのコースや単品でのご利用でも、プレートのご用意ができます。ホールケーキをご希望の場合は、前日までにご予約ください。</p>
 <a class="more" href="{{u:course}}">すべてのコースを見る</a>
</div></section>
<section class="ch room"><div class="wrap two flip">
 <figure class="arch-ph">{img("couple","横ならびで座る2名用のカップルシート",1100,1100)}</figure>
 <div>{ch_head("席","Seat","お祝いの席えらび")}
  <p class="lead">ふたりならカップルシート、友だちと祝うなら個室を。</p><p style="margin-top:14px">カップルシートは5室、個室は4名・5名・7名用があります。サプライズの相談がしやすいよう、まわりを気にせず話せる席です。</p>
  <a class="more" href="{{u:rooms}}">席の案内</a></div>
</div></section>''')

P["access"] = dict(title=f"アクセス・店舗情報・よくあるご質問｜{SHORT}", nav="アクセス", h1="アクセス・店舗情報", latin="Access",
 desc=f"GATTO NERO 鹿児島天文館店は鹿児島市千日町9-25 パークサイド天文館2F。市電「天文館通」電停から徒歩約4分。営業は17:00〜翌1:00（金土祝前日は翌2:00）、不定休。電話 {TEL}。",
 lead="市電「天文館通」電停から歩いて約4分。銀座通りの右手、黒猫の看板のある階段をのぼった2階です。",
 body=f'''
<section class="ch room"><div class="wrap two">
 <div>{ch_head("道順","Route","天文館通電停から")}
  <ol class="steps"><li>市電「天文館通」電停で降りる</li><li>センテラス天文館をまっすぐ抜けて、銀座通りへ入る</li><li>銀座通りを1分ほど歩くと、右手に黒猫の看板</li><li>看板のわきの階段をのぼって2階へ</li></ol>
  <p style="margin-top:22px">〒{ZIP}<br>{ADDR}</p>
  <a class="more" href="https://www.google.com/maps/search/?api=1&query={html.escape('GATTO NERO ガットネーロ 鹿児島天文館店 千日町9-25')}" rel="noopener">Googleマップで開く</a>
  <p class="note" style="margin-top:14px">専用駐車場はありません。近くのコインパーキングをご利用ください。</p></div>
 <div>{INFO}</div>
</div></section>
<section class="ch alley"><div class="wrap">{ch_head("案内","Questions","よくあるご質問")}{faq_html(FAQ)}</div></section>''')

P["en"] = dict(title="GATTO NERO Tenmonkan, Kagoshima | Italian with Private Rooms", nav="English", h1="GATTO NERO Kagoshima Tenmonkan", latin="Italian & Private Rooms", lang="en",
 desc="GATTO NERO is an Italian restaurant with private rooms and two-person couple seats in Tenmonkan, Kagoshima. Pizza, pasta and wagyu-with-sea-urchin 'Uniku'. Courses with all-you-can-drink from 3,500 yen. 4 min walk from Tenmonkan-dori tram stop.",
 lead="A lamp-lit hideaway on the second floor above Ginza-dori street in Tenmonkan. “Gatto nero” means black cat in Italian. Look for the black-cat sign and climb the stairs.",
 body=f'''
<section class="ch room"><div class="wrap two">
 <div>{ch_head("01","At a glance","The essentials")}
  <table class="info"><tbody>
  <tr><th scope="row">Address</th><td>2F Parkside Tenmonkan, 9-25 Sennichicho, Kagoshima 892-0843<br><span class="note">Japanese: 〒{ZIP} {ADDR}</span></td></tr>
  <tr><th scope="row">Phone</th><td><a href="tel:+81992949151">+81 99-294-9151</a> (Japanese)</td></tr>
  <tr><th scope="row">Hours</th><td>Sun–Thu &amp; holidays 17:00–1:00 (last order 23:00)<br>Fri, Sat &amp; day before holidays 17:00–2:00 (last order 0:00)<br>Irregular closing days</td></tr>
  <tr><th scope="row">Access</th><td>About 4 minutes on foot from Tenmonkan-dori tram stop</td></tr>
  <tr><th scope="row">Seats</th><td>45 seats: five couple seats (private rooms for two), three rooms for 4, one for 5, two for 7. Whole-venue hire up to 45.</td></tr>
  <tr><th scope="row">Payment</th><td>Cash, VISA, Mastercard, JCB, AMEX, Diners, Discover, IC cards, PayPay</td></tr>
  <tr><th scope="row">Wi-Fi</th><td>Available</td></tr></tbody></table></div>
 <figure class="arch-ph">{img("room-b","A lamp-lit private room with a wooden table and cushions",1100,1100,False)}</figure>
</div></section>
<section class="ch alley"><div class="wrap">
 {ch_head("02","Course","Courses with all-you-can-drink")}
 <p class="lead">All courses are for two or more people. Prices include tax.</p>
 <table class="info" style="margin-top:18px"><tbody>
 <tr><th scope="row">Koneko</th><td>9 dishes + 2 h drinks, Sun–Thu only — <b class="num">3,500 yen</b></td></tr>
 <tr><th scope="row">Kuroneko</th><td>10 dishes + 2 h drinks — <b class="num">4,000 yen</b></td></tr>
 <tr><th scope="row">GATTO NERO</th><td>12 dishes incl. pizza of your choice and wagyu with sea urchin + 2 h drinks, four parties a day — <b class="num">4,500 yen</b></td></tr>
 <tr><th scope="row">Anniversary</th><td>10 dishes + 2 h premium drinks + message dessert plate — <b class="num">4,500 yen</b></td></tr>
 <tr><th scope="row">Premium</th><td>11 dishes incl. wagyu and fish + 3 h drinks — <b class="num">5,500 yen</b></td></tr></tbody></table>
 <p class="note" style="margin-top:14px">+500 yen on Fridays, Saturdays, days before holidays and 26 Dec–3 Jan. You can also book a table only and order à la carte: Margherita 1,848 yen, pasta from 1,078 yen, “Uniku” (wagyu topped with sea urchin, four servings a day) 1,738 yen.</p>
</div></section>''')

# ---------- 黒猫だより（毎日の日記） ----------
def md(t):
    """文の中の [文字](rooms) を、サイト内のリンクにする。"""
    return re.sub(r"\[([^\]]+)\]\(([a-z]*)\)", lambda m: f'<a href="{{u:{m.group(2)}}}">{m.group(1)}</a>', html.escape(t, quote=False))
def diary_list(items):
    return '<ul class="diary">' + "".join(f'<li><a href="{{u:blog/{d["slug"]}}}"><time datetime="{d["date"]}">{jdate(d["date"])}</time><h3>{html.escape(d["title"])}</h3><p>{html.escape(d["lead"])}</p></a></li>' for d in items) + "</ul>"
if DIARY:
    P["blog"] = dict(title=f"黒猫だより｜天文館の個室イタリアン {SHORT}", nav="黒猫だより", h1="黒猫だより", latin="Diario",
     desc="GATTO NERO 鹿児島天文館店のスタッフ日記。天文館のデート、女子会、誕生日や記念日、個室とカップルシートで過ごす夜のことを、毎日ひとつずつ書いています。",
     lead="天文館の路地の二階から。お店の毎日を、すこしずつ。",
     body=f'<section class="ch room"><div class="wrap">{diary_list(DIARY)}</div></section>')
    for i, d in enumerate(DIARY):
        body = "".join(f"<{k}>{md(t)}</{k}>" for k, t in d["body"])
        near = [x for x in (DIARY[i-1] if i else None, DIARY[i+1] if i+1 < len(DIARY) else None) if x]
        more = f'<h2 class="near">ほかの日の黒猫だより</h2>{diary_list(near)}' if near else ""
        P["blog/" + d["slug"]] = dict(title=f'{d["title"]}｜{SHORT}', nav="", h1=d["title"], latin="Diario", post=d, desc=d["desc"],
         lead=d["lead"], body=f'<section class="ch room"><div class="wrap"><article class="post"><p class="date"><time datetime="{d["date"]}">{jdate(d["date"])}</time>　GATTO NERO スタッフ</p>{body}</article>{more}<a class="more" href="{{u:blog}}">黒猫だより一覧</a></div></section>')
    P[""]["body"] += f'<section class="ch alley"><div class="wrap">{ch_head("日記","Diario","黒猫だより")}{diary_list(DIARY[:3])}<a class="more" href="{{u:blog}}">黒猫だよりをすべて見る</a></div></section>'

NAV = [("rooms","席"),("course","コース"),("menu","お品書き"),("anniversary","お祝い"),("access","アクセス")] + ([("blog","黒猫だより")] if DIARY else [])

def jsonld(slug, p):
    url = SITE_URL + ("/" if not slug else f"/{slug}/")
    rest = {"@type":"Restaurant","@id":SITE_URL+"/#restaurant","name":NAME,"alternateName":["GATTO NERO","ガットネーロ","ガットネーロ 鹿児島天文館店"],
      "url":SITE_URL+"/","telephone":"+81-99-294-9151","image":[SITE_URL+"/img/ogp.jpg"],"servesCuisine":["イタリアン","ピッツァ","パスタ"],"priceRange":"¥3,000〜¥5,999",
      "address":{"@type":"PostalAddress","postalCode":ZIP,"addressRegion":"鹿児島県","addressLocality":"鹿児島市","streetAddress":"千日町9-25 パークサイド天文館2F","addressCountry":"JP"},
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Sunday"],"opens":"17:00","closes":"01:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Friday","Saturday"],"opens":"17:00","closes":"02:00"}],
      "acceptsReservations":True,"hasMenu":SITE_URL+"/menu/","paymentAccepted":"現金, クレジットカード, 電子マネー, PayPay","sameAs":[INSTA],
      "amenityFeature":[{"@type":"LocationFeatureSpecification","name":"個室","value":True},{"@type":"LocationFeatureSpecification","name":"カップルシート","value":True},{"@type":"LocationFeatureSpecification","name":"Wi-Fi","value":True}]}
    g = [rest, {"@type":"WebSite","@id":SITE_URL+"/#website","url":SITE_URL+"/","name":SHORT,"inLanguage":"ja"},
         {"@type":"WebPage","@id":url,"url":url,"name":p["title"],"description":p["desc"],"isPartOf":{"@id":SITE_URL+"/#website"},"about":{"@id":SITE_URL+"/#restaurant"},"inLanguage":p.get("lang","ja")}]
    if slug:
        g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":SITE_URL+"/"},{"@type":"ListItem","position":2,"name":p["h1"],"item":url}]})
    if p.get("post"):
        d = p["post"]
        g[-1]["itemListElement"].insert(1, {"@type":"ListItem","position":2,"name":"黒猫だより","item":SITE_URL+"/blog/"}); g[-1]["itemListElement"][2]["position"] = 3
        g.append({"@type":"BlogPosting","@id":url+"#post","headline":d["title"],"description":d["desc"],"datePublished":d["date"],"dateModified":d["date"],"inLanguage":"ja","image":SITE_URL+"/img/ogp.jpg",
          "mainEntityOfPage":{"@id":url},"author":{"@id":SITE_URL+"/#restaurant"},"publisher":{"@id":SITE_URL+"/#restaurant"},"about":{"@id":SITE_URL+"/#restaurant"},"isPartOf":{"@type":"Blog","@id":SITE_URL+"/blog/#blog","name":"黒猫だより"}})
    if slug == "blog":
        g.append({"@type":"Blog","@id":url+"#blog","name":"黒猫だより","url":url,"inLanguage":"ja","publisher":{"@id":SITE_URL+"/#restaurant"},"blogPost":[{"@type":"BlogPosting","headline":d["title"],"url":f'{SITE_URL}/blog/{d["slug"]}/',"datePublished":d["date"]} for d in DIARY]})
    if slug in ("","access"):
        items = FAQ if slug else FAQ[:8]
        g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]})
    if slug == "menu":
        g.append({"@type":"Menu","@id":SITE_URL+"/menu/#menu","name":"GATTO NERO お品書き","inLanguage":"ja","hasMenuSection":[{"@type":"MenuSection","name":jp,"hasMenuItem":[{"@type":"MenuItem","name":n,"offers":{"@type":"Offer","price":pr,"priceCurrency":"JPY"}} for n,pr in items]} for jp,_,items,_ in MENU+DRINKS]})
    if slug == "course":
        g.append({"@type":"Menu","name":"GATTO NERO コース","hasMenuSection":[{"@type":"MenuSection","name":"コース","hasMenuItem":[{"@type":"MenuItem","name":c["name"],"description":c["body"],"offers":{"@type":"Offer","price":c["price"],"priceCurrency":"JPY"}} for c in COURSES]}]})
    return json.dumps({"@context":"https://schema.org","@graph":g}, ensure_ascii=False)

def header(cur):
    lis = "".join(f'<li><a href="{{u:{s}}}"' + (' aria-current="page"' if s==cur else "") + f'>{t}</a></li>' for s,t in NAV)
    return f'''<header class="head"><div class="wrap"><a class="brand" href="{{u:}}">{CAT_FLAT}<span><b>GATTO NERO</b><small>鹿児島天文館店</small></span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">メニュー</button><ul class="nav" id="nav">{lis}<li><a href="{{u:en}}" lang="en">English</a></li></ul>
<a class="tel-btn" href="{TEL_LINK}">予約<span>　{TEL}</span></a></div></header>'''
FOOT = f'''<footer class="foot"><div class="wrap"><div><b>GATTO NERO</b><p style="margin-top:10px">{NAME}<br>〒{ZIP} {ADDR}<br>TEL {TEL}　17:00〜翌1:00（金土祝前日は翌2:00）不定休</p><p style="margin-top:10px;font-size:12px">掲載内容は{CHECKED}現在のものです。最終更新日 <time datetime="{TODAY}">{jdate(TODAY)}</time>。© GATTO NERO</p></div>
<ul>{"".join(f'<li><a href="{{u:{s}}}">{t}</a></li>' for s,t in [("","トップ")]+NAV+[("en","English")])}<li><a href="{INSTA}" rel="noopener">Instagram</a></li></ul></div></footer>
<a class="dock" href="{TEL_LINK}">電話で予約する　{TEL}</a>'''
JS = "document.addEventListener('click',function(e){var b=e.target.closest('.menu-btn');if(!b)return;var n=b.parentNode.querySelector('.nav');var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Shippori+Mincho:wght@400;500&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap" rel="stylesheet">'

def main_html(slug, p):
    if not slug: return p["body"]
    return f'''<section class="door"><div class="wrap"><ol class="crumbs"><li><a href="{{u:}}">トップ</a></li><li>{p["h1"]}</li></ol><p class="latin">{p["latin"]}</p><h1>{p["h1"]}</h1><p>{p["lead"]}</p></div></section>{p["body"]}'''

def resolve(s, link, asset):
    s = re.sub(r"\{u:([a-z0-9/-]*)\}", lambda m: link(m.group(1)), s)
    return s.replace("{a}", asset)

def build():
    dist = os.path.join(ROOT, "dist", "gattonero"); prev = sys.argv[sys.argv.index("--preview")+1] if "--preview" in sys.argv else None
    for d in filter(None, (dist, prev)):
        shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        shutil.copytree(os.path.join(HERE, "img"), os.path.join(d, "img"))
        shutil.copy(os.path.join(HERE, "site.css"), d)
    for slug, p in P.items():
        url = SITE_URL + ("/" if not slug else f"/{slug}/"); lang = p.get("lang","ja")
        head = f'''<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{p["title"]}</title>
<meta name="description" content="{html.escape(p["desc"])}"><link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ja" href="{SITE_URL}/"><link rel="alternate" hreflang="en" href="{SITE_URL}/en/"><link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
<meta property="og:type" content="{'article' if p.get('post') else 'restaurant'}"><meta property="og:site_name" content="{SHORT}"><meta property="og:title" content="{p["title"]}"><meta property="og:description" content="{html.escape(p["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE_URL}/img/ogp.jpg"><meta property="og:locale" content="{'en_US' if lang=='en' else 'ja_JP'}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#141011"><link rel="icon" href="/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">{jsonld(slug,p)}</script></head><body>'''
        doc = head + header(slug) + "<main>" + main_html(slug,p) + RESERVE + "</main>" + FOOT + f"<script>{JS}</script></body></html>"
        doc = resolve(doc, lambda s: "/" if not s else f"/{s}/", "/")
        out = os.path.join(dist, slug); os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(doc)
    open(os.path.join(dist,"favicon.svg"),"w").write(CAT.replace('aria-hidden="true"','xmlns="http://www.w3.org/2000/svg"').replace('<svg ','<svg style="background:#c8a872" '))
    open(os.path.join(dist,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(dist,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE_URL}{'/' if not s else '/'+s+'/'}</loc><lastmod>{P[s]["post"]["date"] if P[s].get("post") else TODAY if s in ("","blog") else "2026-12-03"}</lastmod></url>\n" for s in P) + "</urlset>\n")
    open(os.path.join(dist,"404.html"),"w",encoding="utf-8").write(f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ページが見つかりません｜{SHORT}</title><meta name="robots" content="noindex">{FONTS}<link rel="stylesheet" href="/site.css"></head><body><main><section class="door"><div class="wrap"><h1>このページは見つかりませんでした</h1><p>黒猫が道をまちがえたようです。<a href="/">トップへ戻る</a></p></div></section></main></body></html>')
    print("built", len(P), "pages")
    if not prev: return
    # 確認用：全ページを1ファイルに入れ、#名前 で切り替える
    views = "".join(f'<div class="view" data-v="{s or "top"}" hidden>' + header(s) + "<main>" + main_html(s,p) + RESERVE + "</main>" + FOOT + "</div>" for s,p in P.items())
    views = resolve(views, lambda s: "#" + (s or "top"), "")
    router = "function show(){var h=(location.hash||'#top').slice(1);var f=false;document.querySelectorAll('.view').forEach(function(v){var on=v.dataset.v===h;v.hidden=!on;if(on)f=true});if(!f)document.querySelector('.view').hidden=false;window.scrollTo(0,0)}window.addEventListener('hashchange',show);show();"
    open(os.path.join(prev,"index.html"),"w",encoding="utf-8").write(f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GATTO NERO 天文館店 サイト案</title>{FONTS}<link rel="stylesheet" href="site.css"></head><body>{views}<script>{JS}{router}</script></body></html>')
if __name__ == "__main__": build()
