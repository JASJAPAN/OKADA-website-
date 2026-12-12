# -*- coding: utf-8 -*-
"""四季家 天文館店サイトのビルド。  cd src/shikiya && python3 build.py  →  dist/shikiya/
ページ：トップ／コース・メニュー／宴会・忘年会／個室／野菜巻き串／アクセス"""
import html, json, os, shutil
from content import *

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "..", "dist", STORE_ID)
PATH = {"top": "/", "maki": "/yasaimaki/", "course": "/course/", "enkai": "/enkai/", "room": "/private-room/", "access": "/access/"}
NAV = [("maki", "野菜巻き串"), ("course", "コース・メニュー"), ("enkai", "宴会・忘年会"), ("room", "個室"), ("access", "アクセス")]
LABEL = dict(NAV, top="トップ")
SEASON = "忘年会・新年会"  # 宴会ページの見出しに入れる季節の言葉。3月は「歓送迎会」などに替える
ALT = {
    "tale-lonely": "色をなくした白い家で、窓辺にひとり座るおばあさんの絵",
    "tale-door": "雪の夜、白い家の扉をあけるおばあさんと、四つの包みを抱えた少女の絵",
    "tale-table": "白い部屋で、色とりどりの串とせいろを囲んで笑うおばあさんと少女の絵",
    "plate": "「お誕生日おめでとう」とチョコレートで書いた、四季家のメッセージ入りデザートプレート",
    "room-hp": "白い壁とあたたかい灯りの、四季家 天文館店の個室。卓に焼酎の瓶と器が並ぶ",
    "drink": "四季家の飲み放題のサワーとカクテル",
    "course": "四季家 天文館店の冬コース。せいろ蒸しご飯、お造り、炭火焼き、天ぷらが並ぶ卓",
    "maki": "鹿児島県産黒豚で野菜を巻いた、四季家の野菜巻き串の盛り合わせ",
    "makibox": "トマト・レタス・オクラ・にらなどの野菜巻き串を並べた木箱",
    "kushishabu": "せいろに盛った野菜巻き串の串しゃぶセット",
    "kushishabu2": "野菜巻き串の串しゃぶ。レタス巻き、えのき巻き、水菜巻きなどの串",
    "fondue": "野菜巻き串のチーズフォンデュ。赤い鍋のチーズを囲むトマト巻き、オクラ巻き、レタス巻き",
    "seiro": "地鶏と彩り根菜のせいろ蒸しご飯",
    "seiro-kanpachi": "かんぱちといくらのせいろ蒸しご飯",
    "seiro-kani": "ズワイガニとうに・いくらのせいろ蒸しご飯",
    "nabe": "和牛もつ鍋と黒豚しゃぶしゃぶが並ぶ、鍋ありの冬コース",
    "nabe6000": "6,000円 冬錦コース（鍋あり）。もつ鍋、黒豚しゃぶしゃぶ、せいろ、馬刺しが並ぶ卓",
    "yogan-buta": "黒豚の溶岩焼き",
    "yogan-jidori": "鹿児島県産地鶏の溶岩焼き",
    "sanshu": "牛・豚・鶏の鹿児島三味串盛り合わせ",
    "room4": "掘りごたつの個室（少人数用）",
    "room10": "テーブルをつなげた個室（10名様前後）",
    "hero-maki": "鹿児島県産黒豚で巻いた野菜巻き串の盛り合わせ。えのき、レタス、水菜、にんじん、ねぎ",
    "hero-table": "冬コースの卓。もつ鍋、黒豚しゃぶしゃぶ、せいろ蒸しご飯、お造り、馬刺しが並ぶ",
    "table": "冬コースの卓。もつ鍋、黒豚しゃぶしゃぶ、せいろ蒸しご飯、お造り、馬刺しが並ぶ",
    "seiro-kabocha": "かぼちゃと地鶏そぼろのせいろ蒸しご飯（4,000円 冬灯りコース）",
    "seiro-wagyu": "A5黒毛和牛といくらのせいろ蒸しご飯",
}
for _g, _items in MAKI:
    for _k, _n, _p in _items:
        ALT["maki-" + _k] = f"四季家の鹿児島県産黒豚の{_n}串（焼く前）"
SMALL = {"room4": 238, "room10": 198, "plate": 480, "room-hp": 480, "drink": 480}
WIDE = {"hero-maki": (1200, 750), "hero-table": (1400, 875), "tale-lonely": (1400, 933), "tale-door": (1400, 933), "tale-table": (1400, 933)}
e = lambda s: html.escape(s, quote=True)
yen = lambda n: f"{n:,}円"

# ------------------------------------------------------------------ 価格表示：税抜を大きく、税込を小さく
import re as _re
_COURSE_PRICES = {3500, 4000, 4500, 5000, 6000, 8000}
_SKIP = ("加算", "計算", "＋", "+", "クオカード")
_PRICE = _re.compile(r"(\d{1,3}(?:,\d{3})*)円(〜)?")


def _tax_text(t):
    def one(m):
        tail = t[m.end():m.end() + 8]
        if any(k in tail for k in _SKIP) or t[max(0, m.start() - 1):m.start()] in ("＋", "+"):
            return m.group(0)
        n = int(m.group(1).replace(",", ""))
        if n in _COURSE_PRICES:   # 飲み放題付きコースは税込だけ（社長の指示 2026-12-11）
            return f'{m.group(1)}円{m.group(2) or ""}<small class="tx">税込</small>'
        ex = round(n / 1.1)
        wave = m.group(2) or ""
        return f'{ex:,}円{wave}<small class="tx">（税込{n:,}円）</small>'
    t = _PRICE.sub(one, t)
    for a, b in (("</small>（税込）", "</small>"), ("</small>（税込・", "</small>（"), ("（税込）", ""), ("・税込）", "）"),
                 ("税込・飲み放題付き", "飲み放題付き"), ("（税込・", "（"), ("税込・", ""), ("価格は税込、抜粋です", "抜粋です"),
                 ("価格はすべてお一人様・税込です", "価格はすべてお一人様です"), ("価格はお一人様・税込。", "価格はお一人様。"), ("価格はお一人様・税込、", "価格はお一人様、"), ("価格はすべて税込です。", "コースの価格は税込です。単品の価格は税抜で、（　）内に税込価格を表示しています。")):
        t = t.replace(a, b)
    return t


def tax_display(html):
    """本文だけを書き換える（head・script・属性は触らない）。"""
    i, j = html.find("<body"), html.rfind("</body>")
    body = html[i:j]
    parts = _re.split(r"(<script[\s\S]*?</script>|<[^>]+>)", body)
    body = "".join(x if (x.startswith("<") or not x.strip()) else _tax_text(x) for x in parts)
    return html[:i] + body + html[j:]

tel_btn = f'<a class="btn solid" href="tel:{TEL_INTL}">電話で予約 <span class="num">&nbsp;{TEL}</span></a>'


def img(k, eager=False):
    w = SMALL.get(k, 640 if k.startswith("maki-") else 1200)
    w, h = WIDE.get(k, (w, w))
    return f'<img src="/assets/img/{k}.jpg" alt="{e(ALT[k])}" width="{w}" height="{h}"{"" if eager else " loading=lazy"} decoding="async">'


def header(page):
    nav = "".join(f'<a href="{PATH[p]}"{" aria-current=page" if p == page else ""}>{t}</a>' for p, t in NAV)
    return f'''<a class="skip" href="#main">本文へ</a>
<header class="hd"><div class="wrap">
<a class="brand" href="/"><b>四季家</b><span>{TAG}　天文館店</span></a>
<nav class="nav" aria-label="メニュー">{nav}</nav>
<a class="tel num" href="tel:{TEL_INTL}">{TEL}</a>
<a class="ig" href="{INSTAGRAM}" target="_blank" rel="noopener me" aria-label="四季家 天文館店のInstagram"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg></a>
<button class="burger" type="button" aria-label="メニューを開く" aria-expanded="false" aria-controls="drawer"><i></i><i></i><i></i></button>
</div>
<nav class="drawer" id="drawer" aria-label="メニュー" hidden><a href="/">トップ</a>{nav}<a class="t num" href="tel:{TEL_INTL}">電話で予約　{TEL}</a></nav>
</header>'''


def footer():
    links = '<a href="/">トップ</a>' + "".join(f'<a href="{PATH[p]}">{t}</a>' for p, t in NAV) + '<a href="/blog/">日記「白いお部屋から」</a>'
    return f"""<footer class="ft"><div class="wrap">
<p class="name">四季家</p>
<p>{FULL}<br>〒{ZIP} {ADDR}<br><span class="num">{TEL}</span>　{ACCESS}</p>
<div class="links">{links}</div>
<p class="ft-media"><span>同じ店の掲載ページ</span>{"".join(f'<a href="{u}" target="_blank" rel="noopener me"><img src="/assets/media/{k}.png" alt="" width="28" height="28" loading="lazy"><span>{n}</span></a>' for n, u, k in MEDIA)}<a href="{MAP_URL}" target="_blank" rel="noopener"><img src="/assets/media/map.png" alt="" width="28" height="28" loading="lazy"><span>Googleマップ</span></a></p>
<p class="updated">最終更新：<time datetime="{UPDATED}">{_jdate(UPDATED)}</time></p>
<small>料理写真はイメージです。内容・価格は仕入れにより変わることがあります。価格はすべて税込です。</small>
</div></footer>
<nav class="bar" aria-label="予約"><a href="{NET_URL}" target="_blank" rel="noopener">ネット予約</a><a class="main" href="tel:{TEL_INTL}">電話で予約　{TEL}</a></nav>"""


def reserve():
    return f"""<section class="sec dark rsv" id="reserve"><div class="wrap">
<h2>ご予約</h2>
<p class="rsv-note">団体のご予約は、お部屋の組み方からご相談ください。</p>
<a class="big num" href="tel:{TEL_INTL}">{TEL}</a>
<p>お電話（営業時間 16:00〜／年中無休）か、ホットペッパーグルメのネット予約で承ります。</p>
<div class="rsv-btns"><a class="btn" href="tel:{TEL_INTL}">電話で予約する</a><a class="btn line" href="{NET_URL}" target="_blank" rel="noopener">ネット予約（ホットペッパー）</a></div>
</div></section>"""


def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items) + "</div>"


def head(tag, h2, lead="", level="h2"):
    return f'<div class="head"><span class="tag" aria-hidden="true">{tag}</span><div><{level}>{h2}</{level}>{f"<p class=lead>{lead}</p>" if lead else ""}</div></div>'


def fig(k, name="", sub="", cls="ph45", eager=False):
    cap = f'<figcaption class="cap">{f"<b>{name}</b>" if name else ""}{sub}</figcaption>' if (name or sub) else ""
    return f'<figure class="{cls}">{img(k, eager)}{cap}</figure>'


ILL_HOUSE = '''<svg class="ill-house" viewBox="0 0 360 240" role="img" aria-label="雪の夜、白い家の扉をあけるおばあさんと、四つの包みを抱えた少女の絵">
<defs><radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#F7D9A3" stop-opacity=".9"/><stop offset="1" stop-color="#F7D9A3" stop-opacity="0"/></radialGradient></defs>
<g fill="#C9C3BA"><circle cx="20" cy="28" r="2"/><circle cx="58" cy="12" r="1.6"/><circle cx="96" cy="44" r="1.4"/><circle cx="124" cy="18" r="1.8"/><circle cx="330" cy="40" r="1.5"/><circle cx="346" cy="98" r="2"/><circle cx="30" cy="92" r="1.4"/><circle cx="74" cy="132" r="1.6"/><circle cx="12" cy="170" r="1.5"/><circle cx="350" cy="160" r="1.4"/><circle cx="104" cy="88" r="1.2"/></g>
<path d="M300 22a13 13 0 1 0 13 17a10 10 0 1 1-13-17z" fill="#E9E2D3"/>
<circle cx="222" cy="168" r="62" fill="url(#glow)"/>
<g fill="#fff" stroke="#86683A" stroke-width="1.3" stroke-linejoin="round">
<rect x="268" y="44" width="16" height="30"/>
<path d="M146 92 L226 34 L306 92 Z"/>
<rect x="158" y="92" width="136" height="120"/>
</g>
<path d="M144 94 Q186 80 226 36 Q266 80 308 94" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
<rect x="252" y="112" width="28" height="24" fill="#EDE9E2" stroke="#86683A" stroke-width="1"/>
<rect x="200" y="128" width="44" height="84" fill="#F6D59A" stroke="#86683A" stroke-width="1.2"/>
<path d="M244 128 L262 136 L262 206 L244 212 Z" fill="#fff" stroke="#86683A" stroke-width="1.1"/>
<!-- おばあさん -->
<g stroke="#6F5A3C" stroke-width="1.1" stroke-linejoin="round">
<circle cx="228" cy="140" r="4.2" fill="#E8E4DE"/>
<circle cx="222" cy="150" r="8.5" fill="#F5E9DC"/>
<path d="M213.5 147c1-7 16-8 17 0" fill="#E8E4DE"/>
<path d="M208 162 Q222 156 236 162 L242 210 L202 210 Z" fill="#D9D6D1"/>
<path d="M206 166 Q222 176 238 166" fill="none"/>
</g>
<path d="M218 151.5q1.2 1 2.4 0M224 151.5q1.2 1 2.4 0" stroke="#6F5A3C" stroke-width=".9" fill="none"/>
<!-- 少女 -->
<g stroke="#6F5A3C" stroke-width="1.1" stroke-linejoin="round">
<path d="M150 210 v-12 M158 210 v-12" fill="none"/>
<path d="M141 198 Q154 166 167 198 Z" fill="#F3EFE8"/>
<path d="M144.5 168c-1-12 3-17 9.5-17s10.5 5 9.5 17z" fill="#5B4636"/>
<circle cx="154" cy="160" r="7.5" fill="#F5E6D8"/>
<path d="M146.5 158c1-6 14-6 15 0c-3-2-12-2-15 0z" fill="#5B4636"/>
<path d="M146 168 Q154 173 162 168 L163 172 Q154 177 145 172 Z" fill="#C9584A"/>
<path d="M158 172 l3 14" fill="none" stroke="#C9584A" stroke-width="3" stroke-linecap="round"/>
</g>
<g stroke="#6F5A3C" stroke-width=".9">
<rect x="160" y="190" width="15" height="7" rx="2" fill="#fff"/>
<rect x="161" y="184" width="13" height="7" rx="2" fill="#E59A5A"/>
<rect x="160" y="178" width="14" height="7" rx="2" fill="#D9603B"/>
<rect x="161" y="172" width="13" height="7" rx="2" fill="#EDB3B8"/>
</g>
<path d="M156 168 Q162 176 164 186" stroke="#6F5A3C" stroke-width="1.1" fill="none"/>
<path d="M10 214 Q180 202 350 214" fill="none" stroke="#C29C95" stroke-width="1.2"/>
<g fill="#E3DED6"><ellipse cx="144" cy="214" rx="5" ry="1.6"/><ellipse cx="122" cy="216" rx="5" ry="1.6"/><ellipse cx="100" cy="215" rx="5" ry="1.6"/></g>
</svg>'''
ILL_TABLE = '''<svg class="ill-table" viewBox="0 0 300 150" role="img" aria-label="白い部屋で、色とりどりの串を囲んで笑うおばあさんと少女の絵">
<ellipse cx="150" cy="80" rx="120" ry="60" fill="#FBEFE6" opacity=".7"/>
<g stroke="#6F5A3C" stroke-width="1.1" stroke-linejoin="round">
<circle cx="88" cy="40" r="4" fill="#E8E4DE"/><circle cx="84" cy="52" r="9" fill="#F5E9DC"/>
<path d="M75 49c1-7 17-8 18 0" fill="#E8E4DE"/>
<path d="M70 66 Q84 60 98 66 L104 104 L64 104 Z" fill="#E7C9C6"/>
<path d="M206.5 70c-1-12 3-17 9.5-17s10.5 5 9.5 17z" fill="#5B4636"/>
<circle cx="216" cy="62" r="7.5" fill="#F5E6D8"/>
<path d="M208.5 60c1-6 14-6 15 0c-3-2-12-2-15 0z" fill="#5B4636"/>
<path d="M204 74 Q216 68 228 74 L232 104 L200 104 Z" fill="#F3EFE8"/>
<path d="M207 70 Q216 75 225 70 L226 74 Q216 79 206 74 Z" fill="#C9584A"/>
</g>
<path d="M80 53q1.2 1 2.4 0M86 53q1.2 1 2.4 0M212 63q1 1.2 2 0M218 63q1 1.2 2 0" stroke="#6F5A3C" stroke-width=".9" fill="none"/>
<path d="M82 58q2 2 4 0M214 67q2 2 4 0" stroke="#B5655B" stroke-width="1" fill="none"/>
<rect x="40" y="104" width="220" height="8" rx="2" fill="#fff" stroke="#86683A" stroke-width="1.1"/>
<ellipse cx="150" cy="102" rx="44" ry="6" fill="#fff" stroke="#86683A" stroke-width="1"/>
<g stroke-width="5.5" stroke-linecap="round"><path d="M122 98h10" stroke="#D9603B"/><path d="M136 96h10" stroke="#7DAA5A"/><path d="M150 98h10" stroke="#E59A5A"/><path d="M164 96h10" stroke="#EDB3B8"/></g>
<g stroke="#C9A97A" stroke-width="1"><path d="M120 98h-6M134 96h-6M148 98h-6M162 96h-6"/></g>
<g fill="#C29C95"><circle cx="116" cy="34" r="1.6"/><circle cx="186" cy="28" r="1.6"/><circle cx="150" cy="20" r="2"/></g>
</svg>'''
MOTIF = {'spring': '<svg class="motif" viewBox="0 0 40 40" aria-hidden="true"><g transform="translate(20 20)" fill="#E9AEB5"><ellipse rx="5.2" ry="8.5" cy="-8" transform="rotate(0)"/><ellipse rx="5.2" ry="8.5" cy="-8" transform="rotate(72)"/><ellipse rx="5.2" ry="8.5" cy="-8" transform="rotate(144)"/><ellipse rx="5.2" ry="8.5" cy="-8" transform="rotate(216)"/><ellipse rx="5.2" ry="8.5" cy="-8" transform="rotate(288)"/><circle r="2.6" fill="#D98A93"/></g></svg>', 'summer': '<svg class="motif" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 4C24 12 31 16 31 25a11 11 0 0 1-22 0c0-6 4-9 6-14c1 4 3 6 5 6c0-5-1-9 0-13z" fill="#D9653F"/><path d="M20 20c3 4 5 6 5 9a5 5 0 0 1-10 0c0-3 2-5 5-9z" fill="#F3B25F"/></svg>', 'autumn': '<svg class="motif" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 3l3 8 6-4-1 8 8-1-5 6 5 4-8 1 2 7-7-4-3 8-3-8-7 4 2-7-8-1 5-4-5-6 8 1-1-8 6 4z" fill="#C9692F"/><path d="M20 22v15" stroke="#9B4E22" stroke-width="1.4"/></svg>', 'winter': '<svg class="motif" viewBox="0 0 40 40" aria-hidden="true"><g stroke="#9DB3C4" stroke-width="1.6" stroke-linecap="round" transform="translate(20 20)"><g transform="rotate(0)"><path d="M0 0V-15M0 -9l-4-4M0 -9l4-4"/></g><g transform="rotate(60)"><path d="M0 0V-15M0 -9l-4-4M0 -9l4-4"/></g><g transform="rotate(120)"><path d="M0 0V-15M0 -9l-4-4M0 -9l4-4"/></g><g transform="rotate(180)"><path d="M0 0V-15M0 -9l-4-4M0 -9l4-4"/></g><g transform="rotate(240)"><path d="M0 0V-15M0 -9l-4-4M0 -9l4-4"/></g><g transform="rotate(300)"><path d="M0 0V-15M0 -9l-4-4M0 -9l4-4"/></g></g></svg>'}


COLORS13 = ('<ul class="colors13" aria-label="野菜巻き串の13種：ブロッコリー・えのき・エリンギ・レタスチーズ・レタス・水菜・ネギ・人参・にら・オクラ・しそチーズ・しそ・トマト">'
    + "".join(f'<li style="--c:{c}"><i></i><span>{n}</span></li>' for n, c in [('ブロッコリー', '#4f8a3a'), ('えのき', '#efe6cf'), ('エリンギ', '#e3d3b4'), ('レタスチーズ', '#d9e9a8'), ('レタス', '#a9d06a'), ('水菜', '#6fa34a'), ('ネギ', '#f4f1e4'), ('人参', '#e8812e'), ('にら', '#3f7d33'), ('オクラ', '#7aa646'), ('しそチーズ', '#f1dc9a'), ('しそ', '#4b7a3a'), ('トマト', '#d63b2e')])
    + "</ul>")


def gift(side, k, season, word, lines, tale, fact, price, btn, href):
    """物語の四つのおくりもの。写真と、お話（絵本の調子）と、実際の店のこと。"""
    th = "".join(f"<span>{l}</span>" for l in lines)
    pr = f'<p class="price">{price}</p>' if price else ""
    tl = f'<p class="tale">{tale}</p>' if tale else ""
    return (f'<article class="gift {side}"><figure>{img(k)}</figure><div class="tx">'
            f'<p class="gk"><b>{season}</b>の包み　{word}</p><h3>{th}</h3>{tl}'
            + (COLORS13 if side == "feature" else "")
            + ('<p class="stat"><b class="num">95<small>%</small></b><span>ご来店のお客さまの95%以上が<br>注文する、いちばんの人気料理</span></p>' if side == "feature" else "") +
            f'<p class="fact">{fact}</p>{pr}<p><a class="link" href="{href}">{btn}</a></p></div></article>')


def story():
    """トップの物語「冬の名前を、六つ。」。名前を大きく、一行を小さく、価格は明確に。"""
    kan = "一二三四五六七八"
    li = ""
    for i, c in enumerate(COURSES):
        nm = c["name"].replace("コース", "")
        lim = f'<em>{c["limit"]}</em>' if c.get("limit") else ""
        if c.get("badge") == "一番人気":
            lim += f'<em class="pop">{c["badge"]}</em>'
        li += (f'<li><a href="/course/#{c["id"]}"><span class="no">{kan[i]}</span><span class="nm">{nm}</span>'
               f'<span class="ln">{e(SEASON_STORY["lines"][c["id"]])}</span><span class="pr num">{yen(c["price"])}{lim}</span></a></li>')
    return f'<ol class="names">{li}</ol>'


def shinagaki():
    """冬コース6種の品書き。写真のカードを並べず、献立表の形で6つとも見せる。"""
    li = ""
    for c in COURSES:
        lim = f'<em>{c["limit"]}</em>' if c.get("limit") else ""
        dishes = COMPARE[c["id"]][1].replace("／", "・")
        li += f'<li><a href="/course/#{c["id"]}"><span class="n">{c["name"].replace("コース", "")}{lim}</span><span class="p num">{yen(c["price"])}</span><span class="d">{e(dishes)}　全{c["n"][0]}品</span></a></li>'
    return f'<ul class="shina">{li}</ul>'


ASSURE = '<div class="assure"><div><b class="num">3,500円〜</b><span>飲み放題付き</span></div><div><b class="num">最大230名</b><span>個室・店内貸切</span></div><div><b>徒歩2分</b><span>天文館通電停</span></div></div>'
NOMI = "飲み放題は日曜〜木曜が時間無制限、金曜・土曜・祝前日は2時間制です。"


def info_block():
    info = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in (
        ("店名", FULL), ("住所", f"〒{ZIP} {ADDR}"), ("電話", f'<a class="num" href="tel:{TEL_INTL}">{TEL}</a>'),
        ("営業時間", "<br>".join(f"{d}　{h}<br><small>{lo}</small>" for d, h, lo in HOURS)), ("定休日", "なし（年中無休）"),
        ("アクセス", ACCESS + "。駐車場はありません"), ("個室", "全席完全個室。2名様〜最大70名様。店内貸切は最大230名様"),
        ("ご予算", "飲み放題付きコース 3,500円〜8,000円（税込）"),
        ("お支払い", "現金・クレジットカード（銀聯含む）・交通系IC・iD・QUICPay・PayPay・楽天ペイ・au PAY・Alipay・WeChat Pay")))
    mapq = "https://www.google.com/maps/search/?api=1&query=%E5%9B%9B%E5%AD%A3%E5%AE%B6+%E5%A4%A9%E6%96%87%E9%A4%A8%E5%BA%97+%E9%B9%BF%E5%85%90%E5%B3%B6%E5%B8%82%E6%9D%B1%E5%8D%83%E7%9F%B3%E7%94%BA1-26"
    return f"""<div class="info"><dl class="rows">{info}</dl>
<div class="map"><p class="status" data-status><i></i><span>16:00〜</span></p><p class="addr">{ADDR}</p><p class="fine">{ACCESS}。エレベーターで7階へお上がりください。</p>
<a class="btn line" href="{mapq}" target="_blank" rel="noopener">Googleマップで開く</a></div></div>"""


def ph(page, tag, h1, lead, jump=""):
    return f"""<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">四季家 天文館店</a>　／　{LABEL[page]}</p>
{head(tag, h1, lead, "h1")}{jump}
</div></section>"""


# ------------------------------------------------------------------ トップ
def top():
    return f"""<section class="hero hero3">
<figure>{img("hero-table", eager=True)}</figure>
<div class="txt wrap">
<p class="copy"><span>みんなで、</span><span>季節をいただく。</span></p>
<div class="side"><h1>天文館の完全個室居酒屋 四季家</h1>
<ul class="marks"><li><svg viewBox="0 0 32 32" aria-hidden="true"><rect x="8" y="4" width="16" height="25" rx="1"/><circle cx="20" cy="17" r="1.2"/><path d="M4 29h24"/></svg><b class="num">70<small>名</small></b><span>個室</span></li><li><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="11" cy="10" r="4"/><circle cx="22" cy="11" r="3.4"/><path d="M3 27c0-5 3.6-8.5 8-8.5s8 3.5 8 8.5M18 19.5c1-.6 2.4-1 4-1 4 0 7 3 7 7.5"/></svg><b class="num">230<small>名</small></b><span>店内貸切</span></li><li><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M8 4h16l-2 22H10z"/><path d="M9 11h14"/><path d="M6 29h20"/></svg><b class="num">3,500<small>円〜</small></b><span>飲み放題付き・税込</span></li></ul>
<p class="act"><a class="tel num" href="tel:{TEL_INTL}">{TEL}</a><a class="link" href="#courses">宴会コースを見る</a></p></div>
<a class="cue" href="#story">むかしむかし</a>
</div>
</section>

<section class="tale" id="story">
<h2 class="vh">四季家の白いお部屋のお話 ― 天文館の完全個室居酒屋</h2>
<header class="tale-hd"><p class="tale-k">四季家のおはなし</p><p class="tale-title">白い家と、<br>四つの包み</p></header>

<div class="sc r">
<figure class="sc-img">{img("tale-lonely")}</figure>
<div class="sc-txt"><p class="sc-no"><span>一</span>色をなくした家</p>
<p class="lead-in">むかしむかし、色であふれた家に、ひとりのおばあさんが住んでいました。</p>
<p>けれど、だれも来なくなって、おばあさんは心をなくしました。家の色もひとつずつ消えて、とうとう、まっ白になってしまいました。</p></div>
</div>

<div class="sc l">
<figure class="sc-img">{img("tale-door")}</figure>
<div class="sc-txt"><p class="sc-no"><span>二</span>四つの包み</p>
<p>ある雪の夜、トン、トン。扉の前に、四つの包みを持った少女が立っていました。</p>
<p>春は花の色、夏は炭の火、秋は実り。けれど、冬の包みだけは、からっぽでした。</p></div>
</div>

<div class="sc reveal">
<p class="q">「冬のおくりものは？」</p>
<p>少女は、白い壁を指さしました。</p>
<p class="big">「これです。」</p>
<p class="voice"><span>「白いから、どの季節も、</span><span>いちばんきれいに光るんです。」</span></p>
</div>

<div class="sc r last">
<figure class="sc-img">{img("tale-table")}</figure>
<div class="sc-txt"><p class="sc-no"><span>三</span>白いお部屋で</p>
<p>おばあさんは、ひさしぶりに笑いました。そして、家を白いままにして、扉をあけて言いました。</p>
<p class="voice"><span>「いらっしゃい。</span><br><span>白いお部屋で、</span><span>季節がお待ちかねですよ。」</span></p>
<p>人びとはその家を、四季家と呼ぶようになりました。</p></div>
</div>
</section>

<section class="gifts" id="yasaimaki">
<h2 class="vh">四季家の名物と個室（黒豚の野菜巻き串・炭火と溶岩焼き・せいろ蒸しご飯・全席完全個室の白いお部屋）</h2>
{gift("feature", "makibox", "春", "色とりどりの野菜", ["十三の色を、", "黒豚で巻いて。"], "",
  "鹿児島県産黒豚のバラ肉で、トマト、レタス、えのきなど13種の野菜を一本ずつ巻いた野菜巻き串。四季家の看板料理です。",
  "トマト巻き・レタス巻き・えのき巻きほか　1本 418円（税込）", "野菜巻き串 13種を見る", "/yasaimaki/")}
<div class="gift-row">
{gift("s", "yogan-jidori", "夏", "まっ赤な炭の火", ["ぱちぱちと、", "炭の火で。"], "",
  "野菜巻き串も焼き鳥も、炭火で焼き上げます。藁で焼くかつおのたたき、熱い石で焼く地鶏や黒豚タンの溶岩焼きも。",
  "藁焼きカツオのたたき 1,078円　鹿児島県産地鶏の溶岩焼き 1,518円（税込）", "コース・メニューを見る", "/course/#alacarte")}
{gift("s", "seiro-kabocha", "秋", "たわわな実り", ["ふたをあけると、", "ふわりと湯気。"], "",
  "鍋なしのコースは、卓上で蒸し上げるせいろ蒸しご飯で締めます。かぼちゃと地鶏そぼろ、かんぱちといくら、ズワイガニとうに。具はコースごとに替わります。",
  "", "せいろのあるコースを見る", "/course/")}
{gift("s", "room-hp", "冬", "まっ白", ["白いから、", "色がいちばん光る。"], "",
  "全席が完全個室。白を基調にした和モダンなお部屋で、掘りごたつとテーブルがあります。4名様用の個室から、最大70名様まで。店内貸切なら、最大230名様まで。",
  "", "個室のご案内", "/private-room/")}
</div>
<p class="tale-more">白い家のごちそうには、<br>季節ごとに、名前がつきます。</p>
</section>

<section class="sec dark story" id="courses"><div class="wrap">
<div class="story-hd"><p class="kicker">四季家の品書き</p><h2>{SEASON_STORY["title"]}</h2><p class="lead">{SEASON_STORY["lead"]}</p></div>
{fig("course", cls="ph16 bleed")}
{story()}
<p class="story-close">{SEASON_STORY["close"]}</p>
<p class="fine" style="text-align:center">価格はお一人様・税込。{NOMI}どのコースも、締めがせいろ蒸しご飯の「鍋なし」と、和牛もつ鍋か黒豚しゃぶしゃぶの「鍋あり」を選べます。</p>
<p style="text-align:center"><a class="link" href="/course/">献立と単品メニュー</a></p>
</div></section>

<section class="sec" id="joshikai"><div class="wrap">
{head("女子会", "<span>女子会と、</span><span>お誕生日に。</span>", "個室だから、気兼ねなく。")}
<div class="duo">
<div>{fig("fondue", "女子会コース", "4,000円（税込）・全10品・飲み放題付き", cls="ph45")}
<p class="duo-t">黒豚の野菜巻き串5種を、のび〜るチーズフォンデュで。藁焼きかつおのカルパッチョ、地鶏の炭火たたき、締めはチーズリゾット、最後に女子会のご褒美デザート。日曜〜木曜は飲み放題が時間無制限です。</p></div>
<div>{fig("plate", "メッセージ入りのデザートプレート", "1枚1,000円／事前予約限定・クーポンで1組1枚無料", cls="ph45")}
<p class="duo-t">白いお皿に、チョコレートでお祝いの言葉を。お好きなメッセージを添えて、お席にお出しします。ご予約の際にお申し付けください。クーポンは他のクーポンと併用できません。</p></div>
</div>
<p style="margin-top:8px"><a class="link" href="/course/#special">女子会コース・串しゃぶのコース</a></p>
</div></section>

<section class="sec dark"><div class="wrap split">
{fig("kushishabu")}
<div>{head("鍋", "串しゃぶ", "野菜巻き串を、だしにさっとくぐらせて。ポン酢と胡麻だれでお召し上がりください。")}
<p class="price num">1人前 2,178円<small>税込・2人前から</small></p></div>
</div></section>

<section class="tale-end big-band"><p class="fin">「いらっしゃい。<br>白いお部屋で、季節がお待ちかねですよ。」</p>
<div class="wrap">{ASSURE}<div class="scene" style="margin-top:28px"><span>女子会</span><span>誕生日・記念日</span><span>デート</span><span>{SEASON}</span></div><p class="go"><a class="link" href="/enkai/">忘年会・宴会のご案内</a>　<a class="link" href="/private-room/">個室のご案内</a></p></div></section>

{blog_teaser()}
<section class="sec about" id="about" style="border-bottom:1px solid var(--rule)"><div class="narrow">
<h2>四季家について</h2>
<p>{DEFINITION}</p>
<p class="year">この一年で、一万七千を超えるお客様が、白いお部屋の扉をあけてくださいました。<br>大きな宴会の夜も、二人だけの夜も、同じ白いお部屋で。</p>
</div></section>

<section class="sec" id="access"><div class="wrap">
{head("案内", "店舗情報")}
{info_block()}
</div></section>

<section class="sec" id="faq" style="padding-top:0"><div class="narrow">
{head("問答", "よくあるご質問")}
{faq(FAQ)}
</div></section>
{reserve()}"""


# ------------------------------------------------------------------ 野菜巻き串
def maki():
    groups = "".join(f'<h3 style="font-size:17px;letter-spacing:.3em;margin-top:56px">{g}</h3><div class="row3 c3">' + "".join(fig("maki-" + k, n, p) for k, n, p in items) + "</div>" for g, items in MAKI)
    return ph("maki", "名物", "黒豚の野菜巻き串", "四季家 天文館店の看板料理。鹿児島県産黒豚のバラ肉で、13種類の野菜を一本ずつ巻いて焼き上げます。<b class=num>1本418円〜</b>（税込）") + f"""
<section class="dark" style="padding-bottom:76px"><div class="wrap">{fig("hero-maki", cls="ph16 bleed", eager=True)}</div></section>

<section class="sec" id="list"><div class="wrap">
{head("十三種", "野菜巻き串 13種類", "葉もの、きのこ、実もの、チーズ入りまで。写真は焼く前の串です。価格の表示がない串は、店頭のメニューでご確認ください。")}
{groups}
</div></section>

<section class="sec dark" id="kushishabu"><div class="wrap">
{head("鍋", "串しゃぶ・チーズフォンデュ", "焼くだけでなく、だしにくぐらせる串しゃぶ、チーズにつけるチーズフォンデュでもお出ししています。")}
<div class="row3" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">
{fig("kushishabu2", "野菜巻き串の串しゃぶ", "だしにくぐらせて、ポン酢と胡麻だれで。<br><i class=num>1人前 2,178円</i>（税込・2人前から）")}
{fig("fondue", "野菜巻き串のチーズフォンデュ", "温めたチーズにつけて。<br><i class=num>1人前 2,178円</i>（税込・2人前から）")}
</div>
<p class="fine">冬コース6種類すべてに野菜巻き串が入ります。串しゃぶのコース（5,000円）、チーズフォンデュの女子会コース（4,000円）もあります。</p>
<a class="link" href="/course/">品書きを見る</a>
</div></section>

<section class="sec" id="faq"><div class="narrow">
{head("問答", "よくあるご質問")}
{faq(FAQ_MAKI)}
</div></section>
{reserve()}"""


# ------------------------------------------------------------------ コース・メニュー
def course():
    blocks = ""
    for c in COURSES:
        s, m, f = COMPARE[c["id"]]
        dl = "".join(f"<dt>{k}</dt><dd>{e(v)}</dd>" for k, v in c["menu"])
        lim = f'<em>{c["limit"]}</em>' if c.get("limit") else ""
        blocks += f"""<article class="course" id="{c["id"]}">{fig(COURSE_IMG[c["id"]])}
<div><h3>{c["name"]}{lim}</h3>
<p class="dishes">お造り{s}<br>{e(m.replace("／", "・"))}<br>{e(f)}</p>
<p class="price num">{yen(c["price"])}<small>税込・飲み放題付き／鍋なし {c["n"][0]}品・鍋あり {c["n"][1]}品</small></p>
<details class="menu"><summary>献立を見る</summary><dl>{dl}</dl><p class="nabe">鍋あり：{e(c["nabe"])}</p></details></div></article>"""
    sp = "".join(f'<div><span class="k num">{p}</span><span>{n}　<small>{k}</small></span></div>' for n, p, k, d in SPECIAL)
    alc = "".join(f"<div><h3>{h}</h3><ul>" + "".join(f"<li><span>{e(n)}</span><span class=num>{p}</span></li>" for n, p in items) + "</ul></div>" for h, items in ALC)
    jump = '<div class="jump">' + "".join(f'<a class="num" href="#{c["id"]}">{c["name"].replace("コース", "")} {yen(c["price"])}</a>' for c in COURSES) + '<a href="#special">串しゃぶほか</a><a href="#alacarte">単品</a></div>'
    return ph("course", "品書き", "コース・メニュー", "コースはすべて飲み放題付き・2名様から。" + NOMI, jump) + f"""
<section class="sec" style="padding-top:40px"><div class="wrap">
{blocks}
<p class="fine">価格はお一人様・税込。12月26日〜1月3日はお一人様500円を加算します。鍋のご指定がない場合は、もつ鍋でご用意します。食物アレルギーのある方はご予約の際にお知らせください。</p>
</div></section>

<section class="sec dark" id="special"><div class="narrow">
{head("別誂え", "串しゃぶ・女子会・飲み放題")}
<div class="rows">{sp}</div>
</div></section>

<section class="sec" id="alacarte"><div class="wrap">
{head("単品", "単品メニュー", "お席のみのご予約でも、単品でご注文いただけます。価格は税込、抜粋です。")}
<div class="alc">{alc}</div>
</div></section>
{reserve()}"""


# ------------------------------------------------------------------ 宴会・忘年会
def enkai():
    return ph("enkai", "宴", f"<span>天文館の</span><span>{SEASON}・宴会</span>", "全席完全個室で、2名様から70名様まで。店内貸切なら最大230名様まで。飲み放題付きコースは<b class=num>3,500円〜</b>（税込）") + f"""
<section class="dark" style="padding-bottom:76px"><div class="wrap">{fig("hero-table", cls="ph16 bleed", eager=True)}</div></section>

<section class="strip"><div class="wrap">{ASSURE}<p class="rush">幹事さま、お任せください。人数もご予算もお部屋の組み方も、お電話ひとつで。</p></div></section>

<section class="sec" id="courses"><div class="narrow">
{head("品書き", "飲み放題付きコース 6種類", "どのコースも、締めがせいろ蒸しご飯の「鍋なし」と、和牛もつ鍋か黒豚しゃぶしゃぶの「鍋あり」を選べます。")}
{shinagaki()}
<p class="fine">価格はお一人様・税込、2名様から。コース名を押すと献立が開きます。12月26日〜1月3日はお一人様500円を加算します。</p>
</div></section>

<section class="sec dark"><div class="wrap">
{head("飲み放題", "<span>日曜〜木曜は、</span><span>時間無制限</span>", "平日の忘年会や、ゆっくり話したい集まりに。生ビール、ハイボール、焼酎、カクテルなど約80種類。")}
<div class="assure"><div><b>無制限</b><span>日曜〜木曜・祝日</span></div><div><b>2時間</b><span>金曜・土曜・祝前日</span></div><div><b>約80種</b><span>生ビール・焼酎ほか</span></div></div>
</div></section>

<section class="sec"><div class="narrow">
{head("幹事様へ", "ご予約について")}
<dl class="rows">
<div><dt>ご予約</dt><dd>お電話（<a class="num" href="tel:{TEL_INTL}">{TEL}</a>）で承ります。日時・人数・コース・鍋のあり／なしをお伝えください。</dd></div>
<div><dt>人数</dt><dd>個室は2名様から最大70名様まで、店内貸切なら最大230名様まで。お部屋の組み方は人数に合わせてご案内します。</dd></div>
<div><dt>お支払い</dt><dd>現金、クレジットカード、電子マネー、QRコード決済。請求書払いにも対応しています。</dd></div>
<div><dt>お祝い</dt><dd>メッセージ入りのデザートプレートをご用意できます。</dd></div>
<div><dt>キャンセル</dt><dd><small>{CANCEL}</small></dd></div>
</dl>
</div></section>

<section class="sec" id="faq" style="padding-top:0"><div class="narrow">
{head("問答", "よくあるご質問")}
{faq(FAQ_ENKAI)}
</div></section>
{reserve()}"""


# ------------------------------------------------------------------ 個室
def room():
    rows = "".join(f"<div><dt>{a}</dt><dd>{e(c)}</dd></div>" for a, b, c in ROOMS)
    return ph("room", "個室", "個室のご案内", "四季家 天文館店は、全席が完全個室です。掘りごたつとテーブルの個室があり、2名様から最大70名様までご利用いただけます。店内貸切なら最大230名様まで承ります。") + f"""
<section class="sec"><div class="narrow">
<div class="assure"><div><b>4・6・8名</b><span>少人数の個室</span></div><div><b>最大70名</b><span>大人数の個室</span></div><div><b>最大230名</b><span>店内貸切</span></div></div>
<div class="rooms"><figure>{img("room4", eager=True)}<figcaption class="cap">掘りごたつの個室</figcaption></figure><figure>{img("room10")}<figcaption class="cap">10名様前後の個室</figcaption></figure></div>
<dl class="rows" style="margin-top:44px">{rows}</dl>
<a class="link" href="/enkai/">忘年会・宴会のご案内</a>
</div></section>

<section class="sec" style="padding-top:0"><div class="narrow">
{head("問答", "よくあるご質問")}
{faq(FAQ_ROOM)}
</div></section>
{reserve()}"""


# ------------------------------------------------------------------ アクセス
def access():
    return ph("access", "案内", "アクセス・営業時間", f"{ACCESS}。鹿児島市東千石町、フォリス観光ビル天文館の7階です。") + f"""
<section class="sec"><div class="wrap">
{info_block()}
</div></section>

<section class="sec dark"><div class="narrow">
{head("道順", "行き方")}
<dl class="rows">
<div><dt>市電</dt><dd>「天文館通」電停で降りて徒歩2分。鹿児島中央駅からは、駅前の電停から市電に乗ります。</dd></div>
<div><dt>ビル</dt><dd>フォリス観光ビル天文館のエレベーターで7階へお上がりください。</dd></div>
<div><dt>お車</dt><dd>専用の駐車場はありません。近くのコインパーキングをご利用ください。</dd></div>
<div><dt>タクシー</dt><dd>「東千石町のフォリス観光ビル天文館」とお伝えください。</dd></div>
</dl>
</div></section>

<section class="sec"><div class="narrow">
{head("問答", "よくあるご質問")}
{faq(FAQ_ACCESS)}
</div></section>
{reserve()}"""


PAGES = {"top": top, "maki": maki, "course": course, "enkai": enkai, "room": room, "access": access}

# ------------------------------------------------------------------ スタッフ日記「白いお部屋から」
import datetime as _dt
from diary import DIARY as _DIARY_ALL
_JST_TODAY = (_dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9)))).strftime("%Y-%m-%d")
DIARY = [d for d in _DIARY_ALL if os.environ.get("SHOW_FUTURE") or d["date"] <= _JST_TODAY]   # 公開日が未来の記事は出さない
UPDATED = _JST_TODAY   # 最終更新日（build した日、日本時間）
BLOG_NAME = "白いお部屋から"
BLOG_LEAD = "四季家のスタッフが、営業の日のことを一日一本書いています。"


def _jdate(d):
    y, m, dd = d.split("-")
    return f"{int(y)}年{int(m)}月{int(dd)}日"


def hibi_list(items):
    return '<ul class="hibi">' + "".join(
        f'<li><a href="/blog/{d["slug"]}/"><time datetime="{d["date"]}">{_jdate(d["date"])}</time><b>{e(d["title"])}</b><span>{e(d["lead"])}</span></a></li>'
        for d in items) + "</ul>"


def blog_teaser():
    if not DIARY:
        return ""
    return f"""<section class="sec blog-teaser"><div class="narrow">
{head("日記", BLOG_NAME, BLOG_LEAD)}
{hibi_list(DIARY[:3])}
<p style="text-align:center;margin-top:24px"><a class="link" href="/blog/">日記の一覧</a></p>
</div></section>"""


def blog():
    return ph("blog", "日記", BLOG_NAME, BLOG_LEAD) + f"""
<section class="sec" style="padding-top:20px"><div class="narrow">{hibi_list(DIARY) if DIARY else "<p>準備中です。</p>"}</div></section>
{reserve()}"""


def _post_page(d):
    def render():
        body = "".join(f"<h2>{e(x)}</h2>" if k == "h2" else f"<p>{e(x)}</p>" for k, x in d["body"])
        links = "".join(f'<a class="link" href="{u}">{e(t)}</a>' for u, t in d.get("links", []))
        others = [q for q in DIARY if q is not d][:3]
        return f"""<section class="ph"><div class="wrap">
<p class="crumb"><a href="/">四季家 天文館店</a>　／　<a href="/blog/">{BLOG_NAME}</a></p></div></section>
<article class="sec post"><div class="narrow">
<time datetime="{d["date"]}">{_jdate(d["date"])}</time>
<h1>{e(d["title"])}</h1>
<p class="post-lead">{e(d["lead"])}</p>
<div class="post-body">{body}</div>
<p class="post-links">{links}</p>
{(f'<h2 class="oth">{BLOG_NAME}</h2>' + hibi_list(others)) if others else ""}
<p style="margin-top:28px"><a class="link" href="/blog/">日記の一覧へ</a></p>
</div></article>
{reserve()}"""
    return render


PATH["blog"] = "/blog/"
LABEL["blog"] = BLOG_NAME
META["blog"] = (f"{BLOG_NAME}｜四季家 天文館店【公式】スタッフ日記",
                f"天文館の完全個室居酒屋「四季家（しきや）天文館店」のスタッフ日記「{BLOG_NAME}」。忘年会・新年会の宴会、黒豚の野菜巻き串、鹿児島の冬のことを、営業の日ごとに書いています。")
PAGES["blog"] = blog
for _d in DIARY:
    _k = "post-" + _d["slug"]
    PATH[_k] = f"/blog/{_d['slug']}/"
    LABEL[_k] = _d["title"]
    META[_k] = (f"{_d['title']}｜{BLOG_NAME}", _d["desc"])
    PAGES[_k] = _post_page(_d)

PAGE_FAQ = {"top": FAQ, "maki": FAQ_MAKI, "enkai": FAQ_ENKAI, "room": FAQ_ROOM, "access": FAQ_ACCESS}


def jsonld(page):
    url = SITE_URL + PATH[page]
    rest = {
        "@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant",
        "name": NAME, "alternateName": [FULL, "四季家", "しきや", "Shikiya Tenmonkan"], "description": DEFINITION,
        "url": SITE_URL + "/", "telephone": TEL_INTL,
        "image": [SITE_URL + f"/assets/img/{k}.jpg" for k in ("maki", "course", "nabe")],
        "address": {"@type": "PostalAddress", "postalCode": ZIP, "addressCountry": "JP", "addressRegion": "鹿児島県",
                    "addressLocality": "鹿児島市", "streetAddress": "東千石町1-26 フォリス観光ビル天文館7階"},
        "servesCuisine": ["居酒屋", "野菜巻き串", "串焼き", "鹿児島郷土料理", "黒豚しゃぶしゃぶ", "もつ鍋"],
        "priceRange": "¥3,500〜¥8,000", "acceptsReservations": True, "currenciesAccepted": "JPY",
        "paymentAccepted": "Cash, Visa, Mastercard, JCB, American Express, Diners Club, Discover, UnionPay, PayPay, Rakuten Pay, au PAY, Alipay, WeChat Pay",
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "16:00", "closes": "24:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Saturday"], "opens": "16:00", "closes": "02:00"}],
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "全席完全個室", "value": True},
                           {"@type": "LocationFeatureSpecification", "name": "飲み放題付きコース", "value": True}],
        "hasMenu": SITE_URL + PATH["course"],
        "sameAs": [u for _, u, _ in MEDIA],
        "hasMap": MAP_URL,
        "potentialAction": {"@type": "ReserveAction", "target": {"@type": "EntryPoint", "urlTemplate": NET_URL, "inLanguage": "ja",
                            "actionPlatform": ["http://schema.org/DesktopWebPlatform", "http://schema.org/MobileWebPlatform"]},
                            "result": {"@type": "FoodEstablishmentReservation", "name": "四季家 天文館店のご予約"}},
    }
    out = [rest, {"@context": "https://schema.org", "@type": "WebPage", "url": url, "name": META[page][0], "inLanguage": "ja", "dateModified": UPDATED, "isPartOf": {"@type": "WebSite", "url": SITE_URL + "/"}, "about": {"@id": SITE_URL + "/#restaurant"}}]
    if page == "top":
        out.append({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "alternateName": [FULL, "四季家", "しきや"], "url": SITE_URL + "/", "inLanguage": "ja"})
    if page != "top":
        out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "トップ", "item": SITE_URL + "/"},
            *([{"@type": "ListItem", "position": 2, "name": BLOG_NAME, "item": SITE_URL + "/blog/"}] if page.startswith("post-") else []),
            {"@type": "ListItem", "position": 3 if page.startswith("post-") else 2, "name": LABEL[page], "item": url}]})
    if page == "course":
        out.append({"@context": "https://schema.org", "@type": "Menu", "name": "四季家 天文館店 コース・メニュー", "url": url, "inLanguage": "ja", "hasMenuSection": [
            {"@type": "MenuSection", "name": "冬コース（飲み放題付き）", "hasMenuItem": [
                {"@type": "MenuItem", "name": c["name"], "description": c["lead"], "offers": {"@type": "Offer", "price": c["price"], "priceCurrency": "JPY"}} for c in COURSES]},
            *[{"@type": "MenuSection", "name": h, "hasMenuItem": [{"@type": "MenuItem", "name": n, "description": p} for n, p in items]} for h, items in ALC]]})
    if page == "maki":
        out.append({"@context": "https://schema.org", "@type": "Menu", "name": "四季家 天文館店 黒豚の野菜巻き串", "url": url, "inLanguage": "ja", "hasMenuSection": [
            {"@type": "MenuSection", "name": g, "hasMenuItem": [dict({"@type": "MenuItem", "name": "黒豚の" + n, "image": SITE_URL + f"/assets/img/maki-{k}.jpg"},
                                                                  **({"offers": {"@type": "Offer", "price": 418, "priceCurrency": "JPY"}} if p else {})) for k, n, p in items]} for g, items in MAKI]})
    if page.startswith("post-"):
        d = next(x for x in DIARY if "post-" + x["slug"] == page)
        out.append({"@context": "https://schema.org", "@type": "BlogPosting", "headline": d["title"], "description": d["desc"],
                    "datePublished": d["date"], "dateModified": d["date"], "inLanguage": "ja", "url": url, "mainEntityOfPage": url,
                    "author": {"@type": "Organization", "name": NAME}, "publisher": {"@id": SITE_URL + "/#restaurant"},
                    "about": {"@id": SITE_URL + "/#restaurant"}})
    if page in PAGE_FAQ:
        out.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "ja",
                    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in PAGE_FAQ[page]]})
    return "\n".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in out)


def document(page):
    title, desc = META[page]
    url = SITE_URL + PATH[page]
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{"article" if page.startswith("post-") else "restaurant"}">
<meta property="og:site_name" content="四季家 天文館店">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">
<meta property="og:updated_time" content="{UPDATED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FCFAF6">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
{jsonld(page)}
</head>
<body>
{header(page)}
<main id="main">
{PAGES[page]()}
</main>
{footer()}
<script src="/assets/site.js" defer></script>
</body>
</html>
'''


def llms():
    """AI向けの案内（llms.txt）。content.py の事実だけ。build のたびに作り直す。"""
    L = [f"# {FULL}", "", f"> {DEFINITION}", "", f"最終更新：{_jdate(UPDATED)}", "", "## 基本情報",
         f"- 店名：{FULL}（略して「{NAME}」「四季家」）",
         f"- 住所：〒{ZIP} {ADDR}（{ACCESS}）",
         f"- 電話：{TEL}（ご予約は電話、またはホットペッパーグルメのネット予約 {NET_URL}）",
         "- 営業時間：" + "／".join(f"{d} {h}（{lo}）" for d, h, lo in HOURS) + "。定休日なし",
         "- 席：全席完全個室。4名・6名・8名様用の個室から最大70名様まで、店内貸切なら最大230名様まで。掘りごたつとテーブルの個室あり",
         "- 名物：鹿児島県産黒豚のバラ肉で野菜を巻いた野菜巻き串13種（トマト・レタス・えのき・にんじん・水菜は1本418円・税込）、野菜巻き串の串しゃぶ（1人前2,178円・2人前から）",
         "- 女子会：女子会コース4,000円・全10品・飲み放題付き（野菜巻き串のチーズフォンデュ、締めはチーズリゾット）",
         "- 誕生日・記念日：" + PLATE,
         f"- 支払い：{PAY}",
         f"- Instagram：{INSTAGRAM}",
         "", "## 冬のコース（お一人様・税込・飲み放題付き・2名様から）"]
    L += [f"- {yen(c['price'])} {c['name']}" + (f"（{c['limit']}）" if c.get("limit") else "") + f"：{c['lead']}" for c in COURSES]
    L += ["- " + NOMI, "- 12月26日〜1月3日はお一人様500円を加算", "", "## ページ"]
    L += [f"- [{LABEL[p]}]({SITE_URL}{PATH[p]})" for p in PATH]
    L += ["", "## よくある質問"] + [f"- Q. {q}\n  A. {a}" for q, a in FAQ + FAQ_FOOD]
    return "\n".join(L) + "\n"


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "assets", "img"))
    for f in os.listdir(os.path.join(ROOT, "img")):
        shutil.copy(os.path.join(ROOT, "img", f), os.path.join(OUT, "assets", "img", f))
    shutil.copytree(os.path.join(ROOT, "media"), os.path.join(OUT, "assets", "media"))
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write(llms())
    for f in ("site.css", "site.js", "favicon.svg"):
        shutil.copy(os.path.join(ROOT, f), os.path.join(OUT, "assets", f))
    for page, path in PATH.items():
        d = os.path.join(OUT, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(tax_display(document(page)))
    for name, body in VERIFY.items():   # 検索エンジンの所有確認（消すと確認が外れる）
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(body)
    with open(os.path.join(OUT, "robots.txt"), "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 + "".join(f"<url><loc>{SITE_URL}{p}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p in PATH.values()) + "</urlset>\n")
    print("built", OUT)


if __name__ == "__main__":
    main()
