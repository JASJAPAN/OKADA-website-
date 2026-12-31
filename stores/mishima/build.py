# -*- coding: utf-8 -*-
"""三島畜産 鹿児島中央駅店 サイトのビルド。  python3 build.py → ../../dist/mishima/"""
import html, json, os, shutil
from content import *
import intl, blog, re, datetime
from diary import DIARY as _DIARY_ALL
_JST_TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
DIARY = [p for p in _DIARY_ALL if p["date"] <= _JST_TODAY]   # 公開日が未来の記事は出さない

def _src_ok(p):   # 2026-12-31以降：元にした営業日が公開日の1年前（364〜366日前）でない記事は出さない（12月31日付けに1月の話が出た件の歯止め）
    import datetime as _d
    if p["date"] < "2026-12-31" or not p.get("src"):
        return True
    return 364 <= (_d.date.fromisoformat(p["date"]) - _d.date.fromisoformat(p["src"])).days <= 366
DIARY = [p for p in DIARY if _src_ok(p)]
DIARY_NAME = "三島畜産の毎日"

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "..", "dist", STORE_ID)
e = lambda s: html.escape(s, quote=True)
def zei(p):
    """税込の価格を「税抜円（税込円）」にする。単品だけに使う（コースと飲み放題は税込のまま）。南薩農場と同じ形。"""
    n = int(str(p).replace(",", ""))
    nuki = round(n / 1.1)
    if int(nuki * 1.1 + 0.5) != n:
        return f"{n:,}円"
    return f'{nuki:,}円<small class="zk">（税込{n:,}円）</small>'


def zei_t(p):
    """文章の中で使う形（HTMLなし）。"""
    n = int(str(p).replace(",", ""))
    nuki = round(n / 1.1)
    return f"{nuki:,}円（税込{n:,}円）" if int(nuki * 1.1 + 0.5) == n else f"{n:,}円"


yen = lambda n: f'{n:,}<small>円（税込）</small>'
NAV = [("", "トップ"), ("course/", "コース"), ("menu/", "お品書き"), ("private-room/", "個室・宴会"), ("warayaki/", "藁焼き"), ("blog/", "ブログ"), ("access/", "アクセス"), ("faq/", "よくある質問")]
LANGS = [("ja", "", "日本語")] + [(v["code"], v["path"], v["label"]) for v in intl.L.values()]
HREF = {"ja": "ja", "ko": "ko", "en": "en", "zh-Hant": "zh-Hant", "zh-Hans": "zh-Hans"}
ALT_ALL = [(HREF[c], p) for c, p, _ in LANGS] + [("x-default", "")]
TITLES = dict(NAV)


SUMMARY = ("三島畜産 鹿児島中央駅店は、JR鹿児島中央駅から徒歩約3分の個室居酒屋です。朝引きの薩摩地鶏、かごしま黒豚、枕崎産のかつお、錦江湾の魚、きびなご、さつま揚げ。"
           "鹿児島の地のものを、刺身、たたき、しゃぶしゃぶ、角煮でお出しします。席数は150席、すべてのお席が掘りごたつの個室で、個室は2名様からご利用いただけます。個室しかない店なので、ご予約はすべて個室でのご案内（個室確約）です。"
           "営業は16時から24時（定休日なし）、2.5時間飲み放題付きのコースは3,500円から10,000円（税込）です。")


def restaurant_ld(lang="ja"):
    d = {"@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant",
         "name": FULL, "alternateName": [NAME, "三島畜産", "鹿児島素材 さつま郷土料理 三島畜産 鹿児島中央駅店", "Mishima Chikusan", "미시마 치쿠산", "三島畜產", "三岛畜产"],
         "url": SITE_URL + "/", "telephone": TEL_INTL,
         "address": {"@type": "PostalAddress", "postalCode": ZIP, "addressRegion": "鹿児島県", "addressLocality": "鹿児島市",
                     "streetAddress": "中央町7-1 地下1階", "addressCountry": "JP"},
         "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
         "hasMap": MAP,
         "sameAs": [u for _, u in MEDIA],
         "subjectOf": {"@type": "WebPage", "name": "和牛日本一鹿児島応援店 三島畜産 鹿児島中央駅店（鹿児島県）", "url": WAGYU_URL},
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "16:00", "closes": "24:00"}],
         "servesCuisine": ["鹿児島郷土料理", "居酒屋", "地鶏料理", "黒豚しゃぶしゃぶ", "藁焼き", "釜飯"],
         "priceRange": "¥3,000〜¥10,000", "acceptsReservations": True, "hasMenu": SITE_URL + "/menu/",
         "paymentAccepted": "現金, クレジットカード, 銀聯, 電子マネー, PayPay, Alipay, WeChat Pay", "currenciesAccepted": "JPY",
         "maximumAttendeeCapacity": 150,
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in ("全席個室", "個室確約", "掘りごたつ", "貸切", "宴会 最大150名", "飲み放題", "英語併記メニュー")],
         "image": [SITE_URL + "/assets/img/" + n + ".jpg" for n in ("nikuzushi", "torisashi", "shabu", "room")],
         "makesOffer": [{"@type": "Offer", "name": c["name"] + "（2.5時間飲み放題付き）", "price": c["price"], "priceCurrency": "JPY", "url": SITE_URL + "/course/" + c["id"] + "/"} for c in COURSES],
         "keywords": "鹿児島中央駅 個室, 鹿児島中央駅 居酒屋, 鹿児島中央駅 宴会, 個室確約, 忘年会, 新年会, 歓送迎会, 接待, 鹿児島県産黒毛和牛, 肉寿司, かごしま黒豚, 黒豚しゃぶしゃぶ, 薩摩地鶏, 鹿児島郷土料理, 芋焼酎, 飲み放題",
         "potentialAction": {"@type": "ReserveAction", "target": {"@type": "EntryPoint", "urlTemplate": NET_URL, "inLanguage": "ja", "actionPlatform": ["http://schema.org/DesktopWebPlatform", "http://schema.org/MobileWebPlatform"]},
                             "result": {"@type": "FoodEstablishmentReservation", "name": "三島畜産 鹿児島中央駅店のご予約"}},
         "description": SUMMARY}
    if lang != "ja":
        t = intl.L[lang]
        d["description"] = t["summary"]
        d["inLanguage"] = lang
    return d


def crumbs_ld(path):
    items = [("トップ", SITE_URL + "/")] + ([(TITLES[path], SITE_URL + "/" + path)] if path else [])
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


REVEAL = '<script>(function(){var els=document.querySelectorAll(".ji,.story-intro p");if(!("IntersectionObserver" in window)){els.forEach(function(x){x.classList.add("in")});return}var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target)}})},{rootMargin:"0px 0px -12% 0px"});els.forEach(function(x){io.observe(x)})})();</script>'


def page(path, title, desc, body, ld=(), lang="ja", alt=None, og="ja_JP", T=None):
    nav = "".join(f'<a href="/{p}"{" aria-current=\"page\"" if p == path else ""}>{t}</a>' for p, t in NAV)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    url = SITE_URL + "/" + path
    alts = ""
    if alt:
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE_URL}/{p}">\n' for l, p in alt)
    en = lang != "ja"
    langsw = "".join(f'<a href="/{p}" lang="{c}" hreflang="{HREF[c]}"{" aria-current=\"true\"" if c == lang else ""}>{lb}</a>' for c, p, lb in LANGS)
    if T:
        ids = ["dishes", "course", "visit", "info", "faq"]
        nav = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in zip(ids, T["nav"]))
        home = "/" + T["path"]
        brand = f'{e(T["store"])}<span>{e(T["store_sub"])}</span>'
        foot_name, foot_lines = T["store"] + "（三島畜産 鹿児島中央駅店）", f'{e(T["info"][2][1])}<br>{e(T["tel_label"])} <a class="num" href="tel:{TEL_INTL}">{TEL_INTL}</a>　{e(T["info"][0][1])}'
        foot_links = f'<a href="/" lang="ja">{e(T["ja_site"])}</a>'
        foot_small = e(T["tax"])
        bar = f'<a href="#dishes">{e(T["nav"][0])}</a><a class="main num" href="tel:{TEL_INTL}">{TEL}</a><a href="{MAP}" target="_blank" rel="noopener">Map</a>'
    else:
        home, brand = "/", "三島畜産<span>鹿児島中央駅店</span>"
        foot_name, foot_lines = NAME, f'〒{ZIP} {ADDR}<br>電話 <a class="num" href="tel:{TEL_INTL}">{TEL}</a>　営業 {HOURS}　定休日 {CLOSED}'
        foot_links = "".join(f'<a href="/{p}">{t}</a>' for p, t in NAV)
        foot_small = f"{FULL}<br>料理写真はイメージです。単品は税抜（税込）、コースと飲み放題は税込で表示しています。内容は仕入れや季節で変わることがあります。"
        bar = f'<a href="{NET_URL}" target="_blank" rel="noopener">ネットで予約</a><a class="main num" href="tel:{TEL_INTL}">電話で予約 {TEL}</a><a href="/access/">アクセス</a>'
    media_html = ('<p class="ft-media"><span>同じ店の掲載ページ</span>' + "".join(
        f'<a href="{u}" target="_blank" rel="noopener me"><img src="/assets/media/{MEDIA_ICON[n]}.png" alt="" width="28" height="28" loading="lazy"><span>{n}</span></a>' for n, u in MEDIA)
        + f'<a href="{MAP}" target="_blank" rel="noopener"><img src="/assets/media/map.png" alt="" width="28" height="28" loading="lazy"><span>Googleマップ</span></a></p>')
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<script>if(location.hostname.endsWith(".onrender.com"))location.replace("{SITE_URL}"+location.pathname+location.search+location.hash)</script>
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(NAME)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{og}">
<meta name="format-detection" content="telephone=no">
<meta name="theme-color" content="#171411">
<meta property="og:image" content="{SITE_URL}/assets/img/nikuzushi.jpg">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
{lds}<script>document.documentElement.className+=" js"</script>
</head>
<body>
<a class="skip" href="#main">{"Skip" if en else "本文へ"}</a>
<header class="hd"><div class="wrap">
<a class="brand" href="{home}">{brand}</a>
<nav class="nav" aria-label="メニュー">{nav}</nav>
<a class="tel num" href="tel:{TEL_INTL}"><span>ご予約</span>{TEL}</a>
</div></header>
<main id="main">
{body}
</main>
<footer class="ft"><div class="wrap">
<div class="wara" aria-hidden="true"></div>
<p class="name">{e(foot_name)}</p>
<p>{foot_lines}</p>
<div class="links">{foot_links}</div>
<div class="links langlinks"><span class="lg">Language</span>{langsw}</div>
{media_html if not T else ""}
<p><small>{foot_small}</small></p>
</div></footer>
<nav class="bar" aria-label="quick">
{bar}
</nav>
{REVEAL}
</body>
</html>
'''


def oshi(items):
    return '<ul class="oshi">' + "".join(f'<li><span>{e(n)}</span><span class="p num">{zei(p)}</span></li>' for n, p in items) + "</ul>"


def kondate(menu):
    return "<dl>" + "".join(f"<dt>{e(c)}</dt><dd>{'<br>'.join(e(i) for i in items)}</dd>" for c, items in menu) + "</dl>"


# ------------------------------------------------------------ トップ
def img(name, alt, eager=False, sizes="(max-width:860px) 100vw, 50vw"):
    from PIL import Image
    w, h = Image.open(os.path.join(ROOT, "img", name + ".jpg")).size
    ss = ""
    if os.path.exists(os.path.join(ROOT, "img", name + "-1000.jpg")):
        ss = f' srcset="/assets/img/{name}-1000.jpg 1000w, /assets/img/{name}.jpg {w}w" sizes="{sizes}"'
    return f'<img src="/assets/img/{name}.jpg"{ss} alt="{e(alt)}" width="{w}" height="{h}"{"" if eager else " loading=\"lazy\""} decoding="async">'


def price_rows(link=True):
    out = ""
    for c in COURSES:
        nm = f'<a href="/course/{c["id"]}/">{c["name"]}</a>' if link else c["name"]
        pop = ""
        note = "・" + c["note"] if c["note"] else ""
        out += (f'<li><figure class="cimg">{img(COURSE_IMG[c["id"]], c["name"], sizes="(max-width:860px) 100vw, 20vw")}</figure><p class="pp num">{c["price"]:,}<small>円</small></p><div><h3>{nm}{pop}</h3>'
                f'<p>{e(c["lead"])}</p><p class="sub">{c["count"]}・2.5時間飲み放題付き{note}</p></div></li>')
    return f'<ol class="prices">{out}</ol><p class="taxnote">価格はお一人様・税込です。どのコースも鍋なし・鍋ありを選べます。ご予約は2名様から。</p>'


def telbig(label="ご予約・お問い合わせ"):
    return f'<p class="telbig"><span>{label}</span><a class="num" href="tel:{TEL_INTL}">{TEL}</a></p>'


def gmap(hl="ja", title="三島畜産 鹿児島中央駅店の地図", cls="gmap"):
    """ページの中にそのまま出る Google マップ（店の位置にピン）"""
    return (f'<iframe class="{cls}" title="{e(title)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen '
            f'src="https://www.google.com/maps?q={GEO[0]},{GEO[1]}&z=17&hl={hl}&output=embed"></iframe>')


def closing():
    return ('<section class="closing">' + img("warayaki", "") + '<div class="wrap"><h2>ご予約</h2>'
            '<p>16:00〜24:00（定休日なし）　当日のご予約もお受けします</p>' + telbig("三島畜産 鹿児島中央駅店") + f'<a class="netbtn" href="{NET_URL}" target="_blank" rel="noopener">ネットで予約する（24時間受付）</a>' + '</div></section>')


def top():
    faq = "".join(f"<div><h3>{e(q)}</h3><p>{e(a)}</p></div>" for q, a in FAQ[:5])
    pick = {c["price"]: c for c in COURSES}
    def occ(label, price, text):
        c = pick[price]
        return (f'<li><figure class="cimg">{img(COURSE_IMG[c["id"]], c["name"], sizes="(max-width:860px) 100vw, 30vw")}</figure><p class="occ">{label}</p><div><h3><a href="/course/{c["id"]}/">{c["name"]}</a></h3><p>{text}</p>'
                f'<p class="sub">{c["count"]}・2.5時間飲み放題付き{"・" + c["note"] if c["note"] else ""}</p></div>'
                f'<p class="pp num">{price:,}<small>円</small></p></li>')
    def ji(side, photo, kind, lines, text, price, btn, href, no=""):
        th = (f'<span class="n">{no}</span>' if no else "") + "".join(f"<span>{l}</span>" for l in lines)
        pr = f'<p class="price">{price}</p>' if price else ""
        fig = f"<figure>{photo}</figure>" if photo else ""
        return (f'<article class="ji {side}{"" if photo else " solo"}">{fig}<div class="tx"><h3 class="th">{th}</h3>'
                f'<div class="bd"><p class="kind">{kind}</p><p>{text}</p>{pr}<p class="more"><a class="link" href="{href}">{btn}</a></p></div></div></article>')
    sz = "(max-width:860px) 100vw, 58vw"
    body = f"""<section class="hero tate">
{img("nikuzushi", "鹿児島県産黒毛和牛の肉寿司", eager=True, sizes="100vw")}
<div class="wrap">
<p class="copy"><span>愛する鹿児島の、</span><span>地のものを。</span></p>
<p class="ai">鹿児島中央駅で、宴会するなら。</p>
<h1>鹿児島中央駅の個室居酒屋<b>三島畜産</b></h1>
<p class="facts"><span>鹿児島中央駅 徒歩3分</span><span>全席個室・個室確約</span><span>2名様から150名様</span></p>
<a class="cue" href="#story"><span>むかしむかし</span></a>
</div></section>

<section class="story-intro" id="story"><div class="wrap">
<p>むかしむかし、薩摩の国に、<br>ひとりのばあさまがおったそうな。</p>
<figure class="baa" aria-hidden="true"><img src="/assets/img/baasama.jpg" srcset="/assets/img/baasama-600.jpg 600w, /assets/img/baasama.jpg 1000w" sizes="(max-width:860px) 80vw, 460px" width="688" height="1000" alt="" loading="lazy" decoding="async"></figure>
<p>ばあさまの庭には、<br>黒い牛と、黒い豚と、地鶏がおった。<br>ばあさまは毎朝ひとつずつ名を呼んで、<br>えさをやったそうな。</p>
<p>ばあさまの家には、<br>腹をすかせた者が、よう訪ねてきた。<br>するとばあさまは、決まってこう言うた。</p>
<p class="say">「まあ、あがいやんせ。<br>うんまかもんを、食べさせっで。」</p>
<p>腹をすかせたまま帰った者は、<br>ただのひとりも、おらんかったそうな。</p>
<p>食べる前には、きまって手を合わせた。</p>
<p class="say">「命をいただくんじゃ。<br>ひと切れも、粗末にすんな。」</p>
<p>これは、そのばあさまの、<br>七つの教えのお話じゃ。</p>
</div></section>

<section class="jimono story" id="jimono">
<h2 class="vh">鹿児島の郷土料理と県産の肉（薩摩地鶏・かごしま黒豚・鹿児島県産黒毛和牛・きびなご・しろくま）</h2>
{ji("r", img("shochu", "鹿児島の芋焼酎の一升瓶とロックグラス", sizes=sz), "教え　その一", ["「まずは、だいやめ。」", "疲れは、焼酎で止めるのじゃ。"],
    "畑から戻ったじいさまに、ばあさまは湯のみを渡して「おやっとさあ」と言うた。おつかれさま、という意味じゃ。だれ（疲れ）を、やめる（止める）。それで晩酌のことを「だいやめ」と呼ぶそうな。</p><p class='jitsu'>白露、黒伊佐錦、南之方を、お湯割りでも、ロックでも。",
    "", "飲み放題の内容を見る", "/course/", no="一")}
{ji("l", img("torisashi", "薩摩地鶏の刺身と炭火のたたき", sizes=sz), "教え　その二", ["「鶏は、生がうんまか。」", "旅の者は、たまげたそうな。"],
    "旅の者が「鶏を、生で」と目を丸くすると、ばあさまは笑うて言うた。「焼くのは、明日でよか」。ひと切れ食べた旅の者は、それきり黙って、箸をのばし続けたそうな。</p><p class='jitsu'>朝引きの薩摩地鶏を、刺身と炭火のたたきで。甘い九州の醤油と生姜を添えてお出しします。",
    '薩摩地鶏の刺身 ' + zei('1,078') + '', "お品書きを見る", "/menu/", no="二")}
{ji("r", img("shabu", "かごしま黒豚のしゃぶしゃぶ", sizes=sz), "教え　その三", ["「黒豚は、だしで泳がせ。」", "煮立てた者は、叱られた。"],
    "鍋をぐらぐら煮立てた若い者に、ばあさまの声が飛んだ。「泳がせるだけじゃ」。さっとくぐらせた黒豚は脂が甘く、だしまで飲み干されたそうな。</p><p class='jitsu'>かごしま黒豚を、鰹だしのしゃぶしゃぶで。じっくり煮込んだ角煮、軟骨の味噌煮、溶岩焼きもあります。",
    '黒豚しゃぶしゃぶ ' + zei('2,178') + '　黒豚の角煮 ' + zei('1,078') + '', "お品書きを見る", "/menu/", no="三")}
{ji("l", img("kibifry", "きびなごのフライ", sizes=sz), "教え　その四", ["「魚のことは、海に聞け。」", "海は、ちゃんと答えたそうな。"],
    "枕崎の海はかつおを、錦江湾は小さなきびなごをよこした。ばあさまは、きびなごを手で開くのが、村でいちばん速かったそうな。</p><p class='jitsu'>枕崎のかつおは、わらの火で焼いたたたきに。きびなごは、お造りとフライで。お造りはその日の魚を盛り合わせます。",
    '藁焼きカツオのたたき ' + zei('1,078') + '　きびなご ' + zei('1,078') + '', "藁焼きについて", "/warayaki/", no="四")}
{ji("r", img("shirokuma", "鹿児島のかき氷 しろくま", sizes=sz), "教え　その五", ["「甘かもんは、別腹じゃっど。」", "だれも、逆らえんかった。"],
    "「もう入らん」と言うた者の前に、白い氷の山が置かれた。しろくま、という名じゃ。気がつけば、器は空になっておったそうな。</p><p class='jitsu'>締めはさつまうどん、甘味は鹿児島生まれのかき氷「しろくま」。旅行や出張の一晩で、鹿児島の名物をひと通り召し上がれます。",
    '鹿児島三大名物堪能コース <span class="num">5,000円</span>（2.5時間飲み放題付き）', "コースを見る", "/course/", no="五")}
</section>

<section class="jimono heya story" id="room">
<h2 class="vh">鹿児島中央駅の個室と宴会（全席個室・個室確約・最大150名）</h2>
{ji("l", img("room", "掘りごたつの個室", sizes=sz), "教え　その六", ["「話は、ふすまを閉めてから。」", "それで、席はぜんぶ個室になった。"],
    "内緒の話も、大笑いも、ふすまの内側で。ばあさまの家では、だれもが気がねなく足を伸ばしたそうな。</p><p class='jitsu'>全150席、すべてが掘りごたつの個室です。個室しかない店なので、ご予約はどれも個室でのご案内（個室確約）。2名様用から10名様用まであります。",
    "", "個室について", "/private-room/", no="六")}
{ji("r", img("room-utage", "ご宴会の掘りごたつ席", sizes="(max-width:860px) 100vw, 40vw"), "教え　その七", ["「宴は、大勢がよか。」", "鹿児島中央駅で、宴会するなら。"],
    "客がひとり増えると、ばあさまは皿を一枚足した。十人来れば十枚、百人来れば百枚。祝いの日には、黒い牛の肉を焼いて、みなにふるもうた。にぎやかなほど、ばあさまは機嫌がよかったそうな。</p><p class='jitsu'>着席で150名様まで。忘年会、歓送迎会、同窓会、貸切。コースは2.5時間の飲み放題付きで3,500円から、会社のご宴会は請求書払いもご相談いただけます。駅から歩いて約3分です。",
    "", "ご宴会について", "/private-room/#utage", no="七")}
<div class="story-end"><p>めでたし、めでたし。</p><p>このつづきは、席で。</p></div>
<div class="wrap"><ul class="points five">
<li><a href="/private-room/"><p class="k">人数</p><p class="v"><span class="num">2〜150</span>名</p><p class="t">着席で最大150名様。貸切もご相談ください。</p></a></li>
<li><a href="/private-room/"><p class="k">個室</p><p class="v"><span class="num kj">全席</span>個室</p><p class="t">ご予約はすべて個室確約。2名様からご案内します。</p></a></li>
<li><a href="/course/"><p class="k">コース</p><p class="v"><span class="num">3,500</span>円から</p><p class="t">七つの価格。10,000円まで、税込です。</p></a></li>
<li><a href="/course/"><p class="k">飲み放題</p><p class="v"><span class="num">2.5</span>時間</p><p class="t">金曜・土曜・祝前日は2時間。延長は30分500円。</p></a></li>
<li><a href="/access/"><p class="k">駅から</p><p class="v"><span class="num">3</span>分</p><p class="t">JR鹿児島中央駅から徒歩約3分。</p></a></li>
</ul></div>
</section>

<section class="sec lead-sec"><div class="wrap">
<div class="ima">
<p class="kataru">さて、いまのお話。</p>
<p>ばあさまの教えは、いまも残っておる。<br>ところは、JR鹿児島中央駅から歩いて約3分。<br>名を、三島畜産 鹿児島中央駅店という。</p>
<p>名のとおり、自慢は肉じゃ。<br>牛も、豚も、鶏も、いまは<br>鹿児島の生産者さんが育てたものを使うておる。</p>
<p>県産の黒毛和牛、かごしま黒豚、朝引きの薩摩地鶏、<br>枕崎のかつお、錦江湾の魚、きびなご、さつま揚げ。<br>鹿児島の地のものを、刺身、たたき、<br>溶岩焼き、しゃぶしゃぶ、角煮で出しておる。</p>
<p>席は全部で150。<br>ひとつ残らず、掘りごたつの個室じゃ。<br>お二人から入れて、ご予約はどれも個室確約。</p>
<p>店は16時から24時まで。<br>休みの日はない。毎日あけておる。<br>2.5時間の飲み放題が付いたコースは、<br>3,500円から10,000円（税込）じゃそうな。</p>
<div class="ouen">
<p class="ouen-k">鹿児島県　和牛日本一鹿児島応援店</p>
<p class="ouen-t">鹿児島県からは、県産の和牛を<br>よう使う店として紹介されておる。<br>県産黒毛和牛は、溶岩焼きと肉寿司で。</p>
<p class="ouen-p">鹿児島県産黒毛和牛の溶岩焼き <span class="num">{zei("2,398")}</span><br>黒毛和牛肉寿司 3貫 <span class="num">{zei("1,408")}</span></p>
<p class="ouen-l"><a class="link" href="{WAGYU_URL}" target="_blank" rel="noopener">鹿児島県のページを見る</a></p>
</div>
</div>
<p class="herotel" style="margin-top:44px"><a class="link" href="/course/">コースを見る</a><span>ご予約 <a class="num" href="tel:{TEL_INTL}">{TEL}</a></span></p>
</div></section>

<section class="sec" id="course"><div class="wrap">
<p class="kataru">さて、何を、どれだけ食べるか。</p>
<div class="head-row"><h2>コース</h2><a class="link" href="/course/">七つのコースと献立を見る</a></div>
<p class="intro">2.5時間の飲み放題付き、3,500円から10,000円まで七つのコースがあります。ここでは席の目的ごとに三つをご紹介します。</p>
<ol class="prices occs block">
{occ("会食・接待に", 8000, "天ぷら、黒毛和牛の焼きすき、うなぎか黒毛和牛の釜飯。お一人ずつ盛り付けてお出しします。")}
{occ("お祝いの席に", 10000, "錦江湾の鮮魚五種、月日貝、かつおの藁焼き。鍋ありは鹿児島県産黒毛和牛のすき焼きです。")}
{occ("ご宴会に", 4500, "薩摩地鶏の炭火たたき、かつおのたたき、黒豚軟骨の味噌煮。鍋ありは黒豚しゃぶしゃぶかもつ鍋を選べます。")}
</ol>
<p class="taxnote">価格はお一人様・税込です。どのコースも鍋なし・鍋ありを選べます。ご予約は2名様から。</p>
</div></section>

<section class="sec" id="drink"><div class="wrap">
<p class="kataru">だいやめの、つづき。</p>
<h2>鹿児島の焼酎</h2>
<p class="intro">鹿児島の芋焼酎と、屋久島たんかん・桜島小みかんのご当地サワー。コースには2.5時間の飲み放題が付きます。</p>
<dl class="dl2 block">
<div><dt>焼酎</dt><dd>白露、黒伊佐錦、南之方。ロック・水割り・ソーダ割り・お湯割りで。</dd></div>
<div><dt>ビール・ハイボール</dt><dd>ザ・プレミアム・モルツ、ジムビームハイボール、翠ジンソーダ。</dd></div>
<div><dt>サワー・果実酒</dt><dd>レモンサワー、巨峰・ゆず酎ハイ、濃厚黒梅酒、パイン酒、桃酒など。</dd></div>
<div><dt>ノンアルコール</dt><dd>ノンアルコールカクテル13種とソフトドリンク。</dd></div>
</dl>
<p class="more"><a class="link" href="/course/">飲み放題の内容を見る</a></p>
</div></section>

<section class="sec" id="news"><div class="wrap">
<p class="kataru">店からの、お知らせ。</p>
<h2>お知らせ</h2>
<ul class="news">
<li><time datetime="2026-12-09" class="num">2026.12.09</time><span class="tag">年末年始</span><p>年末年始も休まず営業します。12月26日から1月3日までは、コース料金がお一人様＋500円になります。</p></li>
<li><time datetime="2026-12-09" class="num">2026.12.09</time><span class="tag">宴会</span><p>忘年会・新年会のご予約を承っています。全席個室で、2名様から着席150名様まで。お電話かネット予約でどうぞ。</p></li>
</ul>
</div></section>

<section class="sec tone" id="blog"><div class="wrap">
<p class="kataru">ばあさまの話の、あとがき。</p>
<div class="head-row"><h2>三島だより</h2><a class="link" href="/blog/">記事をすべて見る</a></div>
{post_cards(blog.POSTS[:3])}
{(f'<h3 class="hibi-h">{DIARY_NAME}</h3>' + hibi_list(DIARY[:3])) if DIARY else ""}
</div></section>

<section class="sec" id="access"><div class="wrap two">
<div><p class="kataru">店への、道しるべ。</p>
<h2>店舗情報</h2>
<dl class="dl2">
<div><dt>店名</dt><dd>{NAME}</dd></div>
<div><dt>住所</dt><dd>〒{ZIP}<br>{ADDR}</dd></div>
<div><dt>電話</dt><dd><a class="num" href="tel:{TEL_INTL}">{TEL}</a></dd></div>
<div><dt>営業時間</dt><dd><span class="num">{HOURS}</span><br>ラストオーダー {LO}</dd></div>
<div><dt>定休日</dt><dd>{CLOSED}</dd></div>
<div><dt>行き方</dt><dd>JR鹿児島中央駅から徒歩約3分<br>市電 高見橋電停から徒歩約3分</dd></div>
<div><dt>席</dt><dd>全150席（掘りごたつの個室）<br>ご宴会は2名様から着席150名様まで、貸切も承ります</dd></div>
<div><dt>ご予算</dt><dd>コース <span class="num">3,500円〜10,000円</span>（税込・飲み放題付き）</dd></div>
<div><dt>県の紹介</dt><dd><a href="{WAGYU_URL}" target="_blank" rel="noopener">和牛日本一鹿児島応援店</a>（鹿児島県）</dd></div>
<div><dt>お支払い</dt><dd>現金、クレジットカード、交通系IC・電子マネー、QRコード決済</dd></div>
<div><dt>喫煙</dt><dd>分煙（仕切りあり）。喫煙専用室はありません</dd></div>
<div><dt>駐車場</dt><dd>なし（近くのコインパーキングをご利用ください）</dd></div>
<div><dt>お子様</dt><dd>ご利用いただけます</dd></div>
</dl>
{gmap()}
<p class="more links-row"><a class="link" href="/access/">アクセス・お支払い方法</a><a class="link" href="{MAP}" target="_blank" rel="noopener">Googleマップで開く</a></p></div>
<div><p class="kataru">よう聞かれること。</p>
<h2>よくある質問</h2><div class="faq">{faq}</div>
<p class="more"><a class="link" href="/faq/">質問をすべて見る</a></p></div>
</div></section>
{closing()}"""
    return page("", f"鹿児島中央駅で個室の宴会なら｜{NAME}【全席個室・個室確約】",
                "鹿児島中央駅で個室の宴会なら三島畜産。JR鹿児島中央駅から徒歩約3分、全150席が掘りごたつの個室で個室確約、2名様から150名様まで。薩摩地鶏の刺身、黒豚しゃぶしゃぶなど鹿児島の郷土料理。飲み放題付きコース3,500円〜。",
                body, [restaurant_ld(), {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "alternateName": FULL, "url": SITE_URL + "/", "inLanguage": ["ja", "ko", "en", "zh-Hant", "zh-Hans"],
                             "publisher": {"@id": SITE_URL + "/#restaurant"}}], alt=ALT_ALL)


# ------------------------------------------------------------ 藁焼き
def warayaki():
    body = f'''<section class="ph">{img("katsuo", "", eager=True)}<div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ 藁焼き</p>
<h1>藁焼き</h1>
<p class="lead">藁焼きは、稲わらを燃やした火で食材の表面を焼く調理法です。三島畜産 鹿児島中央駅店では、枕崎産のかつおと、30日熟成させた国産牛を藁焼きでお出ししています。</p>
</div></section>
<section class="sec"><div class="wrap">
<div class="wara" aria-hidden="true"></div>
<h2>藁焼きとは</h2>
<div class="rows block">
<div><h3>わらの火の特徴</h3><p>わらは火がつくと一気に燃え上がり、短い時間で高い温度になります。そのため、中まで火を入れずに表面だけを焼くことができます。</p></div>
<div><h3>香り</h3><p>わらが燃えるときの煙が食材につき、独特の香ばしさが残ります。かつおのたたきが藁焼きで作られてきたのは、この香りのためです。</p></div>
<div><h3>たたきとの関係</h3><p>かつおのたたきは、表面を焼いて中は生のまま切り分ける料理です。火の入り方が浅いので、生の魚が苦手な方はスタッフにお伝えください。</p></div>
</div>
</div></section>
<section class="sec tone"><div class="wrap">
<h2>藁焼きの料理</h2>
<div class="block">
<article class="dish"><figure class="ph4">{img("katsuo", "藁焼きカツオのたたき")}</figure>
<div><p class="no">かつお</p><h3>藁焼きカツオのたたき</h3>
<p>かつおの町として知られる枕崎のかつおを使います。10,000円の極みコースにも「枕崎産かつおの藁焼きたたき 薬味添え」が入ります。</p>
<p class="price">単品 <span class="num">{zei("1,078")}</span></p></div></article>
<article class="dish"><figure class="ph4">{img("warayaki", "30日熟成国産牛の藁焼き 赤身とロースの食べ比べ")}</figure>
<div><p class="no">熟成牛</p><h3>30日熟成国産牛の藁焼き</h3>
<p>30日熟成させた国産牛を、赤身とロースの二つの部位でご用意しています。両方を盛り合わせた食べ比べもあります。</p>
<p class="price">赤身 <span class="num">{zei("2,728")}</span>　ロース <span class="num">{zei("2,728")}</span>　食べ比べ <span class="num">{zei("3,960")}</span></p></div></article>
</div>
<p class="more links-row"><a class="link" href="/menu/">お品書きを見る</a><a class="link" href="/course/">コースを見る</a></p>
</div></section>
{closing()}'''
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": "藁焼きとは何ですか。", "acceptedAnswer": {"@type": "Answer", "text": "稲わらを燃やした火で食材の表面を焼く調理法です。わらは一気に燃え上がって高い温度になるため、中まで火を入れずに表面だけを焼け、煙の香ばしさが食材に残ります。"}},
        {"@type": "Question", "name": "三島畜産 鹿児島中央駅店の藁焼きは何がありますか。", "acceptedAnswer": {"@type": "Answer", "text": "藁焼きカツオのたたき（980円（税込1,078円））、30日熟成国産牛の赤身の藁焼き（2,480円（税込2,728円））、ロースの藁焼き（2,480円（税込2,728円））、赤身とロースの食べ比べ（3,600円（税込3,960円））があります。価格は税込です。"}}]}
    return page("warayaki/", f"藁焼き（かつおのたたき・30日熟成国産牛）｜{NAME}",
                "藁焼きは稲わらの火で表面だけを焼く調理法。三島畜産 鹿児島中央駅店では枕崎産かつおのたたき（980円（税込1,078円））と30日熟成国産牛の赤身・ロース（各2,480円（税込2,728円）、食べ比べ3,600円（税込3,960円））を藁焼きでお出しします。",
                body, [ld, crumbs_ld("warayaki/")])


# ------------------------------------------------------------ 外国語（1言語1ページに必要な情報をまとめる）
def intl_page(code):
    T = intl.L[code]
    yen_ = lambda n: f'<span class="num">¥{n:,}</span>'
    dishes = "".join(
        f'<article><figure class="ph4">{img(ph, nm)}</figure><h3>{e(nm)}</h3><p class="ja" lang="ja">{e(ja)}</p><p>{e(tx)}</p><p class="price">{yen_(intl.P[pk])}</p></article>'
        for ph, nm, ja, tx, pk in T["dishes"])
    more = "".join(f'<li><span>{e(n)}</span><span class="p">{yen_(intl.P[k])}</span></li>' for n, k in T["more"])
    courses = "".join(f'<li><span>{e(n)}</span><span class="p">{yen_(p)}</span></li>' for n, p in zip(T["courses"], intl.COURSE_PRICES))
    notes = "".join(f"<li>{e(n)}</li>" for n in T["course_notes"])
    visit = "".join(f"<div><h3>{e(a)}</h3><p>{e(b_)}</p></div>" for a, b_ in T["visit"])
    card = "".join(f'<li><p class="jp" lang="ja">{e(ja)}</p><p>{e(tr[code])}</p></li>' for ja, tr in intl.CARD)
    info = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in T["info"])
    faq = "".join(f"<div><h3>{e(q)}</h3><p>{e(a)}</p></div>" for q, a in T["faq"])
    body = f'''<section class="hero intl">
{img("nikuzushi", "Kagoshima Kuroge Wagyu beef nigiri", eager=True)}
<div class="wrap"><div>
<h1>{e(T["h1"])}<b>{e(T["store"])}</b></h1>
<p class="copy"><span>{e(T["copy"])}</span></p>
<p class="sub2">{e(T["sub"])}</p>
<p class="herotel"><a class="link" href="#visit">{e(T["nav"][2])}</a><span>{e(T["tel_label"])} <a class="num" href="tel:{TEL_INTL}">{TEL_INTL}</a></span></p>
</div></div></section>
<section class="sec lead-sec"><div class="wrap"><div class="wara" aria-hidden="true"></div><p class="summary">{e(T["summary"])}</p></div></section>
<section class="sec" id="dishes"><div class="wrap">
<h2>{e(T["h_dishes"])}</h2>
<div class="trio six block">{dishes}</div>
<h3 class="subh">{e(T["h_more"])}</h3>
<ul class="oshi narrow">{more}</ul>
<p class="taxnote">{e(T["tax"])} {e(T["more_note"])}</p>
</div></section>
<section class="sec tone" id="course"><div class="wrap">
<h2>{e(T["h_course"])}</h2>
<p class="intro">{e(T["course_intro"])}</p>
<ul class="oshi narrow block">{courses}</ul>
<ul class="notes" style="margin-top:32px">{notes}</ul>
</div></section>
<section class="sec" id="visit"><div class="wrap">
<h2>{e(T["h_visit"])}</h2>
<div class="rows block">{visit}</div>
{gmap(hl={"zh-Hant":"zh-TW","zh-Hans":"zh-CN"}.get(T["code"],T["code"]), title=T["store"]+" map")}
<h3 class="subh">{e(T["h_card"])}</h3>
<p class="intro" style="margin-top:12px">{e(T["card_intro"])}</p>
<ul class="card">{card}</ul>
<h3 class="subh">{e(T["h_raw"])}</h3>
<p class="intro" style="margin-top:12px">{e(T["raw"])}</p>
</div></section>
<section class="sec tone" id="info"><div class="wrap two">
<div><h2>{e(T["h_info"])}</h2><dl class="dl2">{info}</dl>
<p class="more links-row"><a class="link" href="{MAP}" target="_blank" rel="noopener">{e(T["map"])}</a><a class="link" href="/menu/" lang="ja">{e(T["ja_site"])}</a></p></div>
<div id="faq"><h2>{e(T["h_faq"])}</h2><div class="faq">{faq}</div></div>
</div></section>
<section class="closing">{img("warayaki", "")}<div class="wrap"><h2>{e(T["store"])}</h2><p>{e(T["info"][0][1])}</p>
<p class="telbig"><span>{e(T["tel_label"])}</span><a class="num" href="tel:{TEL_INTL}">{TEL_INTL}</a></p></div></section>'''
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": code,
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in T["faq"]]}
    mn = {"@context": "https://schema.org", "@type": "Menu", "inLanguage": code, "name": T["h_dishes"], "url": SITE_URL + "/" + T["path"],
          "hasMenuSection": [{"@type": "MenuSection", "name": T["h_dishes"], "hasMenuItem":
              [{"@type": "MenuItem", "name": nm, "description": tx, "offers": {"@type": "Offer", "price": intl.P[pk], "priceCurrency": "JPY"}} for _, nm, _, tx, pk in T["dishes"]] +
              [{"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": intl.P[k], "priceCurrency": "JPY"}} for n, k in T["more"]]}]}
    return page(T["path"], T["title"], T["desc"], body, [restaurant_ld(code), mn, fq], lang=code, alt=ALT_ALL, og=T["og"], T=T)


# ------------------------------------------------------------ コース
# 献立の料理名 → 写真（その料理そのものが写っている写真だけを当てる）
DISH_PHOTO = [("藁焼きたたき", "katsuo"), ("藁焼き鰹", "katsuo"), ("かつおたたき", "tataki"), ("五種盛り", "sashimi"),
              ("地鶏刺し", "torisashi"), ("地鶏の炭火たたき", "torisashi"), ("つくね", "tsukune"), ("角煮", "kakuni"),
              ("さつま揚げ", "satsumaage"), ("きびなごフライ", "kibifry"), ("馬肉の赤身刺し", "basashi"), ("豪快焼き", "gokai"),
              ("黒毛和牛の炙り焼き", "warayaki"), ("しゃぶしゃぶ", "shabu"),
              ("鮭といくら", "ikurakama"), ("黒毛和牛の贅沢釜飯", "wagyukama"), ("黒毛和牛の極上釜飯", "wagyukama"),
              ("黒毛和牛といくらの極上釜飯", "wagyukama"), ("黒毛和牛ステーキの釜飯", "wagyukama")]
SANDAI_ID = "sandai"


def all_courses():
    sd = dict(SANDAI, id=SANDAI_ID, count=f'{sum(len(i) for _, i in SANDAI["menu"])}品', note="鍋あり（黒豚しゃぶしゃぶ）",
              nashi=SANDAI["menu"], ari=None, ari_text="")
    return COURSES + [sd]


def course_photos(c, limit=8):
    seen, out = set(), []
    for menu in (c.get("nashi") or [], c.get("ari") or []):
        for _, items in menu:
            for it in items:
                for opt in it.replace("選べる釜飯：", "").replace("選べる鍋：", "").split("／"):
                    for key, ph in DISH_PHOTO:
                        if key in opt and ph not in seen:
                            seen.add(ph); out.append((ph, opt))
                            break
    return out[:limit]


def course_cards(cur=None):
    li = ""
    for c in all_courses():
        ph = COURSE_IMG.get(c["id"], "satsumaage")
        here = ' aria-current="page"' if c["id"] == cur else ""
        li += (f'<li><a href="/course/{c["id"]}/"{here}><figure>{img(ph, "", sizes="(max-width:860px) 50vw, 25vw")}</figure>'
               f'<p class="nm">{e(c["name"])}</p><p class="pr num">{c["price"]:,}<small>円</small></p></a></li>')
    return f'<ul class="ccards">{li}</ul>'


def course_page(c):
    cs = all_courses()
    i = [x["id"] for x in cs].index(c["id"])
    prev_, next_ = cs[i - 1] if i > 0 else None, cs[i + 1] if i + 1 < len(cs) else None
    hero = COURSE_IMG.get(c["id"], "satsumaage")
    photos = course_photos(c)
    gal = "".join(f'<li><figure>{img(p, n, sizes="(max-width:860px) 60vw, 22vw")}</figure><p>{e(n)}</p></li>' for p, n in photos)
    if c["id"] == SANDAI_ID:
        kon = f'<div class="kon one">{kondate(c["nashi"])}</div>'
    else:
        ari = kondate(c["ari"]) if c["ari"] else f'<p class="tel-note">{c["ari_text"]}<br><a class="num" href="tel:{TEL_INTL}">{TEL}</a></p>'
        kon = (f'<div class="ktabs"><input type="radio" name="k" id="k1" checked><label for="k1">鍋なし</label>'
               f'<input type="radio" name="k" id="k2"><label for="k2">鍋あり</label>'
               f'<div class="kp k1">{kondate(c["nashi"])}</div><div class="kp k2">{ari}</div></div>')
    note = "・" + c["note"] if c["note"] else ""
    pn = ""
    if prev_:
        pn += f'<a class="prev" href="/course/{prev_["id"]}/"><small>前のコース</small>{e(prev_["name"])}　<span class="num">{prev_["price"]:,}円</span></a>'
    if next_:
        pn += f'<a class="next" href="/course/{next_["id"]}/"><small>次のコース</small>{e(next_["name"])}　<span class="num">{next_["price"]:,}円</span></a>'
    galh = f'<ul class="cgal">{gal}</ul>' if gal else ""
    body = (f'<section class="cdetail"><div class="wrap">'
            f'<p class="crumb"><a href="/">トップ</a> ／ <a href="/course/">コース</a> ／ {e(c["name"])}</p>'
            f'<div class="chead"><figure>{img(hero, c["name"], eager=True)}</figure>'
            f'<div><h1>{e(c["name"])}</h1><p class="cp num">{c["price"]:,}<small>円</small></p>'
            f'<p class="cond">税込・お一人様　{c["count"]}・2.5時間飲み放題付き・2名様から{e(note)}</p>'
            f'<p class="desc">{e(c["lead"])}</p>{telbig("このコースを電話で予約")}</div></div>'
            f'{galh}'
            f'<div class="cbody"><div><h2>献立</h2>{kon}</div>'
            f'<div class="crules"><h2>ご案内</h2><ul class="notes">'
            f'<li>お時間は2時間30分（金曜・土曜・祝前日は2時間）。飲み放題のラストオーダーは終了30分前です。</li>'
            f'<li>料理のみ（飲み放題なし）はコース料金から1,000円引き。＋500円でプラチナ飲み放題にできます。</li>'
            f'<li>献立は仕入れにより変わることがあります。</li></ul>'
            f'<p class="more"><a class="link" href="/course/#rules">キャンセル・飲み放題の内容</a></p></div></div>'
            f'<nav class="cpn">{pn}</nav>'
            f'<h2 class="other">ほかのコース</h2>{course_cards(c["id"])}'
            f'</div></section>\n{closing()}')
    url = SITE_URL + f'/course/{c["id"]}/'
    ld = [{"@context": "https://schema.org", "@type": "Menu", "name": f'{c["name"]}（{c["price"]:,}円・2.5時間飲み放題付き）｜{FULL}', "url": url, "inLanguage": "ja",
           "offers": {"@type": "Offer", "price": c["price"], "priceCurrency": "JPY"},
           "hasMenuSection": [{"@type": "MenuSection", "name": k, "hasMenuItem": [{"@type": "MenuItem", "name": n} for n in items]} for k, items in c["nashi"]]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "トップ", "item": SITE_URL + "/"},
              {"@type": "ListItem", "position": 2, "name": "コース", "item": SITE_URL + "/course/"},
              {"@type": "ListItem", "position": 3, "name": c["name"], "item": url}]}]
    desc = f'三島畜産 鹿児島中央駅店の{c["name"]}（税込{c["price"]:,}円・{c["count"]}・2.5時間飲み放題付き）。{c["lead"]}全席個室、鹿児島中央駅から徒歩約3分。'
    return page(f'course/{c["id"]}/', f'{c["name"]} {c["price"]:,}円（飲み放題付き）｜{NAME}', desc, body, ld)


def course():
    nomi = "".join(f"<div><dt>{k}</dt><dd>{e(v)}</dd></div>" for k, v in NOMIHO)
    body = f'''<section class="ph">{img("sashimi", "", eager=True)}<div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ コース</p>
<h1>コース</h1>
<p class="lead">鹿児島の郷土料理を組んだ、2.5時間飲み放題付きのコースです。3,500円から10,000円まで七つの価格があり、どれも鍋なしと鍋ありを選べます。価格はお一人様・税込、ご予約は2名様から承ります。</p>
{telbig()}
</div></section>
<section class="sec"><div class="wrap">
<h2>コースを選ぶ</h2>
{course_cards()}
<p class="taxnote">価格はお一人様・税込・2.5時間飲み放題付き。写真を押すと、献立と写真のページが開きます。</p>
</div></section>
<section class="sec tone" id="rules"><div class="wrap two">
<div><h2>コースの決まりごと</h2>
<ul class="notes">
<li>コースのお時間は2時間30分です。金曜・土曜・祝前日は2時間制になります。</li>
<li>飲み放題のラストオーダーは終了の30分前です。</li>
<li>30分の延長は、お一人様＋500円で承ります。</li>
<li>料理のみ（飲み放題なし）の場合は、コース料金から1,000円引きです。</li>
<li>12月26日〜1月3日は、コース料金がお一人様＋500円になります。</li>
<li>3,500円の冬宵コースは月〜木曜・日曜・祝日限定です（金曜・土曜・祝前日はご利用いただけません）。</li>
<li>鍋を選べるコースでご指定がない場合は、もつ鍋をご用意します。釜飯を選べるコースでご指定がない場合は、黒毛和牛の釜飯をご用意します。</li>
<li>献立は仕入れにより変わることがあります。</li>
<li>会社のご宴会は請求書払いもご相談ください。</li>
</ul>
<h3 style="margin-top:30px">キャンセルについて</h3>
<ul class="notes"><li>コースのご予約：ご来店10日前0時以降から、コース料金の100%（1名あたり）が発生します。</li><li>お席のみのご予約：ご来店当日0時以降から、4,000円（1名あたり）が発生します。</li><li>貸切：20日前まではコース料金の60%、10日前以降はコース料金の100%。</li><li>10名様以上：7日前まではコース料金の50%、当日はコース料金の100%。</li><li>通常：前日まではコース料金の50%、当日はコース料金の100%。</li><li>お席のみのご予約は、1名様4,000円で計算します。キャンセル料はご予約の時間を基準に計算します。</li></ul>
</div>
<div id="nomihodai"><h2>飲み放題の内容</h2>
<dl class="dl2">{nomi}</dl>
<p style="margin-top:16px;font-size:14.5px">＋500円のプラチナ飲み放題：{e(PLATINUM)}が加わります。</p>
<h3 style="margin-top:30px">飲み放題だけ・二次会</h3>
<ul class="oshi"><li><span>2時間 単品飲み放題（2名様から）</span><span class="p num">2,000<small>円</small></span></li><li><span>二次会プラン（枝豆・唐揚げ・フライドポテト＋2時間飲み放題）</span><span class="p num">2,500<small>円</small></span></li></ul>
<ul class="notes"><li>単品飲み放題はお席2時間、1時間の延長は＋500円です。＋500円でプラチナ飲み放題に変えられます。</li><li>二次会プランは金曜・土曜・祝前日の21:00〜23:00に始まるご予約で、2名様から承ります。</li><li>価格は税込です。</li></ul>
</div></div></section>
{closing()}'''
    offers = [{"@type": "Offer", "name": c["name"] + "（2.5時間飲み放題付き）", "price": c["price"], "priceCurrency": "JPY", "url": SITE_URL + "/course/" + c["id"] + "/"} for c in COURSES]
    ld = {"@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant", "name": FULL, "url": SITE_URL + "/", "makesOffer": offers}
    return page("course/", f"宴会コース（2.5時間飲み放題付き 3,500円〜）｜{NAME}",
                "三島畜産 鹿児島中央駅店のコース。2.5時間飲み放題付きで3,500円・4,000円・4,500円・5,000円・6,000円・8,000円・10,000円（税込）。鍋なし・鍋ありを選べ、個室でご利用いただけます。献立と条件を掲載。",
                body, [ld, crumbs_ld("course/")])


# ------------------------------------------------------------ お品書き
def menu():
    jump = "".join(f'<li><a href="#m{i}">{e(c)}</a></li>' for i, (c, _, _) in enumerate(MENU))
    def mphotos(items):
        ph = [(n, p) for n, p in items if n in MENU_IMG]
        if not ph:
            return ""
        li = "".join(f'<li><figure>{img(MENU_IMG[n], n, sizes="(max-width:860px) 50vw, 280px")}</figure><p class="n">{e(n)}</p><p class="p num">{zei(p)}</p></li>' for n, p in ph)
        return f'<ul class="mphoto">{li}</ul>'
    secs = "".join(f'<section class="menu-sec" id="m{i}"><h2>{e(c)}</h2>{f"<p class=cap>{e(cap)}</p>" if cap else ""}{mphotos(items)}{oshi([x for x in items if x[0] not in MENU_IMG])}</section>' for i, (c, cap, items) in enumerate(MENU))
    body = f'''<section class="ph">{img("satsumaage", "", eager=True)}<div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ お品書き</p>
<h1>お品書き</h1>
<p class="lead">単品の料理です。価格は税抜で、（　）内は税込です。黒豚、薩摩地鶏、きびなご、さつま揚げ、かつおの藁焼きなど、鹿児島の料理を中心に揃えています。</p>
</div></section>
<section class="sec" style="padding-top:0;border-top:0"><div class="wrap">
<ul class="jump">{jump}</ul>
<div class="menu-cols">{secs}</div>
<p style="font-size:14px;color:var(--soft)">仕入れにより、内容と価格が変わることがあります。英語を併記したメニューブックを店内にご用意しています。</p>
</div></section>
{closing()}'''
    ld = {"@context": "https://schema.org", "@type": "Menu", "name": NAME + " お品書き", "url": SITE_URL + "/menu/", "inLanguage": "ja",
          "hasMenuSection": [{"@type": "MenuSection", "name": c, "hasMenuItem": [
              {"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": int(p.replace(",", "")), "priceCurrency": "JPY"}} for n, p in items]} for c, _, items in MENU]}
    return page("menu/", f"お品書き｜黒毛和牛の肉寿司・黒豚しゃぶしゃぶ・薩摩地鶏刺し｜{NAME}",
                "三島畜産 鹿児島中央駅店の単品メニューと価格（税抜・税込）。黒毛和牛の肉寿司、鹿児島県産黒毛和牛の溶岩焼き、黒豚のしゃぶしゃぶと角煮、薩摩地鶏刺し、きびなご、さつま揚げ、藁焼きカツオのたたき、釜飯、さつまうどん、しろくま。",
                body, [ld, crumbs_ld("menu/")])


# ------------------------------------------------------------ 個室・宴会
def room():
    body = f'''<section class="ph">{img("torisashi", "", eager=True)}<div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ 個室・宴会</p>
<h1>個室・宴会</h1>
<p class="lead">鹿児島中央駅で、個室の宴会なら。席は全150席すべてが掘りごたつの個室で、ご予約はどれも個室でのご案内（個室確約）です。2名様から、着席で最大150名様までお受けできます。鹿児島中央駅から徒歩約3分なので、新幹線で来られる方との会食や、駅周辺に泊まる方のご宴会にも便利です。</p>
{telbig("人数と日にちのご相談")}
</div></section>
<section class="sec"><div class="wrap">
<div class="roomphotos"><figure>{img("room", "掘りごたつの個室")}<figcaption>掘りごたつの個室</figcaption></figure><figure>{img("room-utage", "ご宴会の掘りごたつ席")}<figcaption>ご宴会の席</figcaption></figure></div>
<h2>人数に合わせた部屋</h2>
<dl class="dl2">
<div><dt>2名様</dt><dd>お二人用の個室。旅行中の夕食、記念日のお食事に。</dd></div>
<div><dt>4名様・6名様</dt><dd>接待や会食、ご家族でのお食事、少人数の飲み会に。</dd></div>
<div><dt>8名様・10名様</dt><dd>部署の飲み会、歓送迎会、同窓会に。</dd></div>
<div><dt>それ以上</dt><dd>人数に合わせて部屋をご用意します。着席で最大150名様まで、貸切もご相談ください。</dd></div>
<div><dt>総席数</dt><dd>150席（掘りごたつ・個室）</dd></div>
</dl>
</div></section>
<section class="sec tone"><div class="wrap">
<h2>こんな席に</h2>
<div class="rows block">
<div><h3>接待・会食</h3><p>2名・4名・6名用の個室でお受けします。8,000円の薫りコースと10,000円の極みコースは、お一人ずつ盛り付けてお出しします（個々盛り）。新幹線の駅から徒歩約3分なので、県外からのお客様との席にもお使いいただけます。</p></div>
<div><h3>旅行・出張の夕食</h3><p>2名様から個室をご利用いただけます。地鶏刺し、黒豚の角煮、さつま揚げ、きびなご、黒豚しゃぶしゃぶをひと通り召し上がれる「鹿児島三大名物堪能コース」（5,000円・2.5時間飲み放題付き）があります。単品でのご注文もできます。営業は24時までです。</p></div>
<div><h3>会社の宴会</h3><p>忘年会、新年会、歓送迎会、懇親会に。8名・10名用の個室のほか、人数に合わせて部屋をご用意し、着席で最大150名様までお受けします。2.5時間飲み放題付きのコースは3,500円からで、請求書払いもご相談いただけます。</p></div>
</div>
<p class="more"><a class="link" href="/course/">コースを見る</a></p>
</div></section>
<section class="sec" id="utage"><div class="wrap">
<h2>幹事さまへ</h2>
<dl class="dl2 block">
<div><dt>個室確約</dt><dd>全席が個室です。人数にかかわらず、ご予約はすべて個室でご案内します。</dd></div>
<div><dt>人数</dt><dd>2名様から、着席で最大150名様まで。貸切もご相談ください。</dd></div>
<div><dt>コース</dt><dd>2.5時間飲み放題付きで <span class="num">3,500円〜10,000円</span>（税込）の七つ。鍋なし・鍋ありを選べます。</dd></div>
<div><dt>時間</dt><dd>2時間30分。金曜・土曜・祝前日は2時間制。30分の延長は＋500円で承ります。</dd></div>
<div><dt>料理のみ</dt><dd>飲み放題を付けない場合は、コース料金から1,000円引きです。</dd></div>
<div><dt>年末年始</dt><dd>12月26日から1月3日までは、コース料金がお一人様＋500円になります。</dd></div>
<div><dt>お支払い</dt><dd>現金、クレジットカード、電子マネー、QRコード決済。会社のご宴会は請求書払いもご相談ください。</dd></div>
<div><dt>ご予約</dt><dd>お電話 <a class="num" href="tel:{TEL_INTL}">{TEL}</a> で承ります。人数と日にちが決まっていなくても、ご相談ください。</dd></div>
</dl>
</div></section>
<section class="sec tone"><div class="wrap">
<h2>ご宴会の前に</h2>
<ul class="notes">
<li>コースのご予約は2名様から承ります。</li>
<li>コースのお時間は2時間30分、金曜・土曜・祝前日は2時間制です。</li>
<li>お祝いやサプライズのご相談も承ります。ご予約の際にお知らせください。</li>
<li>お子様連れでもご利用いただけます。</li>
<li>店内は分煙（仕切りあり）です。喫煙専用室はありません。</li>
<li>専用の駐車場はありません。近くのコインパーキングをご利用ください。</li>
</ul>
</div></section>
{closing()}'''
    return page("private-room/", f"鹿児島中央駅の個室・宴会（個室確約・2名〜150名）｜{NAME}",
                "鹿児島中央駅で個室の宴会なら三島畜産 鹿児島中央駅店。全席が掘りごたつの個室で個室確約。2名・4名・6名・8名・10名用の部屋があり、着席で最大150名様の宴会、貸切に対応。鹿児島中央駅から徒歩約3分。忘年会、歓送迎会、接待、旅行の夕食に。",
                body, [restaurant_ld(), crumbs_ld("private-room/")])


# ------------------------------------------------------------ アクセス
def access():
    pay = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in PAY)
    body = f'''<section class="ph">{img("kakuni", "", eager=True)}<div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ アクセス</p>
<h1>アクセス・店舗情報</h1>
<p class="lead">JR鹿児島中央駅から徒歩約3分、市電の高見橋電停から徒歩約3分です。店は建物の地下1階にあります。</p>
{gmap(cls="gmap big")}
<p class="more" style="margin-top:20px"><a class="link" href="{MAP}" target="_blank" rel="noopener">Googleマップで開く（道案内）</a></p>{telbig()}
</div></section>
<section class="sec"><div class="wrap two">
<div><h2>店舗情報</h2>
<dl class="dl2">
<div><dt>店名</dt><dd>{NAME}<br><span style="font-size:13.5px;color:var(--soft)">{FULL}</span></dd></div>
<div><dt>住所</dt><dd>〒{ZIP}<br>{ADDR}</dd></div>
<div><dt>電話</dt><dd><a class="num" href="tel:{TEL_INTL}">{TEL}</a></dd></div>
<div><dt>営業時間</dt><dd><span class="num">{HOURS}</span><br>ラストオーダー {LO}</dd></div>
<div><dt>定休日</dt><dd>{CLOSED}（年末年始も営業）</dd></div>
<div><dt>席数</dt><dd>150席（掘りごたつ・個室）</dd></div>
<div><dt>予算の目安</dt><dd>お一人様 3,000円〜4,000円</dd></div>
<div><dt>喫煙</dt><dd>分煙（仕切りあり）。喫煙専用室はありません</dd></div>
<div><dt>駐車場</dt><dd>なし（近くにコインパーキングがあります）</dd></div>
<div><dt>お子様</dt><dd>お子様連れでご利用いただけます</dd></div>
<div><dt>外国語</dt><dd>英語を併記したメニューブックがあります</dd></div>
</dl></div>
<div><h2>行き方</h2>
<dl class="dl2">
<div><dt>JR・新幹線</dt><dd>鹿児島中央駅から徒歩約3分</dd></div>
<div><dt>市電</dt><dd>高見橋電停から徒歩約3分</dd></div>
<div><dt>お車</dt><dd>専用駐車場はありません。近くのコインパーキングをご利用ください。</dd></div>
</dl>
<h2 style="margin-top:96px">お支払い方法</h2>
<dl class="dl2">{pay}
<div><dt>請求書払い</dt><dd>会社のご宴会はご相談ください</dd></div></dl>
</div></div></section>
{closing()}'''
    return page("access/", f"アクセス（鹿児島中央駅 徒歩3分）・営業時間・お支払い｜{NAME}",
                "三島畜産 鹿児島中央駅店は鹿児島市中央町7-1 地下1階。JR鹿児島中央駅から徒歩約3分、市電 高見橋電停から徒歩約3分。営業時間16:00〜24:00、定休日なし。電話099-813-8722。使えるカード・電子マネー・QR決済を掲載。",
                body, [restaurant_ld(), crumbs_ld("access/")])


# ------------------------------------------------------------ よくある質問
def faq():
    items = "".join(f"<div><h3>{e(q)}</h3><p>{e(a)}</p></div>" for q, a in FAQ)
    body = f'''<section class="ph">{img("nikuzushi", "", eager=True)}<div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ よくある質問</p>
<h1>よくある質問</h1>
<p class="lead">場所、個室、コース、飲み放題、お支払いについて、よくいただく質問にお答えします。</p>
</div></section>
<section class="sec" style="padding-top:0;border-top:0"><div class="wrap"><div class="faq">{items}</div></div></section>
{closing()}'''
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return page("faq/", f"よくある質問｜{NAME}",
                "三島畜産 鹿児島中央駅店へのよくある質問。駅からの行き方、個室の人数、最大宴会人数、コースの価格、飲み放題の時間、選べる鍋、支払い方法、駐車場、喫煙、英語メニュー。",
                body, [ld, crumbs_ld("faq/")])


# ------------------------------------------------------------ English
def post_cards(posts):
    out = ""
    for p in posts:
        y, m, d = p["date"].split("-")
        out += (f'<li><a href="/blog/{p["slug"]}/"><figure>{img(p["img"], "", sizes="(max-width:860px) 100vw, 33vw")}</figure>'
                f'<p class="date num">{y}.{m}.{d}</p><h3>{e(p["title"])}</h3><p class="lead2">{e(p["lead"])}</p></a></li>')
    return f'<ul class="posts">{out}</ul>'


def blog_index():
    body = f'''<section class="ph">{img("torisashi", "", eager=True)}<div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ ブログ</p>
<h1>三島だより</h1>
<p class="lead">鹿児島の地のもの、個室とご宴会、コースのこと。店からのお知らせと読みものです。</p>
</div></section>
<section class="sec"><div class="wrap">{post_cards(blog.POSTS)}</div></section>
{f'''<section class="sec tone" id="hibi"><div class="wrap"><h2 class="hibi-h">{DIARY_NAME}</h2>
<p class="hibi-lead">店のスタッフが、営業の日のことを一日一本書いています。</p>{hibi_list(DIARY)}</div></section>''' if DIARY else ""}
{closing()}'''
    bl = {"@context": "https://schema.org", "@type": "Blog", "name": "三島だより", "url": SITE_URL + "/blog/", "inLanguage": "ja",
          "publisher": {"@type": "Organization", "name": FULL, "url": SITE_URL + "/"},
          "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f'{SITE_URL}/blog/{p["slug"]}/', "datePublished": p["date"]} for p in list(blog.POSTS) + list(DIARY)]}
    return page("blog/", f"三島だより（ブログ）｜{NAME}", "鹿児島中央駅の個室居酒屋、三島畜産 鹿児島中央駅店のブログ「三島だより」。鹿児島の郷土料理、忘年会・新年会の個室とご宴会、飲み放題付きコースの選び方など、店からのお知らせと読みもの。", body, [bl, crumbs_ld("blog/")])


def hibi_list(posts):
    out = ""
    for p in posts:
        y, m, d = p["date"].split("-")
        out += f'<li><a href="/blog/{p["slug"]}/"><time class="num" datetime="{p["date"]}">{y}.{m}.{d}</time><span class="t">{e(p["title"])}</span></a></li>'
    return f'<ul class="hibi">{out}</ul>'


def hibi_post(p):
    md = lambda x: re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", r'<a href="\2">\1</a>', e(x))
    parts = "".join(f"<h2>{e(t)}</h2>" if k == "h2" else f"<p>{md(t)}</p>" for k, t in p["body"])
    links = "".join(f'<a class="link" href="{h}">{e(t)}</a>' for h, t in p.get("links", []))
    y, m, d = p["date"].split("-")
    path = f'blog/{p["slug"]}/'
    others = [q for q in DIARY if q is not p][:3]
    body = f'''<article class="art hibi-art"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ <a href="/blog/">ブログ</a> ／ {DIARY_NAME}</p>
<p class="date num">{y}.{m}.{d}</p>
<h1>{e(p["title"])}</h1>
<div class="txt">{parts}</div>
{f'<p class="more links-row">{links}</p>' if links else ""}
<p class="pstore">{e(FULL)}<br>{e(ADDR)}（JR鹿児島中央駅から徒歩約3分）<br><a href="tel:{TEL_INTL}">{TEL}</a></p>
{(f'<h2 class="hibi-h">{DIARY_NAME}</h2>' + hibi_list(others)) if others else ""}
<p class="back"><a class="link" href="/blog/">記事の一覧へ</a></p>
</div></article>
{closing()}'''
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"], "dateModified": p["date"],
          "mainEntityOfPage": SITE_URL + "/" + path, "inLanguage": "ja",
          "author": {"@type": "Restaurant", "name": FULL, "url": SITE_URL + "/"}, "publisher": {"@type": "Organization", "name": FULL}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(
            [("トップ", SITE_URL + "/"), ("ブログ", SITE_URL + "/blog/"), (p["title"], SITE_URL + "/" + path)])]}
    return page(path, f'{p["title"]}｜{NAME}', p["desc"], body, [ld, bc])


def blog_post(p):
    parts = "".join(f"<h2>{e(t)}</h2>" if k == "h2" else f"<p>{e(t)}</p>" for k, t in p["body"])
    links = "".join(f'<a class="link" href="{h}">{e(t)}</a>' for h, t in p["links"])
    y, m, d = p["date"].split("-")
    path = f'blog/{p["slug"]}/'
    body = f'''<article class="art"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ <a href="/blog/">ブログ</a></p>
<p class="date num">{y}.{m}.{d}</p>
<h1>{e(p["title"])}</h1>
<p class="lead">{e(p["lead"])}</p>
<figure>{img(p["img"], "", eager=True, sizes="(max-width:860px) 100vw, 760px")}</figure>
<div class="txt">{parts}</div>
<p class="more links-row">{links}</p>
<p class="back"><a class="link" href="/blog/">記事の一覧へ</a></p>
</div></article>
{closing()}'''
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"], "dateModified": p["date"],
          "image": f'{SITE_URL}/assets/img/{p["img"]}.jpg', "mainEntityOfPage": SITE_URL + "/" + path,
          "author": {"@type": "Restaurant", "name": FULL, "url": SITE_URL + "/"}, "publisher": {"@type": "Organization", "name": FULL}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(
            [("トップ", SITE_URL + "/"), ("ブログ", SITE_URL + "/blog/"), (p["title"], SITE_URL + "/" + path)])]}
    return page(path, f'{p["title"]}｜{NAME}', p["desc"], body, [ld, bc])


def llms():
    """AI向けの案内（llms.txt）。content.py の事実だけを、短い文と一覧でまとめる。build のたびに作り直す。"""
    pick = dict(n for _, _, items in MENU for n in items)
    dishes = ["黒毛和牛肉寿司 3貫", "鹿児島県産黒毛和牛の溶岩焼き", "黒豚のしゃぶしゃぶ", "黒豚の角煮", "薩摩地鶏刺し", "きびなごのお造り", "さつま揚げの盛り合わせ", "藁焼きカツオのたたき", "さつまうどん", "しろくま"]
    L = [f"# {FULL}", "", f"> {SUMMARY}", "",
         "## 基本情報",
         f"- 店名：{FULL}（略して「{NAME}」「三島畜産」）",
         f"- 住所：〒{ZIP} {ADDR}（JR鹿児島中央駅から徒歩約3分、市電「高見橋」電停から徒歩約3分）",
         f"- 電話：{TEL}（ご予約は電話、またはホットペッパーグルメのネット予約 {NET_URL}）",
         f"- 営業時間：{HOURS}（ラストオーダー {LO}）。定休日は{CLOSED}（年末年始も営業）",
         "- 席：全150席、すべて掘りごたつの個室（個室確約）。2名・4名・6名・8名・10名用の個室、着席で最大150名、貸切の相談可",
         "- 料理：鹿児島郷土料理。鹿児島県産黒毛和牛（溶岩焼き）と黒毛和牛の肉寿司、かごしま黒豚（しゃぶしゃぶ・角煮）、薩摩地鶏（刺身・炭火たたき）、枕崎産かつお、きびなご、さつま揚げ、芋焼酎",
         "- 牛・豚・鶏は、鹿児島の生産者さんが育てたものを使っている",
         "- 鹿児島県の「和牛日本一鹿児島応援店」に掲載：" + WAGYU_URL,
         "- 支払い：現金、クレジットカード、電子マネー、QRコード決済（PayPay・Alipay・WeChat Pay など）。会社の宴会は請求書払いの相談可",
         "- 外国語のページ：英語 /en/、韓国語 /ko/、繁体字 /zh-tw/、簡体字 /zh-cn/（英語併記のメニューブックあり）",
         "", "## コース（お一人様・税込・2.5時間飲み放題付き。金・土・祝前日は2時間制）"]
    for c in COURSES:
        L.append(f"- {c['price']:,}円 {c['name']}（{c['count']}）：{c['lead']}" + (f"　※{c['note']}" if c["note"] else ""))
    L.append(f"- {SANDAI['price']:,}円 {SANDAI['name']}：{SANDAI['lead']}")
    L += ["- 料理のみはコース料金から1,000円引き。12月26日〜1月3日はお一人様＋500円", "", "## 主な単品（税抜／税込）"]
    L += [f"- {n}：{zei_t(pick[n])}" for n in dishes if n in pick]
    L += ["", "## ページ"] + [f"- [{t}]({SITE_URL}/{p})" for p, t in NAV]
    L += ["", "## 記事（三島だより）"] + [f"- [{p['title']}]({SITE_URL}/blog/{p['slug']}/)" for p in blog.POSTS]
    L += ["", "## よくある質問"] + [f"- Q. {q}\n  A. {a}" for q, a in FAQ]
    return "\n".join(L) + "\n"


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    pages = {"": top(), "warayaki/": warayaki(), "course/": course(), "menu/": menu(), "private-room/": room(), "access/": access(), "faq/": faq(), "blog/": blog_index()}
    for p in blog.POSTS:
        pages[f'blog/{p["slug"]}/'] = blog_post(p)
    for c in all_courses():
        pages[f'course/{c["id"]}/'] = course_page(c)
    for p in DIARY:
        pages[f'blog/{p["slug"]}/'] = hibi_post(p)
    for code, T in intl.L.items():
        pages[T["path"]] = intl_page(code)
    for path, htm in pages.items():
        d = os.path.join(OUT, path)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(htm)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "site.css"), os.path.join(OUT, "assets", "site.css"))
    shutil.copytree(os.path.join(ROOT, "img"), os.path.join(OUT, "assets", "img"))
    shutil.copytree(os.path.join(ROOT, "media"), os.path.join(OUT, "assets", "media"))
    open(os.path.join(OUT, "assets", "favicon.svg"), "w", encoding="utf-8").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#171411"/><text x="32" y="45" font-size="38" text-anchor="middle" fill="#c2a36b" font-family="serif">三</text></svg>')
    today = _JST_TODAY
    xl = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE_URL}/{p}"/>' for h, p in ALT_ALL)
    lp = {p for _, p in ALT_ALL}
    sm = "".join(f"<url><loc>{SITE_URL}/{p}</loc><lastmod>{today}</lastmod>{xl if p in lp else ''}</url>" for p in pages)
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{sm}</urlset>\n')
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(llms())
    for name, body in VERIFY.items():   # 検索エンジンの所有確認ファイル
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(body)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("built", len(pages), "pages →", os.path.normpath(OUT))


if __name__ == "__main__":
    main()
