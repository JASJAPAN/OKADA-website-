# -*- coding: utf-8 -*-
"""炭炉庵 天文館店 サイトのビルド。
  cd src/sumiroan && python3 build.py
    → ../../dist/sumiroan/   本番用（言語ごとのURL、hreflang、構造化データ、サイトマップ）
    → preview.html           デザイン確認用の1ファイル（全言語・全ページ・写真を内蔵）
"""
import base64, html, io, json, os, re, shutil
from content import *
from blog import POSTS, BLOG_NAME, BLOG_LEAD
from diary import DIARY as _DIARY_ALL
from intl import STORY_ON, STORY, INTL, DISH_PRICE, COURSE_PRICES, CARD_JA
INTL_LANGS = list(INTL)
INTL_HREF = {c: "/" + INTL[c]["path"] for c in INTL}
ALL_LABEL = [("ja", "日本語", "/"), ("en", "English", "/en/")] + [(c, INTL[c]["label"], INTL_HREF[c]) for c in INTL]
import datetime as _dt
_JST_TODAY = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=9)).strftime("%Y-%m-%d")
DIARY = [p for p in _DIARY_ALL if p["date"] <= _JST_TODAY]   # 公開日が未来の記事は出さない
DIARY_NAME = "炭炉庵の毎日"

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "..", "dist", STORE_ID)

def _last_updated(*names):
    """献立・料金のファイルを最後に変えた日（git の記録）。取れなければ今日。"""
    import subprocess
    try:
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *names], cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        d = ""
    return d or _JST_TODAY[:10]
MENU_UPD = _last_updated("content.py")
MEDIA_ICON = {"ホットペッパーグルメ": "hp", "ぐるなび": "gn", "食べログ": "tb", "ヒトサラ": "hs", "Retty": "rt", "Instagram": "ig"}
PAGES = ["top", "course", "room"]
BLOG_PAGES = ["blog"] + ["post-" + p["slug"] for p in POSTS + DIARY]
PATH = {"top": "", "course": "course/", "room": "private-room/", "blog": "blog/"}
PATH.update({"post-" + p["slug"]: "blog/" + p["slug"] + "/" for p in POSTS + DIARY})
POST = {"post-" + p["slug"]: p for p in POSTS + DIARY}
T["t_blog"] = (f"{BLOG_NAME}｜炭炉庵 天文館店【公式】",) * 2
T["d_blog"] = (f"{BLOG_NAME}。{BLOG_LEAD}天文館の個室居酒屋 炭炉庵が、黒豚しゃぶしゃぶ、鹿児島県産の食材、宴会の幹事さま向けの話を書いています。",) * 2
for _k, _p in POST.items():
    T["t_" + _k] = (f'{_p["title"]}｜炭炉庵 天文館店',) * 2
    T["d_" + _k] = (_p["desc"],) * 2
    T["nav_" + _k] = (_p["title"],) * 2
IMGS = ["room6", "room8", "room6b", "room4", "hero", "lift", "set", "niku", "toro", "steak", "donabe", "buta", "tsukune", "katsu", "nankotsu", "kaki", "katsuo", "kibinago", "torisashi", "satsumaage", "kakuni", "warayaki", "gokai"]
PX = "data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400;1,500&family=Shippori+Mincho:wght@400;500;600&display=swap" rel="stylesheet">')


def e(s):
    return html.escape(s, quote=True)


class R:
    def __init__(self, lang, page, mode):
        self.lang, self.page, self.mode = lang, page, mode
        self.i = LANGS.index(lang)

    def t(self, k):
        return e(T[k][self.i])

    def x(self, tup):
        return e(tup[self.i])

    def base(self, lang=None):
        lang = lang or self.lang
        return "/" if lang == "ja" else f"/{lang}/"

    def href(self, page=None, anchor="", lang=None):
        page, lang = page or self.page, lang or self.lang
        if self.mode == "preview":
            return f'href="#{lang}-{page}" data-go="{lang}:{page}:{anchor}"'
        return f'href="{self.base(lang)}{PATH[page]}{"#" + anchor if anchor else ""}"'

    def img(self, key, eager=False, w=1200, h=1200):
        a = self.x(ALT[key])
        if self.mode == "preview":
            return f'<img src="{PX}" data-img="{key}" alt="{a}" width="{w}" height="{h}">'
        return f'<img src="/assets/img/{key}.jpg" alt="{a}" width="{w}" height="{h}"{"" if eager else " loading=\"lazy\""} decoding="async">'

    def hero_slides(self):
        """最初の画面で写真がゆっくり切り替わる（2枚目以降は読み込み後に取りに行く）"""
        if self.mode == "preview":
            return ""
        return "".join(f'<img class="sl" data-src="/assets/img/{k}.jpg" alt="" aria-hidden="true" width="1400" height="1400" decoding="async">' for k in HERO_SLIDES)

    def story(self):
        return story_html(self.lang, self.img, f'<a class="btn solid" data-cta="story" href="{NET_URL}" target="_blank" rel="noopener">{self.t("cta_net")}</a>')

    def langs_html(self):
        if self.mode == "preview":
            return ""
        return langs_html(self.lang)

    def room_gallery(self):
        i = 0 if self.lang == "ja" else 1
        return '<div class="rgal rv">' + "".join(f'<figure>{self.img(k, False, 800, 800)}<figcaption>{self.x(cap)}</figcaption></figure>' for k, cap in ROOM_PH) + '</div>'

    def yen(self, s):
        return f"{s}円" if self.lang == "ja" else f"¥{s}"

    def nuki(self, s):
        """単品の価格：日本語は「税抜 円（税込 円）」。税抜に戻せない価格と英語は税込のまま。"""
        if self.lang != "ja":
            return f"¥{s}"
        n = int(str(s).replace(",", "")); k = round(n / 1.1)
        if int(k * 1.1 + 0.5) != n:
            return f"{s}円"
        return f'{k:,}円<small class="zk">（税込{n:,}円）</small>'

    # ---------------------------------------------------------- 共通
    def header(self):
        t = self.t
        cur = lambda p: ' aria-current="page"' if p == self.page else ""
        other = "en" if self.lang == "ja" else "ja"
        nav = (f'<a {self.href("top")}{cur("top")}>{t("nav_top")}</a><a {self.href("course")}{cur("course")}>{t("nav_course")}</a>'
               f'<a {self.href("room")}{cur("room")}>{t("nav_room")}</a>'
               + (f'<a {self.href("blog")}{cur("blog")}>{t("nav_blog")}</a>' if self.lang == "ja" else "")
               + f'<a {self.href("top", "access")}>{t("nav_access")}</a>')
        return f'''<a class="skip" href="#main">{t("skip")}</a>
<header class="hd"><div class="wrap">
<a class="brand" {self.href("top")}><b>炭炉庵</b><span>Sumiroan</span></a>
<nav class="nav" aria-label="main">{nav}</nav>
<a class="lang" {self.href("top" if self.page in BLOG_PAGES else None, lang=other)} hreflang="{other}" lang="{other}">{LANG_LABEL[other]}</a>
<a class="call net" data-cta="header" href="{NET_URL}" target="_blank" rel="noopener">{t("cta_net_s")}</a><a class="call" href="tel:{TEL_INTL}">{TEL}</a>
<button class="burger" type="button" aria-label="menu" aria-expanded="false"><i></i><i></i><i></i></button>
</div></header>
<div class="drawer">{nav}<a {self.href("top", "reserve")}>{t("nav_reserve")}</a><a class="tel" href="{NET_URL}" target="_blank" rel="noopener">{t("cta_net")}</a><a class="tel" href="tel:{TEL_INTL}">{t("cta_call")}　{TEL}</a>{self.langs_html()}</div>'''

    def footer(self):
        t = self.t
        return f'''<footer class="ft"><div class="wrap">
<p class="name">炭炉庵</p><span class="lat">Sumiroan Tenmonkan</span>
<p class="addr">{e(STORE["full"])}<br>{self.x(STORE["addr"])}<br>{TEL}</p>
<div class="links"><a {self.href("top")}>{t("nav_top")}</a><a {self.href("course")}>{t("nav_course")}</a><a {self.href("room")}>{t("nav_room")}</a><a {self.href("top", "access")}>{t("nav_access")}</a><a {self.href("top", "reserve")}>{t("nav_reserve")}</a></div>
<div class="media"><p class="media-h">{t("media_h")}</p><div class="media-l">{"".join(f'<a href="{u}" target="_blank" rel="noopener"><img src="/assets/media/{MEDIA_ICON[n]}.png" alt="" width="30" height="30" loading="lazy"><span>{e(n)}</span></a>' for n, u in MEDIA)}</div></div>
{self.langs_html()}
<p style="margin-top:30px">{t("foot_note")}</p>
</div></footer>
<nav class="bar" aria-label="quick"><a class="main" data-cta="sticky" href="{NET_URL}" target="_blank" rel="noopener">{t("cta_net")}</a><a href="tel:{TEL_INTL}">{t("cta_call")}　{TEL}</a></nav>'''

    def head(self, k, h, intro=None, left=False, rule=False):
        t = self.t
        return f'<div class="head{" left" if left else ""}{" rule" if rule else ""} rv"><span class="kicker">{t(k)}</span><h2>{t(h)}</h2>{f"<p class=intro>{t(intro)}</p>" if intro else ""}</div>'

    def shina(self):
        li = []
        for c in COURSES:
            pop = f'<em>{self.x(c["name"])}</em>' if c["pop"] else ""
            nm = "" if c["pop"] else self.x(c["name"])
            cond = f'<span class="c">{self.x(c["days"])}</span>' if c["days"][0] != "毎日" else ""
            price = f'{c["price"]:,}<i>円</i>' if self.lang == "ja" else f'¥{c["price"]:,}'
            li.append(f'<li><span class="p num">{price}</span><span class="n">{nm}{pop}</span><span class="d">{self.x(SHINA[c["price"]])}</span>{cond}</li>')
        return '<ul class="shina rv">' + "".join(li) + "</ul>"

    def course_table(self):
        t, rows = self.t, []
        for c in [c for c in COURSES if not c.get("kaki")]:
            badge = f'<span class="badge">{self.x(c["name"])}</span>' if c["pop"] else f'<span class="cn">{self.x(c["name"])}</span>'
            cnt = f'{c["count"]}品' if self.lang == "ja" else f'{c["count"]} dishes'
            cond = self.x(c["days"]) if c["days"][0] != "毎日" else "—"
            rows.append(f'''<tr id="c{c['price']}"><th scope="row"><span class="p num">{self.yen(f"{c['price']:,}")}</span>{badge}<span class="ct">{cnt}</span></th>
<td data-l="{t("th_maguro")}">{self.x(c["maguro"])}</td><td data-l="{t("th_nabe1")}">{self.x(c["n1"])}</td>
<td data-l="{t("th_nabe0")}">{self.x(c["n0"])}</td><td data-l="{t("th_cond")}" class="{"none" if cond == "—" else "warn"}">{cond}</td></tr>''')
        head = "".join(f'<th scope="col">{t(k)}</th>' for k in ("th_price", "th_maguro", "th_nabe1", "th_nabe0", "th_cond"))
        rules = "".join(f"<li>{self.x(r)}</li>" for r in COURSE_RULES)
        k = [c for c in COURSES if c.get("kaki")][0]
        kaki = f'''<div class="seasonal"><span class="kicker">{t("seasonal_k")}</span><h3>{t("seasonal_h")}</h3></div><div class="kaki" id="c{k['price']}"><h3>{t("kaki_h")}　<span class="num">{self.yen(f"{k['price']:,}")}</span><small>{t("tax")}・{k["count"]}{"品" if self.lang == "ja" else " dishes"}</small></h3>
<p>{self.x(k["maguro"])}。{self.x(k["n0"])}。{self.x(k["n1"])}。</p></div>'''
        return f'''<p class="tcap">{t("lad_h")}</p><div class="ctable"><table><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
{kaki}<div class="rules"><h3>{t("rules_h")}</h3><ul>{rules}</ul></div>
<div class="rules"><h3>{t("cancel_h")}</h3><ul class="cancel">{"".join(f"<li>{e(r[0] if self.lang == chr(106)+chr(97) else r[1])}</li>" for r in CANCEL_RULES)}</ul><p class="note">{t("cancel_p")}</p></div>'''

    def menu(self, keys):
        out = []
        for k in keys:
            li = "".join(f'<li><span>{self.x(n)}</span><span class="num">{self.nuki(p)}</span></li>' for n, p in ALC[k])
            out.append(f'<div><h3>{self.t(k)}</h3><ul>{li}</ul></div>')
        return '<div class="menu">' + "".join(out) + "</div>"

    def dashi(self):
        li = "".join(f"<li>{self.x(d)}</li>" for d in DASHI)
        return f'<div class="dashi rv"><h3>{self.t("dashi_h")}</h3><p class="sub">{self.t("dashi_sub")}</p><ol>{li}</ol><p class="note">{self.t("dashi_note")}</p></div>'

    def form(self):
        t, L = self.t, self.lang
        times = "".join(f"<option>{h}:{m}</option>" for h in range(16, 23) for m in ("00", "30"))
        ppl = "".join(f"<option>{n}{t('people_unit')}</option>" for n in list(range(2, 21)) + [25, 30, 40, 50])
        crs = "".join(f'<option>{self.yen(f"{c["price"]:,}")} {self.x(c["name"])}（{self.x(k)}）</option>' for c in COURSES if not c.get("kaki")
                      for k in (("鍋なし", "no hot pot"), ("鍋あり", "hot pot")))
        crs += "".join(f'<option>{self.yen(f"{c["price"]:,}")} {self.x(c["name"])}</option>' for c in COURSES if c.get("kaki"))
        crs += f'<option>{t("c_seat")}</option><option>{t("c_ask")}</option>'
        sel = f'<option value="">{t("sel")}</option>'
        return f'''<div data-rsv-box hidden><form class="form" method="POST" action="{API_URL}/reserve" data-rsv novalidate>
<h3>{t("rsv_form_h")}</h3><p class="fp">{t("rsv_form_p")}</p>
<input type="hidden" name="store" value="{STORE_ID}"><input type="hidden" name="language" value="{L}">
<p class="hp"><label>Company<input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="g c3"><div><label for="d-{L}">{t("f_date")}</label><input id="d-{L}" type="date" name="date" required></div>
<div><label for="t-{L}">{t("f_time")}</label><select id="t-{L}" name="time" required>{sel}{times}</select></div>
<div><label for="p-{L}">{t("f_people")}</label><select id="p-{L}" name="people" required>{sel}{ppl}</select></div></div>
<div class="g"><div><label for="r-{L}">{t("f_room")}</label><select id="r-{L}" name="room"><option value="">—</option><option>{t("f_room1")}</option><option>{t("f_room2")}</option></select></div></div>
<div class="g"><div><label for="c-{L}">{t("f_course")}</label><select id="c-{L}" name="course" required>{sel}{crs}</select></div></div>
<div class="g c2"><div><label for="n-{L}">{t("f_name")}</label><input id="n-{L}" name="name" autocomplete="name" required></div>
<div><label for="e-{L}">{t("f_email")}</label><input id="e-{L}" type="email" name="email" autocomplete="email" required></div></div>
<div class="g"><div><label for="l-{L}">{t("f_tel")}</label><input id="l-{L}" type="tel" name="tel" autocomplete="tel"></div>
<div><label for="o-{L}">{t("f_note")}</label><textarea id="o-{L}" name="note"></textarea></div></div>
<label class="agree" for="a-{L}"><input id="a-{L}" type="checkbox" name="agree" value="yes" required><span>{t("f_agree")}</span></label>
<button class="btn solid" type="submit" data-label="{t("f_send")}" data-sending="{t("f_sending")}">{t("f_send")}</button>
<p class="msg" role="alert" data-err="{t("f_err")}" data-req="{t("f_req")}"></p></form>
<div class="done" hidden tabindex="-1"><h3>{t("done_h")}</h3><p>{t("done_p")}</p><ul></ul></div></div>'''

    def reserve(self):
        t = self.t
        return f'''<section class="sec kon" id="reserve"><div class="wrap rsv">
<span class="kicker">{t("rsv_k")}</span><h2>{t("rsv_h")}</h2><p class="intro">{t("rsv_p")}</p>
<p class="rsv-net"><a class="btn solid" data-cta="footer" href="{NET_URL}" target="_blank" rel="noopener">{t("cta_net")}</a><span>{t("net_note")}</span></p>
<p class="rsv-tn">{t("rsv_tel_note")}</p>
<a class="tel num" href="tel:{TEL_INTL}">{TEL}</a><p class="sub">{t("rsv_hours")}</p>
{self.form()}
</div></section>'''

    # ---------------------------------------------------------- トップ
    def top(self):
        t = self.t
        facts = "".join(f"<div><dt>{t(k + '_k')}</dt><dd>{t(k + '_v')}</dd></div>" for k in ("f1", "f2", "f3", "f4"))
        info = "".join(f"<div><dt>{t(k)}</dt><dd>{v}</dd></div>" for k, v in (
            ("i_name", e(STORE["full"]) + ("（すみろあん）" if self.lang == "ja" else f'<br>{self.x(STORE["name"])}')),
            ("i_addr", self.x(STORE["addr"]) + ("" if self.lang == "ja" else f'<br><span lang="ja">{STORE["addr_ja"]}</span>')),
            ("i_tel", f'<a href="tel:{TEL_INTL}">{TEL}</a>'),
            ("i_hours", t("i_hours_v")), ("i_closed", t("i_closed_v")), ("i_seats", t("i_seats_v")),
            ("i_access", t("i_access_v")), ("i_park", t("i_park_v")), ("i_pay", t("i_pay_v")),
            ("i_smoke", t("i_smoke_v")), ("i_otoshi", t("i_otoshi_v"))))
        faq = "".join(f"<details><summary>{self.x(q)}</summary><p>{self.x(a)}</p></details>" for q, a in FAQ)
        rooms = "".join(f"<li><span>{self.x(n)}</span><b class='num'>{c}<i>{t('room_unit')}</i></b></li>" for n, c, u in ROOMS)
        def lad(k):
            v = t(k + "_v")
            v = v.replace("円から", "<i>円より</i>") if self.lang == "ja" else v
            anc = {"lad1": "c3500", "lad2": "c4500", "lad3": "c5000"}[k]
            return f'<div><span>{t(k)}</span><b class="num">{v}</b><em>{t(k + "_d")}</em><small>{t(k + "_n")}</small><a class="llink" {self.href("course", anc)}>{t("lad_link")}</a></div>'
        def sig(no, k, media):
            pv = t(k + "_pv")
            if self.lang == "ja":
                pv = self.nuki(pv) + (f'〜{self.nuki("2,748")}' if k == "s3" else "")
            pr = f'<p class="pr">{t(k + "_p")}<span class="num">{pv}</span>{t(k + "_pn")}</p>'
            anc = {"s1": "c4500", "s2": "c5000", "s3": "alacarte"}[k]
            lk = f'<a class="tlink" {self.href("course", anc)}><span>{t(k + "_l")}</span><small>{t(k + "_ln")}</small></a>'
            return f'<article class="rv"><div class="ph-wrap">{media}</div><div class="tx"><p class="no">No.{no}</p><h3>{t(k + "_n")}</h3><p>{t(k + "_d")}</p>{pr}{lk}</div></article>'
        win = "".join(f'<figure>{self.img(k)}<figcaption><span class="n">{self.x(n)}</span><span class="num">{self.nuki(p)}</span></figcaption></figure>' for k, n, p in WINTER)
        hp = f'<span>{t("hero_price")}</span><b class="num">{t("hero_price_v")}</b>{"円より" if self.lang == "ja" else ""}<small>{t("hero_price_n").replace("&lt;br&gt;", "<br>")}</small>'
        return f'''<section class="hero"><figure class="hero-media">{self.img("hero", True, 1800, 1800).replace("<img ", "<img class=\"sl on\" ", 1)}{self.hero_slides()}</figure>
<div class="wrap hero-in">
<div class="hero-copy"><p class="where">{t("hero_k")}</p><p class="yago">{"炭炉庵" if self.lang == "ja" else "炭炉庵 Sumiroan"}</p>
<h1>{"".join("<span>"+x+"</span>" for x in t("hero_h").split("|"))}</h1>
<p class="lead"><b>{t("hero_p")}</b><span>{t("hero_p2")}</span></p>
<div class="btns"><a class="btn solid" data-cta="hero" href="{NET_URL}" target="_blank" rel="noopener">{t("cta_net")}</a><a class="btn" href="tel:{TEL_INTL}">{t("cta_call")}　{TEL}</a></div>
<p class="hlink"><a {self.href("course")}>{t("cta_course_t")}</a></p></div>
</div><p class="kanban" aria-hidden="true">炭炉庵</p></section>
{self.story()}

<section class="def"><div class="wrap rv"><span class="kicker">{t("def_k")}</span><h2>{t("def_h")}</h2><p>{t("def_p1")}</p><p>{t("def_p2")}</p>
<dl class="facts f4 rv"><div><dt>{t("fact0")}</dt><dd><b class="num">{VISITS[0]}</b>{t("fact0_u")}<small>{t("fact0_s")}</small></dd></div><div><dt>{t("fact1")}</dt><dd><b class="num">{REVIEW_SRC[2]}</b>{t("fact1_u")}<small>{t("fact1_s")}</small></dd></div><div><dt>{t("fact2")}</dt><dd><b class="num">{ROOM_TOTAL}</b>{t("fact2_u")}<small>{t("fact2_s")}</small></dd></div><div><dt>{t("fact3")}</dt><dd><b class="num">{MAX_GUESTS}</b>{t("fact3_u")}<small>{t("fact3_s")}</small></dd></div></dl>
</div></section>

<section class="sec" id="signature" style="padding-top:0"><div class="wrap">
{self.head("sig_k", "sig_h", rule=True)}
<div class="sig">
{sig(1, "s1", f'<figure>{self.img("set", False, 1800, 1800)}</figure>')}
{sig(2, "s2", f'<div class="duo">{self.img("toro")}{self.img("steak")}</div>')}
{sig(3, "s3", f'<div class="duo">{self.img("donabe")}{self.img("buta")}</div>')}
</div>
<div class="sanchi rv" id="kagoshima"><span class="kicker">{t("san_k")}</span><h3>{t("san_h")}</h3><p class="sp">{t("san_p")}</p>
<div class="sgrid">{"".join(f'<figure><span class="ph-wrap">{self.img(k)}</span><figcaption><small>{self.x(a)}</small><b>{self.x(b)}</b><span>{self.x(c)}</span></figcaption></figure>' for k, a, b, c in SANCHI_PH)}</div>
<p class="stea">{t("san_tea")}</p></div>
{self.dashi()}
</div></section>

<section class="sec paper" id="price"><div class="wrap">
{self.head("lad_k", "lad_h2", "lad_sub", rule=True)}
<dl class="ladder rv">{lad("lad1")}{lad("lad2")}{lad("lad3")}</dl>
<p class="lnote">{t("lad_note")}</p>
<p class="more"><a class="btn" {self.href("course")}>{t("cta_menu")}</a></p>
</div></section>

<section class="sec paper" id="winter" style="padding-top:0"><div class="wrap">
{self.head("win_k", "win_h")}
<div class="strip rv">{win}</div>
<p class="note" style="text-align:center">{t("alc_note")}</p>
</div></section>

<section class="sec" id="room"><div class="wrap">
{self.head("room_k", "room_top_h", "room_sub", rule=True)}
{self.room_gallery()}
<div class="rooms rv">{f'<p class="total"><b class="num">{ROOM_TOTAL}</b>{t("room_unit")}<span>{t("room_total")}</span></p>' if SHOW_ROOM_TOTAL else ""}
<ul>{rooms}</ul></div>
<div class="kanji rv"><dl>{"".join(f"<div><dt>{t(k + '_h')}</dt><dd>{t(k + '_p')}</dd></div>" for k in ("kan1", "kan2", "kan3", "kan4"))}</dl>
<p class="more"><a class="btn solid" {self.href("room", "layout")}>{t("fl_link")}</a><a class="btn" href="tel:{TEL_INTL}">{t("cta_consult")}　{TEL}</a></p></div>
</div></section>

<section class="sec paper" id="access"><div class="wrap">
{self.head("info_k", "info_h")}
<div class="info"><dl>{info}</dl>
<div class="mapbox"><p class="status" data-open="{t("open_now")}" data-closed="{t("closed_now")}"><i></i><span>16:00–24:00</span></p>
<p class="addr" lang="ja" data-addr>{STORE["addr_ja"]}</p>
<div class="btns"><a class="btn" href="{MAP_Q}" target="_blank" rel="noopener">{t("map_open")}</a><button class="btn" type="button" data-copy data-done="{t("map_copied")}">{t("map_copy")}</button></div>
<a class="tel num" href="tel:{TEL_INTL}">{TEL}</a></div>
</div></div></section>

{self.blog_teaser()}
<section class="sec" id="faq"><div class="wrap">
{self.head("faq_k", "faq_h")}
<div class="faq">{faq}</div>
</div></section>
{self.reserve()}'''

    # ---------------------------------------------------------- コース・料理
    def phead(self, img, nav, h, lead):
        t = self.t
        if img is None:
            return f'''<section class="ph plain"><div class="wrap">
<p class="crumb"><a {self.href("top")}>{t("nav_top")}</a>　／　{t(nav)}</p>
<p class="where">{t("room_ph_k")}</p><h1>{t(h)}</h1><p class="lead">{t("room_ph_sub")}</p><p class="lead2">{t(lead)}</p>
</div></section>'''
        return f'''<section class="ph"><figure class="bg">{self.img(img, True, 1800, 1800)}</figure><div class="wrap">
<p class="crumb"><a {self.href("top")}>{t("nav_top")}</a>　／　{t(nav)}</p>
<h1>{t(h)}</h1><p class="lead">{t(lead)}</p>
</div></section>'''

    def upd_text(self):
        y, m, d = (int(x) for x in MENU_UPD.split("-"))
        return f"{y}年{m}月{d}日" if self.lang == "ja" else _dt.date(y, m, d).strftime("%-d %B %Y")

    def course(self):
        t = self.t
        def lad(k):
            v = t(k + "_v")
            v = v.replace("円から", "<i>円より</i>") if self.lang == "ja" else v
            anc = {"lad1": "c3500", "lad2": "c4500", "lad3": "c5000"}[k]
            return f'<div><span>{t(k)}</span><b class="num">{v}</b><em>{t(k + "_d")}</em><small>{t(k + "_n")}</small><a class="llink" {self.href("course", anc)}>{t("lad_link")}</a></div>'
        return f'''{self.phead("niku", "nav_course", "course_h1", "course_p")}

<section class="sec paper" id="party"><div class="wrap">
{self.head("lad_k", "lad_h2", "lad_sub", rule=True)}
<dl class="ladder rv">{lad("lad1")}{lad("lad2")}{lad("lad3")}</dl>
<p class="lnote">{t("lad_note")}</p>
<div style="height:clamp(64px,9vw,110px)"></div>
{self.head("course_k", "clist_h", "course_p")}
{self.course_table()}
<p class="note">{t("course_note")}</p>
<p class="note upd">{t("updated_l")}　<time datetime="{MENU_UPD}">{self.upd_text()}</time></p>
<h3 class="subh">{t("plan_h")}</h3>
<div class="plans">
<article><h3>{t("p1_n")}</h3><p class="p num">{self.yen("2,000")}<small>{t("tax")}</small></p><p class="d">{t("p1_d")}</p></article>
<article><h3>{t("p2_n")}</h3><p class="d">{t("p2_d")}</p></article>
</div>
<p class="more"><a class="btn solid" href="tel:{TEL_INTL}">{t("cta_call")}　{TEL}</a></p>
</div></section>

<section class="sec" id="alacarte"><div class="wrap">
{self.head("alc_k", "alc_h")}
<div class="kstrip rv">{"".join(f'<figure>{self.img(k)}<figcaption><span class="n">{self.x(n)}</span><span class="num">{self.nuki(p)}</span></figcaption></figure>' for k, n, p in KAGO_STRIP)}</div>
<p class="alctop">{t("alc_top")}</p>
{self.menu(["c_shabu", "c_maguro", "c_donabe", "c_winter", "c_sumi", "c_kago", "c_shime"])}
<p class="note">{t("alc_note")}</p>
{self.dashi()}
</div></section>
{self.reserve()}'''

    # ---------------------------------------------------------- 個室・宴会
    def floor_svg(self, on, boxes, label):
        """店内の見取り図。on の区画の卓に色を付け、boxes の範囲を枠で囲む。卓の並びはホットペッパー掲載の席レイアウト図と同じ。"""
        o = []
        allon = on == "ALL"
        CX, CW, RX, LX = (118, 176), 46, 268, 16
        ry = lambda r: 14 + (r - 1) * 40

        def table(x, y, w, seats, zone, lab=True):
            hit = allon or zone in on
            fill, sc, tx = ("#b0915a", "#e9dcc0", "#0e0e0d") if hit else ("#3d3a34", "#5a564c", "#a8a294")
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="18" fill="{fill}"/>')
            n = max(1, seats // 2); step = w / n
            for i in range(n):
                sx = x + step * i + step * .22
                for sy in (y - 4.5, y + 20):
                    o.append(f'<rect x="{sx:.1f}" y="{sy}" width="{step * .56:.1f}" height="2.5" fill="{sc}"/>')
            if lab:
                o.append(f'<text x="{x + w / 2}" y="{y + 13}" text-anchor="middle" font-size="10" fill="{tx}">{seats}</text>')

        for r in range(1, 8):
            for cx in CX:
                table(cx, ry(r), CW, 6, f"C{r}")
        for r in range(1, 6):
            table(RX, ry(r), 60, 8, f"R{r}")
        for r in (6, 7):
            table(RX + 22, ry(r), 38, 4, f"R{r}")
            table(LX, ry(r), 60, 8, f"L{r}")
        table(184, ry(8), 26, 2, "S2")
        table(238, ry(8), 90, 12, "S12")
        for kind, a, b in boxes:
            if kind == "all":
                x, y, w, h = 6, 4, 332, ry(8) + 26
            else:
                x, w = {"c": (CX[0] - 8, CX[1] + CW + 8 - (CX[0] - 8)), "r": (RX - 8, 76), "lc": (LX - 8, CX[1] + CW + 8 - (LX - 8))}[kind]
                y, h = ry(a) - 9, ry(b) - ry(a) + 36
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="none" stroke="#f3eee4" stroke-width="1.6"/>')
        return f'<svg class="fm" viewBox="0 0 344 {ry(8) + 36}" role="img" aria-label="{e(label)}の席の取り方を示した店内の見取り図">{"".join(o)}</svg>'

    def room(self):
        t = self.t
        rows = "".join(f'<tr><th scope="row">{self.x(n)}</th><td class="c">{c}</td><td>{self.x(u)}</td></tr>' for n, c, u in ROOMS)
        feat = "".join(f"<article><h3>{t(k + '_h')}</h3><p>{t(k + '_p')}</p></article>" for k in ("sc1", "sc2", "sc3", "sc4", "sc5", "sc6"))
        return f'''{self.phead(None, "nav_room", "room_h", "room_p")}

<section class="sec" style="padding-bottom:0"><div class="wrap">{self.room_gallery()}</div></section>

<section class="sec paper"><div class="wrap">
{self.head("room_k", "rt_h")}
<table class="tbl rv"><thead><tr><th scope="col">{t("rt_c1")}</th><th scope="col">{t("rt_c2")}</th><th scope="col">{t("rt_c3")}</th></tr></thead><tbody>{rows}</tbody></table>
<p class="note" style="text-align:center">{t("rt_note")}</p>
<div class="tiers"><article><h3>{t("tier1_h")}</h3><p>{t("tier1_p")}</p></article><article><h3>{t("tier2_h")}</h3><p>{t("tier2_p")}</p></article></div>
</div></section>

<section class="sec" id="layout"><div class="wrap">
{self.head("fl_k", "fl_h", "fl_p", rule=True)}
<p class="legend"><span><i class="on"></i>{t("lg_on")}</span><span><i class="off"></i>{t("lg_off")}</span><span><i class="bx"></i>{t("lg_box")}</span></p>
<p class="lgtap">{t("lg_tap")}</p>
<ul class="floor rv">{"".join(f'<li tabindex="0">{self.floor_svg(on, boxes, self.x(n))}<h3>{self.x(n)}</h3><p>{self.x(d)}</p></li>' for n, on, boxes, d in FLOOR_PLANS[:-1])}</ul>
<div class="kashi rv"><div class="kfig">{self.floor_svg("ALL", FLOOR_PLANS[-1][2], self.x(FLOOR_PLANS[-1][0]))}</div>
<div class="ktx"><span class="kicker">{t("kashi_k")}</span><h3>{t("kashi_h")}</h3><p class="kn">{t("kashi_max")}<b class="num">{MAX_GUESTS}</b>{t("kashi_u")}</p><p>{t("kashi_p")}</p></div></div>
<p class="note" style="text-align:center">{t("fl_note")}</p>
<h3 class="subh" style="text-align:center">{t("big_h")}</h3><p class="intro" style="margin-inline:auto">{t("big_p")}</p>
<p class="more"><a class="btn solid" href="tel:{TEL_INTL}">{t("cta_consult")}　{TEL}</a><a class="btn" data-cta="floorplan" href="{NET_URL}" target="_blank" rel="noopener">{t("cta_net")}</a></p>
</div></section>

<section class="sec paper"><div class="wrap">
{self.head("occ_k", "sc_h")}
<div class="feat rv">{feat}</div>
<p class="more"><a class="btn" {self.href("course")}>{t("cta_course")}</a></p>
</div></section>

<section class="sec"><div class="wrap">
{self.head("flow_k", "flow_h")}
<ol class="flow rv"><li>{t("flow1")}</li><li>{t("flow2")}</li><li>{t("flow3")}</li></ol>
</div></section>
{self.reserve()}'''

    def blog_cards(self, n=None):
        d = lambda p: f'{int(p["date"][:4])}年{int(p["date"][5:7])}月{int(p["date"][8:])}日'
        return "".join(f'<a class="bcard" {self.href("post-" + p["slug"])}><span class="ph-wrap">{self.img(p["img"])}</span><time datetime="{p["date"]}">{d(p)}</time><h3>{e(p["title"])}</h3><p>{e(p["answer"][0])}</p><span class="tl">{self.t("blog_more")}</span></a>' for p in POSTS[:n])

    def hibi_list(self, items):
        d = lambda p: f'{int(p["date"][5:7])}月{int(p["date"][8:])}日'
        return '<ul class="hibi">' + "".join(f'<li><a {self.href("post-" + p["slug"])}><time datetime="{p["date"]}">{d(p)}</time><h3>{e(p["title"])}</h3><p>{e(p["lead"])}</p></a></li>' for p in items) + "</ul>"

    def blog_teaser(self):
        if self.lang != "ja":
            return ""
        return f'''<section class="sec paper" id="journal"><div class="wrap">
<div class="head rv"><span class="kicker">Journal</span><h2>{BLOG_NAME}</h2><p class="intro">{BLOG_LEAD}</p></div>
<div class="blist rv">{self.blog_cards(3)}</div>
{(f'<h3 class="hibi-h">{DIARY_NAME}</h3>' + self.hibi_list(DIARY[:3])) if DIARY else ""}
<p class="more"><a class="btn" {self.href("blog")}>{self.t("blog_all")}</a></p></div></section>'''

    def blog(self):
        return f'''<section class="ph plain"><div class="wrap">
<p class="crumb"><a {self.href("top")}>{self.t("nav_top")}</a>　／　{BLOG_NAME}</p>
<p class="where">Journal</p><h1>{BLOG_NAME}</h1><p class="lead">{BLOG_LEAD}</p></div></section>
<section class="sec paper"><div class="wrap"><div class="blist rv">{self.blog_cards()}</div></div></section>
{f"""<section class="sec paper" id="hibi"><div class="wrap"><h2 class="hibi-h">{DIARY_NAME}</h2>
<p class="hibi-lead">店のスタッフが、営業の日のことを一日一本書いています。</p>{self.hibi_list(DIARY)}</div></section>""" if DIARY else ""}
{self.reserve()}'''

    def post(self):
        p = POST[self.page]
        if "src" in p:
            return self.hibi_post(p)
        d = f'{int(p["date"][:4])}年{int(p["date"][5:7])}月{int(p["date"][8:])}日'
        body = "".join(f'<h2>{e(h)}</h2>' + "".join(f"<p>{e(x)}</p>" for x in ps) for h, ps in p["body"])
        links = "".join(f'<a class="btn" {self.href(pg, an)}>{e(lb)}</a>' for pg, an, lb in p["links"])
        others = "".join(f'<li><a {self.href("post-" + o["slug"])}>{e(o["title"])}</a></li>' for o in POSTS if o is not p)
        return f'''<article class="post">
<header class="ph plain"><div class="wrap">
<p class="crumb"><a {self.href("top")}>{self.t("nav_top")}</a>　／　<a {self.href("blog")}>{BLOG_NAME}</a></p>
<p class="where"><time datetime="{p["date"]}">{d}</time></p><h1>{e(p["title"])}</h1></div></header>
<section class="sec paper"><div class="wrap pbody">
<figure class="pfig">{self.img(p["img"], eager=True)}</figure>
<div class="ans"><h2>{self.t("blog_ans")}</h2><ul>{"".join(f"<li>{e(a)}</li>" for a in p["answer"])}</ul></div>
{body}
<p class="plinks">{links}</p>
<p class="pstore">{e(STORE["full"])}<br>〒892-0842 鹿児島県鹿児島市東千石町1-26 フォリス観光ビル天文館 地下1階<br><a href="tel:{TEL_INTL}">{TEL}</a>　16:00〜24:00</p>
<h2 class="oth">{BLOG_NAME}</h2><ul class="others">{others}</ul>
</div></section></article>
{self.reserve()}'''

    def hibi_post(self, p):
        d = f'{int(p["date"][:4])}年{int(p["date"][5:7])}月{int(p["date"][8:])}日'
        md = lambda s: re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", r'<a href="\2">\1</a>', e(s))
        body = "".join(f"<h2>{e(x)}</h2>" if k == "h2" else f"<p>{md(x)}</p>" for k, x in p["body"])
        links = "".join(f'<a class="btn" {self.href(pg, an)}>{e(lb)}</a>' for pg, an, lb in p.get("links", []))
        others = [q for q in DIARY if q is not p][:3]
        return f'''<article class="post hibi-post">
<header class="ph plain"><div class="wrap">
<p class="crumb"><a {self.href("top")}>{self.t("nav_top")}</a>　／　<a {self.href("blog")}>{BLOG_NAME}</a>　／　{DIARY_NAME}</p>
<p class="where"><time datetime="{p["date"]}">{d}</time></p><h1>{e(p["title"])}</h1></div></header>
<section class="sec paper"><div class="wrap pbody">
{f'<figure class="pfig">{self.img(p["img"], eager=True)}</figure>' if p.get("img") else ""}
{body}
{f'<p class="plinks">{links}</p>' if links else ""}
<p class="pstore">{e(STORE["full"])}<br>〒892-0842 鹿児島県鹿児島市東千石町1-26 フォリス観光ビル天文館 地下1階<br><a href="tel:{TEL_INTL}">{TEL}</a>　16:00〜24:00</p>
{(f'<h2 class="oth">{DIARY_NAME}</h2>' + self.hibi_list(others)) if others else ""}
<p class="more"><a class="btn" {self.href("blog")}>{BLOG_NAME}の一覧へ</a></p>
</div></section></article>
{self.reserve()}'''

    def body(self):
        fn = self.post if self.page in POST else getattr(self, self.page)
        return f'{self.header()}\n<main id="main">\n{fn()}\n</main>\n{self.footer()}'

    # ---------------------------------------------------------- head
    def canonical(self, lang=None, page=None):
        return SITE_URL + self.base(lang) + PATH[page or self.page]

    def jsonld(self):
        i = self.i
        rest = {
            "@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant",
            "name": STORE["name"][i], "alternateName": [STORE["full"], "炭炉庵", "すみろあん", "Sumiroan"],
            "description": T["def_p1"][i] + T["def_p2"][i], "url": self.canonical(page="top"), "telephone": TEL_INTL,
            "image": [SITE_URL + f"/assets/img/{k}.jpg" for k in ("hero", "set", "toro", "donabe")],
            "address": {"@type": "PostalAddress", "postalCode": "892-0842", "addressCountry": "JP", "addressRegion": "鹿児島県",
                        "addressLocality": "鹿児島市", "streetAddress": "東千石町1-26 フォリス観光ビル天文館 地下1階"},
            "areaServed": "天文館", "servesCuisine": ["居酒屋", "黒豚しゃぶしゃぶ", "まぐろ料理", "鹿児島郷土料理", "Izakaya", "Shabu-shabu"],
            "priceRange": "¥3,500〜¥9,000", "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}, "menu": self.canonical(page="course"), "acceptsReservations": NET_URL, "maximumAttendeeCapacity": MAX_GUESTS, "currenciesAccepted": "JPY",
            "paymentAccepted": "Cash, Visa, Mastercard, JCB, American Express, Diners Club, Discover, UnionPay, PayPay, Rakuten Pay, d Barai, au PAY, Alipay, WeChat Pay",
            "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "16:00", "closes": "24:00"}],
            "specialOpeningHoursSpecification": [{"@type": "OpeningHoursSpecification", "validFrom": d, "validThrough": d, "opens": "00:00", "closes": "00:00"} for d in ("2026-12-31", "2027-01-01")],
            "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "個室", "value": True},
                               {"@type": "LocationFeatureSpecification", "name": "掘りごたつ", "value": True}],
            "hasMenu": self.canonical(page="course"), "sameAs": SAME_AS, "availableLanguage": ["ja"],
        }
        out = [rest]
        if self.page == "top":
            out.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": self.lang,
                        "mainEntity": [{"@type": "Question", "name": q[i], "acceptedAnswer": {"@type": "Answer", "text": a[i]}} for q, a in FAQ]})
        if self.page == "course":
            def item(n, p, d=None):
                o = {"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": int(str(p).replace(",", "")), "priceCurrency": "JPY"}}
                if d: o["description"] = d
                return o
            secs = [{"@type": "MenuSection", "name": T["course_k"][i], "hasMenuItem":
                     [item(f'{c["name"][i]}（{c["count"]}品・飲み放題付）' if i == 0 else f'{c["name"][i]} ({c["count"]} dishes, free-flow drinks)',
                           c["price"], ("お造り：" if i == 0 else "Sashimi: ") + c["maguro"][i] + " ／ " + c["n1"][i] + " ／ " + c["n0"][i]) for c in COURSES]}]
            secs += [{"@type": "MenuSection", "name": T[k][i], "hasMenuItem": [item(n[i], p) for n, p in v]} for k, v in ALC.items()]
            out.append({"@context": "https://schema.org", "@type": "Menu", "name": T["nav_course"][i], "url": self.canonical(), "inLanguage": self.lang, "dateModified": MENU_UPD, "hasMenuSection": secs})
        if self.page in POST:
            p = POST[self.page]
            out.append({"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"], "dateModified": p["date"],
                        "image": SITE_URL + f'/assets/img/{p.get("img") or "og"}.jpg', "mainEntityOfPage": self.canonical(), "inLanguage": "ja",
                        "author": {"@type": "Organization", "name": STORE["name"][0], "@id": SITE_URL + "/#restaurant"}, "publisher": {"@id": SITE_URL + "/#restaurant"}})
        if self.page != "top":
            out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": T["nav_top"][i], "item": self.canonical(page="top")},
                {"@type": "ListItem", "position": 2, "name": T["nav_" + self.page][i], "item": self.canonical()}]})
        return "\n".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in out)

    def document(self):
        alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{self.canonical(lang=l)}">' for l in LANGS)
        alts += f'<link rel="alternate" hreflang="x-default" href="{self.canonical(lang="ja")}">'
        if self.page == "top":
            alts += "".join(f'<link rel="alternate" hreflang="{INTL[c]["html"]}" href="{SITE_URL}{INTL_HREF[c]}">' for c in INTL)
        if self.page in BLOG_PAGES:
            alts = ""
        ti, de = self.t("t_" + self.page), self.t("d_" + self.page)
        return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[self.lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ti}</title>
<meta name="description" content="{de}">
<link rel="canonical" href="{self.canonical()}">
{alts}
<meta property="og:type" content="restaurant">
<meta property="og:site_name" content="{e(STORE["name"][0])}">
<meta property="og:title" content="{ti}">
<meta property="og:description" content="{de}">
<meta property="og:url" content="{self.canonical()}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e0e0d">
<meta name="format-detection" content="telephone=no">
{FONTS}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.classList.add("js");window.SR_API="{API_URL}";window.SR_STORE="{STORE_ID}";</script>
{self.jsonld()}
</head>
<body class="{"" if self.page == "top" else "sub"}">
{self.body()}
<script src="/assets/site.js" defer></script>
</body>
</html>
'''


def langs_html(cur):
    return '<p class="langs" aria-label="language">' + "".join(
        f'<a href="{h}" hreflang="{l}" lang="{l}"' + (' aria-current="true"' if l == cur else "") + f'>{e(n)}</a>' for l, n, h in ALL_LABEL) + "</p>"


def story_html(lang, img, cta):
    """物語の節。lang は ja / en / ko / zh-tw / zh-cn"""
    if not STORY_ON:
        return ""
    S = STORY[lang]
    nums = ["一", "二", "三", "四"] if lang in ("ja", "zh-tw", "zh-cn") else ["I", "II", "III", "IV"]
    out = []
    for n, (h, lines, ph) in enumerate(S["ch"]):
        body = "".join(f"<p>{e(x)}</p>" for x in lines)
        if ph and ph.startswith("il"):   # 挿絵を背景に敷く
            out.append(f'<div class="st-ch bg" style="background-image:url(/assets/story/{ph[2:]}.svg);background-color:{ {"1": "#f4f2ec", "2": "#eeebe3", "3": "#2b2118", "4": "#fbfaf6"}[ph[2:]] }"><div class="st-tx rv"><span class="st-no">{nums[n]}</span><h3>{e(h)}</h3>{body}</div></div>')
            continue
        fig = f'<figure class="st-ph">{img(ph)}</figure>' if ph else ""
        out.append(f'<div class="st-ch rv{" has-ph" if ph else ""}"><div class="st-tx"><span class="st-no">{nums[n]}</span><h3>{e(h)}</h3>{body}</div>{fig}</div>')
    return (f'<section class="story paper" id="story"><div class="wrap"><div class="st-head rv"><span class="kicker">{e(S["k"])}</span><h2>{e(S["h"])}</h2></div>'
            + "".join(out) + f'<div class="st-end rv"><p>{"<br>".join(e(x) for x in S["end"].split("|"))}</p>{cta}</div></div></section>')


def intl_document(c):
    L = INTL[c]
    url = SITE_URL + INTL_HREF[c]
    def img(k, eager=False):
        return f'<img src="/assets/img/{k}.jpg" alt="" width="1200" height="1200"{"" if eager else " loading=\"lazy\""} decoding="async">'
    net = f'<a class="btn solid" data-cta="intl" href="{NET_URL}" target="_blank" rel="noopener">{e(L["cta_net"])}</a>'
    tel = f'<a class="btn" href="tel:{TEL_INTL}">{e(L["cta_tel"])}　{TEL_INTL}</a>'
    dishes = "".join(f'<figure class="i-dish">{img(k)}<figcaption><b>{e(n)}</b><span class="ja" lang="ja">{e(j)}</span><span class="pr">{DISH_PRICE[pk]}{e(L["yen"])}</span><small>{e(d)}</small></figcaption></figure>' for k, pk, n, j, d in L["dishes"])
    courses = "".join(f'<li><b class="num">{p:,}</b><span class="u">{e(L["yen"])}</span><span>{e(n)}</span></li>' for p, n in zip(COURSE_PRICES, L["courses"]))
    book = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in L["book"])
    card = "".join(f'<li><span class="ja" lang="ja">{e(j)}</span><small>{e(x)}</small></li>' for j, x in zip(CARD_JA, L["card"]))
    info = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in L["info"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in L["faq"])
    alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{SITE_URL}/{"" if l == "ja" else l + "/"}">' for l in LANGS)
    alts += "".join(f'<link rel="alternate" hreflang="{INTL[x]["html"]}" href="{SITE_URL}{INTL_HREF[x]}">' for x in INTL)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">'
    ld = {"@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant", "name": L["name"], "alternateName": ["炭炉庵 天文館店", "Sumiroan"],
          "description": L["summary"], "url": url, "telephone": TEL_INTL, "image": [SITE_URL + "/assets/img/hero.jpg"],
          "address": {"@type": "PostalAddress", "postalCode": "892-0842", "addressCountry": "JP", "addressRegion": "鹿児島県", "addressLocality": "鹿児島市", "streetAddress": "東千石町1-26 フォリス観光ビル天文館 地下1階"},
          "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}, "priceRange": "¥3,500〜¥9,000", "acceptsReservations": NET_URL, "sameAs": SAME_AS,
          "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "16:00", "closes": "24:00"}]}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L["html"], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]}
    h1 = "".join("<span>" + e(x) + "</span>" for x in L["copy"].split("|"))
    return f'''<!DOCTYPE html>
<html lang="{L["html"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(L["title"])}</title>
<meta name="description" content="{e(L["desc"])}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="restaurant">
<meta property="og:locale" content="{L["og"]}">
<meta property="og:site_name" content="{e(L["name"])}">
<meta property="og:title" content="{e(L["title"])}">
<meta property="og:description" content="{e(L["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e0e0d">
<meta name="format-detection" content="telephone=no">
{FONTS}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.classList.add("js");</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(fq, ensure_ascii=False)}</script>
</head>
<body class="intl">
<a class="skip" href="#main">Skip</a>
<header class="hd"><div class="wrap">
<a class="brand" href="{INTL_HREF[c]}"><b>炭炉庵</b><span>Sumiroan</span></a>
<a class="lang" href="/" hreflang="ja" lang="ja">日本語</a>
<a class="call net" data-cta="header" href="{NET_URL}" target="_blank" rel="noopener">{e(L["cta_net"])}</a>
</div></header>
<main id="main">
<section class="hero"><figure class="hero-media">{img("hero", True).replace("<img ", "<img class=\"sl on\" ", 1)}</figure>
<div class="wrap hero-in"><div class="hero-copy"><p class="where">{e(L["where"])}</p><p class="yago">炭炉庵 <small>{e(L["name"])}</small></p>
<h1>{h1}</h1><p class="lead"><span>{e(L["sub"])}</span></p>
<div class="btns">{net}{tel}</div></div></div><p class="kanban" aria-hidden="true">炭炉庵</p></section>
<section class="i-sum"><div class="wrap rv"><p>{e(L["summary"])}</p></div></section>
{story_html(c, lambda k: img(k), net)}
<section class="sec i-sec"><div class="wrap">
<h2 class="i-h">{e(L["h_dish"])}</h2><p class="i-note">{e(L["dish_note"])}</p>
<div class="i-dishes">{dishes}</div>
<h2 class="i-h">{e(L["h_course"])}</h2><p class="i-note">{e(L["course_intro"])}</p>
<ul class="i-courses">{courses}</ul>
<ul class="i-notes">{"".join(f"<li>{e(x)}</li>" for x in L["course_notes"])}</ul>
<h2 class="i-h">{e(L["h_book"])}</h2><dl class="i-dl">{book}</dl><div class="btns">{net}{tel}</div>
<h2 class="i-h">{e(L["h_card"])}</h2><p class="i-note">{e(L["card_intro"])}</p><ul class="i-card">{card}</ul>
<h2 class="i-h" id="access">{e(L["h_info"])}</h2><dl class="i-dl">{info}</dl>
<p class="i-map"><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query={GEO[0]},{GEO[1]}" target="_blank" rel="noopener">{e(L["map"])}</a></p>
<h2 class="i-h">{e(L["h_faq"])}</h2><div class="i-faq">{faq}</div>
</div></section>
</main>
<footer class="ft"><div class="wrap">
<p class="name">炭炉庵</p><span class="lat">Sumiroan Tenmonkan</span>
<p class="addr">{e(STORE["full"])}<br><span lang="ja">{STORE["addr_ja"]}</span><br>{TEL_INTL}</p>
{langs_html(c)}
<div class="media"><div class="media-l">{"".join(f'<a href="{u}" target="_blank" rel="noopener"><img src="/assets/media/{MEDIA_ICON[n]}.png" alt="" width="30" height="30" loading="lazy"><span>{e(n)}</span></a>' for n, u in MEDIA)}</div></div>
</div></footer>
<nav class="bar" aria-label="quick"><a class="main" data-cta="sticky" href="{NET_URL}" target="_blank" rel="noopener">{e(L["cta_net"])}</a><a href="tel:{TEL_INTL}">{e(L["cta_tel"])}</a></nav>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0e0e0d"/>'
           '<text x="32" y="46" font-size="40" text-anchor="middle" fill="#fff" font-family="serif">炭</text></svg>')


def build_site():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets", "img"))
    for f in ("site.css", "site.js"):
        shutil.copy(os.path.join(ROOT, f), os.path.join(OUT, "assets", f))
    shutil.copytree(os.path.join(ROOT, "media"), os.path.join(OUT, "assets", "media"), dirs_exist_ok=True)
    shutil.copytree(os.path.join(ROOT, "story"), os.path.join(OUT, "assets", "story"), dirs_exist_ok=True)
    open(os.path.join(OUT, "assets", "favicon.svg"), "w", encoding="utf-8").write(FAVICON)
    for k in IMGS + ["og"]:
        shutil.copy(os.path.join(ROOT, "img", k + ".jpg"), os.path.join(OUT, "assets", "img", k + ".jpg"))
    urls = []
    for lang in LANGS:
        for page in PAGES + (BLOG_PAGES if lang == "ja" else []):
            r = R(lang, page, "site")
            d = os.path.join(OUT, r.base().strip("/"), PATH[page])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(r.document())
            urls.append(r.canonical())
    for c in INTL:
        d = os.path.join(OUT, INTL[c]["path"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(intl_document(c))
        urls.append(SITE_URL + INTL_HREF[c])
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    for name, body in VERIFY.items():   # 検索エンジンの所有確認・転送の設定（消すと確認が外れる）
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(body)
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: Googlebot\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    return urls


def build_preview():
    from PIL import Image
    imgs = {}
    for k in IMGS:
        im = Image.open(os.path.join(ROOT, "img", k + ".jpg")); im.thumbnail((900, 900))
        b = io.BytesIO(); im.save(b, "JPEG", quality=68, optimize=True)
        imgs[k] = "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    views = "".join(f'<div class="view{"" if p == "top" else " sub"}" data-view="{l}-{p}" lang="{l}" hidden>{R(l, p, "preview").body()}</div>' for l in LANGS for p in PAGES + (BLOG_PAGES if l == "ja" else []))
    css = open(os.path.join(ROOT, "site.css"), encoding="utf-8").read()
    js = open(os.path.join(ROOT, "site.js"), encoding="utf-8").read()
    doc = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>炭炉庵 天文館店 サイト案</title>{FONTS}
<style>{css}</style><script>document.documentElement.classList.add("js");window.SR_PREVIEW=true;window.SR_IMG={json.dumps(imgs)};</script>
</head><body>{views}<script>{js}</script></body></html>'''
    open(os.path.join(ROOT, "preview.html"), "w", encoding="utf-8").write(doc)
    return len(doc)


if __name__ == "__main__":
    urls = build_site()
    print("pages:", len(urls))
    print("preview bytes:", build_preview())
