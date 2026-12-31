# -*- coding: utf-8 -*-
"""南薩農場 鹿児島天文館店 サイトのビルド。
  python3 build.py            → dist/nansatsu/  公開用
  python3 build.py --preview  → あわせて preview-nansatsu.html（確認用の1ファイル）も作る
日本語はトップ／コース／メニュー／個室・宴会／南薩だより（ブログ。一覧と記事。記事は blog.py）、外国語は案内ページ1枚ずつ。"""
import base64, html, json, os, re, shutil, sys
from urllib.parse import quote
from content import *
from blog import POSTS
from diary import DIARY as _DIARY_ALL
import datetime as _dt
_JST_TODAY = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=9)).date().isoformat()
DIARY = [p for p in _DIARY_ALL if p["date"] <= _JST_TODAY]   # 公開日が未来の記事は出さない

def _src_ok(p):   # 2026-12-31以降：元にした営業日が公開日の1年前（364〜366日前）でない記事は出さない（12月31日付けに1月の話が出た件の歯止め）
    import datetime as _d
    if p["date"] < "2026-12-31" or not p.get("src"):
        return True
    return 364 <= (_d.date.fromisoformat(p["date"]) - _d.date.fromisoformat(p["src"])).days <= 366
DIARY = [p for p in DIARY if _src_ok(p)]

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "..", "dist", STORE_ID)
PATH = {"top": "", "course": "course/", "menu": "menu/", "banquet": "banquet/", "kanji": "kanji/", "blog": "blog/"}
PATH.update({"b-" + p["slug"]: "blog/" + p["slug"] + "/" for p in POSTS})
PATH.update({"b-" + p["slug"]: "blog/" + p["slug"] + "/" for p in DIARY})
POST = {"b-" + p["slug"]: p for p in POSTS + DIARY}
NAV = [("top", "トップ"), ("course", "コース"), ("menu", "メニュー"), ("banquet", "個室・宴会"), ("kanji", "幹事さまへ"), ("blog", "南薩だより")]
def _sizes():
    from PIL import Image
    return {f[:-4]: Image.open(os.path.join(ROOT, "img", f)).size for f in os.listdir(os.path.join(ROOT, "img")) if f.endswith(".jpg")}


SIZE = _sizes()
IMGS = sorted(f[:-4] for f in os.listdir(os.path.join(ROOT, "img")) if f.endswith(".jpg") and f != "og.jpg")
ALT = {"kamameshi": "湯気の立つ黒毛和牛の釜飯", "spread": "鍋を囲む宴会コースの料理", "torisashi": "薩摩地鶏刺し", "kibinago": "きびなごのお造り", "katsuo": "藁焼きカツオのたたき",
       "kakuni": "黒豚の角煮", "satsumaage": "さつま揚げの盛り合わせ", "shabu": "黒豚のしゃぶしゃぶ", "tsukune": "黒豚つくねの鉄板焼き", "basashi": "熊本直送の赤身馬刺し",
       "gokai": "地鶏の豪快焼き", "sake": "鮭といくらの釜飯", "sashimi": "鮮魚のお造り三種盛り", "room": "掘りごたつの個室", "room2": "2名様の掘りごたつ個室", "room4": "4名様の掘りごたつ個室", "room6": "6名様の掘りごたつ個室", "room10": "10名様の掘りごたつ個室", "hall": "通路の両側に掘りごたつの個室が並ぶ店内", "wagyu": "黒毛和牛の釜飯", "warayaki": "熟成国産牛の藁焼き食べ比べ"}
FONTS = ''
e = lambda s: html.escape(str(s), quote=True)
yen = lambda n: f"{n:,}" if isinstance(n, int) else n


def zei(p):
    """税込の価格（"1,078" など）を「税抜 円（税込 円）」にする。単品と飲み物の一覧・注記だけに使う（コースと飲み放題は税込のまま）。"""
    n = int(str(p).replace(",", ""))
    nuki = round(n / 1.1)
    if int(nuki * 1.1 + 0.5) != n:      # 税抜に戻せない価格は税込のまま
        return f"{n:,}円"
    return f'{nuki:,}円<small class="zk">（税込{n:,}円）</small>'


def zei_text(t):
    """注記の文中の「◯円」を同じ形に直す。"""
    return re.sub(r"(\d[\d,]*)円", lambda m: zei(m.group(1)), t)


def img(k, eager=False, alt=None):
    w, h = SIZE[k]
    return (f'<img src="/assets/img/{k}.jpg" srcset="/assets/img/{k}-640.webp 640w, /assets/img/{k}.webp {w}w" sizes="(min-width:900px) 50vw, 100vw" '
            f'alt="{e(alt or ALT.get(k, ""))}" width="{w}" height="{h}"{' fetchpriority="high"' if eager else ' loading="lazy"'} decoding="async">')


def url(page, anchor=""):
    return "/" + PATH[page] + (f"#{anchor}" if anchor else "")


def header(page, lang="ja"):
    nav = "".join(f'<a href="{url(p)}"{" aria-current=page" if p == (page if page in dict(NAV) else "blog") else ""}>{t}</a>' for p, t in NAV)
    langs = "".join(f'<li><a href="{"/" if l == "ja" else f"/{l}/"}" lang="{HTML_LANG[l]}" hreflang="{HTML_LANG[l]}"{" aria-current=true" if l == lang else ""}>{GLABEL[l]}</a></li>' for l in ["ja"] + GL)
    home = "/" if lang == "ja" else f"/{lang}/"
    return f'''<a class="skip" href="#main">本文へ</a>
<header class="hd"><div class="wrap">
<a class="brand" href="{home}"><span class="mon" aria-hidden="true"></span><b>南薩農場</b><small>{"鹿児島天文館店" if lang == "ja" else "Nansatsu Nojo"}</small></a>
{f'<nav class="nav" aria-label="メインメニュー">{nav}</nav>' if lang == "ja" else ""}
<details class="langsel"><summary>{GLABEL[lang]}</summary><ul>{langs}</ul></details>
<a class="hd-tel" href="tel:{TEL_INTL}"><span>{"ご予約" if lang == "ja" else G["call"][GL.index(lang)]}</span> {TEL}</a>
</div></header>'''


MEDIA_ICON = {"ホットペッパーグルメ": "hp", "ぐるなび": "gn", "食べログ": "tb", "ヒトサラ": "hs", "Retty": "rt", "Instagram": "ig"}

def footer(lang="ja"):
    if lang != "ja":
        i = GL.index(lang)
        return f'''<footer class="ft"><div class="wrap"><p class="ft-name">南薩農場 <small>{e(G["name"][i])}</small></p>
<p lang="ja">〒{ZIP} {ADDR}<br><a href="tel:{TEL_INTL}">{TEL_INTL}</a></p><p class="ft-note">{e(G["foot"][i])}</p></div></footer>
<nav class="bar"><a href="{MAP_URL}" target="_blank" rel="noopener">{e(G["map"][i])}</a><a class="go" href="tel:{TEL_INTL}">{e(G["call"][i])} {TEL}</a></nav>'''
    links = "".join(f'<a href="{url(p)}">{t}</a>' for p, t in NAV) + f'<a href="{url("top", "access")}">アクセス</a>'
    media = "".join(f'<a href="{u}" target="_blank" rel="noopener me"><img src="/assets/media/{MEDIA_ICON[n]}.png" alt="" width="30" height="30" loading="lazy"><span>{n}</span></a>' for n, u in MEDIA) + f'<a href="{MAP_URL}" target="_blank" rel="noopener">Googleマップ</a>'
    return f'''<footer class="ft"><div class="wrap">
<p class="ft-name"><span class="mon" aria-hidden="true"></span>南薩農場 <small>鹿児島天文館店</small></p>
<p class="ft-copy">鹿児島を、個室で食べる。</p>
<p>〒{ZIP} {ADDR}<br><a href="tel:{TEL_INTL}">{TEL}</a>　16:00〜24:00　無休</p>
<p class="ft-links">{links}</p>
<p class="ft-media"><span>同じ店の掲載ページ</span>{media}</p>
<p class="ft-note">{FULL}<br>料理写真はイメージです。内容と価格は、仕入れや季節で変わることがあります。コースと飲み放題の価格は税込、単品は税抜（税込）で表示しています。</p>
</div></footer>
<nav class="bar" aria-label="予約"><a href="https://www.hotpepper.jp/strJ003985349/yoyaku/" target="_blank" rel="noopener">ネットで予約</a><a class="go" href="tel:{TEL_INTL}">電話で予約 {TEL}</a></nav>'''


NET_URL = "https://www.hotpepper.jp/strJ003985349/yoyaku/"


def reserve():
    return f'''<section class="rsv" id="reserve"><div class="wrap">
<div><h2>ご予約は、ネットでもお電話でも。</h2>
<p>人数とご予算を教えていただければ、個室とコースをこちらでご提案します。宴会、貸切、請求書払いのご相談もどうぞ。</p></div>
<div class="rsv-box"><a class="rsv-tel" href="tel:{TEL_INTL}">{TEL}</a>
<p>受付 16:00〜24:00（毎日）</p>
<p class="rsv-net"><a class="btn" href="{NET_URL}" target="_blank" rel="noopener">ネットで予約する</a><span>24時間受付。ホットペッパーグルメの予約ページが開きます。</span></p>
<p class="small">キャンセル料：{CANCEL}</p></div>
</div></section>'''


def menu_ol(items):
    out = []
    for it in items:
        note = f'<small>{e(it[2])}</small>' if len(it) > 2 else ""
        dish = e(it[1]).replace("　①", "<br>①").replace("　②", "<br>②").replace("／", "<br>")
        out.append(f'<li><span class="cat">{e(it[0])}</span><span class="dish">{dish}{note}</span></li>')
    return '<ol class="kondate">' + "".join(out) + "</ol>"


def kon_cols(c):
    return f'<div class="kon" data-kon="no"><h4>鍋なし</h4>{menu_ol(c["no"])}</div><div class="kon" data-kon="nabe"><h4>鍋あり</h4>{menu_ol(c["nabe"])}</div>'


def oshinagaki():
    """冬の品書き。主力の5,000円は写真と献立を開いて見せ、ほかの価格は細罫の一覧（押すと献立が開く）。"""
    m = next(c for c in COURSES if c["main"])
    feat = f'''<article class="fcourse" id="{m["id"]}" data-course>
<div class="fc-head"><h3>{m["name"]}</h3>
<p class="price"><b>{yen(m["price"])}</b>円</p>
<p class="fc-meta">税込・お一人様／全{m["count"]}品／飲み放題付き</p>
<p class="fc-lead">{e(m["lead"])}</p>
<div class="fc-ph"><figure>{img("spread")}</figure><figure>{img("wagyu")}</figure></div></div>
<div class="fc-menu"><div class="nabe-sw" role="group" aria-label="鍋の有無"><button type="button" data-nabe="no" aria-pressed="true">鍋なし</button><button type="button" data-nabe="nabe" aria-pressed="false">鍋あり</button></div>
{kon_cols(m)}</div>
</article>'''
    rows = "".join(f'''<details class="crow" id="{c["id"]}"><summary><span class="cn">{c["name"]}</span><span class="cl">{e(c["lead"])}</span><span class="cc">全{c["count"]}品</span><span class="cp"><b>{yen(c["price"])}</b>円</span></summary>
<div class="cbody">{kon_cols(c)}</div></details>''' for c in COURSES if not c["main"])
    return f'<div class="oshina">{feat}<div class="crows">{rows}</div></div>'


COURSE_NOTE = "コースは2名様から、当日のご予約も承ります。飲み放題は2時間30分（金・土・祝前日は2時間制）、ラストオーダーは終了の30分前です。＋500円でプラチナ飲み放題に、＋500円で30分延長できます。料理のみの場合は1,000円引き。12月26日〜1月3日は、年末年始料金としてお一人様500円を加算します。"

SARA = [("torisashi", "薩摩地鶏の刺身", "朝引きの地鶏を、刺身で。甘い醤油と生姜で食べるのが鹿児島の流儀です。"),
        ("kibinago", "きびなごのお造り", "銀の帯が光る、鹿児島の小さな魚。酢味噌で。"),
        ("katsuo", "かつおのたたき", "枕崎のかつおを藁の火で炙り、香りをまとわせます。"),
        ("satsumaage", "さつま揚げ", "魚のすり身を揚げた、鹿児島の味。おろし生姜で。")]


SANCHI = [("枕崎", "かつお。藁の火で炙ります。"), ("知覧", "茶。アイスと、焼酎の茶割りに。"), ("南薩", "冬の野菜。コースの旬彩に。"),
          ("錦江湾", "冬の魚。お造りに。"), ("鹿児島", "黒豚、地鶏、黒毛和牛。")]


def reviews(items=None):
    name, link, score, count, asof = REVIEW_SRC
    li = "".join(f'<li><blockquote>{e(t)}</blockquote><p>{who}｜{when}</p></li>' for t, who, when in (items or REVIEWS))
    return f'''<section class="sec" id="koe"><div class="wrap"><h2>お客様の声</h2>
<p class="intro">{name}にいただいた口コミから。評価は{score}（口コミ{count}件、{asof}時点）です。</p>
<ul class="koe">{li}</ul>
<p class="more"><a class="btn" href="{link}" target="_blank" rel="noopener">口コミをすべて読む</a></p></div></section>'''


def top():
    sara = "".join(f'<li><figure>{img(k)}</figure><h3>{n}</h3><p>{d}</p></li>' for k, n, d in SARA)
    rooms = "".join(f'<li><b>{n}</b><span>{d}</span></li>' for n, _, d in ROOMS)
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
    sanchi = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in SANCHI)
    info = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in (
        ("店名", FULL), ("住所", f"〒{ZIP} {ADDR}"), ("電話", f'<a href="tel:{TEL_INTL}">{TEL}</a>'),
        ("営業時間", "16:00〜24:00<br>料理ラストオーダー 23:00／ドリンク 23:30"), ("定休日", "なし（毎日営業）"),
        ("席", "全230席。全席が掘りごたつの完全個室です。ご宴会は最大230名様まで。"), ("アクセス", "鹿児島市電「天文館通」電停から徒歩2分。駐車場はありません（近くにコインパーキングがあります）。"),
        ("お支払い", PAY), ("たばこ", "分煙（全席が仕切りのある完全個室）。喫煙専用室はありません。"), ("お子様連れ", "歓迎です。お子様用の椅子と食器があります。"), ("外国語", "英語を併記したメニューブックがあります。")))
    return f'''<section class="hero"><div class="hero-in">
<figure class="hero-ph">{img("kamameshi", True)}</figure>
<h1><span>鹿児島を、</span><span>個室で食べる。</span></h1>
<div class="hero-txt"><p>黒豚、薩摩地鶏、枕崎のかつお。炊きたての釜飯。<br>鹿児島の旨いものを囲む、天文館の個室居酒屋。</p>
<p class="btns"><a class="btn fill" href="tel:{TEL_INTL}">電話で予約する</a><a class="btn" href="{NET_URL}" target="_blank" rel="noopener">ネットで予約する</a><a class="btn" href="{url("course")}">冬の品書きを見る</a></p>
<ul class="facts"><li>全席掘りごたつの完全個室</li><li>2名様〜最大230名様</li><li>飲み放題付きコース 3,500円〜</li><li>天文館通電停から徒歩2分</li></ul>
<p class="status" data-status><i></i><span>16:00〜24:00　毎日営業</span></p></div>
</div></section>

<section class="sec v tochi" id="nansatsu"><div class="wrap">
<h2>南薩。</h2>
<div class="tochi-g"><p class="tochi-lead">南薩は、薩摩半島の南のこと。<br>かつおの港、枕崎。<br>茶畑のつづく、知覧。<br>その土地の名を、掲げています。</p>
<dl class="sanchi">{sanchi}</dl></div>
<svg class="crest" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="49"/><path d="M50 1V99M1 50H99"/></svg>
</div></section>

<section class="sec night v" id="sara"><div class="wrap">
<h2>薩摩の皿。</h2>
<div class="buta"><figure class="buta-a">{img("shabuniku", alt="黒豚しゃぶしゃぶ")}<figcaption><b>黒豚しゃぶしゃぶ</b>薄切りの黒豚を、鰹だしにくぐらせて。締めは雑炊か、うどん。</figcaption></figure>
<div class="buta-t"><h3>黒豚</h3><p>鹿児島といえば、まず黒豚。しゃぶしゃぶと角煮、この二皿から始めてください。</p></div>
<figure class="buta-b">{img("kakuni", alt="黒豚の角煮")}<figcaption><b>黒豚の角煮</b>箸で切れるまで、煮込みます。</figcaption></figure></div>
<ul class="sara">{sara}</ul>
<p class="more"><a class="btn" href="{url("menu")}">単品と飲み物を見る</a></p>
</div></section>

<section class="sec paper" id="room"><div class="wrap duo">
<figure>{img("hall")}</figure>
<div><h2>二人から、二百三十人まで。</h2>
<p class="intro">全席が、足を下ろして座れる掘りごたつの完全個室です。仕切りを外せば、人数に合わせた一部屋になります。</p>
<ul class="rooms">{rooms}</ul>
<p class="more btns"><a class="btn" href="{url("banquet")}">個室の写真を見る</a><a class="btn" href="{url("banquet", "layout")}">店内の見取り図を見る</a></p></div>
</div>
<div class="wrap"><ul class="heya"><li><figure>{img("room2")}</figure><b>2名様</b></li><li><figure>{img("room6")}</figure><b>6名様</b></li><li><figure>{img("room")}</figure><b>20名様</b></li></ul></div></section>
{reviews()}

<section class="sec night v" id="scene"><div class="wrap">
<h2>こんな日に。</h2>
<div class="feat scene">{scene_cards()}</div>
</div></section>

<section class="sec v" id="course"><div class="wrap">
<h2>冬の宴。</h2>
<p class="intro">飲み放題付きのコースを、七つの価格でご用意しました。どの価格にも、鍋なしと鍋ありがあります。</p>
{oshinagaki()}
<p class="note">{COURSE_NOTE}</p>
<p class="more"><a class="btn" href="{url("course")}">三大名物コース・二次会プランを見る</a></p>
</div></section>

<section class="sec paper" id="access"><div class="wrap">
<h2>天文館通電停から、歩いて二分。</h2>
<div class="info"><dl>{info}</dl>
<div class="mapbox"><p class="addr" data-addr>{ADDR}</p><p class="hint">フォリス観光ビル天文館の3階です。タクシーではこの住所をお見せください。</p>
<p class="btns"><a class="btn" href="{MAP_URL}" target="_blank" rel="noopener">Googleマップで開く</a><button class="btn" type="button" data-copy data-done="コピーしました">住所をコピー</button></p></div></div>
<iframe class="gmap" title="南薩農場 鹿児島天文館店の地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={quote("南薩農場 鹿児島天文館店 " + ADDR)}&z=17&hl=ja&output=embed"></iframe>
</div></section>

<section class="sec v" id="tayori"><div class="wrap">
<h2>南薩だより</h2>
{post_list(POSTS[:3])}
<p class="more"><a class="btn" href="{url("blog")}">便りの一覧</a></p>
</div></section>

<section class="sec paper" id="faq"><div class="wrap">
<h2>よくあるご質問</h2>
<div class="faq">{faq}</div>
</div></section>
{reserve()}'''


def course():
    sd = SANDAI
    plans = "".join(f'<div class="row"><h3>{n}</h3><p class="p">{p}<small>円</small></p><p class="d">{d}</p></div>' for n, p, d in PLANS)
    return f'''<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ コース</p>
<h1>冬の宴。</h1>
<p>飲み放題付きのコースを、3,500円から10,000円まで七つの価格でご用意しました。歓送迎会、忘年会・新年会、接待、ご旅行の食事に。</p>
<p class="checked">献立と価格の最終確認：<time>{CHECKED["course"]}</time></p>
</div></section>

<section class="sec" id="kondate"><div class="wrap">
<h2>冬の品書き</h2>
<p class="intro">どの価格にも、鍋なしと鍋ありがあります。品数は同じです。コース名を押すと献立が開きます。</p>
{oshinagaki()}
<p class="note">{COURSE_NOTE}</p>
<p class="note">選べる鍋と釜飯は、ご予約のときにお知らせください。仕入れにより内容が変わることがあります。</p>
</div></section>

<section class="sec paper" id="sandai"><div class="wrap duo">
<figure>{img("shabu")}</figure>
<div><h2>{sd["name"]}</h2>
<p class="price"><b>{yen(sd["price"])}</b>円</p><p class="fc-meta">税込・お一人様／全{sd["count"]}品／飲み放題付き</p>
<p class="intro">{sd["lead"]}</p>
{menu_ol(sd["menu"])}</div>
</div></section>

<section class="sec" id="plans"><div class="wrap">
<h2>軽く飲みたい日、二次会に</h2>
<div class="rows">{plans}</div>
</div></section>
{reserve()}'''


def menu():
    def block(title, key, items, note):
        li = "".join(f'<li><span>{e(n)}</span><span class="num">{zei(p)}</span></li>' for n, p in items)
        fig = f'<figure>{img(key)}</figure>' if key else ""
        return f'<section class="mblock">{fig}<div><h3>{title}</h3><ul class="plist">{li}</ul>{f"<p class=note>{zei_text(note)}</p>" if note else ""}</div></section>'
    food = "".join(block(*f) for f in FOOD)
    drink = "".join(block(t, None, items, note) for t, items, note in DRINK)
    nomi = "".join(f'<div class="row"><h3>{n}</h3><p class="d"><b>{p}</b><br>{d}</p></div>' for n, p, d in NOMI)
    return f'''<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ メニュー</p>
<h1>単品と飲み物</h1>
<p>鹿児島の名物から、冬だけの釜飯、焼酎まで。単品の価格は税抜で、（　）内が税込です。</p>
<p class="checked">品書きと価格の最終確認：<time>{CHECKED["menu"]}</time></p>
<p class="anchors"><a href="#food">料理</a><a href="#drink">飲み物</a><a href="#nomihodai">飲み放題</a></p>
</div></section>
<section class="sec" id="food"><div class="wrap"><h2>料理</h2><div class="mgrid">{food}</div></div></section>
<section class="sec paper" id="drink"><div class="wrap"><h2>飲み物</h2><div class="mgrid plain">{drink}</div></div></section>
<section class="sec" id="nomihodai"><div class="wrap"><h2>飲み放題</h2>
<div class="rows">{nomi}</div>
<p class="note">日曜から木曜は、単品の飲み放題が割引になる期間があります。お電話でおたずねください。</p></div></section>
{reserve()}'''


def scene_cards():
    return "".join(f'<article><h3>{n}<small>{k}</small></h3><p>{d}</p><p class="go"><a href="{url(pg, an)}">{lt}</a></p></article>' for n, k, d, pg, an, lt in SCENES)


def seat_svg(n):
    """個室の席数を、卓と座布団の図で見せる（席数のめやす。間取り図ではない）。n=0 は、つなげた宴会場。"""
    def room(x, y, k, w=None):
        half = (k + 1) // 2
        w = w or max(44, half * 22 + 12)
        o = [f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="2" fill="none" stroke="currentColor" stroke-width="1" opacity=".55"/>',
             f'<rect x="{x + 10}" y="{y + 27}" width="{w - 20}" height="16" fill="currentColor" opacity=".8"/>']
        step = (w - 20) / half
        for i in range(half):
            cx = x + 10 + step * (i + .5)
            o.append(f'<circle cx="{cx:.1f}" cy="{y + 15}" r="5.5" fill="currentColor" opacity=".9"/>')
            if i < k - half:
                o.append(f'<circle cx="{cx:.1f}" cy="{y + 55}" r="5.5" fill="currentColor" opacity=".9"/>')
        return "".join(o), w
    if n:
        body, w = room(1, 1, n)
        return f'<svg class="zs" viewBox="0 0 {w + 2} 72" role="img" aria-label="{n}名様の個室の席数の図">{body}</svg>'
    parts, x = [], 1
    for _ in range(3):
        body, w = room(x, 1, 10, 100)
        parts.append(body); x += 100
    parts.append('<text x="318" y="42" font-size="20" fill="currentColor">…</text>')
    return f'<svg class="zs" viewBox="0 0 345 72" role="img" aria-label="個室をつなげた宴会場の図">{"".join(parts)}</svg>'


# 店内の卓の並び。ぐるなびに載せている席レイアウト図（店が確認したもの）と同じ並び。
# 区画: L=左の列の個室8室, C1〜C4=中央上の個室（1段に2卓）, B=中央下の広間, R=右の列の個室5室
FLOOR_PLANS = [
    ("15名様前後", {"C1"}, (106, 16, 148, 46), "個室を2つつなげた一部屋。部署の飲み会、少人数の歓送迎会に。"),
    ("30名様前後", {"C1", "C2"}, (106, 16, 148, 86), "個室を4つつなげます。課やチームの忘年会、同期会に。"),
    ("50名様前後", {"B"}, (106, 196, 148, 128), "仕切りのない広間をそのまま一部屋で。同窓会、会社の宴会に。"),
    ("70名様前後", {"C1", "C2", "C3", "C4"}, (106, 16, 148, 166), "中央の個室8つをすべてつなげます。支店や事業部の宴会に。"),
    ("100名様前後", {"C1", "C2", "C3", "C4", "B"}, (106, 16, 148, 308), "中央の個室と広間をひと続きに。全社の忘年会、結婚式の二次会に。"),
    ("100名様を超える宴会", {"L", "C1", "C2", "C3", "C4", "B"}, (4, 4, 250, 322), "左の列の個室まで広げます。人数に合わせて範囲を決めます。"),
    ("貸切 最大230名様", {"L", "C1", "C2", "C3", "C4", "B", "R"}, (4, 4, 352, 322), "店内をまるごと貸切に。最大230名様までご利用いただけます。"),
]


def floor_svg(on, box, label):
    """店内の見取り図。on に入っている区画の卓に色を付け、box の範囲を枠で囲む。"""
    o = []

    def table(x, y, w, h, seats, zone):
        hit = zone in on
        fill = "#d5a51a" if hit else "#c9c1b3"
        sc = "#1c1a17" if hit else "#b9b09d"
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
        step = w / seats
        for i in range(seats):
            sx = x + step * i + step * .2
            for sy in (y - 4.5, y + h + 2):
                o.append(f'<rect x="{sx:.1f}" y="{sy}" width="{step * .6:.1f}" height="2.5" fill="{sc}"/>')

    def cell(x, y, w, h):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#b9b09d" stroke-width="1"/>')

    for i in range(8):                       # 左の列
        y = 10 + i * 38
        cell(10, y, 70, 38)
        if i == 0:
            table(31, y + 10, 28, 18, 3, "L")
        else:
            table(21, y + 10, 48, 18, 4, "L")
    for r in range(4):                       # 中央上
        y = 20 + r * 40
        for c in range(2):
            x = 110 + c * 70
            cell(x, y, 70, 40)
            table(x + 11, y + 11, 48, 18, 4, f"C{r + 1}")
    cell(110, 200, 140, 120)                 # 中央下（仕切りのない広間）
    for r in range(3):
        for c in range(2):
            table(121 + c * 70, 211 + r * 40, 48, 18, 4, "B")
    for i, y in enumerate((10, 60, 160, 210, 260)):   # 右の列
        cell(285, y, 65, 50)
        table(301, y + 15, 33, 20, 3, "R")
    bx, by, bw, bh = box
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="3" fill="none" stroke="#1c1a17" stroke-width="2.5"/>')
    o.append('<line x1="10" y1="340" x2="150" y2="340" stroke="#b9b09d" stroke-width="1"/><line x1="210" y1="340" x2="350" y2="340" stroke="#b9b09d" stroke-width="1"/>'
             '<text x="180" y="345" text-anchor="middle" font-size="13" fill="#6b5a43" letter-spacing="2">入口側</text>')
    return f'<svg class="fm" viewBox="0 0 360 356" role="img" aria-label="{label}の席の取り方を示した店内の見取り図">{"".join(o)}</svg>'


def banquet():
    ph = {2: "room2", 4: "room4", 6: "room6", 10: "room10", 20: "room", 0: "hall"}
    rooms = "".join(f'<li><figure>{img(ph[k], alt=n + "の個室" if k else None)}</figure><h3>{n}</h3><p>{d}</p></li>' for n, k, d in ROOMS)
    sc = scene_cards()
    sogaku = "".join(f'<tr><th scope="row">{n}名様</th>' + "".join(f'<td class="num">{yen(n * p)}円</td>' for p in (4000, 5000, 6000)) + "</tr>" for n in (15, 30, 50, 70, 100))
    plans = "".join(f'<li>{floor_svg(on, box, n)}<h3>{n}</h3><p>{d}</p></li>' for n, on, box, d in FLOOR_PLANS)
    flow = "".join(f"<li>{x}</li>" for x in ("日にち、人数、ご予算を、ネット予約かお電話でお知らせください。", "人数に合う個室と、ご予算に合うコースをご提案します。鍋の有無、選べる釜飯もこのとき決めます。", "人数の変更は、分かった時点でご連絡ください。", "当日は3階へ。お席でスタッフがコースの流れをご説明します。"))
    return f'''<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ 個室・宴会</p>
<h1>2名様から230名様まで、全席完全個室。</h1>
<p>天文館で、人数に合わせた個室をご用意します。全230席、すべて掘りごたつです。</p>
</div></section>
<section class="sec night"><div class="wrap duo">
<figure>{img("hall", True)}</figure>
<div><h2>人数で選ぶ個室</h2>
<p class="intro">2名様の個室から、仕切りを外してつなげる宴会場まで。全席が、足を下ろして座れる掘りごたつです。</p></div>
</div>
<div class="wrap"><ul class="zaseki">{rooms}</ul>
<p class="note">人数とご予算はご相談ください。</p></div></section>
<section class="sec paper" id="layout"><div class="wrap"><h2>店内の見取り図と、宴会の席の取り方</h2>
<p class="intro">個室の仕切りを外して、人数に合わせた一部屋にします。色の付いた卓と太い枠が、その人数で使う範囲です。</p>
<ul class="floor">{plans}</ul>
<h3 class="sub">人数とコースで見る、総額のめやす</h3>
<div class="tbl"><table class="sogaku"><thead><tr><th scope="col">人数</th><th scope="col">4,000円</th><th scope="col">5,000円</th><th scope="col">6,000円</th></tr></thead><tbody>{sogaku}</tbody></table></div>
<p class="note">お一人様4,000円・5,000円・6,000円のコースで計算した総額です。税込、飲み放題付き。{COURSE_NOTE}</p>
<p class="note">卓の並びは店内のとおりです。人数は着席のめやすで、前後の人数にも合わせます。ここにない人数も、お電話でご相談ください。</p></div></section>
{reviews(REVIEWS_ENKAI)}
<section class="sec" id="scene"><div class="wrap"><h2>こんな日に。</h2><div class="feat scene">{sc}</div>
<p class="more"><a class="btn" href="{url("course")}">コースを見る</a></p></div></section>
<section class="sec"><div class="wrap"><h2>ご予約から当日まで</h2><ol class="flow">{flow}</ol>
<p class="note">キャンセル料：{CANCEL}</p>
<p class="more"><a class="btn" href="{url("kanji")}">幹事様満足宣言（段取りと確認表、花束の手配）</a></p></div></section>
{reserve()}'''


KICON = {
 "hana": '<circle cx="17" cy="14" r="5"/><circle cx="31" cy="14" r="5"/><circle cx="24" cy="9" r="5"/><path d="M17 19l6 10M31 19l-6 10M24 14v15M16 28h16l-5 14h-6z"/>',
 "cake": '<rect x="10" y="24" width="28" height="14"/><path d="M10 30c4 3 6-3 9 0s6-3 9 0 6-3 10 0M24 24V15M6 38h36"/><circle cx="24" cy="11" r="2"/>',
 "heya": '<rect x="8" y="10" width="32" height="28"/><path d="M24 10v28" stroke-dasharray="3 3"/><rect x="12" y="20" width="8" height="8"/><rect x="28" y="20" width="8" height="8"/>',
 "yen": '<circle cx="24" cy="24" r="15"/><path d="M18 15l6 9 6-9M24 24v10M18 26h12M18 30h12"/>',
 "sho": '<rect x="13" y="8" width="22" height="32"/><path d="M18 16h12M18 22h12M18 28h8"/>',
 "hito": '<circle cx="17" cy="17" r="5"/><circle cx="31" cy="17" r="5"/><path d="M8 38c0-7 4-11 9-11s9 4 9 11M22 38c0-7 4-11 9-11s9 4 9 11"/>',
 "tel": '<rect x="16" y="6" width="16" height="36" rx="3"/><path d="M22 36h4"/>',
 "cal": '<rect x="8" y="12" width="32" height="28"/><path d="M8 20h32M16 8v7M32 8v7M18 30l4 4 8-8"/>',
 "saifu": '<rect x="8" y="14" width="32" height="22" rx="2"/><path d="M30 22h10v8H30a4 4 0 010-8z"/>',
}


KILL = {   # 段取りごとの挿し絵（線は墨、色は黄）
 "hito": '<rect x="18" y="16" width="124" height="88" rx="2"/><path d="M44 16v88M116 16v88" stroke-dasharray="4 4" stroke="#b9b09d"/><rect x="52" y="50" width="56" height="20" rx="2" fill="#d5a51a" stroke="none"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="6.5"/>' for x in (62, 80, 98) for y in (36, 84)) + '<circle cx="31" cy="60" r="5" stroke="#b9b09d"/><circle cx="129" cy="60" r="5" stroke="#b9b09d"/>',
 "yen": '<path d="M30 60h64v12a18 18 0 01-18 18H48a18 18 0 01-18-18z" fill="#fff"/><path d="M24 60h76M50 46c-5-7 5-9 0-16M66 46c-5-7 5-9 0-16M82 46c-5-7 5-9 0-16"/><circle cx="124" cy="48" r="20" fill="#d5a51a" stroke="none"/><path d="M116 38l8 11 8-11M124 49v13M116 52h16M116 57h16" stroke="#1c1a17"/><path d="M104 96h40" stroke="#b9b09d"/>',
 "tel": '<rect x="26" y="18" width="42" height="84" rx="7" fill="#fff"/><path d="M42 92h10"/><rect x="82" y="20" width="62" height="38" rx="9" fill="#d5a51a" stroke="none"/><path d="M92 58l-8 12 20-12" fill="#d5a51a" stroke="none"/><circle cx="101" cy="39" r="2.6" fill="#1c1a17" stroke="none"/><circle cx="113" cy="39" r="2.6" fill="#1c1a17" stroke="none"/><circle cx="125" cy="39" r="2.6" fill="#1c1a17" stroke="none"/><circle cx="112" cy="76" r="5"/><circle cx="124" cy="76" r="5"/><circle cx="118" cy="70" r="5"/><path d="M112 81l5 9M124 81l-5 9M112 90h12l-4 14h-4z"/>',
 "cal": '<rect x="22" y="26" width="70" height="66" rx="3" fill="#fff"/><path d="M22 44h70" /><rect x="22" y="26" width="70" height="18" rx="3" fill="#d5a51a" stroke="none"/><path d="M38 20v12M76 20v12M40 68l10 10 20-20"/><path d="M124 100c-14-18-20-27-20-37a20 20 0 0140 0c0 10-6 19-20 37z" fill="#fff"/><circle cx="124" cy="62" r="7" fill="#d5a51a" stroke="none"/>',
 "saifu": '<path d="M30 16h54v88l-9-7-9 7-9-7-9 7-9-7-9 7z" fill="#fff"/><path d="M42 34h30M42 46h30M42 58h18M42 76h30"/><rect x="96" y="46" width="48" height="32" rx="5" fill="#d5a51a" stroke="none"/><path d="M96 56h48" stroke="#1c1a17" stroke-width="5"/><path d="M104 68h12" stroke="#1c1a17"/>',
}


def kill(k):
    return f'<svg class="kil" viewBox="0 0 160 120" aria-hidden="true" fill="none" stroke="#1c1a17" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{KILL[k]}</svg>'


def kicon(k):
    return f'<svg class="kic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{KICON[k]}</svg>'


def kanji():
    help_ = "".join(f'<li>{kicon(ic)}<h3>{t}</h3><p>{sh}</p></li>' for ic, t, sh, _ in KANJI_HELP)
    seki = "".join(f'<tr><th scope="row">{n}</th><td>{d}</td></tr>' for n, _, _, d in FLOOR_PLANS)
    cs = "".join(f'<tr><th scope="row">{yen(c["price"])}円</th><td><b>{c["name"]}</b>（全{c["count"]}品）<br>{e(c["lead"])}</td></tr>' for c in COURSES)
    sogaku = "".join(f'<tr><th scope="row">{n}名様</th>' + "".join(f'<td class="num">{yen(n * p)}円</td>' for p in (4000, 5000, 6000)) + "</tr>" for n in (15, 30, 50, 70, 100))
    tell = "".join(f"<li>{x}</li>" for x in KANJI_TELL)
    check = "".join(f'<details{" open" if i == 0 else ""}><summary>{t}</summary><ul>' + "".join(f'<li><label><input type="checkbox"><span>{x}</span></label></li>' for x in xs) + "</ul></details>" for i, (t, xs) in enumerate(KANJI_CHECK))
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in KANJI_FAQ)
    jis = "".join(f'<li><p class="n"><b>{n}</b><small>{u}</small></p><p class="t">{t}</p></li>' for n, u, t in KANJI_JISSEKI)

    def dan(no, ic, h, pts, more_t, more):
        li = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in pts)
        return f'<section class="dan"><h3><b>{no}</b>{h}</h3><div class="dbody"><ul class="pt">{li}</ul>{kill(ic)}</div><details class="kuwa"><summary>{more_t}</summary><div>{more}</div></details></section>'

    d1 = dan("1", "hito", "人数を決める", [("だいたいで大丈夫", "部屋は店が作ります。"), ("15名様から230名様まで", "仕切りを外して、ひとつの部屋に。")], "人数ごとの席の取り方",
             f'<div class="tbl"><table class="hyo seki"><tbody>{seki}</tbody></table></div><p class="note">2名・4名・6名・10名・20名様の個室もあります。<a href="{url("banquet", "layout")}">店内の見取り図を見る</a></p>')
    d2 = dan("2", "yen", "予算を決める", [("飲み放題付きで3,500円から", "七つの価格から選べます。"), ("総額は、人数×価格", "追加が出るのは延長と単品だけ。")], "コースと総額の表",
             f'<div class="tbl"><table class="sogaku"><thead><tr><th scope="col">人数</th><th scope="col">4,000円</th><th scope="col">5,000円</th><th scope="col">6,000円</th></tr></thead><tbody>{sogaku}</tbody></table></div>'
             f'<p class="note">税込、飲み放題付き。12月26日から1月3日は、お一人様500円を加算します。全員がお酒を飲まない会は、料理だけ（1,000円引き）にもできます。</p>'
             f'<div class="tbl"><table class="hyo"><tbody>{cs}</tbody></table></div><p class="note">どの価格にも「鍋なし」と「鍋あり」があります。<a href="{url("course")}">献立を見る</a></p>')
    d3 = dan("3", "tel", "予約する", [("ネットでも、お電話でも", "ネット予約は24時間。部屋とコースは店がご提案します。"), ("花束とお祝いも、このときに", "予算と色を伝えるだけ。")], "予約で伝える七つと、キャンセル料",
             f'<ol class="tell">{tell}</ol><p class="note"><a href="{NET_URL}" target="_blank" rel="noopener">ネット予約</a>は24時間使えます。伝えたいことは、ご要望の欄にお書きください。お電話は{TEL}（16時〜24時、無休）。</p><p class="note">キャンセル料：{CANCEL}</p>')
    d4 = dan("4", "cal", "当日まで", [("人数が変わったら、早めにご連絡を", "席と料理を合わせ直します。"), ("場所は、天文館通電停から2分", "フォリス観光ビル天文館の3階です。")], "時間・たばこ・お子様・二次会",
             '<ul class="ten"><li><b>時間</b>　飲み放題は2時間30分。金・土・祝前日は2時間制。＋500円で30分延長できます。</li>'
             '<li><b>駐車場</b>　ありません。近くのコインパーキングをご案内ください。</li>'
             '<li><b>たばこ・お子様</b>　分煙で、全席が完全個室です。お子様用の椅子と食器があります。</li>'
             '<li><b>二次会</b>　金・土・祝前日の21時以降は、二次会プラン（2,500円・2名様から）があります。</li></ul>')
    d5 = dan("5", "saifu", "お会計", [("総額は、予約のときに決まります", "当日あわてません。"), ("請求書払いもご相談ください", "カード、交通系IC、QR決済も使えます。")], "支払い方法と領収書",
             f'<ul class="ten"><li><b>当日払い</b>　{PAY}</li><li><b>請求書払い</b>　会社のご利用で。ご予約のときにお知らせください。</li><li><b>領収書</b>　宛名と、分けて出すかどうかを、お会計の前にお伝えください。</li></ul>')
    return f'''<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ 幹事さまへ</p>
<h1 class="sengen"><span>幹事様</span><span>満足宣言</span></h1>
<p class="sengen-sub">幹事さま、あとは店にお任せください。</p>
<p>天文館で宴会の幹事を任されたら。人数、予算、予約、当日、お会計。五つの段取りを、南薩農場が一緒に進めます。</p>
</div></section>

<section class="sec jis" id="jisseki"><div class="wrap"><h2>宴会の実績</h2>
<ul class="jisseki">{jis}</ul></div></section>

<section class="sec paper" id="makaseru"><div class="wrap"><h2>店に任せられること</h2>
<ul class="omakase">{help_}</ul>
<p class="more btns"><a class="btn fill" href="{NET_URL}" target="_blank" rel="noopener">ネットで予約する</a><a class="btn" href="tel:{TEL_INTL}">電話で相談する</a></p></div></section>

<section class="sec" id="dandori"><div class="wrap"><h2>五つの段取り</h2>
<div class="dans">{d1}{d2}{d3}{d4}{d5}</div></div></section>

<section class="sec paper" id="kakunin"><div class="wrap"><h2>幹事さまの確認表</h2>
<p class="intro">済んだものに印を付けながらお使いください。</p>
<div class="chk">{check}</div></div></section>

<section class="sec" id="kanji-faq"><div class="wrap"><h2>よくいただくご質問</h2>
<div class="faq">{faq}</div>
<p class="more btns"><a class="btn" href="{url("banquet")}">個室と宴会のご案内</a><a class="btn" href="{url("course")}">コースを見る</a></p></div></section>
{reserve()}'''


def guide(lang):
    i = GL.index(lang)
    g = lambda k: e(G[k][i])
    keys = ["torisashi", "kibinago", "katsuo", "kakuni", "satsumaage", "shabu"]
    sig = "".join(f'<li><figure>{img(k, alt=n[i])}</figure><div><h3>{e(n[i])}</h3><p>{e(d[i])}</p></div></li>' for k, (n, d) in zip(keys, G["sig"]))
    summ = {"en": [c["en"][1] for c in COURSES], "zh-cn": G["course_zh"], "zh-tw": G["course_tw"], "ko": G["course_ko"]}[lang]
    rows = "".join(f'<tr><th scope="row">{c["en"][0]}<small lang="ja">{c["name"]}</small></th><td class="num">¥{yen(c["price"])}</td><td class="num">{c["count"]} {g("dishes")}</td><td>{e(s)}</td></tr>' for c, s in zip(COURSES, summ))
    info = "".join(f"<div><dt>{e(k[i])}</dt><dd>{e(v[i])}</dd></div>" for k, v in G["rows"])
    return f'''<section class="hero g"><div class="hero-in">
<figure class="hero-ph">{img("kamameshi", True, G["name"][i])}</figure>
<h1>{g("h1")}</h1>
<div class="hero-txt"><p>{g("lead")}</p>
<p class="btns"><a class="btn fill" href="tel:{TEL_INTL}">{g("call")} {TEL_INTL}</a><a class="btn" href="{MAP_URL}" target="_blank" rel="noopener">{g("map")}</a></p></div>
</div></section>
<section class="sec"><div class="wrap"><h2>{g("sig_h")}</h2><ul class="sig">{sig}</ul><p class="note">{g("sig_note")} {g("raw")}</p></div></section>
<section class="sec soil"><div class="wrap"><h2>{g("course_h")}</h2><p class="intro">{g("course_p")}</p>
<div class="tbl"><table><tbody>{rows}</tbody></table></div><p class="note">{g("course_note")}</p></div></section>
<section class="sec paper"><div class="wrap"><h2>{g("info_h")}</h2>
<div class="info"><dl>{info}</dl>
<div class="mapbox"><p class="hint">{g("taxi")}</p><p class="addr" lang="ja" data-addr>{ADDR}</p>
<p class="btns"><a class="btn" href="{MAP_URL}" target="_blank" rel="noopener">{g("map")}</a></p>
<p class="hint"><a href="/course/" lang="ja" hreflang="ja">{g("jp")}</a></p></div></div></div></section>'''


# ---------------------------------------------------------------- 読みもの
jdate = lambda d: "{}年{}月{}日".format(*(int(x) for x in d.split("-")))
inline = lambda t: re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", r'<a href="\2">\1</a>', e(t))


def post_list(posts):
    return '<ul class="posts">' + "".join(f'<li><a href="/blog/{p["slug"]}/"><figure>{img(p["img"])}</figure><div><time datetime="{p["date"]}">{jdate(p["date"])}</time><h3>{e(p["title"])}</h3><p>{e(p["lead"])}</p></div></a></li>' for p in posts) + "</ul>"


def hibi_list(items):
    return '<ul class="hibi">' + "".join(f'<li><a href="/blog/{p["slug"]}/"><time datetime="{p["date"]}">{jdate(p["date"])}</time><h3>{e(p["title"])}</h3><p>{e(p["lead"])}</p></a></li>' for p in items) + "</ul>"


def blog():
    return f"""<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ 南薩だより</p>
<h1>南薩だより</h1>
<p>鹿児島の料理と焼酎のこと、宴会の段取りのこと。店でよく聞かれることを、書いて残していきます。</p>
</div></section>
<section class="sec"><div class="wrap">{post_list(POSTS)}</div></section>
<section class="sec paper" id="hibi"><div class="wrap"><h2>日々のこと</h2>
<p class="hibi-lead">その日に出た料理や、お迎えした人数のこと。店の毎日を、ひとつずつ書いています。</p>
{hibi_list(DIARY)}</div></section>
{reserve()}"""


def article(page):
    p = POST[page]
    out = []
    for b in p["body"]:
        k = b[0]
        if k == "h2": out.append(f"<h2>{e(b[1])}</h2>")
        elif k == "p": out.append(f"<p>{inline(b[1])}</p>")
        elif k == "ul": out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + "</ul>")
        elif k == "dl": out.append('<dl class="pdl">' + "".join(f'<div><dt>{e(n)}<span class="num">{e(v)}</span></dt><dd>{inline(d)}</dd></div>' for n, v, d in b[1]) + "</dl>")
        elif k == "img": out.append(f'<figure class="pfig">{img(b[1], alt=b[2])}<figcaption>{e(b[2])}</figcaption></figure>')
    hibi = "src" in p
    pts = "" if hibi else '<ul class="points">' + "".join(f"<li>{e(x)}</li>" for x in p["points"]) + "</ul>"
    src = ""
    others = [q for q in DIARY if q is not p][:3] if hibi else [q for q in POSTS if q is not p][:2]
    return f"""<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ <a href="/blog/">南薩だより</a></p>
<h1 class="ptitle">{e(p["title"])}</h1>
<p><time datetime="{p["date"]}">{jdate(p["date"])}</time>　{FULL}</p>
</div></section>
<article class="sec post"><div class="wrap">
<figure class="phero">{img(p["img"], True)}</figure>
<div class="pbody">
<p class="plead">{e(p["lead"])}</p>
{pts}
{"".join(out)}
{src}
<p class="psign">{FULL}<br>〒{ZIP} {ADDR}／<a href="tel:{TEL_INTL}">{TEL}</a>／16:00〜24:00・無休</p>
</div></div></article>
<section class="sec paper"><div class="wrap"><h2>{"ほかの日" if hibi else "ほかの便り"}</h2>{(hibi_list(others) if others else '<p><a href="/blog/">南薩だよりの一覧へ</a></p>') if hibi else post_list(others)}</div></section>
{reserve()}"""


def render(page):
    return article(page) if page in POST else globals()[page]()


# ---------------------------------------------------------------- head
TITLE = {"top": "南薩農場 鹿児島天文館店｜天文館の全席完全個室居酒屋・鹿児島郷土料理と宴会コース",
         "course": "天文館の宴会コース・忘年会（飲み放題付き3,500円〜）｜南薩農場 鹿児島天文館店",
         "menu": "メニュー｜黒豚しゃぶしゃぶ・地鶏刺し・きびなご・焼酎｜南薩農場 鹿児島天文館店",
         "banquet": "天文館の個室宴会・接待・歓送迎会（2名〜最大230名）｜南薩農場 鹿児島天文館店",
         "kanji": "幹事様満足宣言｜天文館の宴会幹事さまへ、花束の手配から当日の段取りまで｜南薩農場 鹿児島天文館店"}
DESC = {"top": "鹿児島・天文館の全席完全個室居酒屋。黒豚、薩摩地鶏、枕崎のかつお、釜飯。飲み放題付きコースは3,500円から。掘りごたつ個室は2名様から、宴会は最大230名様まで。天文館通電停 徒歩2分、16時〜24時、無休。",
        "course": "南薩農場 鹿児島天文館店の宴会コース。飲み放題付きで3,500円・4,000円・4,500円・5,000円・6,000円・8,000円・10,000円。鍋なし・鍋ありの献立と、鹿児島三大名物堪能コースの内容。",
        "menu": "南薩農場 鹿児島天文館店の単品メニューと飲み物の価格（税込）。黒豚しゃぶしゃぶ2,178円、薩摩地鶏刺し・きびなご・黒豚の角煮は各1,078円。冬の釜飯、鹿児島の焼酎、飲み放題の内容も載せています。",
        "banquet": "天文館で宴会・忘年会・歓送迎会・接待に使える個室。掘りごたつ個室は2名・4名・6名・10名、つなげて最大230名様。貸切、請求書払い、キャンセル料のご案内。",
        "kanji": "天文館で忘年会・歓送迎会・同窓会の幹事を任された方へ。人数別の部屋（15〜230名）、コース別の総額、予約で伝える七つ、花束の手配、請求書払い、当日の段取りと確認表。南薩農場 鹿児島天文館店が幹事さまをお手伝いします。"}


TITLE["blog"] = "南薩だより｜南薩農場 鹿児島天文館店のブログ"
DESC["blog"] = "鹿児島の郷土料理の頼み方、焼酎の選び方、天文館での宴会の段取り。南薩農場 鹿児島天文館店が、店でよく聞かれることを書いたブログ「南薩だより」の一覧です。"
for _k, _p in POST.items():
    TITLE[_k], DESC[_k] = _p["title"] + "｜南薩農場 鹿児島天文館店", _p["desc"]


def restaurant(lang="ja"):
    return {"@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant",
            "name": FULL, "alternateName": [NAME, "南薩農場", G["name"][0], "Nansatsu Nojo"],
            "url": SITE_URL + "/", "telephone": TEL_INTL,
            "image": [SITE_URL + f"/assets/img/{k}.jpg" for k in ("kamameshi", "spread", "room")],
            "address": {"@type": "PostalAddress", "postalCode": ZIP, "addressCountry": "JP", "addressRegion": "鹿児島県", "addressLocality": "鹿児島市", "streetAddress": "東千石町1-26 フォリス観光ビル天文館3F"},
            "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}, "hasMap": MAP_URL,
            "servesCuisine": ["居酒屋", "鹿児島郷土料理", "黒豚しゃぶしゃぶ", "釜飯", "Izakaya", "Kagoshima regional cuisine"],
            "priceRange": "¥3,500〜¥10,000", "acceptsReservations": True, "currenciesAccepted": "JPY",
            "paymentAccepted": "Cash, Visa, Mastercard, JCB, American Express, Diners Club, Discover, UnionPay, Alipay, WeChat Pay, au PAY",
            "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "16:00", "closes": "24:00"}],
            "maximumAttendeeCapacity": 230, "acceptsReservations": NET_URL, "hasMenu": SITE_URL + "/menu/", "sameAs": SAME_AS,
            "description": DESC["top"],
            "keywords": "天文館 居酒屋, 天文館 完全個室, 天文館 個室, 鹿児島 郷土料理, 黒豚しゃぶしゃぶ, 地鶏刺し, きびなご, 忘年会, 歓送迎会, 接待, 宴会, 飲み放題",
            "areaServed": {"@type": "City", "name": "鹿児島市"},
            "containedInPlace": {"@type": "Place", "name": "フォリス観光ビル天文館"},
            "knowsLanguage": ["ja", "en"],
            "potentialAction": {"@type": "ReserveAction", "target": {"@type": "EntryPoint", "urlTemplate": "tel:" + TEL_INTL, "actionPlatform": "https://schema.org/MobileWebPlatform"},
                                "result": {"@type": "FoodEstablishmentReservation", "name": "ネット予約（24時間）・お電話（16:00〜24:00）"}},
            "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                               ("完全個室", "掘りごたつ", "貸切（最大230名）", "飲み放題", "英語併記メニュー", "お子様用の椅子・食器", "請求書払いの相談", "サプライズプレート")]}


def jsonld(page):
    out = [restaurant()]
    if page == "top":
        out.append({"@context": "https://schema.org", "@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/", "name": FULL,
                    "alternateName": "南薩農場", "inLanguage": "ja", "publisher": {"@id": SITE_URL + "/#restaurant"}})
    if page == "blog":
        out.append({"@context": "https://schema.org", "@type": "Blog", "@id": SITE_URL + "/blog/#blog", "name": "南薩だより", "url": SITE_URL + "/blog/", "inLanguage": "ja",
                    "publisher": {"@id": SITE_URL + "/#restaurant"},
                    "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE_URL + "/blog/" + p["slug"] + "/", "datePublished": p["date"]} for p in POSTS + DIARY]})
    if page in POST:
        p = POST[page]
        pub = {"@type": "Restaurant", "@id": SITE_URL + "/#restaurant", "name": FULL, "url": SITE_URL + "/"}
        out.insert(0, {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
                       "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "inLanguage": "ja",
                       "image": SITE_URL + "/assets/img/" + p["img"] + ".jpg", "mainEntityOfPage": SITE_URL + "/" + PATH[page],
                       "author": pub, "publisher": pub})
        out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "トップ", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": "南薩だより", "item": SITE_URL + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": SITE_URL + "/" + PATH[page]}]})
    elif page != "top":
        out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "トップ", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": dict(NAV)[page], "item": SITE_URL + "/" + PATH[page]}]})
    if page == "top":
        out.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    if page == "kanji":
        out.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in KANJI_FAQ]})
    if page == "course":
        items = [{"@type": "MenuItem", "name": f'{c["name"]}（飲み放題付き・全{c["count"]}品）', "description": c["lead"], "offers": {"@type": "Offer", "price": c["price"], "priceCurrency": "JPY"}} for c in COURSES]
        items.append({"@type": "MenuItem", "name": SANDAI["name"], "description": SANDAI["lead"], "offers": {"@type": "Offer", "price": SANDAI["price"], "priceCurrency": "JPY"}})
        out.append({"@context": "https://schema.org", "@type": "Menu", "name": "宴会コース", "url": SITE_URL + "/course/", "inLanguage": "ja", "hasMenuSection": [{"@type": "MenuSection", "name": "飲み放題付きコース", "hasMenuItem": items}]})
    if page == "menu":
        secs = [{"@type": "MenuSection", "name": t, "hasMenuItem": [{"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": int(p.replace(",", "")), "priceCurrency": "JPY"}} for n, p in items]} for t, _, items, _ in FOOD]
        secs += [{"@type": "MenuSection", "name": t, "hasMenuItem": [{"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": int(p.replace(",", "")), "priceCurrency": "JPY"}} for n, p in items]} for t, items, _ in DRINK]
        out.append({"@context": "https://schema.org", "@type": "Menu", "name": "単品メニューと飲み物", "url": SITE_URL + "/menu/", "inLanguage": "ja", "hasMenuSection": secs})
    return "\n".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in out)


PRELOAD = "".join(f'<link rel="preload" href="/assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in ("mincho", "gothic"))


def document(page, lang="ja"):
    if lang == "ja":
        title, desc, canon, body, ld = TITLE[page], DESC[page], SITE_URL + "/" + PATH[page], render(page), jsonld(page)
    else:
        i = GL.index(lang)
        title, desc, canon, body = G["title"][i], G["desc"][i], f"{SITE_URL}/{lang}/", guide(lang)
        ld = '<script type="application/ld+json">' + json.dumps(restaurant(), ensure_ascii=False) + "</script>"
    alts = ""
    if page == "top":
        alts = f'<link rel="alternate" hreflang="ja" href="{SITE_URL}/">' + "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{SITE_URL}/{l}/">' for l in GL) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/en/">'
    return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="{"article" if page in POST else "restaurant"}">
<meta property="og:site_name" content="{FULL}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/assets/img/{POST[page]["img"] if page in POST else "og"}.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1c1a17">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
{PRELOAD if lang == "ja" or lang == "en" else ""}<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.classList.add("js")</script>
{ld}
</head>
<body class="p-{"post" if page in POST else page}">
{header(page, lang)}
<main id="main">
{body}
</main>
{footer(lang)}
<script src="/assets/site.js" defer></script>
</body>
</html>
'''


import datetime
TODAY = datetime.date.today().isoformat()


def llms():
    """AI向けの案内（llms.txt）。店の事実を、短い文と一覧でまとめる。"""
    L = [f"# {FULL}", "", f"> {DESC['top']}", "",
         "## 基本情報", f"- 店名：{FULL}（略して「{NAME}」「南薩農場」）", f"- 住所：〒{ZIP} {ADDR}（鹿児島市電「天文館通」電停から徒歩2分）", f"- 電話：{TEL}（ご予約はネットでもお電話でも。電話の受付は16:00〜24:00）",
         "- 営業時間：16:00〜24:00（料理ラストオーダー23:00、ドリンク23:30）、定休日なし", "- 席：全230席、全席が掘りごたつの完全個室。2名・4名・6名・10名用があり、仕切りを外して最大230名まで",
         "- 料理：鹿児島の郷土料理（黒豚しゃぶしゃぶ、薩摩地鶏の刺身、きびなご、枕崎のかつおのたたき、さつま揚げ、釜飯）と焼酎", "",
         "## 使い方ごとの案内"] + [f"- {n}（{k}）：{d}" for n, k, d, *_ in SCENES] + ["",
         "## 冬のコース（飲み放題付き・税込・お一人様。どの価格にも鍋なしと鍋ありがあります）"] + [f"- {c['price']:,}円　{c['name']}（全{c['count']}品）：{c['lead']}" for c in COURSES] + [
         f"- {SANDAI['price']:,}円　{SANDAI['name']}（全{SANDAI['count']}品）：{SANDAI['lead']}", "",
         "## ページ"] + [f"- [{t}]({SITE_URL}/{PATH[p]})" for p, t in NAV] + [f"- [{p['title']}]({SITE_URL}/blog/{p['slug']}/)：{p['lead']}" for p in POSTS] + [f"- [{p['title']}]({SITE_URL}/blog/{p['slug']}/)：{p['lead']}" for p in DIARY[:30]] + [
         f"- [English]({SITE_URL}/en/) / [简体中文]({SITE_URL}/zh-cn/) / [繁體中文]({SITE_URL}/zh-tw/) / [한국어]({SITE_URL}/ko/)", "",
         "## 宴会の実績"] + [f"- {n}{u}：{t}" for n, u, t in KANJI_JISSEKI] + ["", "## 幹事さまに店が引き受けること"] + [f"- {t}：{d}" for _, t, _, d in KANJI_HELP] + [f"- くわしくは：{SITE_URL}/kanji/", "", "## 宴会の人数と席の取り方"] + [f"- {n}：{d}" for n, _, _, d in FLOOR_PLANS] + [f"- 見取り図：{SITE_URL}/banquet/#layout", "", "## よくあるご質問"] + [f"- {q} {a}" for q, a in FAQ] + ["", f"更新日：{TODAY}", ""]
    return "\n".join(L)


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "assets", "img"))
    from PIL import Image
    for k in IMGS + ["og"]:
        shutil.copy(os.path.join(ROOT, "img", f"{k}.jpg"), os.path.join(OUT, "assets", "img", f"{k}.jpg"))
        if k != "og":
            im = Image.open(os.path.join(ROOT, "img", f"{k}.jpg")).convert("RGB")
            im.save(os.path.join(OUT, "assets", "img", f"{k}.webp"), "WEBP", quality=80, method=6)
            sm = im.copy(); sm.thumbnail((640, 640)); sm.save(os.path.join(OUT, "assets", "img", f"{k}-640.webp"), "WEBP", quality=78, method=6)
    for f in ("site.css", "site.js", "favicon.svg"):
        shutil.copy(os.path.join(ROOT, f), os.path.join(OUT, "assets", f))
    shutil.copytree(os.path.join(ROOT, "fonts"), os.path.join(OUT, "assets", "fonts"))
    shutil.copytree(os.path.join(ROOT, "media"), os.path.join(OUT, "assets", "media"), dirs_exist_ok=True)
    pages = [("ja", p) for p in PATH] + [(l, "top") for l in GL]
    urls = []
    for lang, page in pages:
        d = os.path.join(OUT, PATH[page] if lang == "ja" else lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(document(page, lang))
        urls.append(SITE_URL + "/" + (PATH[page] if lang == "ja" else lang + "/"))
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms())
    for name, body in VERIFY.items():   # 検索エンジンの所有確認ファイル（消すと確認が外れる）
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(body)
    return pages


def preview(pages):
    """確認用の1ファイル。全ページを内蔵し、リンクで切り替える。"""
    css = open(os.path.join(ROOT, "site.css"), encoding="utf-8").read()
    js = open(os.path.join(ROOT, "site.js"), encoding="utf-8").read()
    views, hrefs = [], {}
    for lang, page in pages:
        vid = page if lang == "ja" else lang
        hrefs["/" + (PATH[page] if lang == "ja" else lang + "/")] = vid
        views.append(f'<div class="view p-{page}" id="v-{vid}" lang="{HTML_LANG[lang]}" hidden>{header(page, lang)}<main>{render(page) if lang == "ja" else guide(lang)}</main>{footer(lang)}</div>')
    doc = "".join(views)
    for fn in os.listdir(os.path.join(ROOT, "fonts")):
        b = base64.b64encode(open(os.path.join(ROOT, "fonts", fn), "rb").read()).decode()
        css = css.replace(f"url(/assets/fonts/{fn})", f"url(data:font/woff2;base64,{b})")
    from PIL import Image
    import io
    imgs = {}
    for k in IMGS:
        im = Image.open(os.path.join(ROOT, "img", f"{k}.jpg")); im.thumbnail((640, 640))
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=66)
        imgs[k] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
        doc = doc.replace(f'src="/assets/img/{k}.jpg"', f'data-i="{k}"')
    doc = re.sub(r' srcset="[^"]*" sizes="[^"]*"', "", doc).replace(' loading="lazy"', "")
    js = "window.NS_IMG=" + json.dumps(imgs) + ";document.querySelectorAll('img[data-i]').forEach(function(i){i.src=NS_IMG[i.dataset.i]});" + js
    def sub(m):
        path, anchor = m.group(1), m.group(2) or ""
        return f'href="#{hrefs[path]}" data-view="{hrefs[path]}" data-anchor="{anchor[1:]}"' if path in hrefs else m.group(0)
    doc = re.sub(r'href="(/[a-z\-/]*)(#[a-z0-9]+)?"', sub, doc)
    nav = "document.addEventListener('click',function(ev){var a=ev.target.closest('a[data-view]');if(!a)return;ev.preventDefault();show(a.dataset.view,a.dataset.anchor)});function show(v,an){document.querySelectorAll('.view').forEach(function(x){x.hidden=x.id!=='v-'+v});var el=an&&document.querySelector('#v-'+v+' #'+an);if(el)el.scrollIntoView();else scrollTo(0,0);try{history.replaceState(null,'','#'+v)}catch(e){}}show(document.getElementById('v-'+(location.hash||'#top').slice(1))?location.hash.slice(1):'top');"
    with open(os.path.join(ROOT, "..", "..", "preview-nansatsu.html"), "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>南薩農場 鹿児島天文館店 サイト案</title>{FONTS}<style>{css}</style></head><body><script>document.documentElement.classList.add("js")</script>{doc}<script>{js}</script><script>{nav}</script></body></html>')


def mkfonts(src):
    """使っている文字だけを切り出した書体を fonts/ に作る。文言を大きく変えたら作り直す。
    python3 build.py --fonts <ttfのあるフォルダ>"""
    import subprocess, glob
    chars = set()
    for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        if any(f"{os.sep}{l}{os.sep}" in f for l in ("zh-cn", "zh-tw", "ko")):
            continue    # 中国語・韓国語のページは、その言語の書体で表示する（日本語の字形を混ぜない）
        chars |= set(re.sub(r"<script.*?</script>|<[^>]+>", "", open(f, encoding="utf-8").read(), flags=re.S))
    chars |= set("0123456789,.-+〜～円名様品税込")
    txt = os.path.join(ROOT, "fonts", "_chars.txt")
    os.makedirs(os.path.join(ROOT, "fonts"), exist_ok=True)
    open(txt, "w", encoding="utf-8").write("".join(sorted(c for c in chars if c >= " ")))
    for ttf, out in (("ShipporiMinchoB1-Regular.ttf", "mincho.woff2"),
                     ("ZenKakuGothicNew-Regular.ttf", "gothic.woff2"), ("ZenKakuGothicNew-Bold.ttf", "gothic-b.woff2")):
        subprocess.run(["pyftsubset", os.path.join(src, ttf), f"--text-file={txt}", "--flavor=woff2", "--layout-features=*",
                        f"--output-file={os.path.join(ROOT, 'fonts', out)}"], check=True)
    os.remove(txt)


if __name__ == "__main__":
    if "--fonts" in sys.argv:
        os.makedirs(os.path.join(ROOT, "fonts"), exist_ok=True)
        open(os.path.join(ROOT, "fonts", ".keep"), "w").close()
        build(); mkfonts(sys.argv[sys.argv.index("--fonts") + 1]); os.remove(os.path.join(ROOT, "fonts", ".keep"))
    pages = build()
    if "--preview" in sys.argv:
        preview(pages)
    print(len(pages), "pages")
