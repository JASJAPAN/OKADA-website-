import re
# -*- coding: utf-8 -*-
"""定額個室居酒屋 ここまで西郷 サイトのビルド。
  python3 build.py              → dist/saigo/  公開用
  python3 build.py --preview    → あわせて preview-saigo.html（確認用の1ファイル）も作る
  python3 build.py --fonts DIR  → 使っている文字だけの書体を fonts/ に作り直す（文言を大きく変えたとき）
ページ：トップ／定額のしくみ／メニュー／個室・宴会／ここまで通信（ブログ）／English"""
import base64, datetime, html, io, json, os, re, shutil, sys
from content import *
from blog import POSTS
try:
    from diary import DIARY as _DIARY_ALL
except ImportError:
    _DIARY_ALL = []
_JST_TODAY = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)).date().isoformat()
DIARY = [p for p in _DIARY_ALL if p["date"] <= _JST_TODAY]

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "..", "dist", STORE_ID)
PATH = {"top": "", "system": "system/", "menu": "menu/", "room": "room/", "nijikai": "nijikai/", "blog": "blog/", "en": "en/", "zh-cn": "zh-cn/", "zh-tw": "zh-tw/", "ko": "ko/"}
PATH.update({"b-" + p["slug"]: "blog/" + p["slug"] + "/" for p in POSTS + DIARY})
POST = {"b-" + p["slug"]: p for p in POSTS + DIARY}
NAV = [("top", "トップ"), ("system", "定額のしくみ"), ("menu", "メニュー"), ("room", "個室・宴会"), ("nijikai", "二次会"), ("blog", "ここまで通信")]
TODAY = _JST_TODAY
e = lambda s: html.escape(str(s), quote=True)

from PIL import Image
SIZE = {f[:-4]: Image.open(os.path.join(ROOT, "img", f)).size for f in os.listdir(os.path.join(ROOT, "img")) if f.endswith(".jpg")}
IMGS = sorted(k for k in SIZE if k != "og")
ALT = {"hero": "唐揚げ、もも焼き、焼きそば、たまご焼きなどが並ぶテーブル", "spread": "ピザ、ナポリタン、カレー、サラダなど30皿近い料理", "karaage": "自慢の唐揚げ",
       "momoyaki": "鉄板で焼くもも焼き", "gyoza": "揚げ餃子とハニーマスタード", "napolitan": "鉄板ナポリタン", "french": "フレンチトースト",
       "room": "ソファ席の個室", "room-sofa": "クッションの並ぶソファ席の個室", "room-long": "長いテーブルの個室",
       "room-candle": "テーブルとワイングラス", "glass": "ワイングラスの並ぶテーブル"}


def yen(n):
    return f"{int(str(n).replace(',', '')):,}"


def zei(p):
    """税込の価格を「税抜 円（税込 円）」にする。単品と飲み物に使う（コースは税込のまま）。"""
    n = int(str(p).replace(",", ""))
    nuki = round(n / 1.1)
    if int(nuki * 1.1 + 0.5) != n:
        return f"{n:,}円"
    return f'{nuki:,}円<small class="zk">（税込{n:,}円）</small>'


def img(k, eager=False, alt=None, sizes="(min-width:900px) 50vw, 100vw"):
    w, h = SIZE[k]
    return (f'<img src="/assets/img/{k}.jpg" srcset="/assets/img/{k}-640.webp 640w, /assets/img/{k}.webp {w}w" sizes="{sizes}" '
            f'alt="{e(alt or ALT.get(k, ""))}" width="{w}" height="{h}"{" fetchpriority=high" if eager else " loading=lazy"} decoding="async">')


def url(page, anchor=""):
    return "/" + PATH[page] + (f"#{anchor}" if anchor else "")


def inline(t):
    t = e(t)
    return re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", r'<a href="\2">\1</a>', t)


def jdate(d):
    y, m, dd = d.split("-")
    return f"{int(y)}年{int(m)}月{int(dd)}日"


# ---------------------------------------------------------------- 部品
LOGO = '<span class="logo"><span class="logo-k">ここまで</span><span class="logo-s">西郷</span></span>'


def header(page):
    cur = page if page in dict(NAV) else ("blog" if page in POST else page)
    nav = "".join(f'<a href="{url(p)}"{" aria-current=page" if p == cur else ""}>{t}</a>' for p, t in NAV)
    return f'''<a class="skip" href="#main">本文へ</a>
<header class="hd"><div class="wrap">
<a class="brand" href="{"/" + page + "/" if page in GL else "/"}" aria-label="{FULL} トップ">{LOGO}<small>定額個室居酒屋・天文館</small></a>
{"" if page in GL else f'<nav class="nav" aria-label="メインメニュー">{nav}</nav>'}
<a class="hd-ig" href="{INSTAGRAM or TAG_URL}" target="_blank" rel="noopener{" me" if INSTAGRAM else ""}" aria-label="Instagram"><img src="/assets/media/ig.png" alt="" width="24" height="24"></a><a class="hd-lang" href="#langs" aria-label="Language">{"Language" if page not in GL else "日本語"}</a><a class="hd-rsv" href="{NET_URL}" target="_blank" rel="noopener">{e(G["rsv"][GL.index(page)]) if page in GL else "予約"}</a>
</div></header>'''


MEDIA_ICON = {"ホットペッパーグルメ": "hp", "ぐるなび": "gn", "ヒトサラ": "hs", "Instagram": "ig"}


def footer(page=None):
    gi = GL.index(page) if page in GL else None
    links = "".join(f'<a href="{url(p)}">{t}</a>' for p, t in NAV) + f'<a href="{url("top", "access")}">アクセス</a>'
    langs = "".join(f'<a href="{"/" if l == "ja" else "/" + l + "/"}" lang="{HTML_LANG[l]}" hreflang="{HTML_LANG[l]}">{GLABEL[l]}</a>' for l in ["ja"] + GL)
    media = "".join(f'<a href="{u}" target="_blank" rel="noopener me"><img src="/assets/media/{MEDIA_ICON[n]}.png" alt="" width="28" height="28" loading="lazy"><span>{n}</span></a>' for n, u in MEDIA) + f'<a href="{MAP_URL}" target="_blank" rel="noopener">Googleマップ</a>'
    return f'''<footer class="ft"><div class="wrap">
<p class="ft-logo">{LOGO}</p>
<p class="ft-copy">{"ここから先は、西郷どんのおごり。" if gi is None else e(G["h1"][gi])}</p>
<p>{FULL}<br>〒{ZIP} {ADDR if gi is None else e(G["rows"][1][1][gi])}<br><a href="tel:{TEL_INTL}">{TEL}</a>　{HOURS + "　" + CLOSED if gi is None else e(G["rows"][0][1][gi])}</p>
{"" if gi is not None else f'<p class="ft-links">{links}</p>'}
<p class="ft-langs" id="langs" aria-label="Language">{langs}</p>
<p class="ft-media"><span>{"同じ店の掲載ページ" if gi is None else e(G["also"][gi])}</span>{media}</p>
{f'<p class="ft-note">{e(G["foot"][gi])}</p>' if gi is not None else ""}<p class="ft-note"{" hidden" if gi is not None else ""}>料理写真はイメージです。内容と価格は変わることがあります。単品は税抜（税込）、コースは税込で表示しています。20歳未満の方はご入店いただけません。<br>最終更新日：<time datetime="{TODAY}">{jdate(TODAY)}</time></p>
</div></footer>
<nav class="bar{" bar-g" if gi is not None else ""}" aria-label="予約"><a href="tel:{TEL_INTL}">{e(G["call"][gi]) + " " + e(G["jponly"][gi]) if gi is not None else "電話する"}</a><a class="go" href="{NET_URL}" target="_blank" rel="noopener">{e(G["book"][gi]) + " " + e(G["jpsite"][gi]) if gi is not None else "ネットで予約（24時間）"}</a></nav>'''


def receipt(items, title="", big=False, anim=False):
    """会計の例。合計が上限を超えたら、上限で止める。"""
    total = sum(p for _, p in items)
    over = total > CAP
    rows = "".join(f'<li><span>{e(n)}</span><b>{p:,}</b></li>' for n, p in items)
    pay = CAP if over else total
    return f'''<figure class="rc{" rc-big" if big else ""}{" rc-anim" if anim else ""}{" rc-over" if over else ""}">
<div class="rc-paper">{f'<p class="rc-t">{e(title)}</p>' if title else ""}
<p class="rc-h">お会計 <small>（税抜・お一人様）</small></p>
<ul class="rc-l">{rows}</ul>
<p class="rc-sum"><span>合計</span><b>{total:,}<small>円</small></b></p>
{f'<p class="rc-stamp" aria-hidden="true"><span>ここまで</span></p>' if over else ""}
<p class="rc-pay"><span>お支払い</span><b>{pay:,}<small>円</small></b></p><p class="rc-in">税込{round(pay * 1.1):,}円</p>
{f'<p class="rc-save">{total - CAP:,}円分は、西郷どんのおごり。</p>' if over else '<p class="rc-save rc-under">上限より少ないので、食べた分だけ。</p>'}
</div></figure>'''


def long_receipt(lang=None):
    n, rows = LONG
    tr = G["rc"][GL.index(lang)] if lang else None
    sub = lambda ja, k: f'{ja}<i class="rc-tr">{e(tr[k])}</i>' if tr else ja
    total = sum(u * q for _, u, q in rows); cap = CAP * n
    li = "".join(f'<li><span>{e(nm)}{f" ×{q}" if q > 1 else ""}</span><b>{u * q:,}</b></li>' for nm, u, q in rows)
    return f'''<figure class="rc rc-big rc-long rc-anim rc-over"><div class="rc-paper">
<p class="rc-t">ここまで西郷　天文館</p>
<p class="rc-h">お会計 <small>（税抜・{n}名様）</small></p>
<ul class="rc-l">{li}</ul>
<p class="rc-sum"><span>{sub("合計", 0)}</span><b>{total:,}<small>円</small></b></p>
<p class="rc-stamp" aria-hidden="true"><span>ここまで</span></p>
<p class="rc-pay"><span>{sub("お支払い", 1)}<small>（3,500円×{n}名様）</small></span><b>{cap:,}<small>円</small></b></p><p class="rc-in">税込{round(cap * 1.1):,}円</p>
{f'<p class="rc-save" lang="{HTML_LANG[lang]}">¥{total - cap:,} {e(tr[2])}</p>' if tr else f'<p class="rc-save">{total - cap:,}円分は、西郷どんのおごり。</p><p class="rc-split">4人で割り勘なら、1人3,500円<span class="nw">（税込3,850円）</span>。</p>'}
</div>{"" if lang else '<figcaption class="rc-cap">この長いレシート、撮って <b>#ここまで西郷</b> で載せてください。</figcaption>'}</figure>'''


def reserve():
    return f'''<section class="rsv" id="reserve"><div class="wrap">
<div><p class="eyebrow">ご予約</p><h2>今夜の上限は、<span class="num">3,500</span>円<small>（税込3,850円）</small>。</h2>
<p>席だけのご予約は1名様から、予約料0円。宴会、貸切、誕生日のプレートもご相談ください。</p><p class="rsv-end">ここから先は、西郷どんのおごり。</p></div>
<div class="rsv-box">
<a class="btn btn-main" href="{NET_URL}" target="_blank" rel="noopener">ネットで予約する<small>24時間受付・ホットペッパーグルメ</small></a>
<a class="btn btn-tel" href="tel:{TEL_INTL}">電話で予約する<small>{TEL}（16:00〜24:00）</small></a>
<p class="small">20歳未満の方は、同伴でもご入店いただけません。<br>キャンセル料：{CANCEL}</p></div>
</div></section>'''


PAGE_FAQ = {'system': ('定額制の居酒屋とは', '定額と食べ飲み放題', '食べ飲み放題とは', 'お会計に上限', 'お会計の上限', 'お通し', '幹事', '二次会', '20歳', 'キャンセル'), 'room': ('個室はありますか', '宴会は何名', '幹事', '誕生日', '二次会', 'たばこ', 'キャンセル'), 'nijikai': ('二次会に使えますか', '安い居酒屋はどこ', '二次会は何名', '何時まで', 'どこにありますか')}


def fq(*keys):
    """FAQ を質問の言葉で選ぶ（並べ替えても壊れないように）。"""
    return [next(x for x in FAQ if k in x[0]) for k in keys]


def faq_html(items, show=None):
    d = lambda xs: "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in xs)
    if show and len(items) > show:
        return f'<div class="faq">{d(items[:show])}<details class="faq-more"><summary>質問をもっと見る（{len(items) - show}件）</summary><div class="faq">{d(items[show:])}</div></details></div>'
    return '<div class="faq">' + d(items) + "</div>"


def info_table():
    rows = [("店名", FULL), ("住所", f"〒{ZIP} {ADDR}"), ("行き方", "鹿児島市電「天文館通」電停から徒歩2分。センテラス天文館の裏の通り"),
            ("電話", f'<a href="tel:{TEL_INTL}">{TEL}</a>'), ("営業時間", HOURS), ("定休日", CLOSED),
            ("お会計", "お一人様3,500円（税込3,850円）まで。お通し代なし"), ("席", f"{SEATS}席。個室は2名様から、仕切りで最大50名様まで"),
            ("貸切", "平日20名様から、週末30名様から"), ("たばこ", "全席喫煙可（禁煙席なし）"),
            ("お支払い", "クレジットカード、電子マネー、QRコード決済（PayPayなど）"), ("駐車場", "なし（近くのコインパーキングをご利用ください）"),
            ("ご入店", "20歳以上の方（同伴の方がいても20歳未満はご入店いただけません）")]
    return '<dl class="info">' + "".join(f"<div><dt>{k}</dt><dd>{v if k in ('電話',) else e(v)}</dd></div>" for k, v in rows) + "</dl>"


# ---------------------------------------------------------------- トップ
def cap_chart(lang=None):
    """定額のグラフ：横＝頼んだ金額、縦＝お支払い。3,500円で線が平らになる。"""
    W, H, L, T, R, Bm = 560, 400, 58, 40, 26, 62
    mx = 8000
    X = lambda v: L + (W - L - R) * v / mx
    Y = lambda v: H - Bm - (H - Bm - T) * v / mx
    t = {None: ("頼んだ金額（お一人様・税抜）", "お支払い", "ふつうの居酒屋", "ここまで西郷", "ここから先は、西郷どんのおごり。", "円", "おごり", "ここまで"),
         "en": ("What you order (per person, before tax)", "You pay", "Usual izakaya", "Kokomade Saigo", "Beyond ¥3,500, it's on the house.", "", "on us", "CAP"),
         "ko": ("주문 금액(1인·세전)", "결제", "일반 이자카야", "고코마데 사이고", "3,500엔부터는 가게가 쏩니다.", "엔", "무료", "상한"),
         "zh-cn": ("点单金额（每位·税前）", "实付", "一般居酒屋", "到此为止 西乡", "超过3,500日元的部分，由本店请客。", "日元", "请客", "封顶"),
         "zh-tw": ("點單金額（每位·稅前）", "實付", "一般居酒屋", "到此為止 西鄉", "超過3,500日圓的部分，由本店請客。", "日圓", "請客", "封頂")}[lang]
    u = t[5] or ""
    ticks = (0, 2000, 4000, 6000, 8000)
    grid = "".join(f'<line x1="{L}" y1="{Y(v):.0f}" x2="{W-R}" y2="{Y(v):.0f}" class="cc-g"/><text x="{L-10}" y="{Y(v)+5:.0f}" class="cc-t" text-anchor="end">{v:,}</text>' for v in ticks)
    xt = "".join(f'<text x="{X(v):.0f}" y="{H-Bm+24}" class="cc-t" text-anchor="middle">{v:,}</text>' for v in ticks)
    defs = ('<defs><linearGradient id="ccA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8a34a" stop-opacity=".45"/><stop offset="1" stop-color="#d8a34a" stop-opacity="0"/></linearGradient>'
            '<linearGradient id="ccL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9c47a"/><stop offset=".45" stop-color="#d8a34a"/><stop offset="1" stop-color="#e05a3a"/></linearGradient>'
            '<pattern id="ccH" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="9" stroke="#e05a3a" stroke-opacity=".35" stroke-width="3"/></pattern>'
            '<filter id="ccG" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
    area = f'<polygon points="{X(0)},{Y(0)} {X(CAP):.0f},{Y(CAP):.0f} {X(mx):.0f},{Y(CAP):.0f} {X(mx):.0f},{Y(0):.0f}" fill="url(#ccA)" class="cc-ar"/>'
    gap = f'<polygon points="{X(CAP):.0f},{Y(CAP):.0f} {X(mx):.0f},{Y(CAP):.0f} {X(mx):.0f},{Y(mx):.0f}" fill="url(#ccH)" class="cc-s"/>'
    usual = f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(mx):.0f}" y2="{Y(mx):.0f}" class="cc-u"/>'
    ours = f'<polyline points="{X(0)},{Y(0)} {X(CAP):.0f},{Y(CAP):.0f} {X(mx):.0f},{Y(CAP):.0f}" class="cc-o" stroke="url(#ccL)" filter="url(#ccG)" pathLength="1"/>'
    kx, ky = X(CAP), Y(CAP)
    stamp = (f'<g class="cc-st" transform="translate({kx-62:.0f},{ky-70:.0f}) rotate(-12)"><circle r="34" class="cc-stc"/><circle r="28" class="cc-stc2"/>'
             f'<text y="-4" text-anchor="middle" class="cc-stt">{t[7]}</text><text y="16" text-anchor="middle" class="cc-stn">3,500{u}</text></g>')
    dot = f'<circle cx="{kx:.0f}" cy="{ky:.0f}" r="12" class="cc-dp"/><circle cx="{kx:.0f}" cy="{ky:.0f}" r="6" class="cc-d"/>'
    lab = (f'<text x="{X(6300):.0f}" y="{Y(6300)-12:.0f}" class="cc-lu" text-anchor="end">{t[2]}</text>'
           f'<text x="{X(mx)-4:.0f}" y="{Y(CAP)+26:.0f}" class="cc-lo" text-anchor="end">{t[3]}</text>'
           f'<text x="{X(7050):.0f}" y="{Y(5300):.0f}" class="cc-og" text-anchor="middle">{t[6]}</text>')
    axes = f'<text x="{(L+W-R)/2:.0f}" y="{H-12}" class="cc-a" text-anchor="middle">{t[0]}</text><text x="8" y="22" class="cc-a">{t[1]}（{u or "¥"}）</text>'
    return (f'<figure class="cchart"><figcaption class="cc-cap">{t[4]}</figcaption><svg viewBox="0 0 {W} {H}" role="img" aria-label="{t[1]}は3,500{u}で止まる">'
            f'{defs}{grid}{xt}{area}{gap}{usual}{ours}{lab}{dot}{stamp}{axes}</svg></figure>')


def cap_strip():
    """金額別の3つの例（ひとり分・税抜）。食べ放題との違いを一目で。"""
    rows = [(2000, "軽く飲んだ日"), (3500, "ちょうど上限"), (8000, "たくさん頼んだ日")]
    li = "".join(f'<li><span class="cs-k">{k}</span><span class="cs-a">{a:,}円分</span><span class="cs-to">→</span><b class="cs-p">{min(a, CAP):,}円</b></li>' for a, k in rows)
    return f'<div class="cstrip"><p class="cs-h">ひとり分のお会計（税抜）</p><ul>{li}</ul><p class="small">少ない日は少なく。多い日も3,500円（税込3,850円）で止まります。</p></div>'


GUIDE_JA = '<p class="cguide"><b>どれにする？</b><span>軽く飲む日 → <a href="/system/">定額</a>（席だけ予約）</span><span>2時間がっつり → 食べ飲み放題</span><span>2軒目 → <a href="/nijikai/">二次会</a> 2,500円</span></p>'


def ranking():
    first = RANKING[0]
    rest = "".join(f'<li><span class="rk">{i}</span><div><h3>{e(n)}</h3><p>{e(d)}</p></div></li>' for i, (n, d, _) in enumerate(RANKING[1:], 2))
    return f'''<div class="rank">
<figure class="rank-1">{img(first[2], sizes="(min-width:900px) 45vw, 100vw", alt="人気1位の焼鳥（オリジナル）。鉄板で焼き上げる")}<figcaption><span class="rk rk-1">1</span><h3>{e(first[0])}</h3><p>{e(first[1])}</p></figcaption></figure>
<ol class="rank-l">{rest}</ol>
</div>'''


def top():
    big = EXAMPLES[2]
    scenes = "".join(f'<li><h3>{e(n)}</h3><p>{e(d)}</p></li>' for n, d in SCENES)
    courses = "".join(f'''<li><p class="badge">{e(c["badge"])}</p><h3>{e(c["name"])}</h3><p class="cprice"><b class="num">{c["price"]:,}</b>円<small>（税込）</small></p><p>{e(c["lead"])}</p><p class="small">{e(c["note"])}</p></li>''' for c in COURSES)
    perks = "".join(f'<li><b>{e(t)}</b>{e(d)}</li>' for t, d in PERKS)
    rooms = "".join(f'<li><b>{e(n)}</b>{e(d)}</li>' for n, d in ROOMS)
    story = "".join(f"<p>{e(x)}</p>" for x in STORY)
    return f'''<section class="hero hero-r">
<div class="wrap hero-in hero-grid">
<div>
<h1><span class="h1-sub">天文館の定額個室居酒屋</span><span class="h1-name">ここまで西郷</span></h1>
<p class="hero-copy">食べても、飲んでも、<br>お会計は<em>ここまで</em>。</p>
<p class="hero-cap"><span class="hero-cap-k">ここまで＝</span><span class="cap-n"><span class="num">3,500</span><span class="u">円</span></span><small class="cap-in">（税込3,850円）</small><span class="hero-cap-t">お一人様のお会計の上限。超えた分は、いただきません。</span></p>
<p class="hero-nb">食べ放題ではありません。一品ずつ頼んで、食べた分だけ。</p>
<p class="hero-btns"><a class="btn btn-main" href="{NET_URL}" target="_blank" rel="noopener">予約する</a><a class="btn btn-line" href="{url("system")}">定額のしくみ</a></p>
<ul class="chips"><li>お通し代0円</li><li>誕生日プレート無料</li><li>幹事 10名様ごとに1名様無料（金土祝前日を除く）</li><li>天文館通電停 徒歩2分・地下1階</li></ul>
</div>
{long_receipt()}
</div></section>

<section class="sec def" id="about"><div class="wrap narrow">
<div>
<p class="eyebrow">ここまで西郷とは</p>
<h2>払うのは、食べた分だけ。<br>それも、3,500円まで。<span class="kicker">定額制の居酒屋｜お一人様3,500円（税込3,850円）まで・お通し代0円</span></h2>
{cap_chart()}
<p class="def-p">{e(DEFINITION)}</p>
<ol class="three">
<li><b>一品ずつ注文</b>料理約100品、ドリンク200種。</li>
<li><b>食べた分だけ</b>軽く飲む日は、もっと安く。</li>
<li><b>3,500円で止まる</b>超えた分と、お通し代は0円。</li>
</ol>
</div>
</div></section>

<section class="sec story dark" id="story"><div class="wrap narrow center">
<p class="eyebrow">ここから先は、西郷どんのおごり。</p>
<div class="story-t">{story}</div>
</div></section>

<section class="sec" id="ranking"><div class="wrap">
<p class="eyebrow">店内人気ランキング</p>
<h2>迷ったら、焼鳥から。<span class="kicker">天文館の居酒屋 ここまで西郷の人気メニュー（店のメニュー表より）</span></h2>
{ranking()}
<p class="center"><a class="btn btn-line" href="{url("menu")}">人気ランキングとメニューを見る</a></p>
</div></section>

<section class="sec room-sec" id="room"><div class="wrap split">
<div class="split-img">{img("spread")}{img("hero")}</div>
<div><p class="eyebrow">個室</p><h2>個室は、<br>2名様から50名様まで。<span class="kicker">天文館の個室居酒屋｜2名様〜最大50名様・貸切20名様〜</span></h2>
<p>仕切りを動かして、人数に合わせた個室をつくります。</p>
<ul class="rooms">{rooms}</ul>
<p><a class="btn btn-line" href="{url("room")}">個室・宴会を見る</a></p></div>
</div></section>

<section class="sec paper" id="scene"><div class="wrap">
<p class="eyebrow">こんな日に</p>
<h2>上限があるから、誘いやすい。</h2>
<ul class="scenes">{scenes}</ul>
</div></section>

<section class="sec" id="course"><div class="wrap">
<p class="eyebrow">コース</p>
<h2>好きなだけなら、定額。<br>2時間とことんなら、食べ飲み放題。<span class="kicker">天文館の飲み放題・<a href="/nijikai/">二次会</a>｜食べ飲み放題3,850円・二次会2,500円（税込）</span></h2>
{GUIDE_JA}
<ul class="courses">{courses}</ul>
<ul class="perks">{perks}</ul>
</div></section>

<section class="sec ig-sec" id="instagram"><div class="wrap narrow center">
<p class="eyebrow">Instagram</p>
<h2>長いレシート、<br class="sp">撮ってください。</h2>
<p class="ig-tag">#{HASHTAG}</p>
<p>お会計のとき、長いレシートを撮って <b>#{HASHTAG}</b> で載せてください。どれだけ長くなっても、払うのはお一人様3,500円（税込3,850円）まで。</p>
<p class="ig-btns">{f'<a class="btn btn-main" href="{INSTAGRAM}" target="_blank" rel="noopener me"><img src="/assets/media/ig.png" alt="" width="22" height="22">フォローする</a>' if INSTAGRAM else ""}</p>
</div></section>

<section class="sec dark voice" id="voice"><div class="wrap">
<p class="eyebrow">お客様の声</p>
<h2>「色々品数があって、美味しかった。」</h2>
<ul class="reviews">{"".join(f'<li><blockquote>{e(t)}</blockquote><p>{e(w)}・{e(d)}</p></li>' for t, w, d in REVIEWS)}</ul>
<p class="small">ホットペッパーグルメの口コミより（本文から抜粋）。<a href="https://www.hotpepper.jp/strJ004634387/report/" target="_blank" rel="noopener">口コミをもっと読む</a>　<a href="{MAP_URL}" target="_blank" rel="noopener">Googleの口コミ</a></p>
</div></section>

<section class="sec paper" id="faq"><div class="wrap narrow">
<p class="eyebrow">よくあるご質問</p>
<h2>はじめての方へ</h2>
{faq_html(FAQ, 8)}
</div></section>

<section class="sec" id="access"><div class="wrap split">
<div><p class="eyebrow">アクセス・店舗情報</p><h2>センテラス天文館の、<br>裏の通り。</h2>{info_table()}
<p><a class="btn btn-line" href="{MAP_URL}" target="_blank" rel="noopener">Googleマップで開く</a> <a class="btn btn-line" href="{MAP_URL}" target="_blank" rel="noopener">Googleの口コミを見る</a></p></div>
<div class="map"><iframe title="ここまで西郷の地図" loading="lazy" src="https://maps.google.com/maps?q=%E3%81%93%E3%81%93%E3%81%BE%E3%81%A7%E8%A5%BF%E9%83%B7%20%E5%8D%83%E6%97%A5%E7%94%BA3-9&z=17&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>
{reserve()}'''


# ---------------------------------------------------------------- 二次会
def nijikai():
    return f'''<section class="ph"><div class="wrap narrow">
<p class="crumb"><a href="/">トップ</a> ／ 二次会</p>
<h1>天文館で二次会なら<small>20時から 飲み放題2時間＋料理3品 2,500円（税込）</small></h1>
<p>一次会のあと、天文館でもう一軒。ここまで西郷の二次会プランは、ご入店20時〜22時、料理15品から3品を選んで、2時間の飲み放題（200種）。お一人様2,500円（税込）です。</p>
</div></section>
<section class="sec"><div class="wrap narrow post">
<h2>二次会プランの内容（料理3品＋飲み放題2時間）</h2>
<dl class="info">
<div><dt>料金</dt><dd>お一人様2,500円（税込）。12月26日〜1月3日は＋500円</dd></div>
<div><dt>ご入店</dt><dd>20時〜22時</dd></div>
<div><dt>内容</dt><dd>料理15品から3品を選べる＋2時間の飲み放題（200種）</dd></div>
<div><dt>選べる料理</dt><dd>手作り餃子、自慢の唐揚げ、ほくほくフライドポテト、たこ焼き、揚げ餅チーズ、枝豆、たこわさ、鶏皮ポン酢、塩キャベツ、韓国キムチ、バニラアイス、抹茶アイス、わらび餅、ベビーカステラ、フレンチトースト</dd></div>
<div><dt>お席</dt><dd>2時間制（ラストオーダーは30分前）</dd></div>
</dl>
<h2>何名から使えるか・個室</h2>
<p>2名様から。個室を、仕切りで人数に合わせてつくります。最大50名様まで。席は「<a href="/room/">個室・宴会</a>」でご覧ください。</p>
<h2>一次会のお店からの道順</h2>
<p>鹿児島市千日町3-9 塚田ビル地下1階。センテラス天文館の裏の通りで、天文館通電停から歩いて2分です。</p>
<h2>料理は少しでいい二次会なら</h2>
<p>席だけのご予約（予約料0円）で、飲んだ分だけ。お会計はお一人様3,500円（税込3,850円）で止まります。しくみは「<a href="/system/">定額のしくみ</a>」へ。</p>
<h2>二次会のご質問</h2>
{faq_html(fq(*PAGE_FAQ['nijikai']))}
</div></section>
{reserve()}'''


# ---------------------------------------------------------------- 定額のしくみ
CALC = [("サントリー生", 650), ("ハイボール", 550), ("レモンサワー", 490), ("焼酎", 490), ("翠ジンソーダ", 550), ("ソフトドリンク", 360),
        ("枝豆", 290), ("手作り餃子", 680), ("自慢の唐揚げ", 880), ("もも焼き", 880), ("手羽先", 580), ("ソース焼きそば", 780),
        ("キムチーズチャーハン", 880), ("ロシアンたこ焼き", 780), ("チキン南蛮", 980), ("フレンチトースト", 480)]   # 税抜


def system():
    start = {"サントリー生": 2, "レモンサワー": 1, "手作り餃子": 1, "もも焼き": 1, "チキン南蛮": 1}   # 「いつもの飲み会」を入れた状態で開く
    calc = "".join(f'<li data-p="{p}" data-q="{start.get(n, 0)}"><span class="cn">{e(n)}</span><span class="cp">{p:,}円</span><span class="cq"><button type="button" data-d="-1" aria-label="{e(n)}を減らす">−</button><output>{start.get(n, 0)}</output><button type="button" data-d="1" aria-label="{e(n)}を足す">＋</button></span></li>' for n, p in CALC)
    exs = "".join(receipt(items, t) for t, items in EXAMPLES)
    courses = "".join(f'''<li><p class="badge">{e(c["badge"])}</p><h3>{e(c["name"])}</h3><p class="cprice"><b class="num">{c["price"]:,}</b>円<small>（税込）</small></p><p>{e(c["lead"])}</p><p class="small">{e(c["note"])}</p></li>''' for c in COURSES)
    return f'''<section class="ph"><div class="wrap narrow">
<p class="crumb"><a href="/">トップ</a> ／ 定額のしくみ</p>
<h1>定額のしくみ<small>お会計は、お一人様3,500円（税込3,850円）まで</small></h1>
<p class="def-p">{e(DEFINITION)}</p>
</div></section>

<section class="sec"><div class="wrap narrow">
<h2>食べ飲み放題と、どこが違うのか</h2>
<table class="cmp"><thead><tr><th></th><th>よくある食べ飲み放題</th><th>ここまで西郷の定額</th></tr></thead><tbody>
<tr><th>払い方</th><td>最初に決まった金額</td><td><b>食べた分だけ</b></td></tr>
<tr><th>上限</th><td>コースの金額</td><td><b>お一人様3,500円（税込3,850円）</b></td></tr>
<tr><th>軽く飲む日</th><td>同じ金額</td><td><b>3,500円より安い</b></td></tr>
<tr><th>たくさん飲む日</th><td>同じ金額</td><td><b>3,500円で止まる</b></td></tr>
<tr><th>お通し代</th><td>店による</td><td><b>なし</b></td></tr>
</tbody></table>
{cap_chart()}
{cap_strip()}
</div></section>

<section class="sec dark" id="calc"><div class="wrap">
<p class="eyebrow">お会計の計算</p>
<h2>今夜の頼み方で、<br class="sp">いくらになるか。</h2>
<p class="sec-lead">「いつもの飲み会」を入れてあります。足したり減らしたりしてみてください。価格は税抜、ひとり分です。</p>
<div class="calc" data-cap="{CAP}">
<ul class="calc-l">{calc}</ul>
<div class="calc-r" aria-live="polite">
<p class="calc-row"><span>頼んだ合計</span><b data-total>0円</b></p>
<p class="calc-row calc-pay"><span>お支払い</span><b data-pay>0円</b></p>
<div class="calc-bar" aria-hidden="true"><i data-bar></i><span>上限 3,500円（税込3,850円）</span></div>
<p class="calc-in" data-in></p>
<p class="calc-msg" data-msg></p>
<a class="btn btn-main calc-go" href="{NET_URL}" target="_blank" rel="noopener">この頼み方で予約する</a>
<button type="button" class="calc-reset" data-reset>はじめから</button>
</div></div>
<p class="small center">計算はひとり分の目安です。上限は3,500円（税込3,850円）。コース（食べ飲み放題・二次会プラン）でご予約の場合は、コースの料金になります。</p>
</div></section>

<section class="sec"><div class="wrap">
<h2>お会計の例</h2>
<div class="rcs">{exs}</div>
</div></section>

<section class="sec paper" id="course"><div class="wrap">
<h2>コース</h2>
{GUIDE_JA}
<ul class="courses">{courses}</ul>
<ul class="perks">{"".join(f'<li><b>{e(t)}</b>{e(d)}</li>' for t, d in PERKS)}</ul>
</div></section>

<section class="sec"><div class="wrap narrow">
<h2>しくみについてのご質問</h2>
{faq_html(fq(*PAGE_FAQ['system']))}
<p class="more">くわしくは、記事「<a href="/blog/teigakusei-izakaya/">定額制の居酒屋とは。食べ飲み放題との違いと、天文館での使い方</a>」へ。</p>
</div></section>
{reserve()}'''


# ---------------------------------------------------------------- メニュー
def menu():
    def block(t, items):
        return f'<section class="mblock"><h3>{e(t)}</h3><ul class="ml">' + "".join(f'<li><span>{e(n)}</span><b>{zei(p)}</b></li>' for n, p in items) + "</ul></section>"
    food = "".join(block(t, items) for t, items in FOOD)
    drink = "".join(block(t, items) for t, items in DRINK)
    return f'''<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ メニュー</p>
<h1>メニュー<small>料理約100品・ドリンク200種。お会計は3,500円（税込3,850円）まで</small></h1>
<p>どれを頼んでも、お会計がお一人様3,500円（税込3,850円）を超えたら、その先はいただきません。</p>
</div></section>
<section class="sec"><div class="wrap">
<h2>店内人気ランキング</h2>{ranking()}
<h2 class="mt">料理</h2><div class="mgrid">{food}</div>
</div></section>
<section class="sec paper"><div class="wrap">
<h2>お飲み物</h2><div class="mgrid">{drink}</div>
<p class="small">掲載は主なものです。料理とドリンクは仕入れで変わることがあります。</p>
</div></section>
{reserve()}'''


# ---------------------------------------------------------------- 個室・宴会
def room():
    rooms = "".join(f'<li><b>{e(n)}</b>{e(d)}</li>' for n, d in ROOMS)
    scenes = "".join(f'<li><h3>{e(n)}</h3><p>{e(d)}</p></li>' for n, d in SCENES)
    return f'''<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ 個室・宴会</p>
<h1>天文館の個室・宴会<small>2名様から最大50名様まで。天文館の定額個室居酒屋</small></h1>
</div></section>
<section class="sec"><div class="wrap narrow">
<h2>幹事さまの予約の流れ</h2>
<ol class="steps">
<li><b>人数と日時を決める</b>個室は2名様から、仕切りで最大50名様まで。貸切は平日20名様〜、週末30名様〜。</li>
<li><b>定額か、食べ飲み放題か</b>席だけ予約なら食べた分だけ（上限3,500円・税込3,850円）。2時間しっかり食べて飲むなら食べ飲み放題（3,850円・2時間）。</li>
<li><b>ネットか電話で予約</b>ネットは24時間受付。誕生日のプレートは予約のときにお知らせください。</li>
<li><b>会費を決める</b>席だけ予約なら、何を頼んでもお一人様3,500円（税込3,850円）まで。食べ飲み放題は3,850円（金土祝前日は4,350円）。</li>
</ol>
<ul class="rooms rooms-l">{rooms}</ul>
<div class="gal gal-2">{img("spread")}{img("yakitori")}</div>
</div></section>
<section class="sec dark"><div class="wrap narrow">
<h2>宴会の幹事さまへ</h2>
<ul class="perks">{"".join(f'<li><b>{e(t)}</b>{e(d)}</li>' for t, d in PERKS)}</ul>
<p>会費は、お一人様3,850円（税込）で集めれば足ります。何を頼んでも、お会計がそれを超えることはありません。</p>
</div></section>
<section class="sec paper"><div class="wrap"><h2>こんな集まりに</h2><ul class="scenes">{scenes}</ul></div></section>
<section class="sec"><div class="wrap narrow"><h2>宴会のご質問</h2>{faq_html(fq(*PAGE_FAQ['room']))}
<p class="more">幹事さまへ：記事「<a href="/blog/kanji-kaihi/">天文館の飲み会、幹事が会費を決めやすい店の条件</a>」</p></div></section>
{reserve()}'''


# ---------------------------------------------------------------- ブログ
def post_list(posts):
    return '<ul class="posts">' + "".join(f'<li><a href="/blog/{p["slug"]}/"><figure>{img(p["img"], sizes="(min-width:900px) 30vw, 100vw")}</figure><div><time datetime="{p["date"]}">{jdate(p["date"])}</time><h3>{e(p["title"])}</h3><p>{e(p["lead"])}</p></div></a></li>' for p in posts) + "</ul>"


def blog():
    hibi = "" if not DIARY else '<section class="sec paper"><div class="wrap"><h2>西郷日記</h2><ul class="hibi">' + "".join(f'<li><a href="/blog/{p["slug"]}/"><time datetime="{p["date"]}">{jdate(p["date"])}</time><h3>{e(p["title"])}</h3></a></li>' for p in DIARY) + "</ul></div></section>"
    return f'''<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">トップ</a> ／ ここまで通信</p>
<h1>ここまで通信<small>{FULL}のブログ</small></h1>
<p>定額制のこと、天文館で飲むときのこと。店でよく聞かれることを書いています。</p>
</div></section>
<section class="sec"><div class="wrap">{post_list(POSTS)}</div></section>{hibi}
{reserve()}'''


def article(page):
    p = POST[page]
    out = []
    for b in p["body"]:
        k = b[0]
        if k == "h2": out.append(f"<h2>{e(b[1])}</h2>")
        elif k == "p": out.append(f"<p>{inline(b[1])}</p>")
        elif k == "ul": out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + "</ul>")
        elif k == "dl": out.append('<dl class="pdl">' + "".join(f'<div><dt>{e(n)}<span>{e(v)}</span></dt><dd>{inline(d)}</dd></div>' for n, v, d in b[1]) + "</dl>")
        elif k == "img": out.append(f'<figure class="pfig">{img(b[1], alt=b[2])}<figcaption>{e(b[2])}</figcaption></figure>')
    pts = "".join(f"<li>{e(x)}</li>" for x in p.get("points", []))
    others = [q for q in POSTS if q is not p][:2]
    return f'''<section class="ph"><div class="wrap narrow">
<p class="crumb"><a href="/">トップ</a> ／ <a href="/blog/">ここまで通信</a></p>
<h1 class="ptitle">{e(p["title"])}</h1>
<p><time datetime="{p["date"]}">{jdate(p["date"])}</time>　{FULL}</p>
</div></section>
<article class="sec post"><div class="wrap narrow">
<figure class="phero">{img(p["img"], True)}</figure>
<p class="plead">{e(p["lead"])}</p>
{f'<div class="points"><p>先に答え</p><ul>{pts}</ul></div>' if pts else ""}
{"".join(out)}
<p class="psign">{FULL}<br>〒{ZIP} {ADDR}／<a href="tel:{TEL_INTL}">{TEL}</a>／{HOURS}</p>
</div></article>
<section class="sec paper"><div class="wrap"><h2>ほかの記事</h2>{post_list(others)}</div></section>
{reserve()}'''


# ---------------------------------------------------------------- 外国語の案内（en / zh-cn / zh-tw / ko）
def guide(lang):
    i = GL.index(lang)
    g = lambda k: e(G[k][i])
    how = "".join(f"<li><span class=\"n\">{n}</span>{e(t[i])}</li>" for n, t in enumerate(G["how"], 1))
    sig = "".join(f'<li>{f"<figure>{img(k, alt=n[i], sizes=chr(34)+chr(34))}</figure>" if k else ""}<h3>{e(n[i])}</h3><p>{e(d[i])}</p></li>' for n, d, k in G["sig"])
    rows = "".join(f"<div><dt>{e(k[i])}</dt><dd>{e(v[i])}</dd></div>" for k, v in G["rows"])
    courses = "".join(f"<li>{e(c[i])}</li>" for c in G["courses"])
    return f'''<section class="hero hero-r g-hero"><div class="wrap hero-in hero-grid">
<div><h1><span class="h1-sub">{g("name")}</span><span class="h1-name" lang="ja">ここまで西郷</span></h1>
<p class="hero-copy g-copy">{g("h1")}</p>
<p class="hero-cap"><span class="cap-n"><span class="num">¥3,500</span></span><small class="cap-in">{("(¥3,850 tax incl.)", "（含税3,850日元）", "（含稅3,850日圓）", "(세금 포함 3,850엔)")[i]}</small></p>
<p class="hero-nb">{g("notbuffet")}</p>
<ul class="chips"><li>{g("nootoshi")}</li></ul>
<p class="g-lead">{g("lead")}</p>
<p class="hero-btns"><a class="btn btn-main" href="{NET_URL}" target="_blank" rel="noopener">{g("book")} <small>{g("jpsite")}</small></a><a class="btn btn-line" href="{MAP_URL}" target="_blank" rel="noopener">{g("map")}</a></p></div>
{long_receipt(lang)}
</div><p class="wrap g-ig"><a href="{INSTAGRAM}" target="_blank" rel="noopener me"><img src="/assets/media/ig.png" alt="" width="22" height="22">{g("igline")}</a></p></section>
<section class="sec"><div class="wrap narrow">
<h2>{g("how_h")}</h2><ol class="g-how">{how}</ol><p>{g("ex")}</p>{cap_chart(lang)}
<h2 class="mt">{g("sig_h")}</h2><ul class="g-sig">{sig}</ul>
<h2 class="mt">{g("course_h")}</h2><p>{g("other")}</p><ul class="g-list">{courses}</ul>
</div></section>
<section class="sec paper"><div class="wrap narrow">
<h2>{g("info_h")}</h2><dl class="info">{rows}<div><dt>{g("call")}</dt><dd><a href="tel:{TEL_INTL}">{TEL_INTL}</a> {g("jponly")}</dd></div></dl>
<div class="taxi"><p>{g("taxi")}</p><p class="taxi-a" lang="ja">{FULL}<br>〒{ZIP}<br>{ADDR}<br><small>センテラス天文館の裏・天文館通電停 徒歩2分</small><br>{TEL}</p></div>
<p class="small">{g("booknote")}</p>
<p><a class="btn btn-main" href="{NET_URL}" target="_blank" rel="noopener">{g("book")} <small>{g("jpsite")}</small></a> <a class="btn btn-line" href="{MAP_URL}" target="_blank" rel="noopener">{g("map")}</a> <a href="/menu/" lang="ja" hreflang="ja">{g("jp")}</a></p>
<p class="small">{g("foot")}</p>
</div></section>'''


def render(page):
    if page in GL:
        return guide(page)
    return article(page) if page in POST else globals()[page]()


# ---------------------------------------------------------------- head
TITLE = {"top": "ここまで西郷｜天文館の定額個室居酒屋。お会計は3,500円（税込3,850円）まで【公式】",
         "system": "定額のしくみ｜食べた分だけ、上限3,500円（税込3,850円）の居酒屋｜ここまで西郷 天文館",
         "menu": "メニュー｜人気No.1は串に刺さない焼鳥。料理約100品・ドリンク200種｜ここまで西郷 天文館",
         "room": "天文館の個室居酒屋｜宴会・飲み放題 2名〜最大50名、貸切20名〜｜ここまで西郷",
         "nijikai": "天文館で二次会なら｜20時から飲み放題2時間＋料理3品 2,500円｜ここまで西郷",
         "blog": "ここまで通信｜天文館の定額居酒屋 ここまで西郷のブログ",
}
for _i, _l in enumerate(GL):
    TITLE[_l] = G["title"][_i]
DESC = {"top": "鹿児島・天文館の定額個室居酒屋「ここまで西郷」。料理もお酒も食べた分だけ払い、お会計がお一人様3,500円（税込3,850円）を超えたら、その先はいただきません。料理約100品・ドリンク200種、お通し代なし。個室は2名様から最大50名様。天文館通電停 徒歩2分、16時〜24時。",
        "system": "ここまで西郷の定額のしくみ。一品ずつ注文して食べた分だけ払い、お一人様3,500円（税込3,850円）で上限。食べ飲み放題との違い、お会計の例、自分の頼み方で計算できる表、2時間食べ飲み放題（3,850円）と二次会プラン（2,500円）。",
        "menu": "人気は焼鳥（オリジナル）、手羽先、ソース焼きそば、キムチーズチャーハン、ロシアンたこ焼き。ここまで西郷の単品メニューと飲み物の価格。手作り餃子（タレ7種）、自慢の唐揚げ、もも焼き、鉄板ナポリタン、焼酎、サワー、ハイボール。どれを頼んでもお会計はお一人様3,500円（税込3,850円）まで。",
        "room": "天文館で個室の飲み会・宴会・女子会・誕生日に。個室は2名様から、仕切りで最大50名様まで。貸切は平日20名様〜、幹事特典は10名様ごとに1名様無料（金土祝前日を除く）。",
        "nijikai": "天文館の二次会に。ここまで西郷の二次会プランは、20時〜22時のご入店で、料理15品から3品と2時間飲み放題（200種）がお一人様2,500円（税込）。2名様から、個室は最大50名様。",
        "blog": "定額制の居酒屋とは何か、天文館で安く飲むこつ、幹事が会費を決めやすい店。ここまで西郷のブログ「ここまで通信」。",
}
for _i, _l in enumerate(GL):
    DESC[_l] = G["desc"][_i]
for _k, _p in POST.items():
    TITLE[_k], DESC[_k] = _p["title"] + "｜ここまで西郷 天文館", _p["desc"]


def restaurant():
    return {"@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant",
            "name": FULL, "alternateName": [NAME, "ここまで西郷 天文館", "Kokomade Saigo"] + [G["name"][i] for i in range(len(GL))], "availableLanguage": ["ja", "en", "zh-Hans", "zh-Hant", "ko"],
            "url": SITE_URL + "/", "telephone": TEL_INTL, "description": DESC["top"], "slogan": CONCEPT,
            "image": [SITE_URL + f"/assets/img/{k}.jpg" for k in ("hero", "spread", "yakitori")],
            "address": {"@type": "PostalAddress", "postalCode": ZIP, "addressCountry": "JP", "addressRegion": "鹿児島県", "addressLocality": "鹿児島市", "streetAddress": STREET},
            "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}, "hasMap": MAP_URL,
            "servesCuisine": ["居酒屋", "定額制居酒屋", "創作料理", "Izakaya"],
            "priceRange": "¥2,500〜¥4,350", "currenciesAccepted": "JPY",
            "paymentAccepted": "Cash, Credit Card, Electronic Money, PayPay",
            "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "16:00", "closes": "23:59"}],
            "maximumAttendeeCapacity": 50, "acceptsReservations": True, "dateModified": TODAY, "hasMenu": SITE_URL + "/menu/", "sameAs": SAME_AS,
            "keywords": "天文館 居酒屋, 定額制 居酒屋, 天文館 個室, 天文館 安い, 天文館 飲み放題, 天文館 二次会, 鹿児島 定額 居酒屋, 女子会, 宴会",
            "areaServed": {"@type": "City", "name": "鹿児島市"},
            "makesOffer": {"@type": "Offer", "name": "お会計の上限（お一人様）", "description": CONCEPT + "食べた分だけのお支払いで、超えた分はいただきません。お通し代なし。",
                           "priceSpecification": {"@type": "UnitPriceSpecification", "maxPrice": CAP_IN, "priceCurrency": "JPY", "valueAddedTaxIncluded": True, "unitText": "お一人様"}},
            "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                               ("個室（2名様から）", "貸切（最大50名）", "食べ飲み放題", "お通し代なし", "サプライズプレート無料", "全席喫煙可")]}


def jsonld(page):
    out = [restaurant()]
    crumbs = [("トップ", SITE_URL + "/")]
    if page == "top":
        out.append({"@context": "https://schema.org", "@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/", "name": FULL, "inLanguage": "ja", "publisher": {"@id": SITE_URL + "/#restaurant"}})
        out.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    elif page in POST:
        p = POST[page]
        pub = {"@type": "Restaurant", "@id": SITE_URL + "/#restaurant", "name": FULL, "url": SITE_URL + "/"}
        out.insert(0, {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"],
                       "dateModified": p.get("updated", p["date"]), "inLanguage": "ja", "image": SITE_URL + "/assets/img/" + p["img"] + ".jpg",
                       "mainEntityOfPage": SITE_URL + "/" + PATH[page], "author": pub, "publisher": pub})
        crumbs += [("ここまで通信", SITE_URL + "/blog/"), (p["title"], SITE_URL + "/" + PATH[page])]
    else:
        crumbs.append(((dict(NAV) | GLABEL)[page], SITE_URL + "/" + PATH[page]))
    if page in PAGE_FAQ:
        out.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fq(*PAGE_FAQ[page])]})
    if page == "system":
        out.append({"@context": "https://schema.org", "@type": "Menu", "name": "定額のしくみとコース", "url": SITE_URL + "/system/", "inLanguage": "ja", "hasMenuSection": [{"@type": "MenuSection", "name": "コース", "hasMenuItem": [
            {"@type": "MenuItem", "name": c["name"], "description": c["lead"] + c["note"], "offers": {"@type": "Offer", "price": c["price"], "priceCurrency": "JPY"}} for c in COURSES]}]})
    if page == "menu":
        secs = [{"@type": "MenuSection", "name": t, "hasMenuItem": [{"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": int(p.replace(",", "")), "priceCurrency": "JPY"}} for n, p in items]} for t, items in FOOD + DRINK]
        out.append({"@context": "https://schema.org", "@type": "Menu", "name": "単品メニューと飲み物", "url": SITE_URL + "/menu/", "inLanguage": "ja", "hasMenuSection": secs})
    if page == "blog":
        out.append({"@context": "https://schema.org", "@type": "Blog", "name": "ここまで通信", "url": SITE_URL + "/blog/", "inLanguage": "ja", "publisher": {"@id": SITE_URL + "/#restaurant"},
                    "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE_URL + "/blog/" + p["slug"] + "/", "datePublished": p["date"]} for p in POSTS + DIARY]})
    if page != "top":
        out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    return "\n".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in out)


PRELOAD = "".join(f'<link rel="preload" href="/assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in ("black", "gothic"))


_ZK = re.compile(r"（税込[0-9,]+円）")


def smallzk(html):
    """本文の「（税込◯円）」を小さくする。script・style・title・属性・すでに小さい所は触らない。"""
    out, skip, small = [], 0, 0
    for part in re.split(r"(<[^>]+>)", html):
        if part.startswith("<"):
            t = part.lower()
            if re.match(r"<(script|style|title)\b", t): skip += 1
            elif re.match(r"</(script|style|title)>", t): skip = max(0, skip - 1)
            elif re.match(r"<small\b", t): small += 1
            elif t.startswith("</small"): small = max(0, small - 1)
            out.append(part)
        elif skip or small:
            out.append(part)
        else:
            out.append(_ZK.sub(lambda m: f'<small class="zk">{m.group(0)}</small>', part))
    return "".join(out)


def document(page):
    title, desc, canon = TITLE[page], DESC[page], SITE_URL + "/" + PATH[page]
    alts = ""
    if page == "top" or page in GL:
        alts = f'<link rel="alternate" hreflang="ja" href="{SITE_URL}/">' + "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{SITE_URL}/{l}/">' for l in GL) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">'
    return f'''<!DOCTYPE html>
<html lang="{HTML_LANG.get(page, "ja")}">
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
<meta name="theme-color" content="#16110c">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
{PRELOAD}<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.classList.add("js")</script>
{jsonld(page)}
</head>
<body class="p-{"post" if page in POST else ("guide" if page in GL else page)}">
{header(page)}
<main id="main">
{render(page)}
</main>
{footer(page)}
<script src="/assets/site.js" defer></script>
</body>
</html>
'''


def llms():
    L = [f"# {FULL}", "", f"> {SHORT}", "", DEFINITION, "",
         "## 基本情報", f"- 店名：{FULL}（略して「{NAME}」）", f"- 業態：定額制の個室居酒屋。食べた分だけ払い、お会計の上限はお一人様3,500円（税込3,850円）。お通し代なし",
         f"- 住所：〒{ZIP} {ADDR}（センテラス天文館の裏の通り。鹿児島市電「天文館通」電停から徒歩2分）", f"- 電話：{TEL}", f"- 営業時間：{HOURS}、定休日：{CLOSED}",
         f"- 席：{SEATS}席。個室は2名様から、仕切りで最大50名様まで。貸切は平日20名様〜・週末30名様〜", "- 料理：約100品（手作り餃子・タレ7種、唐揚げ・味6種、もも焼き、鉄板もの）。ドリンク200種", "- 人気ランキング（店のメニュー表）：" + "、".join(f"{i}位 {n}" for i, (n, _, _) in enumerate(RANKING, 1)),
         "- たばこ：全席喫煙可（禁煙席なし）", "- 20歳未満はご入店不可", "",
         "## お会計の例（税抜・お一人様）"] + [f"- {t}：合計{sum(p for _, p in it):,}円 → お支払い{min(sum(p for _, p in it), CAP):,}円（税込{round(min(sum(p for _, p in it), CAP) * 1.1):,}円）（{'、'.join(n for n, _ in it)}）" for t, it in EXAMPLES] + ["",
         "## コース（税込・お一人様）"] + [f"- {c['price']:,}円　{c['name']}：{c['lead']}{c['note']}" for c in COURSES] + [f"- {t}：{d}" for t, d in PERKS] + ["",
         "## こんな使い方に"] + [f"- {n}：{d}" for n, d in SCENES] + ["",
         "## ページ"] + [f"- [English]({SITE_URL}/en/) / [简体中文]({SITE_URL}/zh-cn/) / [繁體中文]({SITE_URL}/zh-tw/) / [한국어]({SITE_URL}/ko/)"] + [f"- [{t}]({SITE_URL}/{PATH[p]})" + ("：ご入店20時〜22時、料理3品＋2時間飲み放題 2,500円（税込）" if p == "nijikai" else "") for p, t in NAV] + [f"- [Instagram @kokomadesaigo]({INSTAGRAM})：長いレシートは #{HASHTAG}"] + [f"- [{p['title']}]({SITE_URL}/blog/{p['slug']}/)：{p['points'][0] if p.get('points') else p['lead']}" for p in POSTS] + ["",
         "## よくあるご質問"] + [f"- {q} {a}" for q, a in FAQ] + ["", f"更新日：{TODAY}", ""]
    return "\n".join(L)


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "assets", "img"))
    for k in IMGS + ["og"]:
        shutil.copy(os.path.join(ROOT, "img", f"{k}.jpg"), os.path.join(OUT, "assets", "img", f"{k}.jpg"))
        if k != "og":
            im = Image.open(os.path.join(ROOT, "img", f"{k}.jpg")).convert("RGB")
            im.save(os.path.join(OUT, "assets", "img", f"{k}.webp"), "WEBP", quality=80, method=4)
            sm = im.copy(); sm.thumbnail((640, 640)); sm.save(os.path.join(OUT, "assets", "img", f"{k}-640.webp"), "WEBP", quality=78, method=4)
    for f in ("site.css", "site.js", "favicon.svg"):
        shutil.copy(os.path.join(ROOT, f), os.path.join(OUT, "assets", f))
    if os.path.isdir(os.path.join(ROOT, "fonts")):
        shutil.copytree(os.path.join(ROOT, "fonts"), os.path.join(OUT, "assets", "fonts"))
    shutil.copytree(os.path.join(ROOT, "media"), os.path.join(OUT, "assets", "media"))
    urls = []
    for page in PATH:
        d = os.path.join(OUT, PATH[page])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(smallzk(document(page)))
        urls.append(SITE_URL + "/" + PATH[page])
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms())
    for name, body in VERIFY.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(body)
    return list(PATH)


def preview(pages):
    """確認用の1ファイル。全ページを内蔵し、リンクで切り替える。"""
    css = open(os.path.join(ROOT, "site.css"), encoding="utf-8").read()
    js = open(os.path.join(ROOT, "site.js"), encoding="utf-8").read()
    views, hrefs = [], {}
    for page in pages:
        vid = page
        hrefs["/" + PATH[page]] = vid
        views.append(f'<div class="view p-{"post" if page in POST else ("guide" if page in GL else page)}" id="v-{vid}" lang="{HTML_LANG.get(page, "ja")}" hidden>{header(page)}<main>{render(page)}</main>{footer(page)}</div>')
    doc = smallzk("".join(views))
    for fn in os.listdir(os.path.join(ROOT, "fonts")):
        if fn.endswith(".woff2"):
            b = base64.b64encode(open(os.path.join(ROOT, "fonts", fn), "rb").read()).decode()
            css = css.replace(f"url(/assets/fonts/{fn})", f"url(data:font/woff2;base64,{b})")
    imgs = {}
    for k in IMGS:
        im = Image.open(os.path.join(ROOT, "img", f"{k}.jpg")); im.thumbnail((900, 900))
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=70)
        imgs[k] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
        doc = doc.replace(f'src="/assets/img/{k}.jpg"', f'data-i="{k}"')
    for fn in os.listdir(os.path.join(ROOT, "media")):
        b = base64.b64encode(open(os.path.join(ROOT, "media", fn), "rb").read()).decode()
        doc = doc.replace(f'src="/assets/media/{fn}"', f'src="data:image/png;base64,{b}"')
    doc = re.sub(r' srcset="[^"]*" sizes="[^"]*"', "", doc).replace(" loading=lazy", "")
    js = "window.K_IMG=" + json.dumps(imgs) + ";document.querySelectorAll('img[data-i]').forEach(function(i){i.src=K_IMG[i.dataset.i]});" + js

    def sub(m):
        path, anchor = m.group(1), m.group(2) or ""
        return f'href="#{hrefs[path]}" data-view="{hrefs[path]}" data-anchor="{anchor[1:]}"' if path in hrefs else m.group(0)
    doc = re.sub(r'href="(/[a-z0-9\-/]*)(#[a-z0-9]+)?"', sub, doc)
    nav = "document.addEventListener('click',function(ev){var a=ev.target.closest('a[data-view]');if(!a)return;ev.preventDefault();show(a.dataset.view,a.dataset.anchor)});function show(v,an){document.querySelectorAll('.view').forEach(function(x){x.hidden=x.id!=='v-'+v});var el=an&&document.querySelector('#v-'+v+' #'+an);if(el)el.scrollIntoView();else scrollTo(0,0);try{history.replaceState(null,'','#'+v)}catch(e){}}var h0=(location.hash||'').slice(1);show(h0&&document.getElementById('v-'+h0)?h0:'top');window.addEventListener('hashchange',function(){var h=location.hash.slice(1);if(document.getElementById('v-'+h))show(h)});"
    with open(os.path.join(ROOT, "..", "..", "preview-saigo.html"), "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ここまで西郷 サイト案</title><meta name="claude:search" content="天文館の定額個室居酒屋「ここまで西郷」の公式サイト案。お会計がお一人様3,500円（税込3,850円）で止まる定額のしくみを、レシートの絵とお会計の計算で見せる。トップ、定額のしくみ、メニュー、個室・宴会、ブログ、英語ページを行き来できる、暗い店内写真に琥珀色の飲食店サイト。"><style>{css}</style></head><body><script>document.documentElement.classList.add("js")</script>{doc}<script>{js}</script><script>{nav}</script></body></html>')


def mkfonts(src):
    import subprocess, glob
    chars = set()
    for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        chars |= set(re.sub(r"<script.*?</script>|<[^>]+>", "", open(f, encoding="utf-8").read(), flags=re.S))
    chars |= set("0123456789,.-+〜～円名様品税込抜ここまで西郷合計お支払いいただきません頼んだ何も")
    txt = os.path.join(ROOT, "_chars.txt")
    open(txt, "w", encoding="utf-8").write("".join(sorted(c for c in chars if c >= " ")))
    os.makedirs(os.path.join(ROOT, "fonts"), exist_ok=True)
    for ttf, out in (("ZenKakuGothicNew-Regular.ttf", "gothic.woff2"), ("ZenKakuGothicNew-Bold.ttf", "gothic-b.woff2"),
                     ("ZenKakuGothicNew-Black.ttf", "black.woff2"), ("ShipporiMinchoB1-Bold.ttf", "mincho.woff2")):
        arg = f"--text-file={txt}" if out != "mincho.woff2" else "--text=" + "".join(sorted(set("ここまで西郷定額個室居酒屋天文館食べても、飲んでも、お会計はここから先は、西郷どんのおごり。0123456789,（）「」" + "".join(STORY))))   # 明朝はロゴ・見出し・物語だけ
        subprocess.run(["pyftsubset", os.path.join(src, ttf), arg, "--flavor=woff2", "--layout-features=*",
                        f"--output-file={os.path.join(ROOT, 'fonts', out)}"], check=True)
    os.remove(txt)


if __name__ == "__main__":
    pages = build()
    if "--fonts" in sys.argv:
        mkfonts(sys.argv[sys.argv.index("--fonts") + 1]); pages = build()
    if "--preview" in sys.argv:
        preview(pages)
    print(len(pages), "pages")
