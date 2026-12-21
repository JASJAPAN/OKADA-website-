# -*- coding: utf-8 -*-
"""いずみ精肉店 天文館店 サイトの組み立て（2版：6ページ×5言語）。
  python3 build.py           → ../../dist/izumi/    本番用（ルートからのURL、hreflang、構造化データ、サイトマップ）
  python3 build.py preview   → ../../preview/izumi/ 確認用（相対パス。どこに置いても開ける）
"""
import datetime, html, json, os, re, shutil, sys
from content import *
from blog import POSTS as _POSTS
from diary import DIARY as _DIARY

ROOT = os.path.dirname(os.path.abspath(__file__))
MODE = "preview" if len(sys.argv) > 1 and sys.argv[1] == "preview" else "site"
OUT = os.path.join(ROOT, "..", "..", "preview" if MODE == "preview" else "dist", STORE_ID)
PAGES = ["top", "course", "rooms", "kagoshima", "access", "guide", "blog"]
PATH = {"top": "", "course": "course/", "rooms": "rooms/", "kagoshima": "kagoshima/", "access": "access/", "guide": "guide/", "blog": "blog/"}
# 読みもの：公開日が今日（日本時間）より先のものは出さない。日記は日本語だけ
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
DIARY = [dict(d, lang="ja") for d in _DIARY if d["date"] <= TODAY]
POSTS = [p for p in _POSTS if p["date"] <= TODAY]
ALL = POSTS + DIARY
for p in ALL:
    PATH[f'{p["lang"]}:{p["slug"]}'] = f'blog/{p["slug"]}/'


def posts_of(lang):
    return [p for p in POSTS if p["lang"] == lang]


def twin(p, lang):
    """同じ slug の、別の言語の記事（外国語ガイドどうし）。"""
    return next((q for q in POSTS if q["lang"] == lang and q["slug"] == p["slug"]), None)
NAV = ["course", "rooms", "kagoshima", "access", "guide"]
IMGS = ["tsubo", "room", "room2", "counter", "plates", "horumon", "spread", "drinks", "hero", "hero-s", "takara"]
CI = {c["id"]: n for n, c in enumerate(COURSES)}


def e(s):
    return html.escape(s, quote=True)


class R:
    def __init__(self, lang, page, post=None):
        self.lang, self.page, self.post = lang, page, post
        self.i = LANGS.index(lang)

    def t(self, k):
        return T[k][self.i]

    def x(self, tup):
        return tup[self.i]

    # ---- URL
    def rel(self, lang=None, page=None):
        lang = lang or self.lang
        if page is None:
            page = self.page
            if self.post and lang != self.lang:  # 言語切替：同じ記事がなければ、その言語の一覧へ
                q = twin(self.post, lang)
                page = f'{lang}:{q["slug"]}' if q else "blog"
        return ("" if lang == "ja" else lang + "/") + PATH[page]

    def url(self, lang=None, page=None, anchor=""):
        target = self.rel(lang, page)
        a = f"#{anchor}" if anchor else ""
        if MODE == "site":
            return "/" + target + a
        return "../" * self.rel().count("/") + target + "index.html" + a

    def asset(self, f):
        if MODE == "site":
            return "/assets/" + f
        return "../" * self.rel().count("/") + "assets/" + f

    def abs(self, lang=None, page=None):
        return SITE_URL + "/" + self.rel(lang, page)

    def yen(self, n):
        s = f"{n:,}"
        return {"ja": f"<b>{s}</b><small>円</small>", "en": f"<small>¥</small><b>{s}</b>",
                "zh-cn": f"<b>{s}</b><small>日元</small>", "zh-tw": f"<b>{s}</b><small>日圓</small>",
                "ko": f"<b>{s}</b><small>엔</small>"}[self.lang]

    def cname(self, c):
        """日本語ページは方言名が主役、外国語ページは中身の名前が主役。"""
        lab = self.x(LABEL[c["id"]])
        if self.lang == "ja":
            return f'<span class="cn">{c["ja"]}</span><span class="cj">{lab}</span>'
        return f'<span class="cn">{lab}</span><span class="cj"><span lang="ja">{c["ja"]}</span>（{c["roma"]}）</span>'

    def cshort(self, c):
        return c["ja"] if self.lang == "ja" else self.x(LABEL[c["id"]])

    def img(self, key, w, h, eager=False, cls=""):
        load = ' fetchpriority="high"' if eager else ' loading="lazy"'
        c = f' class="{cls}"' if cls else ""
        return f'<img{c} src="{self.asset("img/" + key + ".jpg")}" alt="{e(self.t("alt_" + key))}" width="{w}" height="{h}"{load} decoding="async">'

    # ---- 共通パーツ
    def header(self):
        t = self.t
        cur = lambda p: ' aria-current="page"' if p == self.page else ""
        langs = "".join(
            f'<li><a href="{self.url(lang=l)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}"'
            + (' aria-current="true"' if l == self.lang else "") + f'>{LANG_LABEL[l]}</a></li>' for l in LANGS)
        nav = "".join(f'<a href="{self.url(page=p)}"{cur(p)}>{t("nav_" + p)}</a>' for p in NAV)
        return f'''<a class="skip" href="#main">{t("skip")}</a>
<header class="hd"><div class="wrap">
<a class="brand" href="{self.url(page="top")}"><b>{e(self.x(STORE["short"]))}</b><span>{e(self.x(STORE["tag"]))}</span></a>
<nav class="nav" aria-label="main">{nav}<a class="tel" href="tel:{TEL_INTL}">{TEL}</a></nav>
<details class="langsel"><summary aria-label="{t("lang")}">{LANG_LABEL[self.lang]}</summary><ul>{langs}</ul></details>
</div></header>'''

    def footer(self):
        t = self.t
        links = "".join(f'<a href="{self.url(page=p)}">{t("nav_" + p)}</a>' for p in ["top"] + NAV + ["blog"])
        return f'''<footer class="ft"><div class="wrap">
<p class="name">{e(self.x(STORE["name"]))}</p>
<p>{e(self.x(STORE["addr"]))}<br><span class="num">{TEL}</span>（{TEL_INTL}）</p>
<p>{t("a_h1")}<br>{t("a_h2")}</p>
<p class="links">{links}</p>
<p class="fine">{t("foot_note")}</p>
</div></footer>
<nav class="bar" aria-label="quick">
<a href="{self.url(page="top")}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7v9h-6v-6H9v6H3z"/></svg>{t("bar_top")}</a>
<a href="{self.url(page="course")}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3v8M5 3v5a2 2 0 004 0V3M7 11v10M17 3c-2 0-3 3-3 6s1 4 3 4v8"/></svg>{t("bar_course")}</a>
<a class="main" href="tel:{TEL_INTL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg>{t("bar_call")}</a>
</nav>'''

    def phead(self, h1, lead):
        return f'''<section class="phead"><div class="wrap">
<p class="crumb"><a href="{self.url(page="top")}">{e(self.x(STORE["short"]))}</a><span>／</span>{self.t("nav_" + self.page)}</p>
<h1>{h1}</h1><p class="lead">{lead}</p>
</div></section>'''

    def ladder(self, detail=False):
        """精肉店の品書きのように、罫で区切った5段。"""
        t, rows = self.t, []
        for n, c in enumerate(COURSES):
            stamp = f'<span class="stamp" aria-label="{t("stamp")}">{t("stamp")}</span>' if c["popular"] else ""
            if detail:
                if c["adds"]:
                    body = (f'<p class="inc">{e(t("c_includes").format(self.cshort(COURSES[n - 1])))}</p>'
                            f'<p class="add"><span>＋</span>{e(self.x(c["adds"]))}</p>')
                else:
                    body = '<dl class="base">' + "".join(
                        f'<div><dt>{e(self.x(k))}</dt><dd>{e(self.x(v))}</dd></div>' for k, v in BASE) + "</dl>"
            else:
                body = (f'<p class="add"><span>＋</span>{e(self.x(c["head"]))}</p>' if n else f'<p class="add">{t("base_line")}</p>')
            rows.append(f'''<li class="row{" pop" if c["popular"] else ""}" id="{c["id"]}">
<span class="kn" aria-hidden="true">{NUM_KANJI[n]}</span>
<div class="rn"><p class="nm">{self.cname(c)}</p><p class="mean">{e(self.x(c["mean"]))}</p></div>
<div class="rb">{body}</div>
<p class="pr">{self.yen(c["price"])}</p>{stamp}</li>''')
        return f'<ol class="board{" detail" if detail else ""}">' + "".join(rows) + "</ol>"

    def matrix(self):
        t = self.t
        head = "".join(f'<th scope="col"><span>{self.cshort(c)}</span><b class="num">{c["price"]:,}</b></th>' for c in COURSES)
        body = ""
        for name, start in MATRIX:
            cells = "".join(f'<td>{"<i>○</i>" if n >= start else "<s>—</s>"}</td>' for n in range(len(COURSES)))
            body += f'<tr><th scope="row">{e(self.x(name))}</th>{cells}</tr>'
        return f'''<div class="mx-wrap" tabindex="0"><table class="mx"><thead><tr><th scope="col">{t("cmp_item")}</th>{head}</tr></thead><tbody>{body}</tbody></table></div>
<p class="note">{t("cmp_note")} {t("tax")}</p>'''

    def faqs(self, page=None):
        items = [(q, a) for p, q, a in FAQ2 if p == (page or self.page)]
        return items

    def faq_block(self, more=False):
        items = self.faqs()
        if not items:
            return ""
        li = "".join(f'<details><summary>{e(self.x(q))}</summary><p>{e(self.x(a))}</p></details>' for q, a in items)
        m = f'<p class="more"><a class="lk" href="{self.url(page="guide")}">{self.t("more_faq")}<span aria-hidden="true">›</span></a></p>' if more else ""
        return f'''<section class="sec paper" id="faq"><div class="wrap narrow">
<p class="lbl">{self.t("lbl_faq")}</p><h2>{self.t("s_faq")}</h2><div class="faq">{li}</div>{m}
</div></section>'''

    def reserve(self):
        t = self.t
        return f'''<section class="rsv" id="reserve"><div class="wrap">
<p class="lbl">{t("lbl_reserve")}</p>
<h2>{t("reserve_h")}</h2>
<p>{t("reserve_p")}</p>
<p class="big"><a class="num" href="tel:{TEL_INTL}">{TEL}</a></p>
<p class="netb"><a class="wb" href="{SAME_AS[0]}" rel="noopener" target="_blank">{t("net_btn")}<i aria-hidden="true">→</i></a></p>
<p class="abroad">{t("reserve_from_abroad")} <span class="num">{TEL_INTL}</span></p>
</div></section>'''

    def thumbs(self, keys):
        return '<div class="thumbs">' + "".join(f'<figure>{self.img(k, 480, 480)}<figcaption>{e(self.t("alt_" + k))}</figcaption></figure>' for k in keys) + "</div>"

    def label(self, k):
        return f'<p class="lbl">{self.t(k)}</p>'

    # ---- トップ（Apple風：黒い面に料理、大きな見出し、角丸のタイル）
    def chev(self, href, text, cls="lk"):
        return f'<a class="{cls}" href="{href}">{text}<span aria-hidden="true">›</span></a>'

    def top(self):
        t = self.t
        hero = f'''<section class="h6">
<picture><source media="(max-width:700px)" srcset="{self.asset("img/hero-s.jpg")}"><img src="{self.asset("img/hero.jpg")}" alt="{e(t("alt_hero"))}" width="1920" height="1080" fetchpriority="high" decoding="async"></picture>
<div class="h6-in"><h1>{t("h6_catch")}</h1><p class="h6-sub">{t("h6_sub")}</p><p class="h6-en">{t("h6_en")}</p></div>
<p class="h6-note">{t("h6_note")}</p>
</section>'''
        tiers = ""
        for n, c in enumerate(COURSES):
            items = "・".join(e(self.x(name)) for name, start in MATRIX if start == n)
            inc = e(t("c_includes").format(self.cshort(COURSES[n - 1]))) + " ＋ " if n else ""
            pop = f'<p class="tg">{t("stamp")}</p>' if c["popular"] else ""
            price = f'{c["price"]:,}<small>円</small>' if self.lang == "ja" else f'<small>¥</small>{c["price"]:,}'
            tiers += f'''<li class="tier t{n}">{pop}<h3>{self.cname(c)}</h3>
<p class="tp">{price}<span>{t("tax_in")}</span></p>
<p class="ti">{inc}{items}</p>
<a class="wb" href="{self.url(page="course", anchor=c["id"])}">{t("h6_more")}<i aria-hidden="true">→</i></a></li>'''
        feats = ""
        for img, h, p, page in (("room", "h6_rooms", "h6_rooms_p", "rooms"), ("plates", "h6_kago", "h6_kago_p", "kagoshima")):
            feats += f'''<article class="ft6"><figure>{self.img(img, 480, 480)}</figure>
<div><h2>{t(h)}</h2><p>{t(p)}</p><a class="wb" href="{self.url(page=page)}">{t("h6_more")}<i aria-hidden="true">→</i></a></div></article>'''
        if self.lang == "ja":
            items = sorted([(p, "hibi") for p in DIARY[:3]] + [(p, "post") for p in posts_of("ja")[:3]], key=lambda x: x[0]["date"], reverse=True)[:5]
        else:
            items = [(p, "post") for p in posts_of(self.lang)[:3]]
        news = ""
        if items:
            li = "".join(f'''<li><a href="{self.url(page=f'{p["lang"]}:{p["slug"]}')}"><p class="nm"><span class="tag {k}">{t("h6_tag_" + k)}</span><time datetime="{p["date"]}">{self.jdate(p["date"])}</time></p><p class="nt">{e(p["title"])}</p></a></li>''' for p, k in items)
            news = f'''<section class="sec news6" id="journal"><div class="wrap narrow">
<h2 class="ttl"><span>{t("h6_news_en")}</span>{t("h6_news")}</h2>
<ul class="nl">{li}</ul>
<p class="center"><a class="wb" href="{self.url(page="blog")}">{t("h6_news_more")}<i aria-hidden="true">→</i></a></p>
</div></section>'''
        return f'''{hero}
<section class="sec menu6" id="courses"><div class="wrap">
<h2 class="ttl"><span>{t("h6_menu_en")}</span>{t("h6_menu")}</h2>
<p class="lead6">{t("course_p")}</p>
<ol class="tiers">{tiers}</ol>
<p class="center"><a class="wb ghost" href="{self.url(page="course")}">{t("cmp_all")}<i aria-hidden="true">→</i></a></p>
</div></section>
<section class="feats">{feats}</section>
<section class="sec visit6"><div class="wrap narrow center">
<h2>{t("h6_visit")}</h2><p>{t("t_visit_p")}</p>
<p class="pay" aria-hidden="true"><span>Alipay</span><span>WeChat Pay</span><span>UnionPay</span><span>English</span><span>中文</span></p>
<a class="wb" href="{self.url(page="guide")}">{t("h6_more")}<i aria-hidden="true">→</i></a>
</div></section>
{news}
<section class="sec acc6" id="access"><div class="wrap split">
<div><h2 class="ttl l"><span>ACCESS</span>{t("h6_access")}</h2><p class="lead6 l">{t("ac_lead")}</p><p><a class="wb" href="{self.url(page="access")}">{t("more_access")}<i aria-hidden="true">→</i></a></p></div>
<div>{self.info(short=True)}</div>
</div></section>
{self.faq_block(more=True)}
{self.reserve()}'''

    def info(self, short=False):
        t = self.t
        ja_addr = "" if self.lang == "ja" else f'<p class="taxi"><span>{t("taxi")}</span><b lang="ja">{ADDR_JA}</b></p>'
        rows = [(t("a_addr"), f'<span>{e(self.x(STORE["addr"]))}</span>{ja_addr}<p class="acts"><a class="btn sm" href="{MAP_URL}" rel="noopener">{t("map_open")}</a><button class="btn sm" type="button" data-copy="{e(ADDR_JA)}" data-done="{e(t("map_copied"))}">{t("map_copy")}</button></p>'),
                (t("a_hours"), f'{t("a_h1")}<br>{t("a_h2")}'),
                (t("a_tel"), f'<a class="num" href="tel:{TEL_INTL}">{TEL}</a>（{TEL_INTL}）')]
        if not short:
            rows += [(t("a_closed"), t("a_closed_v")), (t("a_park"), t("a_park_v")), (t("a_pay"), t("a_pay_v"))]
        return '<dl class="info">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"

    # ---- コースと料金
    def course(self):
        t = self.t
        rules = "".join(f"<li>{t(k)}</li>" for k in ("r1", "r2", "r3", "r4", "r5", "r6"))
        return f'''{self.phead(t("c_h1"), t("c_lead"))}
<section class="sec paper"><div class="wrap">
<p class="lbl">{t("lbl_menu")}</p><h2>{t("cmp_h")}</h2>
{self.matrix()}
</div></section>
<section class="sec paper2"><div class="wrap">
<h2>{t("detail_h")}</h2>
{self.ladder(detail=True)}
</div></section>
<section class="sec paper"><div class="wrap two">
<div><h2>{t("c_drink_h")}</h2><p>{t("c_drink_p")}</p><figure class="sm">{self.img("drinks", 480, 480)}</figure></div>
<div><h2>{t("c_rule_h")}</h2><ul class="rules">{rules}</ul></div>
</div></section>
{self.faq_block()}
{self.reserve()}'''

    # ---- 個室
    def rooms(self):
        t = self.t
        types = "".join(f'<div><dt>{t(a)}</dt><dd class="num">{t(b)}</dd></div>' for a, b in (("r_t1", "r_t1n"), ("r_t2", "r_t2n"), ("r_t3", "r_t3n")))
        notes = "".join(f"<li>{t(k)}</li>" for k in ("r_n1", "r_n2", "r_n3"))
        return f'''{self.phead(t("r_h1"), t("r_lead"))}
<section class="sec paper"><div class="wrap two">
<div><h2>{t("r_type")}</h2><dl class="types">{types}</dl><p class="small">{t("r_sunken")}</p></div>
<div><ul class="rules">{notes}</ul></div>
</div></section>
<section class="sec paper2"><div class="wrap">{self.thumbs(["room", "room2", "counter"])}</div></section>
{self.faq_block()}
{self.reserve()}'''

    # ---- 鹿児島の味
    def kagoshima(self):
        t = self.t
        cards = ""
        for cid, name, desc in DISHES:
            c = COURSES[CI[cid]]
            raw = " raw" if name[0] == "鶏刺し" else ""
            cards += f'''<article class="dish{raw}"><p class="from">{e(t("k_from").format(self.cshort(c)))} <span class="num">{c["price"]:,}</span></p>
<h2>{e(self.x(name))}</h2><p>{e(self.x(desc))}</p></article>'''
        return f'''{self.phead(t("k_h1"), t("k_lead"))}
<section class="sec paper"><div class="wrap"><div class="dishes">{cards}</div></div></section>
<section class="sec paper2"><div class="wrap">{self.thumbs(["plates", "tsubo", "horumon"])}</div></section>
{self.faq_block()}
{self.reserve()}'''

    # ---- アクセス
    def access(self):
        t = self.t
        route = "".join(f"<li>{t(k)}</li>" for k in ("ac_r1", "ac_r2", "ac_r3", "ac_r4"))
        return f'''{self.phead(t("ac_h1"), t("ac_lead"))}
<section class="sec paper"><div class="wrap two">
<div>{self.info()}</div>
<div><h2>{t("ac_route_h")}</h2><ol class="route">{route}</ol>
<div class="box"><h3>{t("ac_cruise_h")}</h3><p>{t("ac_cruise_p")}</p></div></div>
</div></section>
{self.faq_block()}
{self.reserve()}'''

    # ---- ご利用の流れ
    def guide(self):
        t = self.t
        steps = "".join(f'<li><h2>{t(f"g{n}_h")}</h2><p>{t(f"g{n}_p")}</p></li>' for n in range(1, 6))
        rules = "".join(f"<li>{t(k)}</li>" for k in ("r1", "r2", "r3", "r4", "r5"))
        visit = "".join(f"<li>{t(k)}</li>" for k in ("v1", "v2", "v3"))
        show = ""
        if self.lang != "ja":
            rows = "".join(f'<li><b lang="ja">{c["ja"]}</b><span>{e(self.x(LABEL[c["id"]]))}</span><i class="num">{c["price"]:,}円</i></li>' for c in COURSES)
            show = f'''<section class="sec paper2"><div class="wrap narrow">
<h2>{t("g_show_h")}</h2><p class="note">{t("g_show_p")}</p>
<div class="show"><p lang="ja">{T["g_show_line"][0]}</p><ul>{rows}</ul></div>
</div></section>'''
        return f'''{self.phead(t("g_h1"), t("g_lead"))}
<section class="sec paper"><div class="wrap narrow"><ol class="steps">{steps}</ol></div></section>
{show}
<section class="sec paper"><div class="wrap two">
<div><h2>{t("c_rule_h")}</h2><ul class="rules">{rules}</ul></div>
<div><h2>{t("s_visit")}</h2><ul class="rules">{visit}</ul></div>
</div></section>
{self.faq_block()}
{self.reserve()}'''

    # ---- 読みもの（いずみだより）
    def jdate(self, d):
        y, m, dd = (int(x) for x in d.split("-"))
        if self.lang == "en":
            return datetime.date(y, m, dd).strftime("%B ") + f"{dd}, {y}"
        if self.lang == "ko":
            return f"{y}년 {m}월 {dd}일"
        return f"{y}年{m}月{dd}日"

    def inline(self, text):
        def link(m):
            path = m.group(2).strip("/")
            if path.startswith("blog/"):
                key = f'{self.lang}:{path.split("/")[1]}'
            else:
                key = next(k for k, v in PATH.items() if v.strip("/") == path)
            return f'<a href="{self.url(page=key)}">{m.group(1)}</a>'
        return re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", link, e(text))

    def plist(self, items):
        if not items:
            return ""
        li = ""
        for p in items:
            href = self.url(page=f'{p["lang"]}:{p["slug"]}')
            li += (f'<li><a href="{href}"><figure>{self.img(p["img"], 480, 480)}</figure>'
                   f'<div><time datetime="{p["date"]}">{self.jdate(p["date"])}</time><h3>{e(p["title"])}</h3><p>{e(p["lead"])}</p></div></a></li>')
        return f'<ul class="posts">{li}</ul>'

    def hlist(self, items):
        li = ""
        for p in items:
            href = self.url(page=f'ja:{p["slug"]}')
            li += f'<li><a href="{href}"><time datetime="{p["date"]}">{self.jdate(p["date"])}</time><h3>{e(p["title"])}</h3><p>{e(p["lead"])}</p></a></li>'
        return f'<ul class="hibi">{li}</ul>'

    def blog_block(self):
        """トップの FAQ の上。日本語は日記があれば日記の最新3本、なければ記事の新しい3本。"""
        t = self.t
        if self.lang == "ja" and DIARY:
            inner = self.hlist(DIARY[:3])
        else:
            items = posts_of(self.lang)[:3]
            if not items:
                return ""
            inner = self.plist(items)
        return (f'<section class="sec white" id="journal"><div class="wrap">\n<h2 class="big">{t("blog_new")}</h2>{inner}\n'
                f'<p class="center">{self.chev(self.url(page="blog"), t("blog_more"))}</p>\n</div></section>')

    def blog(self):
        t = self.t
        hibi = ""
        if self.lang == "ja" and DIARY:
            hibi = (f'<section class="sec gray" id="hibi"><div class="wrap">\n<h2>{t("hibi_h")}</h2>'
                    f'<p class="sub2">{t("hibi_lead")}</p>{self.hlist(DIARY)}\n</div></section>')
        return (f'{self.phead(t("blog_h1"), t("blog_lead"))}\n'
                f'<section class="sec white"><div class="wrap">{self.plist(posts_of(self.lang))}</div></section>\n'
                f'{hibi}\n{self.reserve()}')

    def article(self):
        t, p = self.t, self.post
        out = []
        for b in p["body"]:
            k = b[0]
            if k == "h2": out.append(f"<h2>{e(b[1])}</h2>")
            elif k == "p": out.append(f"<p>{self.inline(b[1])}</p>")
            elif k == "ul": out.append("<ul>" + "".join(f"<li>{self.inline(x)}</li>" for x in b[1]) + "</ul>")
            elif k == "dl": out.append('<dl class="pdl">' + "".join(f'<div><dt>{e(n)}<span class="num">{e(v)}</span></dt><dd>{self.inline(d)}</dd></div>' for n, v, d in b[1]) + "</dl>")
            elif k == "img": out.append(f'<figure class="pfig">{self.img(b[1], 480, 480)}<figcaption>{e(b[2])}</figcaption></figure>')
        hibi = "src" in p
        pts = ""
        if not hibi:
            pts = f'<aside class="points"><p class="ph">{t("points_h")}</p><ul>' + "".join(f"<li>{e(x)}</li>" for x in p["points"]) + "</ul></aside>"
        if hibi:
            others = self.hlist([q for q in DIARY if q is not p][:3])
        else:
            others = self.plist([q for q in posts_of(self.lang) if q is not p][:2])
        all_link = f'<p class="center">{self.chev(self.url(page="blog"), t("blog_all"))}</p>'
        if "<li>" in others:
            more = f'<section class="sec gray"><div class="wrap"><h2>{t("hibi_other" if hibi else "blog_other")}</h2>{others}\n{all_link}</div></section>'
        else:
            more = f'<section class="sec gray"><div class="wrap">{all_link}</div></section>'
        name = e(self.x(STORE["name"]))
        return (f'<section class="phead post-h"><div class="wrap narrow">\n'
                f'<p class="crumb"><a href="{self.url(page="top")}">{e(self.x(STORE["short"]))}</a><span>／</span><a href="{self.url(page="blog")}">{t("nav_blog")}</a></p>\n'
                f'<h1>{e(p["title"])}</h1>\n'
                f'<p class="meta"><time datetime="{p["date"]}">{t("posted")} {self.jdate(p["date"])}</time>　{name}</p>\n'
                f'</div></section>\n'
                f'<article class="sec white post"><div class="wrap narrow">\n'
                f'<figure class="phero">{self.img(p["img"], 480, 480, eager=True)}</figure>\n'
                f'<p class="plead">{e(p["lead"])}</p>\n{pts}\n'
                f'<div class="pbody">{"".join(out)}</div>\n'
                f'<p class="psign">{name}<br>{e(self.x(STORE["addr"]))}<br><a class="num" href="tel:{TEL_INTL}">{TEL}</a>（{TEL_INTL}）<br>{t("a_h1")}／{t("a_h2")}</p>\n'
                f'</div></article>\n{more}\n{self.reserve()}')

    # ---- 構造化データ
    def ld(self):
        out = [{
            "@context": "https://schema.org", "@type": "Restaurant", "@id": SITE_URL + "/#restaurant",
            "name": STORE["name"][0],
            "alternateName": ["完全個室 焼肉食べ放題 いずみ精肉店 天文館店", "Izumi Seinikuten Tenmonkan", "Izumi精肉店 天文館店"],
            "description": T["d_top"][self.i], "url": self.abs(page="top"), "telephone": TEL_INTL,
            "image": [SITE_URL + f"/assets/img/{k}.jpg" for k in ("tsubo", "plates", "room")],
            "address": {"@type": "PostalAddress", "postalCode": "892-0843", "addressCountry": "JP", "addressRegion": "鹿児島県",
                        "addressLocality": "鹿児島市", "streetAddress": "千日町3-5 くらかわビル地下1階"},
            "servesCuisine": ["焼肉", "焼肉食べ放題", "Yakiniku", "Japanese BBQ"],
            "priceRange": "¥2,980〜¥5,980", "acceptsReservations": True, "currenciesAccepted": "JPY",
            "paymentAccepted": "Cash, Visa, Mastercard, JCB, American Express, Diners Club, Discover, UnionPay, Alipay, WeChat Pay, PayPay",
            "openingHoursSpecification": [
                {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "16:00", "closes": "00:00"},
                {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Saturday"], "opens": "16:00", "closes": "02:00"}],
            "hasMenu": self.abs(page="course"), "sameAs": SAME_AS, "availableLanguage": ["ja", "en", "zh"],
            "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "Private rooms", "value": True}],
        }]
        items = self.faqs()
        if items:
            out.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": HTML_LANG[self.lang],
                        "mainEntity": [{"@type": "Question", "name": self.x(q),
                                        "acceptedAnswer": {"@type": "Answer", "text": self.x(a)}} for q, a in items]})
        if self.page == "course":
            mi = [{"@type": "MenuItem", "name": f'{c["ja"]}（{self.x(LABEL[c["id"]])}）',
                   "description": self.x(c["head"]) + (" ／ " + self.x(c["adds"]) if c["adds"] else ""),
                   "offers": {"@type": "Offer", "price": c["price"], "priceCurrency": "JPY"}} for c in COURSES]
            out.append({"@context": "https://schema.org", "@type": "Menu", "name": self.t("c_h1"), "inLanguage": HTML_LANG[self.lang],
                        "url": self.abs(page="course"), "hasMenuSection": {"@type": "MenuSection", "name": self.t("c_h1"), "hasMenuItem": mi}})
        if self.page == "top":
            out.append({"@context": "https://schema.org", "@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/",
                        "name": STORE["name"][0], "inLanguage": [HTML_LANG[l] for l in LANGS], "publisher": {"@id": SITE_URL + "/#restaurant"}})
        crumbs = [(self.x(STORE["name"]), self.abs(page="top"))]
        if self.post:
            p = self.post
            crumbs += [(self.t("nav_blog"), self.abs(page="blog")), (p["title"], self.abs())]
            out.append({"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
                        "inLanguage": HTML_LANG[self.lang], "datePublished": p["date"], "dateModified": p.get("modified", p["date"]),
                        "image": SITE_URL + f'/assets/img/{p["img"]}.jpg', "url": self.abs(),
                        "mainEntityOfPage": {"@type": "WebPage", "@id": self.abs()},
                        "isPartOf": {"@type": "Blog", "@id": self.abs(page="blog") + "#blog", "name": self.t("nav_blog")},
                        "author": {"@id": SITE_URL + "/#restaurant"}, "publisher": {"@id": SITE_URL + "/#restaurant"},
                        "about": {"@id": SITE_URL + "/#restaurant"}})
        elif self.page == "blog":
            crumbs += [(self.t("nav_blog"), self.abs())]
            mine = posts_of(self.lang) + (DIARY if self.lang == "ja" else [])
            out.append({"@context": "https://schema.org", "@type": "Blog", "@id": self.abs() + "#blog", "name": self.t("nav_blog"),
                        "url": self.abs(), "inLanguage": HTML_LANG[self.lang], "publisher": {"@id": SITE_URL + "/#restaurant"},
                        "blogPost": [{"@type": "BlogPosting", "headline": q["title"], "datePublished": q["date"],
                                      "url": SITE_URL + "/" + self.rel(page=f'{q["lang"]}:{q["slug"]}')} for q in mine]})
        elif self.page != "top":
            crumbs += [(self.t("nav_" + self.page), self.abs())]
        if len(crumbs) > 1:
            out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": n + 1, "name": nm, "item": u} for n, (nm, u) in enumerate(crumbs)]})
        return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in out)

    def render(self):
        t = self.t
        if self.post:
            p = self.post
            title, desc = f'{p["title"]}｜{self.x(STORE["name"])}', p["desc"]
            sib = [(l, q) for l in LANGS for q in [p if l == self.lang else twin(p, l)] if q]
            alts = ""
            if len(sib) > 1:
                alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{self.abs(lang=l)}">' for l, q in sib)
                if any(l == "en" for l, q in sib):
                    alts += f'<link rel="alternate" hreflang="x-default" href="{self.abs(lang="en")}">'
            body = self.article()
        else:
            title, desc = t("t_" + self.page), t("d_" + self.page)
            alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{self.abs(lang=l)}">' for l in LANGS)
            alts += f'<link rel="alternate" hreflang="x-default" href="{self.abs(lang="en")}">'
            body = getattr(self, self.page)()
        return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[self.lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{self.abs()}">
{alts}
<meta property="og:type" content="{"article" if self.post else "restaurant"}">
<meta property="og:site_name" content="{e(self.x(STORE["name"]))}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{self.abs()}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#151312">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="{self.asset("favicon.svg")}" type="image/svg+xml">
<link rel="stylesheet" href="{self.asset("site.css")}">
{self.ld()}</head>
<body class="p-{"post" if self.post else self.page}">
{self.header()}
<main id="main">
{body}
</main>
{self.footer()}
<script src="{self.asset("site.js")}" defer></script>
</body>
</html>
'''


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets", "img"))
    for k in IMGS + ["og"]:
        shutil.copy(os.path.join(ROOT, "img", f"{k}.jpg"), os.path.join(OUT, "assets", "img", f"{k}.jpg"))
    for f in ("site.css", "site.js", "favicon.svg"):
        shutil.copy(os.path.join(ROOT, f), os.path.join(OUT, "assets", f))
    urls = []
    for lang in LANGS:
        for page in PAGES:
            r = R(lang, page)
            d = os.path.join(OUT, r.rel())
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(r.render())
            urls.append(r.abs())
    for p in ALL:
        r = R(p["lang"], f'{p["lang"]}:{p["slug"]}', post=p)
        d = os.path.join(OUT, r.rel())
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(r.render())
        urls.append(r.abs())
    if MODE == "site":
        with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
            f.write(llms())
        with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                    + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
        with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(MODE, "→", os.path.normpath(OUT), len(urls), "pages")


def llms():
    lines = [f"# {STORE['name'][0]}", "", f"> {T['d_top'][0]}", "",
             f"- 住所: {ADDR_JA}", f"- 電話: {TEL}（{TEL_INTL}）", f"- 営業: {T['a_h1'][0]}／{T['a_h2'][0]}",
             "- コース（税込・お一人様、120分制・注文90分まで、2名様から）: " + "、".join(f"{c['ja']} {c['price']:,}円" for c in COURSES),
             "", "## ページ"]
    for l in LANGS:
        for pg in PAGES:
            r = R(l, pg)
            lines.append(f"- [{T['t_' + pg][r.i]}]({r.abs()})")
    lines += ["", "## いずみだより（記事）"]
    for p in ALL:
        r = R(p["lang"], f'{p["lang"]}:{p["slug"]}', post=p)
        lines.append(f"- [{p['title']}]({r.abs()}): {p['desc']}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
