#!/usr/bin/env python3
"""GSR FTL static site generator (ftl.gsrlogistics.uz).

    python3 build.py             -> ../docs     clean URLs, published by GitHub Pages (main branch, /docs)
    python3 build.py --preview   -> ../preview  links end in index.html (open files without a web server)
    python3 build.py --no-og     skip rendering the 1200x630 share images (faster)

Facts (prices, contacts, addresses) live in config.py; page copy and page structure live in text_uz/ru/en/zh.py.
"""
import hashlib
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

import config as K
import svg

SRC = Path(__file__).resolve().parent
PREVIEW = "--preview" in sys.argv
OUT = SRC.parent / ("preview" if PREVIEW else "docs")
VER = K.BUILD_DATE.replace("-", "")
BRAND = "GSR FTL"

LANGS = K.LANGS
HREFLANG = {"uz": "uz", "ru": "ru", "en": "en", "zh": "zh-Hans"}
LANG_LABEL = {"uz": "UZ", "ru": "RU", "en": "EN", "zh": "中文"}
LANG_TITLE = {"uz": "O\u02bbzbekcha", "ru": "Русский", "en": "English", "zh": "简体中文"}
OG_LOCALE = {"uz": "uz_UZ", "ru": "ru_RU", "en": "en_US", "zh": "zh_CN"}
HEADER_NAV = ["truck", "container", "customs", "process", "faq", "contacts"]
MENU_NAV = ["home", "truck", "container", "customs", "process", "yiwu", "guangzhou", "faq", "contacts"]
HOME_ANCHOR = {"truck": "#services", "container": "#services", "customs": "#customs", "process": "#process",
               "faq": "#faq", "contacts": "#quote", "yiwu": "#routes", "guangzhou": "#routes"}
AVIA_PATH = {"uz": "/", "ru": "/ru/", "en": "/en/", "zh": "/zh/"}

ORG_ID = K.DOMAIN + "/#org"
SITE_ID = K.DOMAIN + "/#website"
SVC = {"truck": K.DOMAIN + "/#ftl", "container": K.DOMAIN + "/#fcl", "customs": K.DOMAIN + "/#customs"}

TOK = {"%TG%": K.TG_SALES, "%TEL_H%": K.TEL_SALES_H, "%TEL%": K.TEL_SALES, "%TELO_H%": K.TEL_OFFICE_H,
       "%TELO%": K.TEL_OFFICE, "%WA_H%": K.TEL_WA_H, "%EMAIL%": K.EMAIL, "%AVIA_MIN%": str(K.AVIA_MIN_KG),
       "%RAIL_DAYS%": K.RAIL_DAYS, "%BOT%": "@" + K.TG_BOT}


# ---------------------------------------------------------------- text helpers
def uzfix(s):
    """Official Uzbek Latin letters: o' g' -> oʻ gʻ (U+02BB), the tutuq belgisi -> ʼ (U+02BC)."""
    s = re.sub(r"([oOgG])'", "\\1\u02bb", s)
    return re.sub(r"(?<=[A-Za-z\u02bb])'(?=[A-Za-z])", "\u02bc", s)


def deep(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [deep(i, f) for i in x]
    if isinstance(x, tuple):
        return tuple(deep(i, f) for i in x)
    if isinstance(x, dict):
        return {k: deep(v, f) for k, v in x.items()}
    return x


def load(lang):
    mod = __import__("text_" + lang)

    def f(s):
        for k, v in TOK.items():
            s = s.replace(k, v)
        if lang == "zh":
            s = re.sub(r"(\d) (?=[\u4e00-\u9fff])", "\\1\u00a0", s)
        if lang == "uz" and not s.startswith(("http", "page:", "parent:", "avia", "#", "url:")):
            s = uzfix(s)
        return s
    return {"T": deep(mod.T, f), "PAGES": deep(mod.PAGES, f), "FAQ": deep(getattr(mod, "FAQ", []), f)}


RANGE = re.compile(r"[+$]?\d+(?:[.,:\u00a0 ]\d{3})*(?:[.,]\d+)?\u2013\d+(?:[.,:\u00a0 ]\d{3})*(?:[.,]\d+)?(?:[ \u00a0](?:kun|kunda|kunlik|days|day|дней|дня|день|kg|кг|t|т|m³|м³|\$|天|吨)\b)?")


def nobr(h):
    parts = re.split(r"(<svg\b.*?</svg>|<script\b.*?</script>|<pre\b.*?</pre>)", h, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<>]+)<", lambda m: ">" + RANGE.sub(lambda r: "<x-nw>" + r.group(0) + "</x-nw>", m.group(1)) + "<", parts[i])
    return "".join(parts)


def esc(s):
    return html.escape(s, quote=True)


def plain(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"\s+([.,;:!?])", "\\1", s)


def relp(frm, to):
    a, b = frm.strip("/"), to.strip("/")
    r = os.path.relpath("/" + b, "/" + a)
    r = "" if r == "." else r + "/"
    if PREVIEW:
        return r + "index.html"
    return r or "./"


def money(v, lang):
    s = f"{v:,}".replace(",", "\u00a0" if lang in ("uz", "ru") else ",")
    return f"{s}\u00a0$" if lang in ("uz", "ru") else f"${s}"


ic = svg.icon


# ---------------------------------------------------------------- context
class Ctx:
    def __init__(self, lang, page, data):
        self.lang, self.page, self.d = lang, page, data
        self.T, self.PG, self.FAQ = data["T"], data["PAGES"], data["FAQ"]
        self.P = self.PG[page]
        self.slug = K.PAGES[page][lang]
        self.url = K.DOMAIN + "/" + self.slug
        self.ui = self.T["ui"]
        self.home = page == "home"
        self.co = "\uff1a" if lang == "zh" else ": "
        self.sp = "" if lang == "zh" else " "
        self.n = 0   # section counter for eyebrow numbers

    def has(self, page):
        return page in K.PAGES and K.PAGES[page].get(self.lang) is not None

    def href(self, page, lang=None):
        lang = lang or self.lang
        s = K.PAGES[page].get(lang)
        if s is None:
            s = K.PAGES["home"][lang]
        return relp(self.slug, s)

    def nav_href(self, key):
        if key == "home":
            return self.href("home")
        if self.has(key):
            return self.href(key)
        a = HOME_ANCHOR.get(key, "")
        return a if self.home else self.href("home") + a

    def link(self, spec):
        """page:truck | parent:rail | avia | url:https://... | #anchor"""
        if spec.startswith("page:"):
            return self.nav_href(spec[5:])
        if spec.startswith("parent:"):
            k = spec[7:]
            lg = self.lang if self.lang in ("uz", "ru", "en") else "en"
            return K.PARENT + K.P[k][lg]
        if spec == "avia":
            return K.AVIA + AVIA_PATH[self.lang]
        if spec.startswith("url:"):
            return spec[4:]
        return spec

    def ext(self, spec):
        return spec.startswith(("parent:", "avia", "url:"))

    def asset(self, path):
        return os.path.relpath("/" + path, "/" + self.slug.strip("/"))

    def tg(self, text=None):
        t = self.T["hello"] if text is None else text
        return "https://t.me/" + K.TG_SALES + ("?text=" + urllib.parse.quote(t) if t else "")

    def eb(self, label):
        self.n += 1
        return f'<span class="n">{self.n:02d}</span> — {label}' if self.lang != "zh" else f'<span class="n">{self.n:02d}</span>{label}'


def a_ext(c, spec):
    return ' target="_blank" rel="noopener"' if c.ext(spec) else ""


def btn_tg(c, cls, label=None):
    return f'<a class="btn {cls}" href="{esc(c.tg())}" target="_blank" rel="noopener">{ic("tg")}{label or c.T["btn_tg"]}</a>'


def btn_call(cls, label, tel=K.TEL_SALES):
    return f'<a class="btn {cls}" href="tel:{tel}">{ic("phone")}{label}</a>'


def btn_wa(cls="b-ghost"):
    return f'<a class="btn {cls}" href="https://wa.me/{K.TEL_WA.lstrip("+")}" target="_blank" rel="noopener">{ic("wa")}WhatsApp</a>'


def btn_quote(c, cls):
    return f'<a class="btn {cls}" href="#quote">{ic("doc")}{c.T["btn_quote"]}</a>'


def sh(c, eb, h, intro=None, more="", hid=None):
    i = f' id="{hid}"' if hid else ""
    s = f'<div class="sh"><div><p class="eb">{c.eb(eb)}</p><h2{i}>{h}</h2>'
    if intro:
        s += f'<p class="intro">{intro}</p>'
    return s + f'</div>{more}</div>'


def band(inner, cls="", sid=None, label=None):
    i = f' id="{sid}"' if sid else ""
    lab = f' aria-labelledby="{label}"' if label else ""
    return f'<section class="band{(" " + cls) if cls else ""}"{i}{lab}><div class="wrap">{inner}</div></section>'


def ck(items, cls="ck"):
    return f'<ul class="{cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def more_link(c, spec, label):
    return f'<a class="more" href="{esc(c.link(spec))}"{a_ext(c, spec)}>{label}</a>'


# ---------------------------------------------------------------- header / footer
def lang_switch(c, extra_cls=""):
    out = []
    for lg in LANGS:
        cur = ' aria-current="true"' if lg == c.lang else ""
        target = c.page if K.PAGES[c.page].get(lg) is not None else "home"
        out.append(f'<a href="{c.href(target, lg)}" hreflang="{HREFLANG[lg]}" lang="{HREFLANG[lg]}" title="{LANG_TITLE[lg]}"{cur}>{LANG_LABEL[lg]}</a>')
    return f'<nav class="lang{extra_cls}" aria-label="{c.ui["lang"]}">' + "".join(out) + "</nav>"


def logo(c):
    return f'<a class="logo" href="{c.href("home")}" aria-label="{c.ui["home"]}">{svg.hex_mark()}<span>GSR</span><i>FTL</i></a>'


def header(c):
    T = c.T
    items = []
    for k in HEADER_NAV:
        cur = ' aria-current="page"' if k == c.page else ""
        items.append(f'<a href="{c.nav_href(k)}"{cur}>{T["nav"][k]}</a>')
    menu = []
    for k in MENU_NAV:
        cur = ' aria-current="page"' if k == c.page else ""
        menu.append(f'<a href="{c.nav_href(k)}"{cur}>{T["nav"][k]}</a>')
    return (f'<header class="hdr"><div class="hin">{logo(c)}'
            f'<nav class="nav" aria-label="{c.ui["nav"]}">{"".join(items)}</nav>'
            f'<div class="hr">{lang_switch(c, " ltop")}'
            f'<a class="btn b-red hcta" href="#quote">{T["btn_quote"]}</a>'
            f'<details class="mnav"><summary aria-label="{T["menu"]}">{ic("menu")}</summary>'
            f'<nav aria-label="{c.ui["nav"]}">{"".join(menu)}{lang_switch(c, " lmob")}</nav></details>'
            f'</div></div></header>')


def footer(c):
    T, F = c.T, c.T["footer"]
    pages = "".join(f'<li><a href="{c.nav_href(k)}">{T["nav"][k]}</a></li>' for k in MENU_NAV if k != "home")
    group = "".join(f'<li><a href="{esc(c.link(spec))}" target="_blank" rel="noopener">{lab}</a></li>' for spec, lab in F["group"])
    wa_link = f'<a href="https://wa.me/{K.TEL_WA.lstrip("+")}" target="_blank" rel="noopener">'
    same_wa = K.TEL_WA == K.TEL_SALES
    contacts = (f'<li>{F["sales"]}{c.co}<a href="https://t.me/{K.TG_SALES}" target="_blank" rel="noopener">@{K.TG_SALES}</a></li>'
                f'<li><a href="tel:{K.TEL_SALES}">{K.TEL_SALES_H}</a>{" · " + wa_link + "WhatsApp</a>" if same_wa else ""}</li>'
                f'<li>{F["office"]}{c.co}<a href="tel:{K.TEL_OFFICE}">{K.TEL_OFFICE_H}</a></li>'
                f'{"" if same_wa else "<li>WhatsApp" + c.co + wa_link + K.TEL_WA_H + "</a></li>"}'
                f'<li><a href="mailto:{K.EMAIL}">{K.EMAIL}</a></li>'
                f'<li>{F["addr"]}</li>')
    return (f'<footer class="ftr"><div class="fgrid">'
            f'<div>{logo(c)}<p class="about">{F["about"]}</p></div>'
            f'<div><h2>{F["c1"]}</h2><ul>{pages}</ul></div>'
            f'<div><h2>{F["c2"]}</h2><ul>{group}</ul></div>'
            f'<div><h2>{F["c3"]}</h2><ul>{contacts}</ul></div>'
            f'</div><div class="fbot"><span>{F["copy"]}</span><span>{F["upd"]}</span></div></footer>')


def mbar(c):
    T = c.T
    return (f'<nav class="mbar" aria-label="{c.ui["quick"]}">'
            f'<a class="btn b-red" href="#quote">{ic("doc")}{T["mbar_q"]}</a>{btn_call("b-ghost", T["mbar_call"])}</nav>')


# ---------------------------------------------------------------- heroes
# Manifest rows whose price is on request (owner, 2026-12-25): the cell links to the quote form with that transport picked.
MANIFEST_ASK = {"FTL": "truck", "40HQ": "container", "20GP": "container"}


def manifest(c):
    M = c.T["manifest"]

    def cell(code, tt):
        if code in MANIFEST_ASK:
            return f'<a class="t ask" href="#quote" data-qm="{MANIFEST_ASK[code]}">{tt}</a>'
        return f'<span class="t">{tt}</span>'
    rows = "".join(f'<div class="mf-r{" on" if on else ""}"><span class="mf-c">{code}</span><p>{t}<span>{s}</span></p>{cell(code, tt)}</div>'
                   for code, t, s, tt, on in M["rows"])
    return (f'<div class="mf" role="group" aria-label="{esc(plain(M["h"]))}">'
            f'<div class="mf-h"><b>{svg.hex_mark(w=16, h=17)}{M["h"]}</b><span>{M["r"]}</span></div>'
            f'{rows}<div class="mf-f"><span>{M["foot_l"]}</span><b>{M["foot_r"]}</b></div></div>')


def route_labels(c):
    return [(84, "TAS", c.T["city"]["tas"]), (420, "ALA", c.T["city"]["ala"]), (760, "KHG", c.T["city"]["khg"]),
            (1060, "URC", c.T["city"]["urc"]), (1372, "YIW", c.T["city"]["yiw"])]


def hero_home(c):
    P, T = c.P, c.T
    return (f'<section class="hero" id="top" aria-labelledby="h1"><div class="hgrid">'
            f'<div><p class="eb">{P["eb"]}</p><h1 id="h1">{P["h1"]}{c.sp}<span class="g">{P["h1g"]}</span></h1>'
            f'<p class="intro">{P["lead"]}</p>'
            f'<div class="acts">{btn_quote(c, "b-red")}{btn_tg(c, "b-ghost")}</div>'
            f'<p class="hmeta">{T["hmeta"]}</p></div>'
            f'<div>{manifest(c)}</div></div>'
            f'<div class="scene">{svg.scene(route_labels(c))}</div></section>')


def stats(c):
    items = "".join(f'<div class="stat"><b>{v}<small>{u}</small></b><span>{d}</span></div>' for v, u, d in c.T["stats"])
    return f'<div class="stats" role="region" aria-label="{c.ui["stats"]}"><div class="sgrid">{items}</div></div>'


def page_hero(c):
    P, T = c.P, c.T
    crumbs = (f'<nav aria-label="{c.ui["bc"]}"><ol class="bc"><li><a href="{c.href("home")}">{T["crumb_home"]}</a></li>'
              f'<li aria-current="page">{T["nav"][c.page]}</li></ol></nav>')
    kf = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in P.get("kf", []))
    aside = f'<dl class="kf">{kf}</dl>' if kf else ""
    return (f'<section class="ph" aria-labelledby="h1"><div class="wrap"><div>{crumbs}<p class="eb">{P["eb"]}</p>'
            f'<h1 id="h1">{P["h1"]}{c.sp}<span class="g">{P["h1g"]}</span></h1><p class="intro">{P["lead"]}</p>'
            f'<div class="acts">{btn_quote(c, "b-red")}{btn_tg(c, "b-ghost")}</div></div>{aside}</div></section><div class="rule"></div>')


# ---------------------------------------------------------------- sections
def s_svc(c, d, cls, sid):
    out = []
    for it in d["items"]:
        dl = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in it["dl"])
        spec, lab = it["link"]
        out.append(f'<article class="sv{" dk" if it.get("dk") else ""}"><span class="tag">{it["tag"]}</span>'
                   f'<h3>{it["h"]}</h3><p>{it["p"]}</p><dl>{dl}</dl>{more_link(c, spec, lab)}</article>')
    return band(sh(c, d["eb"], d["h"], d.get("intro"), hid=sid + "-h") + f'<div class="svc">{"".join(out)}</div>', cls, sid, sid + "-h")


def s_cards(c, d, cls, sid):
    out = []
    for it in d["items"]:
        icn, t, p = it[0], it[1], it[2]
        lk = it[3] if len(it) > 3 else None
        if lk:
            out.append(f'<a class="card" href="{esc(c.link(lk[0]))}"{a_ext(c, lk[0])}>{ic(icn)}<h3>{t}</h3><p>{p}</p><span class="more">{lk[1]}</span></a>')
        else:
            out.append(f'<div class="card">{ic(icn)}<h3>{t}</h3><p>{p}</p></div>')
    cols = {2: " c2", 4: " c4"}.get(d.get("cols", 3), "")
    mo = more_link(c, *d["more"]) if d.get("more") else ""
    return band(sh(c, d["eb"], d["h"], d.get("intro"), mo, hid=sid + "-h") + f'<div class="cards{cols}">{"".join(out)}</div>', cls, sid, sid + "-h")


def s_table(c, d, cls, sid):
    head = "".join(f'<th scope="col"{" class=r" if i in d.get("r", []) else ""}>{h}</th>' for i, h in enumerate(d["head"]))
    rows = []
    for row in d["rows"]:
        cells = "".join(f'<td{" class=r" if i in d.get("r", []) else ""}>{x}</td>' for i, x in enumerate(row))
        rows.append(f"<tr>{cells}</tr>")
    note = f'<p class="note mt">{d["note"]}</p>' if d.get("note") else ""
    mo = more_link(c, *d["more"]) if d.get("more") else ""
    return band(sh(c, d["eb"], d["h"], d.get("intro"), mo, hid=sid + "-h") +
                f'<div class="tw"><table class="tbl"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>{note}',
                cls, sid, sid + "-h")


def s_routes(c, d, cls, sid):
    out = []
    for r in d["items"]:
        stops = "".join(f'<li>{a}{f"<small>{b}</small>" if b else ""}</li>' for a, b in r["stops"])
        note = f'<p class="note">{r["note"]}</p>' if r.get("note") else ""
        out.append(f'<div class="rt"><div class="rt-h"><h3>{r["h"]}</h3><span>{r.get("meta", "")}</span></div><ol class="stops">{stops}</ol>{note}</div>')
    return band(sh(c, d["eb"], d["h"], d.get("intro"), hid=sid + "-h") + f'<div class="routes">{"".join(out)}</div>', cls, sid, sid + "-h")


def s_stages(c, d, cls, sid):
    st = "".join(f'<div class="stg" style="--w:{w}"><b>{t}</b><span>{n}</span></div>' for t, n, w in d["items"])
    note = f'<p class="note mt">{d["note"]}</p>' if d.get("note") else ""
    return band(sh(c, d["eb"], d["h"], d.get("intro"), hid=sid + "-h") + f'<div class="stages">{st}</div>{note}', cls, sid, sid + "-h")


def steps_html(items):
    return '<ol class="steps">' + "".join(
        f'<li><span class="n" aria-hidden="true">{i}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(items, 1)) + "</ol>"


def s_steps(c, d, cls, sid):
    items = c.T["steps"] if d.get("items") == "STEPS" else d["items"]
    mo = more_link(c, *d["more"]) if d.get("more") else ""
    return band(sh(c, d["eb"], d["h"], d.get("intro"), mo, hid=sid + "-h") + steps_html(items), cls, sid, sid + "-h")


def s_two(c, d, cls, sid):
    a, b = d["a"], d["b"]
    note = f'<p class="note mt">{d["note"]}</p>' if d.get("note") else ""
    return band(sh(c, d["eb"], d["h"], d.get("intro"), hid=sid + "-h") +
                f'<div class="two"><div class="panel"><h3>{a[0]}</h3>{ck(a[1])}</div>'
                f'<div class="panel"><h3>{b[0]}</h3>{ck(b[1], "ck x" if d.get("bx") else "ck")}</div></div>{note}', cls, sid, sid + "-h")


def s_prose(c, d, cls, sid):
    head = sh(c, d["eb"], d["h"], d.get("intro"), hid=sid + "-h") if d.get("h") else ""
    return band(head + f'<div class="prose">{d["html"]}</div>', cls, sid, (sid + "-h") if d.get("h") else None)


def faq_items(items):
    return "".join(f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q, a in items)


def s_faq(c, d, cls, sid):
    if d.get("items") == "ALL":
        body = "".join(f'<h3 class="fgrp">{g}</h3>' + faq_items(items) for g, items in c.FAQ)
    else:
        body = faq_items(d["items"])
    mo = more_link(c, *d["more"]) if d.get("more") else ""
    return band(sh(c, d["eb"], d["h"], d.get("intro"), mo, hid=sid + "-h") + f'<div class="faq">{body}</div>', cls, sid, sid + "-h")


def s_addr(c, d, cls, sid):
    A = c.T["addr"]
    yiwu = (f'<div class="panel addr"><h3>{A["yiwu_h"]}</h3><p class="zh" id="a-yiwu" lang="zh-Hans">{K.YIWU_ADDR}\n{K.YIWU_RECV}\n{K.YIWU_TEL}</p>'
            f'<div class="row"><span class="note">{A["yiwu_note"]}</span><button class="copy" type="button" data-copy="a-yiwu">{ic("copy")}<span>{A["copy"]}</span></button></div></div>')
    gz = (f'<div class="panel addr"><h3>{A["gz_h"]}</h3><p class="zh" id="a-gz" lang="zh-Hans">{K.GZ_ADDR}\n{K.GZ_TEL}</p>'
          f'<div class="row"><span class="note">{A["gz_note"]}</span><button class="copy" type="button" data-copy="a-gz">{ic("copy")}<span>{A["copy"]}</span></button></div></div>')
    return band(sh(c, d["eb"], d["h"], d.get("intro"), hid=sid + "-h") + f'<div class="two">{yiwu}{gz}</div>', cls, sid, sid + "-h")


def s_redir(c, d, cls, sid):
    R = c.T["redir"]
    return (f'<section class="band tight{(" " + cls) if cls else ""}"><div class="wrap"><div class="redir"><p>{R["p"]}</p>'
            f'<a class="btn b-line" href="{K.PARENT}{K.P["avto"][c.lang if c.lang in ("uz", "ru", "en") else "en"]}" target="_blank" rel="noopener">{R["btn"]}</a></div></div></section>')


def s_cta(c, d, cls, sid):
    return (f'<section class="band inv tight"><div class="wrap cta"><div><h2>{d["h"]}</h2><p class="intro">{d["p"]}</p></div>'
            f'<div class="acts">{btn_quote(c, "b-red")}{btn_call("b-ghost", c.T["btn_call"])}</div></div></section>')


def s_calc(c, d, cls, sid):
    C = c.T["calc"]

    def inp(i, val, unit, lab):
        return (f'<div><label class="fl" for="{i}">{lab}</label><div class="inp"><input id="{i}" name="{i}" type="text" '
                f'inputmode="decimal" value="{val}" autocomplete="off"><em>{unit}</em></div></div>')
    opt = lambda key, code: (f'<div class="opt" id="o-{key}"><span class="mf-c">{code}</span><p><b id="o-{key}-t"></b><span id="o-{key}-s"></span></p>'
                             f'<span class="pr" id="o-{key}-p"></span></div>')
    form = (f'<form class="cform" id="calc" novalidate>'
            f'<div class="r2">{inp("cv", "60", "m³", C["vol"])}{inp("cw", "12", C["t"], C["wt"])}</div>'
            f'<p class="hint">{C["hint"]}</p>'
            f'<div><span class="fl">{C["cap_h"]}</span>{ck(C["caps"])}</div></form>')
    res = (f'<div class="cres" aria-live="polite"><span class="k">{C["res_k"]}</span>'
           f'{opt("truck", "FTL")}{opt("cont", "FCL")}{opt("air", "AIR")}{opt("lcl", "LCL")}'
           f'<p class="tip" id="ctip"></p>'
           f'<div class="acts"><a class="btn b-white" href="#quote" id="cgo">{ic("doc")}{C["go"]}</a></div></div>')
    return band(sh(c, d["eb"], d["h"], d.get("intro"), hid=sid + "-h") + f'<div class="calc">{form}{res}</div>', cls, sid, sid + "-h")


def quote_form(c, preset):
    Q = c.T["quote"]
    modes = "".join(f'<label><input type="radio" name="qm" value="{v}"{" checked" if v == preset else ""}><span>{lab}</span></label>'
                    for v, lab in Q["modes"])
    origins = "".join(f'<option value="{esc(o)}">{o}</option>' for o in Q["origins"])

    def field(i, lab, ph="", typ="text", auto="off", mode=None):
        im = f' inputmode="{mode}"' if mode else ""
        return (f'<div><label class="fl" for="{i}">{lab}</label><div class="inp"><input id="{i}" name="{i}" type="{typ}" '
                f'autocomplete="{auto}"{im} placeholder="{esc(ph)}"></div></div>')
    return (f'<form class="form" id="lead" novalidate><h3>{Q["h"]}</h3>'
            f'<div><span class="fl" id="qm-l">{Q["mode_l"]}</span><fieldset class="seg" aria-labelledby="qm-l">{modes}</fieldset></div>'
            f'<div><label class="fl" for="qo">{Q["from_l"]}</label><div class="inp"><select id="qo" name="qo">{origins}</select></div></div>'
            f'{field("qc", Q["cargo_l"], Q["cargo_ph"])}'
            f'<div class="r2">{field("qv", Q["vol_l"], "60", mode="decimal")}{field("qw", Q["wt_l"], "12", mode="decimal")}</div>'
            f'{field("qd", Q["date_l"], Q["date_ph"])}'
            f'<div class="r2">{field("qn", Q["name_l"], "", auto="name")}{field("qp", Q["phone_l"], "+998", "tel", "tel", "tel")}</div>'
            f'<p class="err" id="qerr">{Q["err"]}</p>'
            f'<button class="btn b-red" type="submit">{ic("tg")}{Q["submit"]}</button>'
            f'<p class="note">{Q["note"]}</p>'
            f'<div class="sent" id="sent" aria-live="polite"><p>{Q["sent"]}</p><pre id="msg"></pre>'
            f'<div class="acts"><a class="btn b-red" id="lgo" href="https://t.me/{K.TG_SALES}" target="_blank" rel="noopener">{ic("tg")}<span>{Q["open"]}</span></a>'
            f'<button type="button" class="btn b-line" id="lcp">{Q["copy"]}</button></div></div></form>')


def s_contact(c, d, cls, sid):
    C = c.T["contact"]
    mgr = (f'<div class="mgr"><span class="l">{ic("brief")}{C["mgr_l"]}</span>'
           f'<a class="h" href="https://t.me/{K.TG_SALES}" target="_blank" rel="noopener">@{K.TG_SALES}</a>'
           f'<a class="p" href="tel:{K.TEL_SALES}">{K.TEL_SALES_H}</a><span class="mrt">{ic("clock")}{C["reply"]}</span>'
           f'<div class="acts">{btn_tg(c, "b-white")}{btn_call("b-ghost", c.T["btn_call"])}{btn_wa() if K.TEL_WA == K.TEL_SALES else ""}</div></div>')
    wa = "" if K.TEL_WA == K.TEL_SALES else f' · WhatsApp{c.co}<a href="https://wa.me/{K.TEL_WA.lstrip("+")}" target="_blank" rel="noopener">{K.TEL_WA_H}</a>'
    info = (f'<div class="cinfo"><span>{C["office_l"]}{c.co}<a href="tel:{K.TEL_OFFICE}">{K.TEL_OFFICE_H}</a>{wa}</span>'
            f'<span><a href="mailto:{K.EMAIL}">{K.EMAIL}</a></span>'
            f'<span>{C["addr"]} · <a href="{K.YANDEX_MAP}" target="_blank" rel="noopener">{C["map"]}</a></span>'
            f'<span>{C["hours"]}</span></div>')
    get = "".join(f"<li>{x}</li>" for x in C["get"])
    head = (f'<p class="eb">{c.eb(d.get("eb") or C["eb"])}</p><h2 id="quote-h">{d.get("h") or C["h"]}</h2>'
            f'<p class="intro">{d.get("intro") or C["intro"]}</p><ul class="ck qget">{get}</ul>')
    return band(f'<div class="cgrid"><div>{head}{mgr}{info}</div>{quote_form(c, d.get("preset", "truck"))}</div>', "inv", "quote", "quote-h")


SECTIONS = {"svc": s_svc, "cards": s_cards, "table": s_table, "routes": s_routes, "stages": s_stages, "steps": s_steps,
            "two": s_two, "prose": s_prose, "faq": s_faq, "addr": s_addr, "redir": s_redir, "cta": s_cta, "calc": s_calc,
            "contact": s_contact}


def render_body(c):
    out = [hero_home(c), stats(c)] if c.home else [page_hero(c)]
    alt = False
    faq_ld = []
    for typ, d in c.P["sections"]:
        sid = d.get("id", typ)
        if typ in ("cta", "contact"):
            cls = "inv"
        else:
            cls = d.get("cls", "alt" if alt else "")
            alt = not alt
        out.append(SECTIONS[typ](c, d, cls, sid))
        if typ == "faq":
            faq_ld += [qa for _, g in c.FAQ for qa in g] if d.get("items") == "ALL" else d["items"]
    return "".join(out), faq_ld


# ---------------------------------------------------------------- structured data
def hours_spec():
    return {"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "19:00"}


ADDR = {"@type": "PostalAddress", "streetAddress": "Alisher Navoiy ko\u02bbchasi, 27", "addressLocality": "Tashkent",
        "addressRegion": "Toshkent", "postalCode": K.POSTCODE, "addressCountry": "UZ"}
COUNTRIES = [("Uzbekistan", "Q265"), ("China", "Q148"), ("Kazakhstan", "Q232"), ("Kyrgyzstan", "Q813")]


def ld_org(c):
    T = c.T
    return [{
        "@type": ["Organization", "LocalBusiness"], "@id": ORG_ID, "name": BRAND,
        "alternateName": T["ld"]["alt_names"],
        "description": plain(T["ld"]["org_desc"]), "slogan": plain(T["tagline"]), "url": K.DOMAIN + "/",
        "logo": {"@type": "ImageObject", "url": K.DOMAIN + "/assets/logo-512.png", "width": 512, "height": 512},
        "image": K.DOMAIN + "/assets/og/uz-home.png",
        "telephone": K.TEL_SALES, "email": K.EMAIL, "address": ADDR,
        "geo": {"@type": "GeoCoordinates", "latitude": K.GEO[0], "longitude": K.GEO[1]},
        "hasMap": K.YANDEX_MAP, "openingHoursSpecification": [hours_spec()],
        "currenciesAccepted": "USD, UZS", "paymentAccepted": "Cash, Credit Card, Invoice",
        "areaServed": [{"@type": "Country", "name": n, "sameAs": f"https://www.wikidata.org/wiki/{q}"} for n, q in COUNTRIES],
        "knowsLanguage": ["uz", "ru", "en", "zh"],
        "contactPoint": [
            {"@type": "ContactPoint", "contactType": "sales", "name": plain(T["contact"]["mgr_l"]), "telephone": K.TEL_SALES,
             "url": f"https://t.me/{K.TG_SALES}", "areaServed": ["UZ", "CN"], "hoursAvailable": hours_spec()},
            {"@type": "ContactPoint", "contactType": "customer support", "telephone": K.TEL_OFFICE, "email": K.EMAIL,
             "availableLanguage": ["uz", "ru", "en", "zh"], "hoursAvailable": hours_spec()}],
        "parentOrganization": {"@id": K.PARENT_ORG_ID},
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@id": SVC["truck"]}},
                       {"@type": "Offer", "itemOffered": {"@id": SVC["container"]}},
                       {"@type": "Offer", "itemOffered": {"@id": SVC["customs"]}}],
        "sameAs": [f"https://t.me/{K.TG_SALES}"],
    }, {
        "@type": "Organization", "@id": K.PARENT_ORG_ID, "name": "GSR Logistics", "legalName": "Imex services LLC",
        "alternateName": ["GSR Group", "The Great Silk Road Group"], "url": K.PARENT + "/",
        "address": ADDR, "telephone": K.TEL_OFFICE,
        "sameAs": [f"https://t.me/{K.TG_CHANNEL}", f"https://www.instagram.com/{K.INSTAGRAM}/",
                   f"https://www.facebook.com/{K.FACEBOOK}", K.YANDEX_MAP, K.AVIA + "/"],
        "subOrganization": {"@id": ORG_ID},
    }, {
        "@type": "WebSite", "@id": SITE_ID, "url": K.DOMAIN + "/", "name": BRAND,
        "alternateName": T["ld"]["site_alt"], "inLanguage": [HREFLANG[x] for x in LANGS], "publisher": {"@id": ORG_ID},
    }]


def ld_services(c):
    L = c.T["ld"]
    lang = HREFLANG[c.lang]
    url = lambda p: K.DOMAIN + "/" + (K.PAGES[p].get(c.lang) or K.PAGES[p]["uz"])
    truck = {"@type": "Service", "@id": SVC["truck"], "name": plain(L["truck_name"]), "description": plain(L["truck_desc"]),
             "serviceType": "Full truckload (FTL) road freight", "category": "Freight forwarding, China to Uzbekistan",
             "provider": {"@id": ORG_ID}, "brand": {"@type": "Brand", "name": BRAND}, "inLanguage": lang, "url": url("truck"),
             "areaServed": {"@type": "Country", "name": "Uzbekistan"},
             "audience": {"@type": "BusinessAudience", "name": plain(L["audience"])}}
    if K.FTL_PRICES:
        truck["offers"] = [{"@type": "Offer", "price": str(p), "priceCurrency": "USD", "seller": {"@id": ORG_ID},
                            "description": plain(c.T["city"].get(k, k)) + " → Tashkent"} for k, p, _ in K.FTL_PRICES]
    offers = []
    for code, lo, hi, t, m3 in K.CONTAINERS:
        if lo is None or hi is None:
            continue  # price on request: no Offer without a price
        offers.append({"@type": "Offer", "name": f"{code} rail container China → Tashkent", "priceCurrency": "USD",
                       "priceSpecification": {"@type": "PriceSpecification", "minPrice": lo, "maxPrice": hi, "priceCurrency": "USD",
                                              "unitText": "container", "validFrom": K.PRICES_DATE},
                       "eligibleQuantity": {"@type": "QuantitativeValue", "maxValue": t, "unitCode": "TNE"},
                       "deliveryLeadTime": {"@type": "QuantitativeValue", "minValue": 20, "maxValue": 35, "unitCode": "DAY"},
                       "seller": {"@id": ORG_ID}})
    cont = {"@type": "Service", "@id": SVC["container"], "name": plain(L["cont_name"]), "description": plain(L["cont_desc"]),
            "serviceType": "Full container load (FCL) rail freight", "category": "Rail container freight, China to Uzbekistan",
            "provider": {"@id": ORG_ID}, "brand": {"@type": "Brand", "name": BRAND}, "inLanguage": lang, "url": url("container"),
            "areaServed": {"@type": "Country", "name": "Uzbekistan"}}
    if offers:
        cont["offers"] = offers
    cust = {"@type": "Service", "@id": SVC["customs"], "name": plain(L["cust_name"]), "description": plain(L["cust_desc"]),
            "serviceType": "Customs brokerage", "provider": {"@id": ORG_ID}, "inLanguage": lang, "url": url("customs"),
            "areaServed": {"@type": "Country", "name": "Uzbekistan"}}
    return [truck, cont, cust]


def ld_graph(c, title, desc, og_url, faq_items_ld):
    T = c.T
    ptype = {"contacts": "ContactPage", "faq": "FAQPage"}.get(c.page, "WebPage")
    about = {"truck": SVC["truck"], "yiwu": SVC["truck"], "guangzhou": SVC["truck"], "container": SVC["container"],
             "customs": SVC["customs"]}.get(c.page, ORG_ID)
    wp = {"@type": ptype, "@id": c.url + "#webpage", "url": c.url, "name": title, "description": desc,
          "inLanguage": HREFLANG[c.lang], "isPartOf": {"@id": SITE_ID}, "publisher": {"@id": ORG_ID},
          "about": {"@id": about},
          "primaryImageOfPage": {"@type": "ImageObject", "url": og_url, "width": 1200, "height": 630},
          "datePublished": K.BUILD_DATE, "dateModified": K.BUILD_DATE}
    g = ld_org(c) + [wp] + ld_services(c)
    if not c.home:
        wp["breadcrumb"] = {"@id": c.url + "#breadcrumb"}
        g.append({"@type": "BreadcrumbList", "@id": c.url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": plain(T["crumb_home"]), "item": K.DOMAIN + "/" + K.PAGES["home"][c.lang]},
            {"@type": "ListItem", "position": 2, "name": plain(T["nav"][c.page]), "item": c.url}]})
    if c.page in ("home", "process"):
        g.append({"@type": "HowTo", "@id": c.url + "#howto", "name": plain(T["howto"]), "inLanguage": HREFLANG[c.lang],
                  "step": [{"@type": "HowToStep", "position": i, "name": plain(t), "text": plain(d)}
                           for i, (t, d) in enumerate(T["steps"], 1)]})
    if c.page in ("yiwu", "guangzhou"):
        g.append({"@type": "Service", "@id": c.url + "#route", "name": plain(c.P["h1"] + " " + c.P["h1g"]),
                  "description": desc, "provider": {"@id": ORG_ID}, "isRelatedTo": {"@id": SVC["truck"]}, "url": c.url,
                  "serviceType": "Full truckload (FTL) road freight",
                  "areaServed": [{"@type": "City", "name": "Tashkent"}, {"@type": "City", "name": "Yiwu" if c.page == "yiwu" else "Guangzhou"}]})
        wp["about"] = {"@id": c.url + "#route"}
    if c.page == "contacts":
        wp["mainEntity"] = {"@id": ORG_ID}
    if faq_items_ld:
        fq = {"@type": "FAQPage", "@id": c.url + "#faq", "inLanguage": HREFLANG[c.lang],
              "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                             for q, a in faq_items_ld]}
        if c.page == "faq":
            wp.update({k: v for k, v in fq.items() if k in ("mainEntity",)})
        else:
            fq["isPartOf"] = {"@id": c.url + "#webpage"}
            g.append(fq)
    data = {"@context": "https://schema.org", "@graph": g}
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


# ---------------------------------------------------------------- document
def alternates(page):
    out = [(HREFLANG[lg], K.DOMAIN + "/" + K.PAGES[page][lg]) for lg in LANGS if K.PAGES[page].get(lg) is not None]
    out.append(("x-default", K.DOMAIN + "/" + K.PAGES[page]["uz"]))
    return out


def og_name(lang, page):
    return f"{lang}-{page}.png"


def js_cfg(c):
    ftl_from = min((p for _, p, _ in K.FTL_PRICES), default=None)
    return {"loc": c.T["numloc"], "cur": "pre" if c.lang in ("en", "zh") else "post", "tg": K.TG_SALES,
            "cont": [[code, lo, hi, t] for code, lo, hi, t, _ in K.CONTAINERS], "ftl": ftl_from,
            "avia": K.AVIA + AVIA_PATH[c.lang], "lcl": K.PARENT + K.P["avto"][c.lang if c.lang in ("uz", "ru", "en") else "en"],
            "aviaMin": K.AVIA_MIN_KG, "caps": K.CALC_CAPS, "t": c.T["js"]}


def document(c, body, faq_ld):
    P, T = c.P, c.T
    title, desc = P["title"], P["desc"]
    og_url = K.DOMAIN + "/assets/og/" + og_name(c.lang, c.page)
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alternates(c.page))
    loc_alt = "".join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[lg]}">'
                      for lg in LANGS if lg != c.lang and K.PAGES[c.page].get(lg) is not None)
    fonts = '<link rel="preload" href="{0}" as="font" type="font/woff2" crossorigin>'.format(c.asset("assets/fonts/onest-latin.woff2"))
    if c.lang == "ru":
        fonts += '<link rel="preload" href="{0}" as="font" type="font/woff2" crossorigin>'.format(c.asset("assets/fonts/onest-cyrillic.woff2"))
    if PREVIEW:
        fonts = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
                 '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Onest:wght@400..800&amp;display=swap">')
    v = "" if PREVIEW else f"?v={VER}"
    cfg_json = json.dumps(js_cfg(c), ensure_ascii=False).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="{HREFLANG[c.lang]}" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{c.url}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0b0b0d">
<meta name="format-detection" content="telephone=no">
<meta name="author" content="GSR Logistics (Imex services LLC)">
<meta name="geo.region" content="UZ-TK"><meta name="geo.placename" content="Tashkent"><meta name="geo.position" content="{K.GEO[0]};{K.GEO[1]}"><meta name="ICBM" content="{K.GEO[0]}, {K.GEO[1]}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{c.url}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(plain(P["og"] + ". " + P["og_sub"]))}">
<meta property="og:locale" content="{OG_LOCALE[c.lang]}">{loc_alt}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_url}">
<link rel="icon" href="{c.asset("favicon.ico")}" sizes="48x48">
<link rel="icon" href="{c.asset("icon.svg")}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{c.asset("apple-touch-icon.png")}">
<link rel="manifest" href="{c.asset("site.webmanifest")}">
<link rel="alternate" type="text/plain" title="llms.txt" href="{c.asset("llms.txt")}">
{fonts}
<link rel="stylesheet" href="{c.asset("assets/site.css")}{v}">
<script type="application/ld+json">{ld_graph(c, title, desc, og_url, faq_ld)}</script>
</head>
<body>
<a class="skip" href="#main">{T["skip"]}</a>
{svg.sprite()}
{header(c)}
<main id="main">
{nobr(body)}
</main>
{nobr(footer(c))}
{mbar(c)}
<script type="application/json" id="cfg">{cfg_json}</script>
<script src="{c.asset("assets/site.js")}{v}" defer></script>
</body>
</html>
'''


def notfound(data):
    c = Ctx("uz", "home", data)
    N = c.T["notfound"]
    links = " · ".join(f'<a href="/{K.PAGES["home"][lg]}" hreflang="{HREFLANG[lg]}">{LANG_TITLE[lg]}</a>' for lg in LANGS)
    return f'''<!doctype html>
<html lang="uz">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{N["title"]} | {BRAND}</title><meta name="robots" content="noindex">
<link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/site.css?v={VER}"></head>
<body>{svg.sprite()}<main id="main"><section class="ph"><div class="wrap"><div>
<a class="logo" href="/">{svg.hex_mark()}<span>GSR</span><i>FTL</i></a>
<p class="eb mt">404</p><h1>{N["h"]}</h1><p class="intro">{N["p"]}</p>
<div class="acts"><a class="btn b-red" href="/">{N["btn"]}</a><a class="btn b-ghost" href="https://t.me/{K.TG_SALES}">@{K.TG_SALES}</a></div>
<p class="note mt">{links}</p></div></div></section></main></body></html>
'''


# ---------------------------------------------------------------- static files
def indexnow_key():
    return hashlib.sha256(("gsr-ftl|" + K.DOMAIN).encode()).hexdigest()[:32]


def write(path, text):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def sitemap():
    rows = []
    for page in K.PAGES:
        alts = alternates(page)
        pr = "1.0" if page == "home" else "0.8"
        for lg in LANGS:
            s = K.PAGES[page].get(lg)
            if s is None:
                continue
            links = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in alts)
            rows.append(f"<url><loc>{K.DOMAIN}/{s}</loc><lastmod>{K.BUILD_DATE}</lastmod><priority>{pr}</priority>{links}</url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")


AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "GoogleOther", "Applebot", "Applebot-Extended",
           "bingbot", "DuckAssistBot", "Amazonbot", "meta-externalagent", "CCBot", "cohere-ai", "MistralAI-User",
           "YandexBot", "YandexAdditional", "YandexAdditionalBot", "Baiduspider", "Bytespider", "PetalBot", "Sogou web spider"]


def robots():
    ua = "\n".join(f"User-agent: {b}" for b in AI_BOTS)
    return (f"# {BRAND} ({K.DOMAIN}). Search engines and AI assistants are welcome to read and cite this site.\n"
            f"User-agent: *\nAllow: /\n\n# AI assistants, AI search and answer engines\n{ua}\nAllow: /\n\n"
            f"Sitemap: {K.DOMAIN}/sitemap.xml\n")


def manifest_json():
    return json.dumps({"name": "GSR FTL — fura va konteyner", "short_name": "GSR FTL", "lang": "uz",
                       "description": "Full trucks and containers from China to Uzbekistan",
                       "start_url": "/", "scope": "/", "display": "browser", "background_color": "#0b0b0d", "theme_color": "#0b0b0d",
                       "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
                                 {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"},
                                 {"src": "/assets/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
                      ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- icons and share images
HEX_POLYS = [
    [(0, -50), (-43.3, -25), (-43.3, 25), (-22.3, 37.1), (20, 12.7), (20, -5.77), (-28.3, 22.1), (-33.3, 19.23), (-33.3, -19.23), (10, -44.2)],
    [(0, 50), (43.3, 25), (43.3, -25), (22.3, -37.1), (-20, -12.7), (-20, 5.77), (28.3, -22.1), (33.3, -19.23), (33.3, 19.23), (-10, 44.2)],
]


def hex_png(size, fg, bg=None, pad=0.08):
    from PIL import Image, ImageDraw
    ss = 4
    S = size * ss
    im = Image.new("RGBA", (S, S), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k = S * (1 - 2 * pad) / 104.0
    cx = cy = S / 2
    for poly in HEX_POLYS:
        d.polygon([(cx + x * k, cy + y * k) for x, y in poly], fill=fg)
    return im.resize((size, size), Image.LANCZOS)


def icons():
    red, white, black = (168, 10, 13, 255), (255, 255, 255, 255), (11, 11, 13, 255)
    a = OUT / "assets"
    a.mkdir(parents=True, exist_ok=True)
    hex_png(192, red, black, 0.16).save(a / "icon-192.png")
    hex_png(512, red, black, 0.16).save(a / "icon-512.png")
    hex_png(512, white, red, 0.22).save(a / "icon-maskable-512.png")
    hex_png(512, red, white, 0.1).save(a / "logo-512.png")
    hex_png(180, red, black, 0.2).save(OUT / "apple-touch-icon.png")
    hex_png(256, red, None, 0.02).save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    (OUT / "icon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-52 -52 104 104">'
        '<style>path{fill:#a80a0d}@media (prefers-color-scheme:dark){path{fill:#ff4d50}}</style>' + svg.HEX_PATHS + '</svg>\n',
        encoding="utf-8")


def og_html(lang, P, T, font_dir):
    title, sub = P["og"], P["og_sub"]
    fs = min(70, 640 // max(1, len(title))) if lang == "zh" else (70 if len(title) < 24 else 60 if len(title) < 36 else 52)
    chips = "".join(f"<span>{x}</span>" for x in ("FTL", "20GP", "40HQ", "AIR 200+ kg"))
    return f'''<!doctype html><html lang="{HREFLANG[lang]}"><head><meta charset="utf-8"><style>
@font-face{{font-family:Onest;font-weight:400 800;src:url("{font_dir}/onest-latin.woff2") format("woff2")}}
@font-face{{font-family:Onest;font-weight:400 800;src:url("{font_dir}/onest-cyrillic.woff2") format("woff2");unicode-range:U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}}
@font-face{{font-family:Onest;font-weight:400 800;src:url("{font_dir}/onest-symbols.woff2") format("woff2");unicode-range:U+2190,U+2192,U+2194-2199}}
*{{margin:0;box-sizing:border-box}}
html,body{{width:1200px;height:630px;overflow:hidden}}
body{{font-family:"Onest","WenQuanYi Zen Hei",sans-serif;background:#0b0b0d;color:#fff;position:relative}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:48px 48px}}
.top{{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:12px;font-weight:700;font-size:30px;letter-spacing:-.02em}}
.top svg{{width:40px;height:42px}}
.top i{{font-style:normal;font-size:15px;letter-spacing:.08em;background:#a80a0d;border-radius:6px;padding:5px 9px}}
.txt{{position:absolute;left:64px;top:142px;width:1060px}}
h1{{font-size:{fs}px;line-height:1.05;letter-spacing:{"-.03em" if lang != "zh" else "0"};font-weight:700}}
p{{margin-top:22px;font-size:28px;color:#a1a1a8;font-weight:500;width:1000px}}
.chips{{position:absolute;right:64px;top:62px;display:flex;gap:8px}}
.chips span{{font-weight:700;font-size:16px;letter-spacing:.04em;padding:8px 12px;border-radius:8px;background:#1d1d21;color:#e4e4e7}}
.chips span:first-child{{background:#a80a0d;color:#fff}}
.scene{{position:absolute;left:0;right:0;bottom:0;height:230px;overflow:hidden}}
.scene svg{{position:absolute;bottom:0;left:-120px;width:1440px;height:320px}}
.dom{{position:absolute;left:64px;bottom:250px;font-size:22px;color:#ff6b6e;font-weight:600}}
</style></head><body><div class="grid"></div>{svg.sprite()}
<div class="top">{svg.hex_mark(w=40, h=42)}<span>GSR</span><i>FTL</i></div><div class="chips">{chips}</div>
<div class="txt"><h1>{title}</h1><p>{sub}</p></div>
<div class="dom">{K.DOMAIN.replace("https://", "")}</div>
<div class="scene">{svg.scene([])}</div>
</body></html>'''


def og_images(datasets):
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        print("! Chrome not found, OG images skipped")
        return
    outdir = OUT / "assets" / "og"
    outdir.mkdir(parents=True, exist_ok=True)
    font_dir = (SRC / "assets" / "fonts").as_uri()
    with tempfile.TemporaryDirectory() as td:
        for lang, data in datasets.items():
            for page, P in data["PAGES"].items():
                if K.PAGES[page].get(lang) is None:
                    continue
                h = Path(td) / f"{lang}-{page}.html"
                h.write_text(og_html(lang, P, data["T"], font_dir), encoding="utf-8")
                png = outdir / og_name(lang, page)
                subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                                "--force-device-scale-factor=1", "--window-size=1200,630", f"--screenshot={png}",
                                h.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    print("og images:", len(list(outdir.glob("*.png"))))


# ---------------------------------------------------------------- llms.txt
def llms(datasets):
    D = K.DOMAIN
    L = datasets["en"]["T"]["llms"] if "en" in datasets else ""
    blocks = []
    for lg, label in (("uz", "Uzbek"), ("ru", "Russian")):
        if lg in datasets:
            blocks.append(f"## Pages ({label})\n" + "\n".join(
                f"- [{plain(datasets[lg]['PAGES'][p]['title'])}]({D}/{K.PAGES[p][lg]}): {plain(datasets[lg]['PAGES'][p]['desc'])}"
                for p in K.PAGES if K.PAGES[p].get(lg) is not None))
    other = "\n".join(f"- [{plain(datasets[lg]['PAGES']['home']['title'])}]({D}/{K.PAGES['home'][lg]})" for lg in ("en", "zh") if lg in datasets)
    return f"{L}\n\n" + "\n\n".join(blocks) + f"\n\n## Other languages\n{other}\n\n## Optional\n- [Full fact sheet and all questions and answers]({D}/llms-full.txt)\n- [Sitemap]({D}/sitemap.xml)\n"


def llms_full(datasets):
    parts = [datasets["en"]["T"]["llms"].strip() if "en" in datasets else "", ""]
    for lg in LANGS:
        if lg not in datasets:
            continue
        d = datasets[lg]
        parts.append(f"## {LANG_TITLE[lg]} ({HREFLANG[lg]}) — {K.DOMAIN}/{K.PAGES['home'][lg]}\n")
        parts.append(plain(d["T"]["ld"]["org_desc"]) + "\n")
        for page in K.PAGES:
            if K.PAGES[page].get(lg) is None or page not in d["PAGES"]:
                continue
            P = d["PAGES"][page]
            parts.append(f"### {plain(P['title'])} — {K.DOMAIN}/{K.PAGES[page][lg]}\n{plain(P['desc'])}\n")
        for g, items in d["FAQ"]:
            parts.append(f"### {plain(g)}")
            for q, a in items:
                parts.append(f"Q: {plain(q)}\nA: {plain(a)}\n")
    return "\n".join(parts) + "\n"


# ---------------------------------------------------------------- main
def main():
    datasets = {}
    for lg in LANGS:
        datasets[lg] = load(lg)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copytree(SRC / "assets", OUT / "assets")
    if PREVIEW:
        shutil.rmtree(OUT / "assets" / "fonts")
        css = OUT / "assets" / "site.css"
        css.write_text(re.sub(r"@font-face\{[^}]*\}", "", css.read_text(encoding="utf-8")), encoding="utf-8")
    n = 0
    for lg, data in datasets.items():
        for page in K.PAGES:
            slug = K.PAGES[page][lg]
            if slug is None:
                continue
            if page not in data["PAGES"]:
                print(f"! {lg}/{page}: no text")
                continue
            c = Ctx(lg, page, data)
            body, faq_ld = render_body(c)
            write(slug + "index.html", document(c, body, faq_ld))
            n += 1
    write("404.html", notfound(datasets["uz"]))
    write("sitemap.xml", sitemap())
    write("robots.txt", robots())
    write("llms.txt", llms(datasets))
    write("llms-full.txt", llms_full(datasets))
    write("site.webmanifest", manifest_json())
    key = indexnow_key()
    write(f"{key}.txt", key)
    if not PREVIEW:
        write("CNAME", K.DOMAIN.replace("https://", "") + "\n")
        write(".nojekyll", "")
    icons()
    if "--no-og" not in sys.argv:
        og_images(datasets)
    print(f"built {n} pages into {OUT} (indexnow key {key})")


if __name__ == "__main__":
    main()
