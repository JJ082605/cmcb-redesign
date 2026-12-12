#!/usr/bin/env python3
"""Build the CMCB concept site: content/*.json + templates below -> dist/.
Usage: python3 -I build.py   (no dependencies)"""
import json, re, shutil, datetime, html, os
from urllib.parse import quote as urlq
from zoneinfo import ZoneInfo
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
C = ROOT / "content"
NOW = datetime.datetime.now(ZoneInfo("America/New_York")).replace(tzinfo=None)  # CMCB's clock, not the build server's
TODAY = NOW.date()

def ev_over(e):
    """Finished as of the build, in Boston time: a timed event once its end time passes, an all-day one after its date."""
    en = e.get("end") or e.get("start") or ""
    if len(en) <= 10 or e.get("all_day"): return en[:10] < TODAY.isoformat()
    try: return datetime.datetime.fromisoformat(en).replace(tzinfo=None) < NOW
    except ValueError: return en[:10] < TODAY.isoformat()
# The day content/ was last copied from cmcb.org. Change it when you refresh content with scripts/.
CONTENT_DATE = datetime.date(2026, 12, 11)
# Path the site is served under, e.g. "/cmcb-redesign/" on GitHub Pages. Only the 404 page needs it.
ON_VERCEL = os.environ.get("VERCEL") == "1"  # Vercel sets this during its builds
SITE_BASE = os.environ.get("SITE_BASE", "/" if ON_VERCEL else "")
# On a web host, link to /learn/ like the real site; on disk (file://) links need /learn/index.html.
CLEAN_URLS = ON_VERCEL or os.environ.get("CLEAN_URLS") == "1"
E = html.escape

def load(name, default):
    p = C / name
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))

UNK = '<span class="unk">per cmcb.org, Dec 2026</span>'
MARK = "\u2063UNK\u2063"
PLAIN_KEYS = {"status", "format", "day", "instruments", "min", "max", "slug", "old_slug", "next", "register_url", "start", "end", "category", "group", "image", "photo", "photo_focus", "series", "type", "date", "youtube_id", "external_url", "lang"}

def unwrap(o, key=None):
    """{"value":v,"unknown":true} -> v (+ a marker that becomes a quiet (unknown) note), plain for attribute keys."""
    if isinstance(o, dict):
        if "value" in o and set(o) <= {"value", "unknown", "note", "alt", "alternatives", "sources"}:
            v = unwrap(o["value"], key)
            if o.get("unknown") and key not in PLAIN_KEYS and isinstance(v, (str, int, float)) and str(v):
                return f"{v}{MARK}"
            return v
        return {k: unwrap(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [unwrap(v, key) for v in o]
    return o
RAW_PROGRAMS = load("programs.json", [])
RAW_EVENTS = load("events.json", {"series": [], "events": []})
def mark_unk(progs):
    """Keep which section facts the source marks uncertain (status, start...), since unwrap drops the flag for attribute keys."""
    for _rp, _p in zip(RAW_PROGRAMS, progs):
        for _rs, _s in zip(_rp.get("sections") or [], _p.get("sections") or []):
            _s["_unk"] = sorted(k for k, v in _rs.items() if isinstance(v, dict) and v.get("unknown"))
    return progs
PROGRAMS = mark_unk(unwrap(RAW_PROGRAMS))
PEOPLE = unwrap(load("people.json", []))
EVENTS = unwrap(RAW_EVENTS)
NEWS = unwrap(load("news.json", []))

# ---------- languages ----------
# cmcb.org's other two languages: Spanish, and Simplified Chinese (its aid form offers Mandarin help).
LANGS = {"en": ("English", "en", ""), "es": ("Español", "es", "/es"), "zh": ("中文", "zh-Hans", "/zh")}
I18N = {k: load(f"i18n/{k}.json", {}) for k in LANGS if k != "en"}
LANG, PFX, T = "en", "", {}

def t(s):
    """UI text in the current language (English is the key)."""
    return T.get(s, s)

def tf(s, **kw):
    return t(s).format(**kw)

def overlay(base, tr):
    """Lay a translation over an English record, field by field; lists line up by position."""
    if isinstance(base, dict) and isinstance(tr, dict):
        out = dict(base)
        for k, v in tr.items():
            out[k] = overlay(base.get(k), v) if k in base else v
        return out
    if isinstance(base, list) and isinstance(tr, list):
        return [overlay(b, tr[i]) if i < len(tr) else b for i, b in enumerate(base)]
    if isinstance(tr, str) and tr.strip() and isinstance(base, (str, type(None))):
        return tr
    return base
FIX_TITLES = {"COMMUNITY MUSIC CENTER OF BOSTON ANNOUNCES NEW CHIEF EXECUTIVE OFFICER DR. IAN SAUNDERS": "Community Music Center of Boston announces new CEO Dr. Ian Saunders",
              "SAME MISSION. EXPANDED LOCATION.": "Same mission, expanded location"}
for _n in NEWS:
    _n["title"] = FIX_TITLES.get(_n.get("title", ""), _n.get("title", ""))
    _x = re.sub(r"\s+([.,;:])", r"\1", (_n.get("excerpt") or "").strip())
    _x = re.sub(r"(\.{2,}|…)+$", "…", _x)
    _x = re.sub(r"\s+(Dr|Mr|Ms|Mrs|St|Jr)\.$", "", _x)
    if _x and not _x.endswith((".", "!", "?", "”", '"', "…")):
        _ends = [m.end() - 1 for m in re.finditer(r"(?<!\bDr)(?<!\bMr)(?<!\bMs)(?<!\bMrs)(?<!\bSt)(?<!\bJr)(?<!\b[A-Z])[.?!](?=\s)", _x)]
        _cut = _ends[-1] if _ends else -1
        _x = _x[:_cut + 1] if _cut > 60 else _x.rstrip(" .,;:…") + "…"
    _n["excerpt"] = _x
    if _n.get("type") == "press":
        _n["image"] = ""
    # cmcb.org's generic "Featured image for the story …" alt only repeats the headline beside it: the picture is decoration
    if (_n.get("image_alt") or "").startswith("Featured image for the story"): _n["image_alt"] = ""
    if _n.get("slug") == "a-j-gaudreau-featured-on-mix-104-1-good-vibe-tribe":
        _n["image"], _n["image_alt"] = "assets/img/a-j-gaudreau-mt-bc.jpg", "A.J. Gaudreau, CMCB clinical lead and music therapist, smiling in a checked shirt"
PAGES = {k: v for k, v in load("pages.json", {}).items() if not k.startswith("/es/")}
EN = {"programs": PROGRAMS, "events": EVENTS, "pages": PAGES, "news": NEWS}

def news_overlay(tr):
    """News stays in English (cmcb.org publishes it in English); an i18n "news" record may give a translated title and excerpt.
    A translated field is marked so the page drops lang="en" from it; the article body stays English."""
    out = []
    for n in EN["news"]:
        loc = (tr.get("news") or {}).get(n["slug"]) or {}
        m = dict(n)
        for k in ("title", "excerpt"):
            v = loc.get(k)
            if isinstance(v, str) and v.strip(): m[k] = v.strip(); m["_loc_" + k] = True
        out.append(m)
    return out

def set_lang(code):
    """Switch every content table and UI string to one language for the next round of pages."""
    global LANG, PFX, T, PROGRAMS, EVENTS, PAGES, NEWS
    LANG, PFX = code, LANGS[code][2]
    if code == "en":
        T, PROGRAMS, EVENTS, PAGES, NEWS = {}, EN["programs"], EN["events"], EN["pages"], EN["news"]
        return
    tr = I18N.get(code) or {}
    T = tr.get("ui", {})
    PROGRAMS = mark_unk(unwrap([overlay(p, (tr.get("programs") or {}).get(p["slug"], {})) for p in RAW_PROGRAMS]))
    ev = dict(RAW_EVENTS)
    ev["events"] = [overlay(e, (tr.get("events") or {}).get(e["slug"], {})) for e in RAW_EVENTS.get("events", [])]
    ev["series"] = [overlay(x, (tr.get("series") or {}).get(x["slug"], {})) for x in RAW_EVENTS.get("series", [])]
    EVENTS = unwrap(ev)
    PAGES = {k: overlay(v, (tr.get("pages") or {}).get(k, {})) for k, v in EN["pages"].items()}
    NEWS = news_overlay(tr)
VIDEOS = load("videos.json", [])
# The unfinished top storey of the Roxbury house: a dashed outline where brick will go, with scaffolding.
SCAFFOLD = ('<svg class="scaf" viewBox="0 0 240 96" preserveAspectRatio="none" aria-hidden="true">'
            '<rect x="14" y="10" width="212" height="86" fill="none" stroke="#1b1a17" stroke-width="2.5" stroke-dasharray="7 6"/>'
            '<g stroke="#1b1a17" stroke-width="4" stroke-linecap="square"><path d="M6 0V96M234 0V96M120 4V96"/>'
            '<path d="M6 44L120 92M234 44L120 92" stroke-width="2.5"/></g>'
            '<g fill="#b98c4a" stroke="#1b1a17" stroke-width="2"><rect x="0" y="36" width="240" height="9"/><rect x="0" y="86" width="240" height="9"/></g></svg>')
SITE = {
    "phone": "617-482-7494", "address": "34 Warren Avenue, Boston, MA 02116",
    "mail": "P.O. Box 171737, Boston, MA 02117",
    "registration": "registration@cmcb.org", "aid": "financialaid@cmcb.org",
    "asap": "https://cmcb.asapconnected.com/?org=5521",
    "donate_live": "https://cmcb.org/donate/#donor-form",  # the one-time gift form is embedded on this page (checked 2026-12-11); #donor-form is CMCB's own "Donate Online" anchor
    # the form embedded on cmcb.org/support-cmcb/donate-monthly/ and CMCB's hiring site (verified 2026-12-11)
    "monthly_live": "https://host.nxt.blackbaud.com/donor-form?formId=7c227d56-7d17-4f57-b790-b5ef6c606de1&envid=p-6DSS7il6T0W_blQpT_5oHg",
    "jobs": "https://cmcb.isolvedhire.com/jobs/",
    # verified on cmcb.org 2026-12-11
    "reports": {"2026": "https://drive.google.com/file/d/1-77Aqq3Cg7zjmA5ErBBHqR1dzQKMpk7T/view?usp=sharing",
                "2025": "https://cmcb.org/wp-content/uploads/2025/09/CMCB_2025_Annual_Report.pdf",
                "2024": "https://cmcb.org/wp-content/uploads/2024/09/CMCB_2024_Annual_Report.pdf",
                "2023": "https://cmcb.org/wp-content/uploads/2023/10/CMCB_2023_Annual_Report_10.5.23.pdf",
                "2022": "https://cmcb.org/wp-content/uploads/2023/05/CMCB_2022_Annual_Report.pdf",
                "2021": "https://cmcb.org/wp-content/uploads/2022/05/CMCB_2021_Annual_Report-website.pdf",
                "2020": "https://cmcb.org/wp-content/uploads/2021/04/CMCB_2020_Annual_Report-web.pdf"},
    "inquiry": "https://forms.monday.com/forms/86b1f13b89af25949ceee0351d6dcb5b?r=use1",
    "aid_forms": {"en": "https://forms.gle/tnFtwbWmagkMhfds9", "es": "https://forms.gle/CGMbjSREmiTb8Tie8", "zh": "https://forms.gle/LcsN56oaQxztUQZz5"},
    "social": [("Instagram", "https://www.instagram.com/communitymusiccenterofboston"),
               ("Facebook", "https://www.facebook.com/communitymusiccenter"),
               ("YouTube", "https://www.youtube.com/channel/UCOcVkq0OgqxA2od_qHH-iSg"),
               ("X", "https://twitter.com/cmcbdotorg")],
}
NAV = [("Learn", "/learn/"), ("Music Therapy", "/music-therapy/"), ("In the Community", "/community/"),
       ("Events", "/events/"), ("About", "/about/")]

# ---------- helpers ----------
def rel(target, cur, lang=None):
    """Relative link from page path cur (like /learn/x/) to target (like /give/ or assets/x).
    Paths are written without the language prefix; pages get the current (or given) language's prefix."""
    here = PFX + cur if PFX else cur
    depth = here.strip("/").count("/") + 1 if here.strip("/") else 0
    pre = "../" * depth
    if target.startswith(("http:", "https:", "mailto:", "tel:", "#")):
        return target
    t = target.lstrip("/")
    lp = LANGS[lang][2] if lang else PFX
    if lp and not t.startswith(("assets/", "cmcb-redesign-design-decisions.pdf")):
        t = lp.strip("/") + "/" + t
    q = ""
    if "?" in t:
        t, q = t.split("?", 1); q = "?" + q
    frag = ""
    if "#" in t:
        t, frag = t.split("#", 1); frag = "#" + frag
    if t and not t.startswith("assets/") and not t.endswith((".html", ".xml", ".json", ".pdf")) and not t.endswith("/"):
        t += "/"
    if (t.endswith("/") or t == "") and not CLEAN_URLS:
        t += "index.html"
    return E((pre + t + q + frag) or "./")

ALLOWED = {"p", "h2", "h3", "ul", "ol", "li", "a", "strong", "em", "blockquote", "table", "thead",
           "tbody", "tr", "th", "td", "br", "span"}

class Clean(HTMLParser):
    def __init__(self, cur):
        super().__init__(convert_charrefs=True); self.out = []; self.cur = cur; self.skip = 0; self.inh = False; self.lasth = ""
    def handle_starttag(self, t, a):
        if t in ("script", "style", "iframe"): self.skip += 1; return
        if t not in ALLOWED: return
        d = dict(a)
        if t == "a":
            href = (d.get("href") or "#").strip()
            live = "data-live" in d and href.startswith("https://")
            if not live:
                for pre in ("https://cmcb.org", "http://cmcb.org", "https://www.cmcb.org", "http://www.cmcb.org"):
                    if href.startswith(pre + "/"): href = href[len(pre):]
            if live:
                href = E(href)
            elif href.startswith("/"):
                href = internal(href, self.cur)
            elif not href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
                href = "#"
            else:
                href = E(href)
            ext = href.startswith("http")
            self.out.append(f'<a href="{href}"' + (' rel="noopener"' if ext else "") + ">")
        elif t == "span" and "data-unknown" in d:
            self.out.append(UNK); self._void = True
        elif t == "span":
            pass
        elif t == "table":
            # site.js makes the box a named, focusable scroll region when the table is wider than the page
            lab = tf("Table: {h}", h=self.lasth.strip()) if self.lasth.strip() else tf("Table")
            self.out.append(f'<div class="tw" data-label="{E(lab)}"><table>')
        elif t in ("h2", "h3"):
            self.inh = True; self.lasth = ""; self.out.append(f"<{t}>")
        else:
            self.out.append(f"<{t}>")
    def handle_endtag(self, t):
        if t in ("script", "style", "iframe"): self.skip = max(0, self.skip - 1); return
        if t not in ALLOWED or t in ("br", "span"): return
        if t in ("h2", "h3"): self.inh = False
        self.out.append("</table></div>" if t == "table" else f"</{t}>")
    def handle_data(self, d):
        if not self.skip:
            self.out.append(E(d, quote=False))
            if self.inh: self.lasth += d

REDIRS = {}
KNOWN = set()

def internal(path, cur):
    """An old or new cmcb.org path -> a working link: new page if we build it, else the live site."""
    p = path.split("#")[0].split("?")[0]
    tail = path[len(p):]  # ?query and #fragment travel with the link
    if re.search(r"\.[a-z0-9]{2,4}$", p, re.I) or p.startswith("/wp-"):
        return E("https://cmcb.org" + path)
    key = "/" + p.strip("/") + "/" if p.strip("/") else "/"
    if key == "/learn/find/": key = "/learn/"
    if key.startswith("/es/"):  # cmcb.org's few Spanish pages -> the same page in our Spanish build
        sub = key[3:]
        return rel(sub if sub in KNOWN else "/register/", cur, lang="es") + (E(tail) if sub in KNOWN else "")
    if key in KNOWN: return rel(key, cur) + E(tail)
    if key.rstrip("/") in REDIRS:
        # a redirect target may carry its own query (e.g. ?group=leadership): merge it with the link's, keep the fragment
        tgt = REDIRS[key.rstrip("/")]
        tp, _, tq = tgt.partition("?")
        lq, _, frag = tail.partition("#")
        q = "&".join(x for x in (tq, lq.lstrip("?")) if x)
        return rel(tp, cur) + E(("?" + q if q else "") + ("#" + frag if frag else ""))
    return E("https://cmcb.org" + path)

def clean(h, cur):
    if not h: return ""
    p = Clean(cur); p.feed(h); return "".join(p.out)

def val(v):
    """A fact that may be {"value":..,"unknown":true}."""
    if isinstance(v, dict):
        return E(str(v.get("value", ""))) + (UNK if v.get("unknown") else "")
    return E(str(v)) if v is not None else ""

MON_ES = "ene feb mar abr may jun jul ago sep oct nov dic".split()
MONL_ES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
WK_ES = "lun mar mié jue vie sáb dom".split()
WKL_ES = "lunes martes miércoles jueves viernes sábado domingo".split()
WK_ZH = "一二三四五六日"

def ldate(d, kind="short"):
    """A date in the current language. kind: short (Dec 11, 2026), long (December 11, 2026), md (Dec 11), full (Friday, December 11, 2026)."""
    if not d: return ""
    if LANG == "es":
        m = MON_ES[d.month - 1] if kind in ("short", "md") else MONL_ES[d.month - 1]
        core = f"{d.day} {m}" if kind in ("short", "md") else f"{d.day} de {m}"
        if kind == "md": return core
        core += f" {d.year}" if kind == "short" else f" de {d.year}"
        return (WKL_ES[d.weekday()] + ", " + core) if kind == "full" else core
    if LANG == "zh":
        core = f"{d.month}月{d.day}日"
        if kind == "md": return core
        core = f"{d.year}年" + core
        return core + f" 星期{WK_ZH[d.weekday()]}" if kind == "full" else core
    fmt = {"short": "%b %-d, %Y", "long": "%B %-d, %Y", "md": "%b %-d", "full": "%A, %B %-d, %Y"}[kind]
    return d.strftime(fmt)

def ltime(d):
    if LANG == "zh":
        return ("上午" if d.hour < 12 else "下午") + f"{(d.hour - 1) % 12 + 1}:{d.minute:02d}"
    s = d.strftime("%-I:%M %p").replace(":00", "").lower()
    return s.replace("am", "a. m.").replace("pm", "p. m.") if LANG == "es" else s

def fdate(s, fmt="%b %-d, %Y"):
    try: d = datetime.date.fromisoformat(s[:10])
    except Exception: return s or ""
    return ldate(d, {"%b %-d, %Y": "short", "%B %-d, %Y": "long", "%b %-d": "md", "%A, %B %-d, %Y": "full"}.get(fmt, "short"))

def initials(n):
    return "".join(w[0] for w in n.split()[:2]).upper()

def plaque(rows, cls="facts"):
    items = "".join(f"<div><dt>{E(k)}</dt><dd>{v}</dd></div>" for k, v in rows if v)
    return f'<dl class="{cls}">{items}</dl>'

STATUS = {"open": "Open", "few": "Few spots", "waitlist": "Waitlist", "closed": "Closed", "opens": "Opens soon",
          "inquire": "Ask for a time", "tba": "Dates to come", "assess": "Free assessment first",
          "confirm": "Dates to confirm", "past": "Ended"}

def sec_past(sec):
    """F23: a section whose end date is before the build day (Boston) has finished; it no longer counts as open."""
    try: return datetime.date.fromisoformat(str(sec.get("end") or "")[:10]) < TODAY
    except Exception: return False

def sec_live_open(sec):
    """F01: a section counts as having spots only when its dates are confirmed and cmcb.org reported it open or few."""
    return sec.get("status", "open") in ("open", "few") and not sec_past(sec) and sec_dates(sec)[1]

def pstatus(p):
    secs = p.get("sections") or []
    if secs and all(sec_past(x) for x in secs): return "tba"
    secs = [x for x in secs if not sec_past(x)]
    if not secs: return "assess" if p.get("format") == "therapy" else "inquire" if p.get("format") in ("private", "semi-private") else "tba"
    st = [s.get("status", "open") for s in secs]
    for k in ("open", "few", "waitlist", "opens", "closed"):
        if k in st: return k
    return "open"

def pill(s):
    return f'<span class="pill {E(s)}">{t(STATUS.get(s, s))}</span>'

# ---------- layout ----------
def js(o):
    return json.dumps(o).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")

NEWSLETTER_URL = "https://cmcb.org/sign-up-for-updates/"  # CMCB's real Constant Contact sign-up page
ACAD_CAL_URL = "https://cmcb.org/wp-content/uploads/2026/08/26-27-Academic-Calendar.pdf"
CLOSINGS_URL = "https://cmcb.org/calendar/category/holidays-closings/"  # CMCB's live Holidays/Closings calendar (verified 2026-12-11)

def closings_json():
    out = []
    for e in EVENTS.get("events", []):
        if e.get("category") == "closing":
            out.append({"t": e.get("title", ""), "s": e.get("start", ""), "e": e.get("end", "")})
    return js(out)

def lang_links(cur):
    """The same page in the other languages."""
    return "".join(f'<a href="{rel(cur, cur, lang=k)}" lang="{v[1]}" hreflang="{v[1]}" data-lang-link>{v[0]}</a>' for k, v in LANGS.items() if k != LANG)

def alternates(cur):
    return "".join(f'<link rel="alternate" hreflang="{v[1]}" href="{rel(cur, cur, lang=k)}">' for k, v in LANGS.items())

def layout(cur, title, body, desc="", section=None, lang=None):
    r = lambda t: rel(t, cur)
    if cur == "/register/": section = None  # F55: on Register itself the Register door is the current item, not Learn
    nav = "".join(f'<li><a href="{r(u)}"' + (' aria-current="page"' if cur == u else ' class="here"' if section == u else "") + f">{t(n)}</a></li>" for n, u in NAV)
    give_cur = ' aria-current="page"' if cur == "/give/" else ""
    reg_cur = ' aria-current="page"' if cur == "/register/" else ""
    nav += f'<li class="nav-give"><a href="{r("/give/")}"{give_cur}>{t("Give")}</a></li>'

    soc = "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in SITE["social"])
    year = TODAY.year
    return f"""<!DOCTYPE html>
<html lang="{LANGS[LANG][1]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(t(title))} | Community Music Center of Boston</title>
<meta name="description" content="{E(desc or t('Community Music Center of Boston: music lessons, classes, ensembles and music therapy for every age, in Boston since 1910.'))}">
{alternates(cur)}
<link rel="preload" href="{r('assets/fonts/archivo-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r('assets/site.css')}">{CJK_FONT if LANG == "zh" else ""}
<link rel="icon" href="{r('assets/img/cmcb-mark.svg')}" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="concept"><span class="c-long">{E(tf("Unofficial redesign concept. Not affiliated with or published by CMCB. Facts are from cmcb.org as of {date}.", date=ldate(CONTENT_DATE)))}</span><span class="c-short">{E(t("Unofficial concept. Not affiliated with CMCB."))}</span> <a href="{r('cmcb-redesign-design-decisions.pdf')}">{t("Why it looks like this (PDF)")}</a></div>
<div class="alert" id="closing" role="status" hidden><div class="wrap"><strong>Closed:</strong><span id="closing-text"></span> <a href="{r('/families/calendar/')}" style="color:#fff">School calendar</a></div></div>
<div class="utility"><nav class="wrap" aria-label="Utility">
<a href="{r('/families/')}">Current families</a><span class="langs" aria-label="{E(t('Language'))}">{lang_links(cur)}</span><a href="{r('/about/contact/')}">Contact</a><a href="{r('/search/')}">Search</a><a class="tel" href="tel:+16174827494">{SITE['phone']}</a>
</nav></div>
<header class="masthead"><div class="wrap">
<a class="brand" href="{r('/')}"><img src="{r('assets/img/cmcb-logo-black.svg')}" alt="Community Music Center of Boston home" width="353" height="71"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav aria-label="Main" style="display:contents"><ul class="nav" id="nav">{nav}</ul></nav>
<div class="acts"><a class="btn" href="{r('/give/')}"{give_cur}>Give</a><a class="door" href="{r('/register/')}"{reg_cur}>Register</a></div>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="grid">
<div><h2>Community Music Center of Boston</h2>
<p class="addr">{SITE['address']}<br>In Boston's South End, near Back Bay station<br>Phone <a href="tel:+16174827494">{SITE['phone']}</a><br><a href="mailto:{SITE['registration']}">{SITE['registration']}</a></p>
<p><a class="door" href="{NEWSLETTER_URL}" rel="noopener">Get the newsletter</a></p><p class="ext-note">{t("Sign-up opens on cmcb.org.")}</p></div>
<div><h2>Learn</h2><ul><li><a href="{r('/learn/')}">Find a class</a></li><li><a href="{r('/register/')}">{t("How to register")}</a></li><li><a href="{r('/register/tuition/')}">Tuition</a></li><li><a href="{r('/register/financial-aid/')}">Financial aid</a></li><li><a href="{r('/families/')}">Current families</a></li><li><a href="{r('/music-therapy/')}">Music therapy</a></li></ul></div>
<div><h2>About</h2><ul><li><a href="{r('/about/')}">About CMCB</a></li><li><a href="{r('/about/people/')}">People</a></li><li><a href="{r('/news/')}">News</a></li><li><a href="{r('/events/')}">Events</a></li><li><a href="{r('/about/careers/')}">Careers</a></li><li><a href="{r('/about/accessibility/')}">Accessibility</a></li></ul></div>
<div><h2>Support</h2><ul><li><a href="{r('/give/')}">Give</a></li><li><a href="{r('/give/monthly/')}">Give monthly</a></li><li><a href="{r('/give/volunteer/')}">Volunteer</a></li><li><a href="{r('/about/roxbury/')}">Roxbury campus</a></li></ul><h2 style="margin-top:18px">Follow</h2><ul>{soc}</ul></div>
</div>
<div class="small"><p>Accredited by the Accrediting Commission for Community and Precollegiate Arts Schools, an accredited institutional member of the National Association of Schools of Music, and a full member of the National Guild for Community Arts Education. A 501(c)(3) nonprofit.</p>
<p>© {year} Community Music Center of Boston · <a href="{r('/privacy/')}">Privacy</a> · <a href="{r('/about/accessibility/')}">Accessibility</a></p></div>
</div></footer>
<script>window.CMCB_CLOSINGS={closings_json()};window.CMCB_T={js(JS_T())};</script>
<script src="{r('assets/site.js')}" defer></script>
</body>
</html>"""

CJK_FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700;900&amp;display=swap">')

JS_STRINGS = [
    'People',
    'News',
    'Events',
    'Couldn’t copy. Select your answers above and copy them instead.',
    'Show {n} programs',
    'This event has already happened.',
    'Ended',
    'Dates to come',
    'This session has ended. Ask Student Services when the next one starts.',
    'Check current availability in ASAP',
    'Copied: {x}',
    'Could not copy. The session is: {x}',
    'Using exact age {n}',
    'Ask about a time on {day}',
    'Show 1 program',
    'Remove filter: {f}',
    'Show only',
    'All results',
    'Classes',
    'Pages',
    'Copied. Paste your answers into the real form or an email.',
    "Couldn't copy. Select your answers above and copy them instead.",
    'Enter a whole number of years from 0 to 120, like 7. For a baby under 1, enter 0.',
    'Age filter on: {n}. The age group is set aside.',
    'Age filter removed.',
    'Matches your search: {x}',
    'Only age {n} in this group',
    'Copied. Paste it into a note or message and fill it in.',
    'Couldn’t copy. Select the list and copy it instead.',
    'Back to filtered results',
    'Showing {shown} of {n} results. Add a word to narrow them.',
    'No results for “{q}”.',
    '{n} people in {group}',
    '{n} people',
    'View 1 result',
    'Enter an age from 0 to 120.',
    'View {n} results',
    'A filter in this link could not be used (“{v}”), so it was left out.',
    'Age {n}',
    'Times that match your search',
    'Other times and locations',
"Already happened", "On now", "Today", "Next 7 days", "No results. Try a shorter word, or call 617-482-7494.",
              "Back to your results", "Please fill this in.", "1 answer needs fixing. The message under it says how.", "{n} answers need fixing. The message under each says how.", "Nobody in {group} matches “{q}”.", "Nobody matches “{q}”.",
              "That email doesn’t look complete. Check for an @ and a dot.", "{n} programs", "1 program", "{n} results", "1 result",
              "No upcoming events in this category.", "Show all upcoming events", "Remove “{f}”"]

def JS_T():
    return {k: T[k] for k in JS_STRINGS if k in T}

def facade(cur, title, lede="", crumbs=None, extra="", cls=""):
    cr = ""
    if crumbs:
        cr = '<ol class="crumbs">' + "".join(f'<li><a href="{rel(u, cur)}">{E(n)}</a></li>' for n, u in crumbs) + f'<li class="cur"><span aria-current="page">{E(title)}</span></li></ol>'
    ld = f'<p class="lede">{lede}</p>' if lede else ""
    return f'<section class="facade {cls}"><div class="wrap"><nav aria-label="Breadcrumb">{cr}</nav><h1>{E(title)}</h1>{ld}{extra}</div></section>'

LEARN_UP = "../" if CLEAN_URLS else "../index.html"

def translate_html(doc):
    """Swap every whole text node and label attribute that is a known UI string for its translation."""
    if not T: return doc
    def node(m):
        raw = m.group(1); s = html.unescape(raw); core = s.strip()
        if core not in T: return m.group(0)
        lead, trail = s[:len(s) - len(s.lstrip())], s[len(s.rstrip()):]
        return ">" + E(lead + T[core] + trail, quote=False) + "<"
    # scripts and the English half of names like 音乐治疗（<span lang="en">Music Therapy</span>） stay as they are
    parts = re.split(r'(<script\b.*?</script>|<span lang="en">[^<]*</span>|<!--keep-->.*?<!--/keep-->)', doc, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<]+)<", node, ">" + parts[i] + "<")[1:-1] if parts[i] else parts[i]
        parts[i] = re.sub(r'\b(aria-label|placeholder|alt|title)="([^"]+)"',
                          lambda m: f'{m.group(1)}="{E(T.get(html.unescape(m.group(2)), html.unescape(m.group(2))))}"', parts[i])
    return re.sub(r"<!--/?keep-->", "", "".join(parts))

PHONE_RE = re.compile(r"617-482-7494(?:,? (?:ext\.?|ext|extensión|分机|转)\s?(\d+))?|[\w.+-]+@cmcb\.org")
def linkify(doc):
    """Make plain-text CMCB phone numbers and emails tappable (tel:/mailto:), outside links, buttons, scripts and the head."""
    out, skip = [], 0
    for part in re.split(r"""(<(?:[^>"']|"[^"]*"|'[^']*')*>)""", doc):
        if part.startswith("<"):
            m = re.match(r"</?(a|button|script|style|head|title|option|textarea|label)\b", part, re.I)
            if m: skip += -1 if part.startswith("</") else 1
            out.append(part)
        elif skip > 0 or not part.strip():
            out.append(part)
        else:
            def sub(m):
                x = m.group(0)
                if "@" in x: return f'<a href="mailto:{x}">{x}</a>'
                return f'<a href="tel:+16174827494' + (f',{m.group(1)}' if m.group(1) else "") + f'">{x}</a>'
            out.append(PHONE_RE.sub(sub, part))
    return "".join(out)

def outline(doc):
    """No skipped heading levels inside <main>: a heading may go at most one level deeper than the one before it."""
    a, b = doc.find("<main"), doc.find("</main>")
    if a < 0 or b < 0: return doc
    prev, stack = 0, []
    def fix(m):
        nonlocal prev
        close, lv = m.group(1), int(m.group(2))
        if close:
            return f"</h{stack.pop() if stack else lv}"
        new = min(lv, prev + 1) if prev else lv
        prev = new; stack.append(new)
        return f"<h{new}"
    def walk(m):
        return m.group(0) if m.group(3) else fix(m)
    # script and style bodies pass through untouched
    return doc[:a] + re.sub(r"<(/?)h([1-6])(?=[\s>])|(<(script|style)\b.*?</\4>)", walk, doc[a:b], flags=re.S | re.I) + doc[b:]

def write(cur, doc):
    full = PFX + cur if PFX else cur
    p = DIST / full.strip("/") / "index.html" if full.strip("/") else DIST / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    doc = re.sub(r'="([^"]*)"', lambda m: '="' + m.group(1).replace(MARK, "") + '"', doc) if MARK in doc else doc
    doc = linkify(outline(translate_html(doc.replace(MARK, UNK))))
    p.write_text(doc, encoding="utf-8")
    BUILT.append(full)

BUILT = []

# ---------- data derived ----------
AGES = [("0-3", "Babies & toddlers (0–3)", 0, 3), ("4-6", "Young children (4–6)", 4, 6), ("7-12", "Kids (7–12)", 7, 12),
        ("13-18", "Teens (13–18)", 13, 18), ("adult", "Adults (18+)", 18, 120)]
FORMATS = {"private": "Private lessons", "semi-private": "Semi-private lessons", "group-class": "Group classes",
           "ensemble": "Ensembles", "seminar": "Seminars", "therapy": "Music therapy", "partner": "Partner programs"}

SEASONS = {"Spring": ("Primavera", "春季"), "Summer": ("Verano", "夏季"), "Fall": ("Otoño", "秋季"), "Winter": ("Invierno", "冬季"),
           "Full year": ("Año completo", "全年"), "Year-long": ("Todo el año", "全年")}

def lterm(s):
    """'Spring 2027' -> 'Primavera 2027' / '2027春季'."""
    if LANG == "en" or not s: return s
    def sub(m):
        es, zh = SEASONS[m.group(1)]
        return f"{es} {m.group(2)}".strip() if LANG == "es" else f"{m.group(2)}{zh}".strip()
    return re.sub(r"\b(" + "|".join(SEASONS) + r")\s*(\d{4})?", sub, s)

def lday(s):
    """'Saturdays 10:00 am' -> day words translated, times kept."""
    if LANG == "en" or not s: return s
    return re.sub(r"\b(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)days?\b", lambda m: t(m.group(1) + "day"), s)

def lclock(s):
    """'4:30–5:15 pm' -> '下午 4:30–5:15' (zh) or '4:30–5:15 p. m.' (es)."""
    m = re.fullmatch(r"(.*?)\s*(am|pm)", s or "")
    if LANG == "en" or not m: return s
    if LANG == "zh": return ("上午" if m.group(2) == "am" else "下午") + m.group(1)
    return m.group(1) + (" a. m." if m.group(2) == "am" else " p. m.")

def lcap(s):
    return t(s.capitalize()) if LANG != "en" else s.capitalize()

def age_keys(p):
    a = p.get("ages") or {}
    lo = a.get("min") if isinstance(a.get("min"), int) else 0
    hi = a.get("max") if isinstance(a.get("max"), int) else 120
    return [k for k, _, mn, mx in AGES if lo <= mx and hi >= mn]

def instruments():
    s = {}
    for p in PROGRAMS:
        for i in p.get("instruments") or []:
            s.setdefault(i.lower(), []).append(p)
    return dict(sorted(s.items()))

FAMILIES = [("Keyboard", ["piano", "keyboard"]), ("Voice", ["voice"]), ("Strings", ["violin", "viola", "cello", "bass", "guitar", "ukulele", "harp"]),
            ("Woodwinds", ["flute", "clarinet", "saxophone", "oboe", "bassoon", "woodwinds"]), ("Brass", ["trumpet", "trombone", "horns", "brass"]),
            ("Drums and percussion", ["drums", "percussion"]), ("Writing and theory", ["songwriting", "composition", "music production", "music theory"]),
            ("Music therapy", ["music therapy"])]

def inst_options():
    have = instruments(); used = set(); out = ""
    for fam, keys in FAMILIES:
        ks = [k for k in keys if k in have]; used |= set(ks)
        allf = f'<option value="fam-{loc_key(fam)}" data-keys="{E("|".join(ks))}">{E(tf("{x}: all", x=t(fam)))}</option>' if len(ks) > 1 else ""
        if ks: out += f'<optgroup label="{E(t(fam))}">' + allf + "".join(f'<option value="{E(k)}">{E(lcap(k))}</option>' for k in ks) + "</optgroup>"
    rest = [k for k in have if k not in used]
    if rest: out += f'<optgroup label="{E(t("Other"))}">' + "".join(f'<option value="{E(k)}">{E(lcap(k))}</option>' for k in rest) + "</optgroup>"
    return out

FORMAT_ORDER = ["private", "group-class", "ensemble", "semi-private", "seminar", "therapy", "partner"]

def days(p):
    return sorted({(s.get("day") or "").split()[0] for s in p.get("sections") or [] if s.get("day")})

REG_FEE = ("$50", "$65")  # yearly registration fee, one person / family: content/pages.json /register/tuition/

def plain(x):
    return str(x or "").replace(MARK, "")

def sec_locs(p):
    """Campuses named on the sections themselves, in order."""
    out = []
    for s in p.get("sections") or []:
        l = plain(s.get("location"))
        if l and l not in out: out.append(l)
    return out

def locs(p):
    return sec_locs(p) or ([plain(p.get("location"))] if plain(p.get("location")) else [])

def day_key(sec):
    """'tuesday' from 'Tuesdays 4:30', or '' while a section's day isn't set."""
    d = (sec.get("day") or "").split()
    return d[0].lower() if d else ""

def slots(p):
    """'day@campus' for each section, so a day and a campus filter must match the same section."""
    fb = plain(p.get("location"))
    return sorted({day_key(sec) + "@" + loc_key(plain(sec.get("location")) or fb)
                   for sec in p.get("sections") or [] if day_key(sec) and (plain(sec.get("location")) or fb)})

def sec_tokens(p):
    """'day@campus@open' for each section, so day, campus and 'with spots' are all tested against the same section."""
    fb = plain(p.get("location"))
    return sorted({day_key(sec) + "@" + loc_key(plain(sec.get("location")) or fb) + "@" + ("1" if sec_live_open(sec) else "0") + "@" + str(sec.get("end") or "")[:10]
                   for sec in p.get("sections") or []})

def loc_key(l):
    return re.sub(r"[^a-z0-9]+", "-", l.lower()).strip("-")

def where_text(p):
    """Plain text of where a program meets (sections may span campuses); keeps the source's 'uncertain' marker."""
    ls = sec_locs(p)
    if len(ls) > 1: return tf("{a} and {b}", a=t(ls[0]), b=", ".join(t(x) for x in ls[1:]))
    if ls: return t(ls[0])
    loc = p.get("location") or ""
    return t(plain(loc)) + (MARK if MARK in loc else "")

def en_bits(h):
    """On translated pages, tag the English part of names like '小提琴入门班（Beginning Violin）' with lang="en"."""
    if LANG == "en": return h
    return re.sub(r"([（(])([A-Za-z][A-Za-z0-9 &;#'’.,:/+\-–]*)([）)])", r'\1<span lang="en">\2</span>\3', h)

def program_row(p, cur):
    st = pstatus(p)
    a = p.get("eligibility") or (p.get("ages") or {}).get("label", "")
    pr = p.get("price") or {}
    d = ("、" if LANG == "zh" else ", ").join(t(x) for x in days(p)) or (t("Scheduled with your teacher") if p.get("format") in ("private", "semi-private", "therapy") else t("Days to be announced"))
    unit = re.split(r" ?[(（]|[;；]", pr.get("unit") or "")[0].strip()
    ghost = " ghost" if st in ("waitlist", "closed") else ""
    flex = "1" if p.get("format") in ("private", "semi-private", "therapy") and not days(p) else "0"
    data = f'data-age="{" ".join(age_keys(p))}" data-inst="{E("|".join(i.lower() for i in p.get("instruments") or []))}" data-format="{E(p.get("format",""))}" data-day="{E(" ".join(x.lower() for x in days(p)))}" data-flex="{flex}" data-loc="{E(" ".join(loc_key(x) for x in locs(p)))}" data-slots="{E(" ".join(slots(p)))}" data-open="{1 if any(sec_live_open(x) for x in p.get("sections") or []) else 0}" data-secs="{E(" ".join(sec_tokens(p)))}"'
    ag = p.get("ages") or {}
    # F04: no numeric minimum on record means eligibility is unknown (empty), not "every age"; an open top ("18+") is 120
    all_ages = re.fullmatch(r"all ages", (EN_PROG.get(p["slug"], p).get("ages") or {}).get("label", "").strip(), re.I)
    data += f' data-amin="{ag["min"] if isinstance(ag.get("min"), int) else 0 if all_ages else ""}" data-amax="{ag["max"] if isinstance(ag.get("max"), int) else 120}"'
    ends = [str(x.get("end") or "")[:10] for x in p.get("sections") or []]
    if ends and all(ends): data += f' data-ends="{max(ends)}"'
    return (f'<li class="row{ghost}" id="r-{E(p["slug"])}" {data}><h3><a href="{rel("/learn/" + p["slug"] + "/", cur)}">{en_bits(E(p["title"]))}</a></h3>'
            + (f'<p class="meta elig">{E(a)}</p>' if p.get("eligibility") else "")
            + f'<p class="meta">' + ("" if p.get("eligibility") else f'{E(a)} · ') + f'{E(t(FORMATS.get(p.get("format",""), "")))} · {E(d)} · {E(where_text(p))}</p>'
            + f'<div class="price"><b>{E(pr.get("amount",""))}</b><span class="note">{E(unit)}</span>{row_status(p, st)}</div></li>')

def row_status(p, st):
    """F7/F55: the pill carries its own 'reported' date; open classes whose dates aren't confirmed get their own state."""
    live = [x for x in p.get("sections") or [] if not sec_past(x)]
    if st in ("open", "few") and live and not any(sec_dates(x)[1] for x in live if x.get("status", "open") in ("open", "few")):
        return pill("confirm") + f'<small class="rep">{E(tf("Reported “{x}” {date}", x=t(STATUS[st]), date=ldate(CONTENT_DATE, "md")))}</small>'
    if st not in ("open", "few", "waitlist", "closed", "opens"): return pill(st)
    out = pill(st) + f'<small class="rep">{E(tf("Reported {date}", date=ldate(CONTENT_DATE, "md")))}</small>'
    if st == "closed": out += f'<small class="rep next">{t("Ask about the next intake")}</small>'
    return out

# ---------- pages ----------
def page_home():
    cur = "/"
    r = lambda t: rel(t, cur)
    inst = instruments()
    io = inst_options()
    ao = "".join(f'<option value="{k}">{E(t(l))}</option>' for k, l, *_ in AGES)
    dayo = "".join(f'<option value="{d.lower()}">{t(d)}</option>' for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    houses = [
        ("Lessons &amp; classes", "Private lessons in 20+ instruments, group classes and ensembles at our South End home.",
         [("Ages", "5 months to adult"), ("Lessons from", "$61"), ("Classes from", "$480 / semester"), ("Aid", "Every program")],
         "/learn/", "Find a class"),
        ("Music therapy", "Board-certified music therapists working toward goals like communication, movement and well-being.",
         [("Ages", "All ages"), ("First visit", "Free assessment"), ("Cost", "Reduced rates on request")],
         "/music-therapy/", t("Explore music therapy")),
        ("In schools &amp; neighborhoods", "Music in Boston Public Schools, charter and parochial schools, and community centers.",
         [("Schools and sites", "30+" + UNK), ("When", "In school, after school, summer"), ("Where", "Across Boston")],
         "/community/", "Partner with us"),
        ("Youth employment", "Paid jobs for teens: teaching assistants, event crew and more, with mentoring and college and career prep.",
         [("Who", "Teens"), ("Pay", "$18.20 an hour" + UNK), ("Includes", "Training, mentoring")],
         "/youth-employment/", "See jobs and how to apply"),
    ]
    hh = ""
    for i, (ht, d, rows, u, cta) in enumerate(houses):
        no = '<span class="no" aria-hidden="true">34</span>' if i == 0 else ""
        doc_ph = (f'<figure class="house-photo"><img src="{r("assets/img/program-beginning-violin.jpg")}" alt="{E(t("A young child draws a bow across a violin that a teacher holds out"))}" width="1400" height="1400" loading="lazy"><figcaption>{t("A first violin lesson, from CMCB’s Beginning Violin class")}</figcaption></figure>') if i == 0 else ""
        hh += (f'<article class="house h{i}" id="way-{u.strip("/")}"><div class="cap"></div><div class="dentil"></div><div class="in"><h3>{ht}</h3><a class="door" href="{r(u)}">{cta}</a><p>{d}</p>'  # F16: the door follows the heading in reading order (phones show it there; desktop moves it below the facts)
               f'<dl class="plaque">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"
               f'{doc_ph}{no}</div><div class="step"></div></article>')
    hh += (f'<article class="house h4 building" id="way-roxbury"><div class="unbuilt" aria-hidden="true">{SCAFFOLD}</div><div class="in"><h3>{t("Roxbury campus")}</h3><a class="door" href="{r("/about/roxbury/")}">{t("See the Roxbury plans")}</a>'
           f'<p>{t("A second CMCB home is being built in Nubian Square, Roxbury.")}</p>'
           f'<dl class="plaque"><div><dt>{t("Raised")}</dt><dd>$17 million+{UNK}</dd></div><div><dt>{t("Goal")}</dt><dd>$20 million{UNK}</dd></div>'
           f'<div class="meter-row"><dt class="sr">{t("Progress")}</dt><dd><span class="meter" role="img" aria-label="{t("Roughly 85% of the goal, per cmcb.org, December 2026")}"><i style="width:85%"></i></span><small class="approx">{t("About 85%, per cmcb.org Dec 2026")}</small></dd></div>'
           f'<div><dt>{t("Opens")}</dt><dd>{t("2027, planned")}{UNK}</dd></div></dl></div><div class="step"></div></article>')
    # phones: the five houses stack into a long scroll, so list them first as short jump links
    jump = (f'<nav class="house-jump" aria-label="{E(t("Ways into CMCB"))}"><ul>'
            + "".join(f'<li><a href="#way-{u.strip("/")}">{ht}</a></li>' for ht, d, rows, u, cta in houses)
            + f'<li><a href="#way-roxbury">{t("Roxbury campus")}</a></li></ul></nav>')
    upcoming = sorted([e for e in EVENTS.get("events", []) if not ev_over(e)], key=lambda e: e.get("start", ""))  # the browser hides ones that have finished and shows the next 6
    wins = "".join(event_window(e, cur).replace('<li class="win', '<li hidden class="win', 1) if i >= 6 else event_window(e, cur) for i, e in enumerate(upcoming)) + '<li class="empty"' + (" hidden" if upcoming else "") + '>' + t("No events are listed yet.") + ' <a href="' + r("/events/") + '">' + t("All events") + '</a></li>'
    stories = news_lead_first(NEWS)[:5]
    st = "".join(story_card(n, cur, lead=(i == 0)) for i, n in enumerate(stories))
    body = f"""
<section class="sky"><div class="wrap">
<h1>Music for every age, on every block in Boston</h1>
<p class="lede">Lessons, classes, ensembles and music therapy since 1910, at 34 Warren Avenue and in schools and neighborhoods across the city.</p>
<div class="stoop"><form action="{r('/learn/')}" method="get" role="search" aria-label="Find a class">
<span>I'm looking for</span>
<label><span class="sr">Age</span><select class="pick" name="age"><option value="">any age</option>{ao}</select></label>
<label><span class="sr">Instrument</span><select class="pick" name="instrument"><option value="">any instrument</option>{io}</select></label>
<label><span class="sr">Day</span><select class="pick" name="day"><option value="">any day</option>{dayo}</select></label>
<button class="door" type="submit">Show classes</button>
<p class="hint">Not sure where to start? Call Student Services at {SITE['phone']} ext 54, or <a href="{r('/register/financial-aid/')}">read about financial aid</a>.</p>
</form></div>
<p class="sky-quick"><span>{t("Current families")}</span> <a class="btn" href="{r('/families/calendar/')}">{t("School calendar and closings")}</a></p>
</div></section>
<section class="block" aria-labelledby="ways-h"><div class="wrap"><h2 class="sr" id="ways-h">Ways into CMCB</h2>{jump}<div class="houses">{hh}</div></div><div class="sidewalk" aria-hidden="true"></div></section>
<section class="band iron"><div class="wrap">
<div class="split ev-head" style="align-items:end"><div><h2 style="margin-top:0;color:#fff">Coming up at CMCB</h2><p>{t("Events happening today are marked “Today”, and their windows are lit. Each event shows its cost, or says when CMCB hasn’t listed one.")}</p><noscript><p class="note on-dark">{E(tf("Labels as of {date}.", date=ldate(TODAY)))}</p></noscript></div>
<p class="acts-row" style="justify-content:flex-end"><a class="door" href="{r('/events/')}">All events</a><a class="btn on-dark" href="{r('/families/calendar/')}">School calendar and closings</a><a class="btn on-dark" href="{r('/news/')}">News</a></p></div>
<ul class="windows" data-max="6">{wins}</ul>
</div></section>
<section class="band"><div class="wrap split">
<div><h2 style="margin-top:0">An ecosystem, not a single class</h2>
<p>A student who walks into CMCB can stay for life: early childhood classes, then lessons and ensembles, then Pathways for serious teens, a paid job in our Youth Employment Program, and adult bands later on. We are the largest outside provider of arts education to Boston Public Schools.</p>
<dl class="plaque wide"><div><dt>Founded</dt><dd>1910</dd></div><div><dt>{t("Students each week, all programs")}</dt><dd>2,500{UNK}</dd></div><div><dt>Schools and sites across Boston</dt><dd>30+{UNK}</dd></div><div><dt>Accredited by</dt><dd>NASM and ACCPAS</dd></div></dl></div>
<figure class="quote"><div><blockquote>“CMCB’s focus on the joy of music and not necessarily where one ends up with music is really important. Anyone can come here and enjoy music. I think so many music schools eliminate people and CMCB brings together.”</blockquote>
<figcaption><b>Catherine Infantino</b>, CMCB parent</figcaption></div></figure>
</div></section>
<section class="band ruled"><div class="wrap">
<div class="split" style="align-items:end"><h2 style="margin-top:0">News</h2><p style="text-align:right"><a class="btn" href="{r('/news/')}">All news</a></p></div>
<div class="stories">{st}</div></div></section>
"""
    write(cur, layout(cur, "Music lessons, classes and therapy in Boston", body))

CJK_RUN = re.compile(r"[\u3400-\u9fff\uf900-\ufaff][\u3000-\u303f\u3400-\u9fff\uf900-\ufaff\uff00-\uffef]*")
def keep_en(h):
    """An English-only block (article body, biography): Chinese lines CMCB wrote inside it are tagged as Chinese, and on a
    translated page the block is fenced so translate_html leaves its words alone (a "Questions?" stays English mid-article)."""
    h = re.sub(r">([^<]+)<", lambda m: ">" + CJK_RUN.sub(lambda c: f'<span lang="zh-Hans">{c.group(0)}</span>', m.group(1)) + "<", ">" + h + "<")[1:-1]
    return h if LANG == "en" else "<!--keep-->" + h + "<!--/keep-->"

def EN_ATTR():
    """Mark text that stays in English on a translated page, so screen readers pronounce it right."""
    return ' lang="en"' if LANG != "en" else ""

def EN_NOTE(msg="This page is only available in English."):
    return f'<p class="note">{t(msg)}</p>' if LANG != "en" else ""

def news_lead_first(items):
    """The lead story is an editorial choice: the record marked "lead": true in news.json, else the newest."""
    lead = next((n for n in items if n.get("lead")), items[0] if items else None)
    return ([lead] + [n for n in items if n is not lead]) if lead else []

def story_card(n, cur, lead=False, feat=False):
    img = f'<img src="{rel(n["image"], cur)}" alt="{E(n.get("image_alt",""))}" loading="lazy">' if n.get("image") else ""
    kind = t({"story": "Story", "announcement": "Announcement", "press": "In the press"}.get(n.get("type"), "Story"))
    if feat: kind = t({"announcement": "Featured announcement"}.get(n.get("type"), "Featured story"))
    bits = [f'<span class="type">{kind}</span>']
    if n.get("date"): bits.append(f'<time datetime="{E(n["date"])}">{fdate(n["date"])}</time>')
    if n.get("outlet"): bits.append(f'<span{EN_ATTR()}>{E(n["outlet"])}</span>')
    if LANG != "en" and (n.get("body_html") or not n.get("_loc_excerpt")): bits.append(t("In English"))
    la = lambda k: "" if n.get("_loc_" + k) else EN_ATTR()
    return (f'<article class="story{" lead" if lead else ""}{"" if img else " noimg"}">{img}'
            f'<h3{la("title")}><a href="{rel("/news/" + n["slug"] + "/", cur)}">{E(n["title"])}</a></h3><p class="meta">{"".join(f"<span>{x}</span>" for x in bits)}</p><p{la("excerpt")}>{E(n.get("excerpt",""))}</p></article>')

def event_window(e, cur):
    s = e.get("start", ""); en = e.get("end", "") or s
    try: d = datetime.datetime.fromisoformat(s)
    except Exception: d = None
    try: d2 = datetime.datetime.fromisoformat(en)
    except Exception: d2 = None
    mon = (MON_ES[d.month - 1] if LANG == "es" else f"{d.month}月" if LANG == "zh" else d.strftime("%b")) if d else ""
    day = d.strftime("%-d") if d else ""
    wk = (WK_ES[d.weekday()] if LANG == "es" else "周" + WK_ZH[d.weekday()] if LANG == "zh" else d.strftime("%a")) if d else ""
    if d and d.year != TODAY.year: wk = f"{wk} {d.year}" if LANG != "zh" else f"{d.year} {wk}"
    multi = d and d2 and d2.date() > d.date()
    tm = ((ldate(d.date(), "md") + " – " + ldate(d2.date(), "short")) if multi else t("All day")) if e.get("all_day") or not d else ltime(d)
    v = (e.get("venue") or {}).get("name", "")
    cls = "closing" if e.get("category") == "closing" else ""
    # baseline state as of the build day (Boston); site.js recomputes it live
    st = ""
    if d:
        dd = (d.date() - TODAY).days; last = (d2 or d).date()
        if (last < TODAY or ev_over(e)) and not (dd == 0 and cls): st = "past"
        elif dd <= 0 <= (last - TODAY).days: st = "lit"
        elif 0 < dd <= 7: st = "warm"
    label = {"past": t("Already happened"), "lit": t("Today"), "warm": t("Next 7 days")}.get(st, "")
    cls = " ".join(x for x in (cls, st) if x)
    when = f'<span class="sr">, {E(ldate(d.date(), "full"))}</span>' if d else ""  # the date is part of the link's name, so two same-titled events stay distinct
    return (f'<li class="win {cls}" data-start="{E(s)}" data-end="{E(en)}"{' data-allday="1"' if e.get("all_day") else ""}><div class="when"><span>{mon}</span><b>{day}</b><span>{wk}</span></div>'
            f'<div><h3><a href="{rel("/events/" + e["slug"] + "/", cur)}">{E(e["title"])}{when}</a></h3><p>{E(tm)}{" · " + E(t(v)) if v else ""}{" · " + E(e.get("cost","")) if e.get("cost") else ("" if e.get("category") in ("closing", "make-up-week") else " · " + t("Cost not listed"))}</p><p class="state">{label}</p></div></li>')

EN_TITLE = {p["slug"]: p["title"] for p in EN["programs"]}
EN_PROG = {p["slug"]: p for p in EN["programs"]}  # one order for every language

def page_learn():
    cur = "/learn/"
    pg = PAGES.get(cur, {})
    inst = instruments()
    fo_ = lambda p: FORMAT_ORDER.index(p.get("format")) if p.get("format") in FORMAT_ORDER else 9
    rows = "".join(program_row(p, cur) for p in sorted(PROGRAMS, key=lambda p: (pstatus(p) in ("waitlist", "closed"), not p.get("sections"), fo_(p), EN_TITLE.get(p["slug"], p["title"]))))
    ao = "".join(f'<option value="{k}">{E(t(l))}</option>' for k, l, *_ in AGES)
    io = inst_options()
    fo = "".join(f'<option value="{k}">{E(t(v))}</option>' for k, v in FORMATS.items() if any(p.get("format") == k for p in PROGRAMS))
    do = "".join(f'<option value="{d.lower()}">{t(d)}</option>' for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    lede = E(pg.get("lede", "Every class, lesson and ensemble in one list. Filter by age, instrument, format or day; your choices stay in the address bar, so you can share them."))
    groups = [("By type of instruction", [("Private lessons", "/learn/private-lessons/"), ("Group classes", "/learn/group-classes/"), ("Ensembles", "/learn/ensembles/")]),
              ("By stage of life", [("Early childhood", "/learn/early-childhood/"), ("Teens & Pathways", "/learn/teens/"), ("Adults", "/learn/adults/")]),
              ("By season", [("Summer", "/learn/summer/")])]
    sub = [x for _, g in groups for x in g]
    chips = (f'<nav class="guides" aria-label="{t("Program guides")}"><details class="gdisc"><summary>{E(tf("Browse program guides ({n})", n=len(sub)))}</summary><div class="ggroups">'
             + "".join(f'<div class="ggroup"><p class="ghead" id="gg{i}">{E(t(h))}</p><ul aria-labelledby="gg{i}">' + "".join(f'<li><a href="{rel(u, cur)}">{E(t(n))}</a></li>' for n, u in g) + "</ul></div>"
                       for i, (h, g) in enumerate(groups)) + "</div></details></nav>")
    lc = {}
    for p in PROGRAMS:
        for l in locs(p): lc[l] = lc.get(l, 0) + 1
    lo = "".join(f'<option value="{loc_key(l)}">{E(t(l))}</option>' for l in sorted(lc, key=lambda l: -lc[l]))
    body = facade(cur, "Find a class", lede, [("Home", "/")], extra=chips, cls="tool") + f"""
<div class="wrap finder">
<details class="fdisc" id="fdisc" open><summary><span>Filters <span class="fsum" id="fsum"></span></span></summary>
<form class="facets" id="facets" aria-label="Filter classes">
<fieldset><legend><label for="f-age">Age</label></legend><select id="f-age" name="age" aria-describedby="age-hint"><option value="">Any age</option>{ao}</select>
<label class="years" for="f-years">{t("Or exact age")}</label><input id="f-years" name="years" type="number" inputmode="numeric" min="0" max="120" step="1" aria-describedby="age-hint">
<p class="hint" id="age-hint">{t("An exact age, in whole years, replaces the age group and shows only classes that accept it. For a baby under 1, enter 0.")}</p><p class="sr" id="age-live" role="status"></p></fieldset>
<fieldset><legend><label for="f-inst">Instrument or subject</label></legend><select id="f-inst" name="instrument"><option value="">Any instrument or subject</option>{io}</select></fieldset>
<fieldset><legend><label for="f-format">Format</label></legend><select id="f-format" name="format"><option value="">Any format</option>{fo}</select></fieldset>
<fieldset><legend><label for="f-day">Day</label></legend><select id="f-day" name="day"><option value="">Any day</option>{do}</select></fieldset>
<fieldset><legend><label for="f-loc">{t("Location")}</label></legend><select id="f-loc" name="location"><option value="">{t("Any location")}</option>{lo}</select></fieldset>
<label class="check"><input type="checkbox" name="open" value="1" id="f-open" data-short="{E(t("Dates set, with spots"))}" aria-describedby="open-hint"> {t("Only show classes with set dates and spots")}</label>
<p class="hint" id="open-hint">{E(tf("Counts sessions whose dates are confirmed and that cmcb.org listed as open or with few spots on {date}. ASAP Connected shows what is open now.", date=ldate(CONTENT_DATE)))}</p>
<button class="btn" type="reset" id="f-reset">Clear filters</button>
<div class="fview-bar"><button class="door fview" type="button" id="fview" hidden>{E(tf("Show {n} programs", n=len(PROGRAMS)))}</button></div>
</form></details>
<section aria-labelledby="res-h"><h2 class="sr" id="res-h">{t("Classes and lessons")}</h2><div class="countbar"><p class="count" id="count" aria-live="polite">{E(tf("{n} programs", n=len(PROGRAMS)))}</p>
<div class="achips" id="achips" hidden></div></div>
<p class="note badq" id="badq" role="status" hidden></p>
<noscript><p class="note nojs">{E(t("The filters need JavaScript, so every program is listed below. You can also browse the program guides above, or call Student Services at 617-482-7494 ext 54."))}</p></noscript>
<p class="note aidline">{E(tf("Prices are tuition, plus a {a} yearly registration fee.", a=REG_FEE[0]))} <a href="{rel('/register/financial-aid/', cur)}">{t("Financial aid is available for every program: how to apply")}</a></p>
<ul class="results" id="results" data-asof="{CONTENT_DATE.isoformat()}">{rows}<li class="flexhead" id="askhead" hidden><h3>{t("Ask about eligibility")}</h3><p class="note">{t("These programs don’t list an exact age range. Student Services can tell you whether this age can join.")}</p></li><li class="flexhead" id="flexhead" hidden><h3>{t("Ask about your preferred day")}</h3><p class="note">{t("Private lessons and music therapy are arranged individually, so this day is not confirmed. Student Services will tell you which days a teacher has open.")}</p></li></ul>
<button type="button" class="fjump" id="fjump" hidden>{t("Edit filters")} <span class="fjsum" id="fjsum"></span></button>
<div class="empty" id="none" hidden><h3 style="margin-top:0">Nothing matches all of that</h3><p class="acts-row" id="unfilter"></p><p>Or ask Student Services: {SITE['phone']} ext 54, <a href="mailto:{SITE['registration']}">{SITE['registration']}</a>. Private lessons can be scheduled around almost any week.</p></div>
<details class="fnotes"><summary>{t("About prices, spots and private lessons")}</summary>
<p class="note asof" id="asof">{E(tf("Open, Few spots and Waitlist are as reported on cmcb.org on {date}. ASAP Connected shows what is open now.", date=ldate(CONTENT_DATE)))}</p>
<p class="note feeline">{E(tf("Prices shown are tuition. Every student also pays a {a} yearly registration fee ({b} per family).", a=REG_FEE[0], b=REG_FEE[1]))} <a href="{rel('/register/tuition/', cur)}">{t("All fees")}</a></p>
<p class="note privline">{t("Scheduled classes come first. Private lessons are arranged with a teacher:")} <a href="{rel('/learn/private-lessons/', cur)}">{t("how private lessons work")}</a></p></details>
</section></div>"""
    write(cur, layout(cur, "Find a class", body, section="/learn/"))
    write("/learn/find/", f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Find a class</title><meta http-equiv="refresh" content="0; url={LEARN_UP}"><script>location.replace("{LEARN_UP}"+location.search)</script></head><body><a href="{LEARN_UP}">Find a class</a></body></html>')

def inq_note():
    """On translated pages: the inquiry form is in English, and who helps."""
    return (f'<p class="note handoff inq-lang">{t("The New Student Inquiry Form is in English.")} {tf("For help filling it in, call Student Services at {phone} ext 54.", phone=f'<a href="{STAFF_TEL}" class="nw">{SITE["phone"]}</a>')}</p>') if LANG != "en" else ""

def handoff_lang():
    """F8: on translated pages the English-screens notice and the help line come BEFORE the Register buttons."""
    return (f'<p class="note handoff lang-first">{t("ASAP’s screens are in English.")} {tf("Need help? Student Services: {phone} ext 54.", phone=SITE["phone"])}</p>') if LANG != "en" else ""

def handoff_note():
    return (f'<p class="note handoff">{t("Register opens ASAP Connected, the system CMCB uses for sign-up and payment. Sign in or create a family account and check the class in your cart. At checkout, choose Please Bill Me Later: you pay afterwards in ASAP, under My Billing Info. A window confirms your registration.")}'
            + (f' {tf("Need help? Student Services: {phone} ext 54.", phone=SITE["phone"])}' if LANG == "en" else "") + '</p>')

def sec_dates(sec):
    """(text, confirmed). A start date the source marks uncertain, or whose weekday contradicts the class day, is shown as to be confirmed."""
    st, en = sec.get("start") or "", sec.get("end") or ""
    if not (st and en): return t("Dates to be confirmed"), False
    def off(key, val):
        if key in sec.get("_unk", ()): return True
        try: return bool(sec.get("day")) and not sec["day"].startswith(datetime.date.fromisoformat(val[:10]).strftime("%A"))
        except Exception: return True
    bs, be = off("start", st), off("end", en)
    if bs and be: return t("Dates to be confirmed"), False
    if bs: return tf("Start date to be confirmed; ends {date}", date=fdate(en, "%b %-d")), False
    if be: return tf("Starts {date}; end date to be confirmed", date=fdate(st, "%b %-d")), False
    return fdate(st, "%b %-d") + "–" + fdate(en, "%b %-d"), True

def teacher_link(name, cur):
    """A section's teacher, linked to their profile when we have one."""
    x = next((x for x in PEOPLE if plain(name) and x.get("name") == plain(name)), None)
    return f'<a href="{rel("/about/people/" + x["slug"] + "/", cur)}">{E(name)}</a>' if x else E(name)

def rental_price():
    """Instrument rental amounts, read from the fee table on the tuition page (content/pages.json)."""
    for sec in EN["pages"].get("/register/tuition/", {}).get("sections") or []:
        m = re.search(r"Instrument rental</td><td>([^<]*)</td>", sec.get("body_html", ""))
        if m:
            a = re.findall(r"\$\d+(?:\.\d+)?", m.group(1))
            if len(a) == 2: return a
    return None

def rental_bit(cur):
    rp = rental_price()
    txt = tf("Rental: {a} a semester or {b} a year (not covered by aid).", a=rp[0], b=rp[1]) if rp else t("Rental prices")
    return f' {E(txt) if rp else ""} <a href="{rel("/register/tuition/", cur)}#fee-rental">{t("Rental prices") if not rp else t("See the fee table")}</a>'

def ROX_ADDR(cur):
    """The Roxbury campus address and opening, as CMCB's 2026-27 Student & Family Handbook gives them."""
    return f'<br><small>2164 Washington St · {t("opens January 2027")} · <a href="{rel("/about/roxbury/", cur)}">{t("About the campus")}</a></small>'

def SE_ACCESS(cur):
    """F45: the South End's accessible entrance is not the front door; link the directions beside the campus."""
    return f'<br><small><a href="{rel("/about/accessibility/", cur)}#s0">{t("Accessible entrance: 537 Tremont St")}</a></small>'

STAFF_TEL = "tel:+16174827494,54"  # F9: one extension-aware Student Services number everywhere

def section_card(p, sec, cur, shared=False):
    st = sec.get("status", "open")
    unsure = "status" in sec.get("_unk", ())
    dates, dok = sec_dates(sec)
    url = sec.get("register_url") or SITE["asap"]
    course = t(sec["course"]) if sec.get("course") else p["title"]
    loc = sec.get("location") or p.get("location") or ""
    when = " ".join(x for x in [lday(sec.get("day", "")), lclock(sec.get("time", ""))] if x)
    label = " · ".join(x for x in [course, lterm(sec.get("term", "")), when, t(plain(loc))] if x)
    notes, pre = [], []
    nodates = not dok and not (sec.get("start") and sec.get("end"))
    if not dok:
        # F1: until the dates are confirmed, asking comes first and the warning sits right above the actions
        pre.append(t("Confirm dates before registering.") + " " + (tf("Dates aren’t posted yet. Ask Student Services: {phone} ext 54.", phone=SITE["phone"]) if nodates
                   else tf("The start date on cmcb.org doesn’t match the class day. Ask Student Services: {phone} ext 54.", phone=SITE["phone"])))
    past = sec_past(sec)
    if past:
        # F23: a finished session can't be joined; say so instead of offering Register
        btn = ""
        notes.append(t("This session has ended. Ask Student Services when the next one starts."))
    elif st == "closed":
        btn = f'<a class="btn" href="{SITE["inquiry"]}" rel="noopener">{t("Ask about joining")}<span class="sr"> · {E(label)}</span></a>'
        notes.append(t("Ask Student Services whether there is room, or when the next group starts."))
    else:
        act = t("Join the waitlist") if st == "waitlist" else tf("Open {x} in ASAP", x=course) if shared else t("Register")
        if shared:
            # the link opens the course, not this time: name the time and campus to pick right before the button
            pre.append(tf("In ASAP, choose {when}, {where}.", when=when, where=t(plain(loc))) if plain(loc) else tf("In ASAP, choose {when}.", when=when))
        btn = f'<a class="door" href="{E(url)}" rel="noopener">{act}<span class="sr"> · {E(label)}</span></a>'
        if shared and dok:
            btn = (f'<p class="acts-row copyrow">{btn}<button type="button" class="btn copysec" data-copy="{E(label)}">{t("Copy session details")}<span class="sr"> · {E(label)}</span></button></p>'
                   f'<p class="note copied" role="status"></p>')
        if not dok:
            # F2: no Register button until the dates are confirmed; ASAP is offered only as a place to check them
            # F22 (round 5): the email names the course, term and time so nobody has to retype them; still editable before sending
            # the email goes to CMCB staff, so it is written in English on every language's page (the family can add their own words)
            en_course = sec.get("course") or EN_TITLE.get(p["slug"], p["title"])
            en_label = " · ".join(x for x in [en_course, sec.get("term", ""), " ".join(x for x in [sec.get("day", ""), sec.get("time", "")] if x), plain(loc)] if x)
            subj = f"Dates for {en_course}" + (f" · {sec['term']}" if sec.get("term") else "")
            mbody = f"Hello, I would like to know the confirmed dates for {en_label}.\r\n\r\nStudent name:\r\nPhone:\r\n"
            mhref = f'mailto:{SITE["registration"]}?subject={urlq(subj, safe="")}&body={urlq(mbody, safe="")}'
            btn = (f'<p class="acts-row"><a class="door" href="{E(mhref)}">{t("Ask Student Services about dates")}<span class="sr"> · {E(label)}</span></a></p>'
                   f'<p class="snote chk"><a href="{E(url)}" rel="noopener">{t("Check current dates in ASAP")}<span class="sr"> · {E(label)}</span></a></p>')
    status = (pill("past") + f' <small class="unsure">{E(tf("Ended {date}", date=fdate(sec.get("end", ""), "%b %-d")))}</small>') if past else (
        pill("confirm") + f' <small class="unsure">{E(tf("Reported “{x}” {date}", x=t(STATUS[st]), date=ldate(CONTENT_DATE, "md")))}</small>') if not dok and st in ("open", "few") else pill(st) + (f' <small class="unsure">{E(tf("Listed as “{x}” on cmcb.org, not confirmed", x=t(STATUS.get(st, st))))}</small>' if unsure else f' <small class="unsure">{E(t("As reported on cmcb.org"))}</small>')
    where = E(t(plain(loc))) + (MARK if MARK in str(loc) else "")
    if plain(loc) == "Roxbury": where += ROX_ADDR(cur)
    if plain(loc) == "South End": where += SE_ACCESS(cur)
    rows = plaque([("Term", E(lterm(sec.get("term", "")))), ("When", E(when)), ("Where", where),
                   ("Dates", E(dates)), ("Teacher", teacher_link(sec.get("instructor", ""), cur) if sec.get("instructor") else ""), ("Status", status)], cls="facts sec")
    dkey = day_key(sec)
    return (f'<li class="section" data-end="{E(str(sec.get("end") or "")[:10])}" data-day="{E(dkey)}" data-loc="{E(loc_key(plain(loc)))}" data-course="{E(sec.get("course") or "")}" data-open="{1 if sec_live_open(sec) else 0}"{(' data-req="' + E((p.get("course_notes") or {}).get(sec.get("course") or "", "")) + '"') if (p.get("course_notes") or {}).get(sec.get("course") or "") else ""}>{rows}'
            + "".join(f'<p class="note snote pre">{E(x)}</p>' for x in pre) + btn + "".join(f'<p class="note snote">{E(x)}</p>' for x in notes) + '</li>')

def jpeg_size(path):
    """(width, height) from a JPEG's frame header, or None."""
    try: b = Path(path).read_bytes()
    except OSError: return None
    i = 2
    while i + 9 < len(b) and b[0:2] == b"\xff\xd8":
        if b[i] != 0xFF: return None
        m, ln = b[i + 1], int.from_bytes(b[i + 2:i + 4], "big")
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + ln
    return None

def page_program(p):
    cur = f"/learn/{p['slug']}/"
    st = pstatus(p)
    pr = p.get("price") or {}
    secs = p.get("sections") or []
    where = E(where_text(p))
    if locs(p) == ["South End"]:
        where = f'<a href="{rel("/about/contact/", cur)}#s1">{where}</a><br><small>34 Warren Ave</small>' + SE_ACCESS(cur)
    elif locs(p) == ["Roxbury"]:
        where += ROX_ADDR(cur)
    unit = pr.get("unit") or ""
    m = re.match(r"\s*([^(（;；]*?)\s*(?:[(（](.*)[)）]|[;；]\s*(.*))?\s*$", unit)
    core, extra = (m.group(1), m.group(2) or m.group(3) or "") if m else (unit, "")
    price = E(pr.get("amount", "")) + (f'<br><small>{E(core)}</small>' if core else "")
    # F31: itemized rates, the yearly fee and the cost links sit in one full-width line under the facts
    cost = (f'<p class="costline">' + (f'{E(extra)}. ' if extra else "")
            + f'{E(tf("Plus a {a} yearly registration fee ({b} per family).", a=REG_FEE[0], b=REG_FEE[1]))}'
            f' <a href="{rel("/register/tuition/", cur)}">{t("Tuition")}</a> · <a href="{rel("/register/financial-aid/", cur)}">{t("Financial aid")}</a></p>')
    who = ("Eligibility", E(p["eligibility"])) if p.get("eligibility") else ("Ages", E((p.get("ages") or {}).get("label", "")))
    facts = plaque([who, ("Format", E(t(FORMATS.get(p.get("format", ""), "")))),
                    ("Where", where), ("Price", price)] + ([] if secs else [("Status", pill(st))])) + cost
    back = f'<a href="{rel("/learn/", cur)}" data-back-results>{t("Back to all classes")}</a>'
    if secs:
        urls = [x.get("register_url") or SITE["asap"] for x in secs]
        card = lambda x: section_card(p, x, cur, shared=urls.count(x.get("register_url") or SITE["asap"]) > 1)
        courses = []
        for x in secs:
            c = x.get("course") or ""
            if c not in courses: courses.append(c)
        cn = p.get("course_notes") or {}
        if len(courses) > 1:
            lists = "".join(f'<h3 class="sec-h">{en_bits(E(t(c)))}</h3>' + (f'<p class="note sec-pre">{E(cn[c])}</p>' if cn.get(c) else "")
                            + '<ul class="sections">' + "".join(card(x) for x in secs if (x.get("course") or "") == c) + "</ul>" for c in courses)
        else:
            lists = '<ul class="sections">' + "".join(card(x) for x in secs) + "</ul>"
        # F30: on wide screens the sessions sit on one side and the sign-up, fee and materials help on the other
        help_ = (handoff_note() if any(x.get("status", "open") != "closed" and not sec_past(x) for x in secs) else "")
        if p.get("materials"):
            help_ += (f'<p class="note bring"><strong>{t("What to bring:")}</strong> {E(p["materials"])}'
                      + (rental_bit(cur) if p.get("rental") else "") + "</p>")
        cta = (f'<h2 class="sr">{t("Choose a section")}</h2><div class="regarea" data-asof="{CONTENT_DATE.isoformat()}"><div class="reg-main"><p class="note sec-asof">{E(tf("Spots and status as listed on cmcb.org on {date}. ASAP Connected shows what is open now.", date=ldate(CONTENT_DATE)))}</p>'
               + (handoff_lang() if any(x.get("status", "open") != "closed" and not sec_past(x) for x in secs) else "")
               + lists + '</div>' + (f'<div class="reg-help">{help_}</div>' if help_ else "") + '</div>')
    elif p.get("format") == "therapy":
        cta = (inq_note() + f'<p class="acts-row"><a class="door" href="{SITE["inquiry"]}" rel="noopener">{t("Request a free assessment")}</a>'
               f'<a class="btn" href="{rel("/music-therapy/", cur)}">{t("About music therapy")}</a></p>'
               f'<p class="note handoff">{t("Use the New Student Inquiry Form; a music therapist will contact you about a free assessment.")} {tf("To check that your request arrived, call Student Services at {phone} ext 54.", phone=f'<a href="{STAFF_TEL}" class="nw">{SITE["phone"]}</a>')}</p>')
    elif st == "inquire":
        cta = (inq_note() + f'<p class="acts-row"><a class="door" href="{SITE["inquiry"]}" rel="noopener">{t("Ask for a lesson time")}</a>'
               f'<a class="btn" href="{rel("/register/financial-aid/", cur)}">{t("Financial aid")}</a></p>'
               f'<p class="note handoff">{t("The New Student Inquiry Form goes to Student Services, who match you with a teacher and a time, then send you the ASAP sign-up link.")}</p>')
    elif (p.get("prerequisite") or {}).get("type") == "audition":
        cta = (inq_note() + f'<p class="acts-row"><a class="door" href="{SITE["inquiry"]}" rel="noopener">{t("Ask about placement")}</a>'
               f'<a class="btn" href="mailto:{SITE["registration"]}">{t("Already in a group? Email us")}</a></p>'
               f'<p class="note handoff">{t("New students send the New Student Inquiry Form. Student Services places you in a group after a short audition with a teacher.")}</p>')
    else:
        reg = p.get("register_url") or ""
        cta = ((handoff_lang() + f'<p class="acts-row"><a class="door" href="{E(reg)}" rel="noopener">{t("Register")}</a></p>' + handoff_note()) if reg else
               f'<p class="acts-row"><a class="door" href="{SITE["inquiry"]}" rel="noopener">{t("Ask about the next dates")}</a></p>')
    cta += (f'<p class="quickhelp">{back} · {t("Questions?")} <a href="{STAFF_TEL}">{SITE["phone"]} ext 54</a> · '
            f'<a href="mailto:{SITE["registration"]}">{SITE["registration"]}</a></p>')
    parts = []
    parts.append(clean(p.get("description_html", ""), cur))
    if p.get("expect"):
        parts.append(f"<h2>{t('What to expect')}</h2><ul>" + "".join(f"<li>{E(x)}</li>" for x in p["expect"]) + "</ul>")
    if p.get("image"):
        wh = jpeg_size(ROOT / p["image"])  # F49: reserve the space and load it only when it nears the screen
        parts.append(f'<img src="{rel(p["image"], cur)}" alt="{E(p.get("image_alt",""))}"' + (f' width="{wh[0]}" height="{wh[1]}"' if wh else "") + ' loading="lazy" decoding="async" style="margin:8px 0 24px">')
    pq = p.get("prerequisite") or {}
    if pq.get("text") or p.get("audition"):
        parts.append(f"<h2>{t('Before you join')}</h2>" + (f"<p>{E(pq.get('text',''))}</p>" if pq.get("text") else "") + (f"<p><strong>{t('Audition:')}</strong> {E(p['audition'])}</p>" if p.get("audition") else ""))
    if p.get("materials") and not secs:
        parts.append(f"<h2>{t('What to bring')}</h2><p>{E(p['materials'])}</p>")
    if p.get("performance"):
        parts.append(f"<h2>{t('Performances')}</h2><p>{E(p['performance'])}</p>")
    if pr.get("midyear") or pr.get("dropin"):
        parts.append(f"<h2>{t('Other ways to join')}</h2><ul>" + (f"<li>{E(tf('Join mid-year: {x}', x=pr['midyear']))}</li>" if pr.get("midyear") else "") + (f"<li>{E(tf('Drop in: {x}', x=pr['dropin']))}</li>" if pr.get("dropin") else "") + "</ul>")
    if p.get("faq"):
        parts.append(f"<h2>{t('Questions')}</h2>" + "".join(f"<details><summary><strong>{E(f.get('q',''))}</strong></summary><p>{E(f.get('a',''))}</p></details>" for f in p["faq"]))
    nxt = next((q for q in PROGRAMS if q["slug"] == p.get("next")), None)
    side = (f'<p class="back">{back}</p>'
            f'<h2 class="side-h">{t("Questions?")}</h2><p>{t("Student Services")}<br><a href="{STAFF_TEL}">{SITE["phone"]} ext 54</a><br><a href="mailto:{SITE["registration"]}">{SITE["registration"]}</a></p>')
    if nxt:
        side += f'<h2 class="side-h">{t("Next step")}</h2><p><a href="{rel("/learn/" + nxt["slug"] + "/", cur)}">{E(nxt["title"])}</a></p>'
    # F24: the English half of a bilingual title keeps lang="en" in the heading and breadcrumb, as in the finder
    body = facade(cur, p["title"], E(p.get("summary", "")), [("Home", "/"), ("Learn", "/learn/")], extra=facts + cta).replace(f'>{E(p["title"])}</', f'>{en_bits(E(p["title"]))}</', 2)
    body += f'<div class="wrap read side-r"><div class="prose">{"".join(parts)}</div><aside class="toc" aria-label="{t("Help")}">{side}</aside></div>'
    write(cur, layout(cur, p["title"], body, p.get("summary", ""), section="/learn/"))

def page_instrument(name, progs):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    cur = f"/learn/instruments/{slug}/"
    teach = [x for x in PEOPLE if any(name.lower() == i.lower() for i in x.get("instruments") or [])]
    rows = "".join(program_row(p, cur) for p in progs)
    tl = "".join(person_card(x, cur) for x in teach[:12])
    body = facade(cur, lcap(name), E(tf("Every way to learn {x} at CMCB: private lessons, classes and ensembles.", x=lcap(name).lower() if LANG != "zh" else lcap(name))), [("Home", "/"), ("Learn", "/learn/")])
    body += f'<div class="wrap band"><h2 style="margin-top:0">Programs</h2><ul class="results">{rows}</ul>'
    if tl: body += f'<h2>Teachers</h2><ul class="people">{tl}</ul>'
    body += f'<p style="margin-top:28px"><a class="door" href="{rel("/learn/?instrument=" + name.lower(), cur)}">Filter all classes</a></p></div>'
    write(cur, layout(cur, tf("{x} lessons and classes", x=lcap(name)), body, section="/learn/"))
    return slug

def palt(x):
    a = x.get("photo_alt", "")
    return tf("Headshot of {x}", x=x["name"]) if LANG != "en" and a.startswith("Headshot of ") else a

def person_card(x, cur):
    fp = f' style="object-position:{E(x["photo_focus"])}"' if x.get("photo_focus") else ""
    ph = f'<img src="{rel(x["photo"], cur)}" alt="{E(palt(x))}" loading="lazy"{fp}>' if x.get("photo") else f'<span aria-hidden="true">{E(initials(x["name"]))}</span>'
    sub = x.get("title") or ", ".join(lcap(i) for i in x.get("instruments") or [])
    return f'<li class="person" data-group="{E(x.get("group",""))}" data-q="{E((x["name"] + " " + sub + " " + t(sub) + " " + " ".join(x.get("instruments") or []) + " " + " ".join(lcap(i) for i in x.get("instruments") or [])).lower())}"><div class="ph">{ph}</div><h3><a href="{rel("/about/people/" + x["slug"] + "/", cur)}">{E(x["name"])}</a></h3><p>{E(sub)}</p>{f'<p class="note bio-lang">{t("Biography in English")}</p>' if LANG != "en" else ""}</li>'

def page_people():
    cur = "/about/people/"
    groups = [("leadership", "Leadership"), ("staff", "Staff"), ("faculty", "Faculty"), ("board", "Board"), ("corporation", "Corporation")]
    # F33: the two governance groups are explained beside the filter that combines them, not only further down the list
    chips_help = f'<p class="note pchips-help">{t("Board & Corporation lists the Board first, then the Corporation.")} {t("Corporation members are a wider group of CMCB supporters, such as parents, alumni and volunteers, alongside the Board.")}</p>'
    search = f'<p class="psearch"><label for="pq">{t("Find a person by name or instrument")}</label><input id="pq" type="search" autocomplete="off"><span id="pcount" class="note" aria-live="polite"></span></p>'
    # Board and Corporation share one plainly named chip (the board chip key keeps old ?group=board links working)
    cg = [(k, n) for k, n in groups if k in ("leadership", "staff", "faculty")] + [("board", "Board & Corporation")]
    chips = '<ul class="chips" id="pchips"><li><button type="button" aria-pressed="true" data-g="">Everyone</button></li>' + "".join(f'<li><button type="button" aria-pressed="false" data-g="{k}"{' data-also="corporation"' if k == "board" else ""}>{n}</button></li>' for k, n in cg if any(p.get("group") == k or (k == "board" and p.get("group") == "corporation") for p in PEOPLE)) + "</ul>"
    cards = "".join(person_card(x, cur) for x in sorted(PEOPLE, key=lambda x: ([g for g, _ in groups].index(x.get("group", "staff")) if x.get("group") in [g for g, _ in groups] else 9, x["name"].split()[-1])))
    body = facade(cur, "Our people", "Teachers, therapists, staff and the board who keep CMCB running.", [("Home", "/"), ("About", "/about/")])
    secs = ""
    for k, n in groups:
        mine = [x for x in PEOPLE if x.get("group") == k]
        if mine:
            secs += f'<section class="pgroup" id="g-{k}" data-group="{k}{" board" if k == "corporation" else ""}"><h2>{n}</h2>' + (chips_help if k == "board" else "") + '<ul class="people">' + "".join(person_card(x, cur) for x in sorted(mine, key=lambda x: x["name"].split()[-1])) + "</ul></section>"
    nomatch = (f'<div class="empty" id="pnone" role="status" hidden><p id="pnone-msg" style="margin-top:0">{t("Nobody matches that.")}</p>'
               f'<p>{t("Try part of a first or last name, or an instrument.")}</p><p class="acts-row"><button type="button" class="btn" id="pnone-all">{t("Search everyone")}</button><button type="button" class="btn" id="pnone-clear">{t("Clear search")}</button></p></div>')
    jump = ('<noscript><style>#pchips,.psearch{display:none}</style><nav class="pjump" aria-label="' + E(t("Directory sections")) + '"><ul class="chips">'
            + "".join(f'<li><a href="#g-{k}">{n}</a></li>' for k, n in groups if any(p.get("group") == k for p in PEOPLE)) + "</ul></nav></noscript>")
    body += f'<div class="wrap band">{search}{chips}{jump}<div id="plist">{secs}</div>{nomatch}</div>'
    write(cur, layout(cur, "Our people", body, section="/about/"))
    for x in PEOPLE:
        c2 = f"/about/people/{x['slug']}/"
        rows = plaque([("Role", E(x.get("title", ""))), ("Teaches", E(", ".join(lcap(i) for i in x.get("instruments") or []))), ("Ages", E(x.get("ages", ""))), ("Languages", E(", ".join(x.get("languages") or [])))])
        bio = clean(x.get("bio_html", ""), c2) or f"<p>{E(x.get('bio',''))}</p>"
        edu = ("<h2>Education</h2><ul>" + "".join(f"<li>{E(e)}</li>" for e in x["education"]) + "</ul>") if x.get("education") else ""
        ph = f'<img src="{rel(x["photo"], c2)}" alt="{E(palt(x))}">' if x.get("photo") else ""
        progs = [p for p in PROGRAMS if any(x["name"] in (s.get("instructor") or "") for s in p.get("sections") or [])]
        pl = ("<h2>Classes</h2><ul>" + "".join(f'<li><a href="{rel("/learn/" + p["slug"] + "/", c2)}">{E(p["title"])}</a></li>' for p in progs) + "</ul>") if progs else ""
        side = ph + (f'<p style="margin-top:14px"><a href="mailto:{E(x["email"])}">{E(x["email"])}</a></p>' if x.get("email") else "")
        body2 = facade(c2, x["name"], E(x.get("title", "")), [("Home", "/"), ("About", "/about/"), ("People", "/about/people/")], extra=rows)
        body2 += f'<div class="wrap read"><aside class="toc" style="border:0">{side}<p><a href="{rel("/about/people/", c2)}" data-back-index>{t("All people")}</a></p></aside><div class="prose">{EN_NOTE("Biography available in English.")}<div{EN_ATTR()}>{keep_en(bio + edu)}</div>{pl}</div></div>'
        write(c2, layout(c2, x["name"], body2, x.get("bio", ""), section="/about/"))

def page_events():
    cur = "/events/"
    evs = sorted(EVENTS.get("events", []), key=lambda e: e.get("start", ""))
    up = [e for e in evs if not ev_over(e)]
    past = [e for e in evs if e not in up][-12:][::-1]  # newest first
    series = EVENTS.get("series", [])
    chips = f'<ul class="chips" id="echips" aria-labelledby="up-h"><li><button type="button" aria-pressed="true" data-c="">{t("All upcoming")}</button></li>' + "".join(f'<li><button type="button" aria-pressed="false" data-c="{c}">{n}</button></li>' for c, n in [("concert", "Concerts"), ("recital", "Recitals"), ("community-conversation", "Talks"), ("special", "Special events"), ("closing", "Closings")] if any(e.get("category") == c for e in up)) + "</ul>"
    def wl(lst, here=cur): return "".join(event_window(e, here).replace('<li class="win', f'<li data-cat="{E(e.get("category",""))}" class="win', 1) for e in lst)
    sl = "".join(f'<li><a href="{rel("/events/series/" + s["slug"] + "/", cur)}">{E(s["title"])}</a></li>' for s in series)
    body = facade(cur, "Events", "Recitals, concerts, talks and school closings. Events happening today are marked “Today”, and events coming soon are marked “Next 7 days”; their windows are lit.", [("Home", "/")])
    body += (f'<section class="band iron"><div class="wrap"><div class="ev-head"><h2 id="up-h">{t("Upcoming events")}</h2><p class="acts-row"><a class="btn on-dark" href="{rel("/families/calendar/", cur)}">{t("School calendar and closings")}</a><a class="btn on-dark" href="#recent-h">{t("Recent past events")}</a></p></div>{chips}<ul class="windows" id="ewins">{wl(up) or "<li>No upcoming events are listed.</li>"}</ul><div class="empty on-dark" id="enone" hidden><div id="enone-cat"><p>{t("No upcoming events in this category.")}</p><p><button class="btn on-dark" type="button" id="eall">{t("Show all upcoming events")}</button></p></div>'
             f'<div id="enone-all" hidden><p>{t("No upcoming events are listed right now.")}</p><p class="acts-row"><a class="btn on-dark" href="{rel("/families/calendar/", cur)}">{t("School calendar and closings")}</a><a class="btn on-dark" href="#series-h">{t("Series")}</a></p></div></div>'
             f'<noscript><p class="note on-dark">{E(tf("Labels as of {date}.", date=ldate(TODAY)))}</p></noscript></div></section>')
    body += f'<div class="wrap band split"><div><h2 style="margin-top:0" id="series-h">Series</h2><ul>{sl}</ul></div><div><h2 style="margin-top:0" id="recent-h">{t("Recent past events")}</h2><ul class="windows" id="epast">{wl(past)}</ul></div></div>'
    write(cur, layout(cur, "Events", body, section="/events/"))
    for e in evs:
        c2 = f"/events/{e['slug']}/"
        v = e.get("venue") or {}
        try: d = datetime.datetime.fromisoformat(e.get("start", ""))
        except Exception: d = None
        try: d2 = datetime.datetime.fromisoformat(e.get("end", ""))
        except Exception: d2 = None
        if d and d2 and d2.date() > d.date():
            when = ldate(d.date(), "full") + " – " + ldate(d2.date(), "full")
        else:
            when = (ldate(d.date(), "full") if d else "") + ("" if e.get("all_day") or not d else " · " + ltime(d) + (("–" + ltime(d2)) if d2 else ""))
        rows = plaque([("When", E(when)), ("Where", E(t(v.get("name", ""))) + (f"<br><small>{E(v.get('address',''))}</small>" if v.get("address") else "")), ("Cost", E(e.get("cost", "") or tf("Not listed. Call {phone} to ask.", phone=SITE["phone"])))])
        ser = next((s for s in series if s["slug"] == e.get("series")), None)
        x = f'<p>{E(e.get("summary",""))}</p>'
        over = ev_over(e)
        dd = (d.date() - TODAY).days if d else None
        st = "past" if over else "lit" if d and dd <= 0 <= ((d2 or d).date() - TODAY).days else "warm" if d and 0 < dd <= 7 else ""
        stat = f'<p class="evstat {st}" data-start="{E(e.get("start",""))}" data-end="{E(e.get("end","") or e.get("start",""))}"{' data-allday="1"' if e.get("all_day") else ""}{" hidden" if not st else ""}>{ {"past": t("This event has already happened."), "lit": t("Today"), "warm": t("Next 7 days")}.get(st, "") }</p>'
        if e.get("register_url"): x += f'<p class="ev-tix"{" hidden" if over else ""}><a class="door" href="{E(e["register_url"])}" rel="noopener">Register or get tickets</a></p>'
        if ser: x += f'<p>Part of <a href="{rel("/events/series/" + ser["slug"] + "/", c2)}">{E(ser["title"])}</a>.</p>'
        if v.get("address") and not v.get("online"):
            x += f'<h2>{t("Getting here")}</h2><p>{E(v.get("address"))}. ' + (E(t("Back Bay station (Orange Line, commuter rail) is a 5-minute walk.")) if "Warren" in v.get("address", "") else "") + f' <a href="{rel("/about/accessibility/", c2)}">{t("Access and accessibility")}</a></p>'
        img = f'<img src="{rel(e["image"], c2)}" alt="{E(e.get("image_alt",""))}">' if e.get("image") else ""
        body2 = facade(c2, e["title"], "", [("Home", "/"), ("Events", "/events/")], extra=stat + rows)
        body2 += f'<div class="wrap read"><aside class="toc">{img}<p><a href="{rel("/events/", c2)}" data-back-index>{t("All events")}</a></p></aside><div class="prose">{x}</div></div>'
        write(c2, layout(c2, e["title"], body2, e.get("summary", ""), section="/events/"))
    for s in series:
        c3 = f"/events/series/{s['slug']}/"
        mine = [e for e in evs if e.get("series") == s["slug"]]
        body3 = facade(c3, s["title"], E(s.get("summary", "")), [("Home", "/"), ("Events", "/events/")])
        body3 += f'<section class="band iron"><div class="wrap"><ul class="windows">{wl(mine, c3) or "<li>No dates are listed right now.</li>"}</ul></div></section>'
        write(c3, layout(c3, s["title"], body3, section="/events/"))

def page_news():
    cur = "/news/"
    chips = '<ul class="chips" id="nchips"><li><button type="button" aria-pressed="true" data-t="">All</button></li><li><button type="button" aria-pressed="false" data-t="story">Stories</button></li><li><button type="button" aria-pressed="false" data-t="announcement">Announcements</button></li><li><button type="button" aria-pressed="false" data-t="press">In the press</button></li></ul>'
    card = lambda n, lead=False: story_card(n, cur, lead=lead, feat=lead).replace('<article class="story', f'<article data-t="{E(n.get("type","story"))}" data-y="{E(n.get("date","")[:4])}" class="story', 1)
    items = news_lead_first(NEWS)
    # the lead first, then the archive grouped by year (newest first), each year an address (#y-2024) the jump list links to
    cards = card(items[0], True) if items else ""
    years = []
    for n in sorted(items, key=lambda n: n.get("date", ""), reverse=True):  # the featured story also keeps its place in its year
        y = n.get("date", "")[:4] or "—"
        if y not in years:
            years.append(y); cards += f'<h3 class="yr" id="y-{E(y)}">{E(y)}</h3>'
        cards += card(n).replace("<h3", "<h4", 1).replace("</h3>", "</h4>", 1)
    yl = lambda ys: "".join(f'<li><a href="#y-{E(y)}">{E(y)}</a></li>' for y in ys)
    # wide screens: every year in one row; phones: the newest year plus one "Earlier years" disclosure
    jump = (f'<nav class="yrs" aria-labelledby="yrs-h"><h2 id="yrs-h">{t("News by year")}</h2><ul class="yrs-all">{yl(years)}</ul>'
            f'<ul class="yrs-now">{yl(years[:1])}</ul><details class="yrs-more"><summary>{t("Earlier years")}</summary><ul>{yl(years[1:])}</ul></details></nav>') if len(years) > 1 else ""
    body = facade(cur, "News", "Stories from our students and teachers, announcements, and CMCB in the press.", [("Home", "/")])
    body += f'<div class="wrap band"><h2 class="sr">{t("All stories")}</h2>{chips}{jump}<div class="stories" id="nlist">{cards}</div></div>'
    write(cur, layout(cur, "News", body))
    for n in NEWS:
        c2 = f"/news/{n['slug']}/"
        kind = t({"story": "Story", "announcement": "Announcement", "press": "In the press"}.get(n.get("type"), "Story"))
        img = f'<img src="{rel(n["image"], c2)}" alt="{E(n.get("image_alt",""))}" style="margin-bottom:24px">' if n.get("image") else ""
        ext = f'<p><a class="door" href="{E(n["external_url"])}" rel="noopener">{E(tf("Read it at {x}", x=n.get("outlet") or t("the source")))}</a></p>' if n.get("external_url") else ""
        meta = f'<p class="lede">{kind} · <time datetime="{E(n.get("date",""))}">{fdate(n.get("date",""), "%B %-d, %Y")}</time>{(" · " + E(n["outlet"])) if n.get("outlet") else ""}</p>'
        body2 = facade(c2, n["title"], "", [("Home", "/"), ("News", "/news/")], extra=meta).replace("<h1>", f"<h1{'' if n.get('_loc_title') else EN_ATTR()}>", 1).replace('<span aria-current="page">', f'<span aria-current="page"{"" if n.get("_loc_title") else EN_ATTR()}>', 1)
        # with no article body the excerpt is the text shown: when it is translated, drop the English note and lang marker
        loc_body = not n.get("body_html") and n.get("_loc_excerpt")
        body2 += f'<div class="wrap read"><aside class="toc"><p><a href="{rel("/news/", c2)}" data-back-index>{t("All news")}</a></p></aside><div class="prose">{"" if loc_body else EN_NOTE()}<div{"" if loc_body else EN_ATTR()}>{img}{(keep_en(clean(n["body_html"], c2)) if n.get("body_html") else "<p>" + E(n.get("excerpt","")) + "</p>")}</div>{ext}</div></div>'
        write(c2, layout(c2, n["title"], body2, n.get("excerpt", "")))

SECTION_OF = {"learn": "/learn/", "register": "/learn/", "families": None, "music-therapy": "/music-therapy/", "community": "/community/",
              "youth-employment": "/community/", "about": "/about/", "give": None}

def crumbs_for(path):
    parts = path.strip("/").split("/")
    out = [("Home", "/")]
    acc = "/"
    for p in parts[:-1]:
        acc += p + "/"
        if acc in PAGES or acc in ("/learn/", "/events/", "/news/", "/about/people/"):
            out.append((PAGES.get(acc, {}).get("title") or p.replace("-", " ").capitalize(), acc))
    return out

FORM_PAGES = {
    "/about/contact/": [("name", "Your name", "text", True), ("email", "Email", "email", True), ("phone", "Phone", "tel", False), ("topic", "What is it about?", "select:Registration|Financial aid|Music therapy|School partnership|Giving|Something else", True), ("msg", "Message", "textarea", True)],
    "/give/volunteer/": [("name", "Your name", "text", True), ("email", "Email", "email", True), ("when", "When can you help?", "select:Weekdays|Evenings|Weekends|Events only", True), ("how", "How would you like to help?", "textarea", False)],
    "/give/in-kind/": [("name", "Your name", "text", True), ("email", "Email", "email", True), ("item", "What would you like to give?", "textarea", True), ("receipt", "Do you need a tax receipt?", "select:Yes|No", True)],
    "/community/bring-cmcb/": [("name", "Your name", "text", True), ("org", "School or organization", "text", True), ("email", "Email", "email", True), ("hood", "Neighborhood", "text", False), ("msg", "What are you hoping for?", "textarea", True)],
}

# Where each demo form's real version lives (verified on cmcb.org 2026-12-11).
FORM_LIVE = {
    "/about/contact/": [("the contact form on cmcb.org", "https://cmcb.org/contact-us/"), ("617-482-7494", "tel:+16174827494")],
    "/give/volunteer/": [("the volunteer form on cmcb.org", "https://cmcb.org/volunteer-opportunities/"), ("development@cmcb.org", "mailto:development@cmcb.org")],
    "/give/in-kind/": [("the in-kind form on cmcb.org", "https://cmcb.org/in-kind-donations/"), ("development@cmcb.org", "mailto:development@cmcb.org")],
    "/community/bring-cmcb/": [("rchao@cmcb.org", "mailto:rchao@cmcb.org"), ("617-482-7494 ext. 26", "tel:+16174827494,26")],
    "/newsletter/": [("the sign-up page on cmcb.org", "https://cmcb.org/sign-up-for-updates/")],
}

def form_route(path):
    links = [f'<a href="{E(u)}"' + (' rel="noopener"' if u.startswith("http") else "") + f'>{E(t(x))}</a>' for x, u in FORM_LIVE.get(path, [])]
    if not links: return ""
    zh = LANG == "zh"
    return t("To reach CMCB:") + ("" if zh else " ") + ("、" if zh else ", ").join(links) + ("。" if zh else ".")

def form_real(path):
    """F49 (round 5): the real route is the main action, above the preview; the preview ends with a copyable summary of the answers."""
    live = FORM_LIVE.get(path, [])
    def go(x, u, cls):
        lab = tf("Email {x}", x=x) if u.startswith("mailto:") else tf("Call {x}", x=x) if u.startswith("tel:") else tf("Open {x}", x=t(x))
        return f'<a class="{cls}" href="{E(u)}"' + (' rel="noopener"' if u.startswith("http") else "") + f'>{E(lab)}</a>'
    return (f'<div class="form-real"><h2 class="fr-h">{t("Send your message to CMCB")}</h2><p class="acts-row">' + "".join(go(x, u, "door" if i == 0 else "btn") for i, (x, u) in enumerate(live)) + '</p>'
            f'<p class="note">{t("The form below is only a preview of a future form: it checks your answers but sends nothing. If you fill it in, copy your answers at the end and paste them into the real form or an email.")}</p></div>') if live else ""

def form_html(path, cur):
    fs = ""
    for k, lab, typ, req in FORM_PAGES[path]:
        rq = " required" if req else ""
        star = "" if req else f' <span class="opt">{t("(optional)")}</span>'
        aria = f' aria-describedby="e-{k}"'
        if typ.startswith("select:"):
            opts = "".join(f"<option>{E(o)}</option>" for o in typ[7:].split("|"))
            ctl = f'<select id="f-{k}"{rq}{aria}><option value="">Choose one</option>{opts}</select>'
        elif typ == "textarea":
            ctl = f'<textarea id="f-{k}"{rq}{aria}></textarea>'
        else:
            ctl = f'<input id="f-{k}" type="{typ}"{rq}{aria} autocomplete="{ {"email":"email","name":"name","tel":"tel"}.get(typ if typ!="text" else k, "off") }">'
        fs += f'<div class="field"><label for="f-{k}">{E(lab)}{star}</label>{ctl}<p class="err" id="e-{k}" hidden></p></div>'
    route = form_route(path)
    opt = f'<p class="note">{t("Every field is required unless it says optional.")}</p>' if any(not r for *_, r in FORM_PAGES[path]) else ""
    # F3: the preview can't send anything even without JavaScript: its fields have no names, and the check button stays off until site.js runs
    return (f'<p class="note demo-note"><strong>{t("This form is a preview: it checks your answers but sends nothing.")}</strong></p>'
            f'<form class="form" data-demo="form" action="#" novalidate>{opt}<div class="form-errs" role="alert" hidden></div>{fs}'
            f'<noscript><p class="note">{t("The check button needs JavaScript. To reach CMCB, use the links above this form.")}</p></noscript>'
            f'<p><button class="door" type="submit" disabled data-demo-btn>{t("Check my answers (demo)")}</button></p>'
            f'<div class="success" role="status" hidden><strong>{t("This is a demo; nothing was sent.")}</strong>'
            f'<div class="form-copy"><p class="note">{t("Your answers:")}</p><pre class="form-sum" data-form-sum></pre>'
            f'<p class="acts-row"><button type="button" class="btn" data-copy-answers hidden>{t("Copy my answers")}</button><span class="note" aria-live="polite" data-copy-msg></span></p></div><p>{route}</p></div></form>')

def page_long(path, pg):
    cur = path
    secs = pg.get("sections") or []
    toc = "".join(f'<li><a href="#s{i}">{E(s.get("h",""))}</a></li>' for i, s in enumerate(secs) if s.get("h"))
    content = ""
    if pg.get("image"):
        content += f'<img src="{rel(pg["image"], cur)}" alt="{E(pg.get("image_alt",""))}" style="margin-bottom:24px">'
    me = re.escape(PFX + path)  # a sentence that only sends readers to the page they are on is dropped
    hub = hub_children(path, cur)
    for i, s in enumerate(secs):
        if path == "/give/" and hub and re.fullmatch(r'<ul>(<li><a href="/give/[^"]+">[^<]*</a></li>)+</ul>', s.get("body_html", "").strip()):
            content += (f'<h2 id="s{i}">{E(s.get("h",""))}</h2>' if s.get("h") else "") + hub  # "Go further": the directory replaces the bare link list
            hub = ""
            continue
        bh = re.sub(rf'(?<=[.。]\s)[^.。<]*<a href="{me}">[^<]*</a>[.。]\s*', "", s.get("body_html", "")) if PFX else s.get("body_html", "")
        ch = clean(bh, cur)
        if s.get("h"): ch = ch.replace(f'<div class="tw" data-label="{E(tf("Table"))}">', f'<div class="tw" data-label="{E(tf("Table: {h}", h=s["h"]))}">')
        if path == "/register/tuition/":  # class pages link straight to the rental row
            rp = rental_price()
            if rp: ch = re.sub(r"<tr>(?=(?:(?!</tr>).)*" + re.escape(rp[1]) + ")", '<tr id="fee-rental">', ch, count=1, flags=re.S)
        content += (f'<h2 id="s{i}">{E(s.get("h",""))}</h2>' if s.get("h") else "") + ch
    if path in FORM_PAGES:
        content += form_real(path) + f"<h2>{t('Preview of the form')}</h2>" + form_html(path, cur)
    if path == "/newsletter/":
        content += f'<p><a class="door" href="{NEWSLETTER_URL}" rel="noopener">{t("Sign up on cmcb.org")}</a></p>'
    if path == "/families/calendar/":
        # same source and date logic as the events page: built from events.json, finished ones hidden in the browser
        evs = sorted(EVENTS.get("events", []), key=lambda e: e.get("start", ""))
        live = [e for e in evs if not ev_over(e)]
        up = [e for e in live if e.get("category") not in ("closing", "make-up-week")]
        cl = [e for e in live if e.get("category") in ("closing", "make-up-week")]
        toc += f'<li><a href="#s-up">{t("Coming up")}</a></li><li><a href="#s-closed">{t("Closings and make-up weeks")}</a></li>'
        content += (f'<h2 id="s-up">{t("Coming up")}</h2><ul class="windows cal-wins" data-max="10">{"".join(event_window(e, cur) for e in up)}'
                    f'<li class="empty"{" hidden" if up else ""}>{t("No upcoming events are listed.")}</li></ul>'
                    f'<p><a href="{rel("/events/", cur)}">{t("See the full events list")}</a></p>')
        content += f'<h2 id="s-closed">{t("Closings and make-up weeks")}</h2>'
        if cl:
            content += f'<ul class="windows cal-wins">{"".join(event_window(e, cur) for e in cl)}</ul>'
        # F51: the coverage limit and where to check a date come first, before any list that could look complete
        # F33: this concept has no verified closure dates, so CMCB's live closings calendar is the first answer
        content = (f'<div class="cal-check"><p><strong>{t("Is CMCB closed on a given day? Check CMCB’s live closings calendar.")}</strong></p>'
                   f'<p><a class="door" href="{CLOSINGS_URL}" rel="noopener">{t("Holidays and closings on cmcb.org")}</a></p>'
                   f'<p>{t("This concept site does not have CMCB’s closure dates, so it can’t tell you whether a day is closed. Other ways to check:")}</p><ul>'
                   f'<li><a href="{ACAD_CAL_URL}">{t("26-27 Academic Calendar")}</a> ({t("PDF, closed days are marked")})</li>'
                   f'<li><a href="https://cmcb.org/calendar/" rel="noopener">{t("CMCB’s digital calendar on cmcb.org")}</a> ({t("up-to-date holiday closings")})</li>'
                   f'<li>{tf("Student Services: {phone} ext 54", phone=SITE["phone"])}</li></ul></div>') + content
        content += f'<p>{t("Make-up week for lessons, ensembles and full-year classes: June 11-17, 2027.")}</p>' 
    if path == "/about/videos/" and VIDEOS:
        content += '<div class="cols3" style="margin-top:20px">' + "".join(f'<figure style="margin:0"><a class="video" href="https://www.youtube.com/watch?v={E(v["youtube_id"])}" rel="noopener" aria-label="{E(tf("Watch on YouTube: {x}", x=v.get("title","")))}"><img src="https://i.ytimg.com/vi/{E(v["youtube_id"])}/hqdefault.jpg" alt="" loading="lazy"><span>Watch on YouTube</span></a><figcaption><strong>{E(v.get("title",""))}</strong>{(" · " + E(v["date"])) if v.get("date") else ""}<br>{E(v.get("caption",""))}</figcaption></figure>' for v in VIDEOS if v.get("youtube_id")) + "</div>"
    if path == "/about/reports/":
        def rep_link(m):
            y = m.group(1); u = SITE["reports"].get(y)
            label = tf("Annual report FY{y}", y=y)
            return f'<li><a href="{u}" rel="noopener">{E(label)}</a> <span class="note">{"PDF" if u.endswith(".pdf") else t("Google Drive")}</span></li>' if u else m.group(0)
        content = re.sub(r"<li>\s*(?:FY\s?|AF\s?)?(\d{4})(?:\s*财年)?\s*</li>", rep_link, content)
        content += f'<p class="note">{t("The research reports are not posted online. To ask for a copy,")} <a href="{rel("/about/contact/", cur)}">{t("contact CMCB")}</a>.</p>'
    if path == "/register/" and LANG != "en":
        content = tag_en_labels(content)
    if path == "/register/":
        kids = [(p, v) for p, v in PAGES.items() if p.startswith(path) and p.count("/") == 3]
        content += f'<h2>{t("Prices, aid and policies")}</h2><ul class="hub-list">' + "".join(f'<li><a href="{rel(p, cur)}">{E(v.get("title",""))}</a> <span>{E(v.get("lede") or "").replace("&lt;span data-unknown&gt;&lt;/span&gt;", "")}</span></li>' for p, v in kids) + "</ul>"
    elif hub and path == "/about/" and '<h2 id="s1">' in content and '<h2 id="s2">' in content:
        # F51: People is the one lead route after the mission; everything else is a short directory after Programs
        lead = (f'<p class="acts-row about-lead"><a class="door" href="{rel("/about/people/", cur)}">{E(tf("See {x}", x=lfirst(t("Our people"))))}</a>'
                f'<span>{t("Teachers, therapists, staff and the board who keep CMCB running.")}</span></p>')
        kids = [("/news/", t("News"))] + [(p, v.get("title", "")) for p, v in PAGES.items() if p != path and p.startswith(path) and p.count("/") == 3]
        dirh = f'<h2>{t("Find your way around")}</h2><ul class="dir">' + "".join(f'<li><a href="{rel(p, cur)}">{E(n)}</a></li>' for p, n in kids) + "</ul>"
        content = content.replace('<h2 id="s1">', lead + '<h2 id="s1">', 1).replace('<h2 id="s2">', dirh + '<h2 id="s2">', 1)
    elif hub and path == "/about/" and secs and secs[0].get("h"):
        first = (f'<h2 id="s0">{E(secs[0]["h"])}</h2>') + clean(secs[0].get("body_html", ""), cur)
        content = first + hub + content[len(first):] if content.startswith(first) else hub + content
    elif hub:
        content = hub + content
    if path in ("/learn/private-lessons/", "/learn/group-classes/", "/learn/ensembles/", "/learn/early-childhood/", "/learn/teens/", "/learn/adults/", "/learn/summer/"):
        rule = {"/learn/private-lessons/": lambda p: p.get("format") in ("private", "semi-private"),
                "/learn/group-classes/": lambda p: p.get("format") == "group-class",
                "/learn/ensembles/": lambda p: p.get("format") in ("ensemble", "seminar"),
                "/learn/early-childhood/": lambda p: ((p.get("ages") or {}).get("min") if isinstance((p.get("ages") or {}).get("min"), int) else 99) <= 6,
                "/learn/teens/": lambda p: "13-18" in age_keys(p),
                "/learn/adults/": lambda p: "adult" in age_keys(p),
                "/learn/summer/": lambda p: "summer" in json.dumps(p).lower()}[path]
        lst = [p for p in PROGRAMS if rule(p)]
        content += "<h2>Programs</h2>" + (f'<ul class="results">{"".join(program_row(p, cur) for p in lst)}</ul>' if lst else "<p>" + E(tf("Nothing is listed for this yet. Call Student Services at {phone} ext 54.", phone=SITE["phone"])) + "</p>")
    sec = "/" + path.strip("/").split("/")[0] + "/"
    cls = "therapy" if sec == "/music-therapy/" else ""
    upd = f'<p>{E(tf("Last updated {date}", date=fdate(pg.get("updated", TODAY.isoformat()), "%B %-d, %Y")))}</p>'
    tocb = f'<aside class="toc" aria-label="{t("On this page")}"><details class="tocd" open><summary>{t("On this page")}</summary><ol>{toc}</ol></details>{upd}</aside>' if toc else f'<aside class="toc">{upd}</aside>'
    body = facade(cur, pg.get("title", ""), E(pg.get("lede", "")).replace("&lt;span data-unknown&gt;&lt;/span&gt;", UNK), crumbs_for(path), cls=cls)
    if path == "/give/":
        body += give_block(cur)
    body += page_actions(path, cur)
    body += f'<div class="wrap read">{tocb}<div class="prose">{content}</div></div>'
    write(cur, layout(cur, pg.get("title", ""), body, pg.get("lede", ""), section=SECTION_OF.get(path.strip("/").split("/")[0])))

ASAP_LABELS = ("Please Bill Me Later", "My Billing Info", "Pay Now", "Register / Class Search", "Place Order", "Checkout", "Submit", "Agree", "view cart",
               "Save Credit Card for Future Purchases", "30 Min Private Lessons")

def tag_en_labels(h):
    """F25 (round 5): exact English screen labels quoted in translated prose get lang="en" (text only, never inside tags or existing spans)."""
    rx = re.compile(r"(?<![\w/])(" + "|".join(re.escape(x) for x in sorted(ASAP_LABELS, key=len, reverse=True)) + r")(?![\w])")
    parts = re.split(r"(<[^>]+>)", h); out, inen = [], 0
    for x in parts:
        if x.startswith("<"):
            if re.match(r'<span[^>]*lang="en"', x): inen += 1
            elif x == "</span>" and inen: inen -= 1
            out.append(x)
        else:
            out.append(x if inen else rx.sub(r'<span lang="en">\1</span>', x))
    return "".join(out)

def page_actions(path, cur):
    """The first thing to do on a page, right under its header."""
    inq = f'<a class="door" href="{SITE["inquiry"]}" rel="noopener">{{}}</a>'
    if path == "/register/":
        steps = (PAGES.get(path) or {}).get("paths") or {}
        eng = (f'<p class="note handoff">{t("ASAP Connected and the New Student Inquiry Form are in English.")} '
               f'{tf("For help, call Student Services at {phone} or email", phone=f'<a href="{STAFF_TEL}" class="nw">{E(tf("{phone} ext 54", phone=SITE["phone"]))}</a>')} <a href="mailto:{SITE["registration"]}">{SITE["registration"]}</a>.</p>') if LANG != "en" else ""
        # F15: on translated pages each exact ASAP label carries its meaning; F19: the list can be copied or printed with the same field names
        gloss = {"Instrument/Subject": t("the instrument or subject"), "Requested Teacher": t("the teacher Student Services matched you with"), "Requested Time": t("the lesson day and time you were given")}
        fields = ["30 / 45 / 60 Min Private Lessons", "Instrument/Subject", "Requested Teacher", "Requested Time"]
        copy_txt = t("Have ready for ASAP") + "\n" + "\n".join(f + ": " for f in fields) + "\n" + SITE["asap"]
        ready = (f'<div class="asap-ready" id="asap-ready"><h3>{t("Have ready for ASAP")}</h3><ul>'
                 f'<li>{t("Lesson length")}: <span lang="en">30 / 45 / 60 Min Private Lessons</span></li>'
                 + "".join(f'<li><span lang="en">{x}</span>' + (f' <span class="gloss">({gloss[x]})</span>' if LANG != "en" else "") + '</li>' for x in fields[1:])
                 + f'</ul><p class="note">{t("Student Services gives you these when they match you with a teacher. Enter them exactly as they wrote them.")}</p>'
                 f'<p class="ready-acts" hidden><button type="button" class="btn" data-copy="{E(copy_txt)}">{t("Copy this list")}</button>'
                 f'<button type="button" class="btn" data-print-ready>{t("Print this list")}</button><span class="note" role="status"></span></p></div>')
        def lhelp(what):  # F24 (round 5): the language notice and a help number sit beside each button, not only above the three paths
            return (f'<p class="note path-lang">{what} <a href="{STAFF_TEL}" class="nw">{E(tf("Help: {phone} ext 54", phone=SITE["phone"]))}</a></p>') if LANG != "en" else ""
        def card(i, key, h, intro, act):
            act += lhelp(t("The form is in English.") if key == "private" else t("ASAP Connected is in English."))
            if key == "private":  # F14: the inquiry form comes first; matching and ASAP steps follow under "After you submit"
                after = re.sub(r"<li>.*?</li>", "", clean(steps.get(key, ""), cur), count=1, flags=re.S)
                return (f'<div class="path" id="path-{key}"><h2>{h}</h2><p>{intro}</p><div class="path-act">{act}</div>'
                        f'<h3 class="after-h">{t("After you submit")}</h3>{after}{ready}</div>')
            return (f'<div class="path" id="path-{key}"><h2>{h}</h2><p>{intro}</p>{clean(steps.get(key, ""), cur)}<div class="path-act">{act}</div></div>')
        jump = (f'<nav class="path-jump" aria-label="{t("Choose your path")}"><p class="pj-l">{t("Jump to the steps for:")}</p><a href="#path-class">{t("A class or ensemble")}</a>'
                f'<a href="#path-private">{t("Private lessons")}</a><a href="#path-returning">{t("Returning family")}</a></nav>')
        aid = (f'<div class="reg-aid"><p><strong>{t("Need help paying? Check financial aid before enrolling.")}</strong> '
               f'<a href="{rel("/register/financial-aid/", cur)}">{t("How financial aid works")}</a></p>'
               f'<p class="note">{t("Starting after the fall? Check spring eligibility with Student Services before registering:")} '
               f'<a href="{STAFF_TEL}" class="nw">{E(tf("{phone} ext 54", phone=SITE["phone"]))}</a>, <a href="mailto:{SITE["aid"]}">{SITE["aid"]}</a>.</p></div>')
        return (f'<section class="band stone actions reg-paths"><div class="wrap">{jump}{eng}{aid}<div class="cols3">'
                + card(0, "class", t("Joining a class or ensemble"), t("Find the class, then register for it in ASAP Connected."), f'<a class="door" href="{rel("/learn/", cur)}">{t("Find a class")}</a>')
                + card(1, "private", t("New to private lessons"), t("Tell Student Services what you’d like to learn; they match you with a teacher and a time."), inq.format(t("New Student Inquiry Form")))
                + card(2, "returning", t("Already a CMCB family"), t("Sign in to ASAP Connected to re-enroll, pay or see your schedule."), f'<a class="btn" href="{SITE["asap"]}" rel="noopener">{t("Open ASAP Connected")}</a>')
                + '</div></div></section>')
    inq_lang = inq_note()
    if path in ("/learn/private-lessons/",):
        return f'<section class="band stone actions"><div class="wrap">{inq_lang}<p class="acts-row">{inq.format(t("Request private lessons"))}<span>{t("Student Services matches you with a teacher and a time.")}</span></p></div></section>'
    if path in ("/music-therapy/", "/music-therapy/individual-sessions/"):
        # F46 (round 5): who, first step and cost come before the three destinations; F47: schools and agencies get their own named route
        summ = (f'<ul class="mt-sum"><li><strong>{t("Who:")}</strong> {t("children, adults and seniors.")}</li>'
                f'<li><strong>{t("First step:")}</strong> {t("a free assessment.")}</li>'
                f'<li><strong>{t("Cost:")}</strong> {tf("the same as private lessons, from {price} for 30 minutes.", price=(EN_PROG.get("private-lessons", {}).get("price") or {}).get("amount") or "$61")} <a href="{rel("/register/financial-aid/", cur)}">{t("Financial aid can help.")}</a></li></ul>') if path == "/music-therapy/" else ""
        # the referral email goes to CMCB staff, so its template stays in English on every language's page
        rsubj = "Music therapy referral"
        rbody = "\r\n".join(["Organization:", "Your name and role:", "Phone or email:", "Participant’s age:", "What support are you looking for?", ""])
        rhref = f"mailto:rchao@cmcb.org?subject={urlq(rsubj, safe='')}&body={urlq(rbody, safe='')}"
        ref = (f'<div class="mt-ref"><h2>{t("Referring someone from a school or agency?")}</h2>'
               f'<p class="acts-row"><a class="btn" href="{E(rhref)}">{t("Refer a participant")}</a>'
               f'<span>{t("Email Rachel Chao, Director of Programming, Community Engagement:")} rchao@cmcb.org, <a href="tel:+16174827494,26" class="nw">{E(tf("{phone} ext 26", phone=SITE["phone"]))}</a>. '
               f'{t("Include your organization, how to reach you, the participant’s age and what support you are looking for.")}</span></p></div>')
        return (f'<section class="band stone actions"><div class="wrap">{summ}{inq_lang}<p class="acts-row">{inq.format(t("Request a free assessment"))}<span>{t("Use the New Student Inquiry Form; a music therapist will contact you about a free assessment.")} '
                f'{tf("To check that your request arrived, call Student Services at {phone} ext 54.", phone=f'<a href="{STAFF_TEL}" class="nw">{SITE["phone"]}</a>')}</span></p>{ref}</div></section>')
    if path == "/register/financial-aid/":
        order = [LANG] + [k for k in ("en", "es", "zh") if k != LANG]
        names = {"en": "Apply in English", "es": "Solicitar en español", "zh": "中文申请表"}
        btns = "".join(f'<a class="{"door" if i == 0 else "btn"}" href="{SITE["aid_forms"][k]}" rel="noopener" lang="{LANGS[k][1]}">{names[k]}</a>' for i, k in enumerate(order))
        prep = (f'<div><p class="aid-covers"><strong>{t("Aid covers tuition only, not the registration fee or instrument rental. CMCB does not give 100% awards.")}</strong></p>'
                f'<h3>{t("Have these ready")}</h3><ul><li>{t("The first two pages of your most recent 1040 tax return, and any supplemental schedules.")}'
                f'<p class="note no1040"><strong>{t("Don’t have a 1040?")}</strong> {tf("Ask the aid team what you can send instead: {email}.", email=f'<a href="mailto:{SITE["aid"]}">{SITE["aid"]}</a>')}</p></li>'
                f'<li>{t("Optional: a letter about extra expenses or special circumstances.")}</li></ul>'
                f'<p><strong>{t("Black out your Social Security number before you send any document.")}</strong></p></div>')
        aid_mail = f'<a href="mailto:{SITE["aid"]}">{SITE["aid"]}</a>'
        aid_tel = f'<a href="tel:+16174827494,54">{SITE["phone"]}</a>'
        how = (f'<div><ol class="aid-steps"><li><strong>{t("Submit the application.")}</strong> {t("It is a Google Form: you must sign in to a Google account to open it.")}'
               # F1: cmcb.org and the handbook give different deadline rules, so the confirm step sits right above the buttons
               f'<p class="aid-deadline"><strong>{t("Confirm your deadline before you register.")}</strong> '
               f'{tf("CMCB states the deadline in more than one way ({see}). Email {email} or call {phone} ext 54 and ask: “Can I still apply for aid this school year?”", see=f'<a href="#s1">{t("see the school-year rules")}</a>', email=aid_mail, phone=aid_tel)}</p>'
               f'<p class="acts-row">{btns}</p>'
               f'<p>{tf("No Google account? Call {phone} ext 54 or email {email} and ask how to apply another way.", phone=aid_tel, email=aid_mail)}</p></li>'
               # F28 (round 5): documents are a separate step, done ONE way; uploading in the form finishes both steps at once
               f'<li><strong>{t("Send your documents one way.")}</strong> {t("If you upload them in the form’s last question, this step is done when you submit.")} '
               f'{t("Or send them by mail, email or in person:")} <a href="#s3">{t("see How to apply")}</a>.</li></ol>'
               f'<p>{tf("After you apply, watch for a confirmation email from {email}. The decision comes from the same address; allow at least 2 weeks.", email=aid_mail)}</p></div>')
        return f'<section class="band stone actions aid-apply"><div class="wrap"><h2 style="margin-top:0">{t("Apply for financial aid")}</h2><div class="split">{prep}{how}</div></div></section>'
    if path == "/give/monthly/":
        return (f'<section class="band stone actions"><div class="wrap"><p class="acts-row"><a class="door" href="{E(SITE["monthly_live"])}" rel="noopener">{t("Give monthly")}</a>'
                f'<span>{t("Opens CMCB’s monthly donation form, where you choose the amount.")}</span></p>'
                + (f'<p class="note">{t("CMCB’s donation forms are in English.")} {t("For help in your language, contact the Development Office:")} '
                   f'<a href="mailto:development@cmcb.org">development@cmcb.org</a>, <a href="tel:+16174827494" class="nw">617-482-7494</a>.</p>' if LANG != "en" else "")
                + '</div></section>')
    if path == "/youth-employment/":
        return (f'<section class="band stone actions"><div class="wrap"><p class="acts-row"><a class="door" href="{SITE["jobs"]}" rel="noopener">{t("See current positions and apply")}</a>'
                f'<span>{t("Ages 14 and up. Part time, 5-25 hours a week.")}</span></p></div></section>')
    return ""

def lfirst(x):
    """'Monthly giving' -> 'monthly giving' after 'See' / 'Ver' (English and Spanish; keeps names like 'CMCB' or 'Performathon' as they are)."""
    if LANG not in ("en", "es") or not x or x[1:2].isupper() or x.split()[0] in ("Performathon", "Roxbury", "Boston", "CMCB"): return x
    return x[0].lower() + x[1:]

def hub_children(path, cur):
    kids = [(p, v) for p, v in PAGES.items() if p != path and p.startswith(path) and p.count("/") == path.count("/") + 1]
    if path == "/about/":
        kids = [("/about/people/", {"title": t("Our people"), "lede": t("Teachers, therapists, staff and the board who keep CMCB running.")}),
                ("/news/", {"title": t("News"), "lede": t("Stories from our students and teachers, announcements, and CMCB in the press.")})] + kids
    if not kids or path == "/":
        return ""
    if path == "/give/":  # the yellow band already holds both online gifts (once, monthly); the rest is one compact directory
        return '<ul class="hub-list give-dir">' + "".join(f'<li><a href="{rel(p, cur)}">{E(v.get("title",""))}</a> <span>{E((v.get("lede") or "")[:150]).replace("&lt;span data-unknown&gt;&lt;/span&gt;", "")}</span></li>' for p, v in kids if p != "/give/monthly/") + "</ul>"
    rest = kids[3:] if path == "/about/" else []
    kids = kids[:3] if path == "/about/" else kids
    h = f'<h2 class="sr">{t("In this section")}</h2>' if path != "/about/" else f'<h2>{t("Find your way around")}</h2>'
    h += '<div class="houses hub-houses" style="grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));border:0;margin-bottom:28px">'
    for p, v in kids:
        h += f'<article class="house"><div class="in"><h3 style="font-size:1.15rem">{E(v.get("title",""))}</h3><p>{E((v.get("lede") or "")[:150]).replace("&lt;span data-unknown&gt;&lt;/span&gt;", "")}</p><a class="door" href="{rel(p, cur)}">{E(v.get("title","") if (EN["pages"].get(p, {}).get("title", "").split() or [""])[0] in ("Bring", "Join", "Apply", "Find", "Give") else tf("See {x}", x=lfirst(v.get("title",""))))}</a></div><div class="step"></div></article>'
    h += "</div>"
    if rest:
        h += f'<h3 class="side-h">{t("More about CMCB")}</h3><ul class="dir">' + "".join(f'<li><a href="{rel(p, cur)}">{E(v.get("title",""))}</a></li>' for p, v in rest) + "</ul>"
    return h

def give_block(cur):
    # F32 (round 5): one concrete reason comes first on every screen; F30: once and monthly are both direct actions; F31: destinations and language named
    lang = (f'<p class="note give-lang">{t("CMCB’s donation forms are in English.")} {t("For help in your language, contact the Development Office:")} '
            f'<a href="mailto:development@cmcb.org">development@cmcb.org</a>, <a href="tel:+16174827494" class="nw">617-482-7494</a>.</p>') if LANG != "en" else ""
    return f"""<section class="band yellow"><div class="wrap split">
<div><h2 style="margin-top:0">{t("Give online")}</h2>
<p class="give-why"><strong>{t("Your gift helps keep CMCB’s lessons, classes and music therapy within reach for Boston families.")}</strong></p>
<p>{t("Give once on CMCB’s donation page on cmcb.org, or every month on CMCB’s monthly donation form (a separate Blackbaud page). Gifts are tax-deductible; CMCB is a 501(c)(3) nonprofit.")}</p>
{lang}<p class="acts-row"><a class="door dark" href="{SITE['donate_live']}" rel="noopener">{t("Give once")}</a><a class="door dark" href="{E(SITE['monthly_live'])}" rel="noopener">{t("Give monthly")}</a></p>
<p><a href="{rel('/give/monthly/', cur)}">{t("How monthly giving works")}</a></p>
{"" if lang else f'<p class="note">{t("Questions about a gift? Development Office:")} <a href="mailto:development@cmcb.org">development@cmcb.org</a>, <a href="tel:+16174827494" class="nw">617-482-7494</a>.</p>'}</div>
<div><h2 style="margin-top:0">{t("Where a gift goes")}</h2><ul><li>{t("Financial aid for students who couldn’t pay full tuition")}</li><li>{t("Music in Boston Public Schools and community centers")}</li><li>{t("Paid jobs for teens in the Youth Employment Program")}</li><li>{t("The new Roxbury campus")}</li></ul></div>
</div></section>"""

# Search words people use that a page does not contain, per language (search keywords only, not page text)
SEARCH_ALIASES = {
    "/about/accessibility/": {"en": "wheelchair accessible elevator ramp disability disabled", "es": "silla de ruedas accesible accesibilidad ascensor elevador rampa discapacidad", "zh": "轮椅 无障碍 电梯 坡道 残障 残疾"},
    "/register/financial-aid/": {"en": "financial assistance scholarship scholarships tuition help discount", "es": "beca becas asistencia financiera ayuda descuento", "zh": "奖学金 助学金 经济援助 学费资助 资助 补助"},
    "/families/calendar/": {"en": "make-up makeup week closings snow holiday vacation", "es": "recuperación semana cierres nieve feriado vacaciones", "zh": "补课 补课周 停课 下雪 假期 放假"},
    "/register/tuition/": {"en": "price prices cost fees", "es": "precio precios costo cuotas", "zh": "价格 费用 收费"},
    "/about/contact/": {"en": "phone email address directions", "es": "teléfono correo dirección", "zh": "电话 邮箱 地址"},
}

def plain_words(h, minlen=3):
    """The distinct words of some HTML, for the search index: tags dropped, short words and numbers left out."""
    txt = html.unescape(re.sub(r"<[^>]+>", " ", h or "")).lower()
    return {w for w in re.findall(r"[\w’'-]+", txt) if (len(w) >= minlen and not w.isdigit()) or re.search(r"[\u3400-\u9fff]", w)}

def page_search():
    cur = "/search/"
    kw = lambda xs: " ".join(set(" ".join(xs).lower().split()))
    insts = lambda o: [i for i in o.get("instruments") or []] + [lcap(i) for i in o.get("instruments") or []]
    pwords = lambda p: " ".join(sorted(plain_words(p.get("description_html", "") or "") | set(" ".join([sec.get("instructor", "") or "" for sec in p.get("sections") or []] + [sec.get("course", "") or "" for sec in p.get("sections") or []]).lower().split())))
    # "y": result type for the type shortcuts; "e": English title and instrument words, so a misspelling finds its closest match in every language
    idx = [{"t": p["title"], "u": "/learn/" + p["slug"] + "/", "k": t("Class"), "y": "class", "e": " ".join([EN_TITLE.get(p["slug"], p["title"])] + list(p.get("instruments") or [])), "s": kw(insts(p) + [p.get("summary", ""), t(FORMATS.get(p.get("format", ""), ""))]), "b": pwords(p)} for p in PROGRAMS]
    shown = {"/learn/": t("Find a class"), "/about/people/": t("Our people"), "/events/": t("Events"), "/news/": t("News")}
    # pages: title and lede, plus section headings ("h", ranked above body text) and the distinct words of the body ("b")
    secs = lambda v: v.get("sections") if isinstance(v.get("sections"), list) else []
    idx += [{"t": shown.get(k, v.get("title", "")), "u": k, "k": t("Page"), "y": "page", "e": EN["pages"].get(k, {}).get("title", ""), "s": kw([v.get("title", ""), v.get("lede", ""), (SEARCH_ALIASES.get(k) or {}).get(LANG, "")]),
             "h": " · ".join(x.get("h", "") for x in secs(v) if x.get("h")),
             "b": " ".join(sorted(set().union(*[plain_words(x.get("body_html", "")) for x in secs(v)]) - set(kw([v.get("title", ""), v.get("lede", "")]).split())))} for k, v in PAGES.items()]
    idx += [{"t": v, "u": k, "k": t("Page"), "y": "page", "s": ""} for k, v in shown.items() if k not in PAGES]
    idx += [{"t": x["name"], "u": "/about/people/" + x["slug"] + "/", "k": t("Person") + (" · " + x["title"] if x.get("title") else ""), "y": "person", "e": " ".join(x.get("instruments") or []), "s": kw(insts(x) + [x.get("title", "")])} for x in PEOPLE]
    idx += [{"t": e["title"], "u": "/events/" + e["slug"] + "/", "k": t("Event") + (" · " + fdate(e.get("start", "")) if e.get("start") else ""), "y": "event", "s": kw([e.get("summary", "")])} for e in EVENTS.get("events", [])]
    idx += [{"t": n["title"], "u": "/news/" + n["slug"] + "/", "k": t("News") + (" · " + fdate(n.get("date", "")) if n.get("date") else ""), "y": "news", "s": "", **({"l": "en"} if LANG != "en" and not n.get("_loc_title") else {})} for n in NEWS]
    # one record per address: a program that is also a page keeps its first title and kind, with both keyword sets
    merged = {}
    for it in idx:
        if it["u"] in merged: merged[it["u"]]["s"] = kw([merged[it["u"]]["s"], it["s"], it["t"]])
        else: merged[it["u"]] = it
    idx = list(merged.values())
    for it in idx:
        it["u"] = rel(it["u"], cur)
        if it.get("e") == it["t"] or it.get("e") == "": del it["e"]
        for f in ("h", "b"):
            if f in it and not it[f]: del it[f]
    (DIST / "search").mkdir(parents=True, exist_ok=True)
    body = facade(cur, "Search", "Classes, people, events, news and pages.", [("Home", "/")])
    body += (f'<div class="wrap band"><form class="form" role="search" id="sform"><div class="field"><label for="q">Search the site</label><input id="q" name="q" type="search" autocomplete="off"></div></form><p class="count" id="scount" aria-live="polite"></p><div id="stypes" hidden></div>'
             f'<div class="empty" id="snone" hidden><div id="snear" hidden><h2 class="snear-h">{t("Closest matches")}</h2><ul class="results" id="snear-l"></ul></div><p style="margin-top:0">{t("Try a shorter word, or go straight to:")}</p><ul class="acts-row snone-links"><li><a class="btn" href="{rel("/learn/", cur)}">{t("Find a class")}</a></li><li><a class="btn" href="{rel("/events/", cur)}">{t("Events")}</a></li><li><a class="btn" href="{rel("/families/calendar/", cur)}">{t("School calendar and closings")}</a></li><li><a class="btn" href="{rel("/about/contact/", cur)}">{t("Contact")}</a></li><li><a class="btn" href="tel:+16174827494">{E(tf("Call {phone}", phone=SITE["phone"]))}</a></li></ul></div>'
             f'<section aria-labelledby="sres-h"><h2 class="sr" id="sres-h">{t("Search results")}</h2><ul class="results" id="sres"></ul></section>'
             f'<noscript><p>{t("Search needs JavaScript. Browse instead:")}</p><ul>' + "".join(f'<li><a href="{rel(u, cur)}">{t(n)}</a></li>' for n, u in [("Find a class", "/learn/"), ("Our people", "/about/people/"), ("Events", "/events/"), ("News", "/news/"), ("Current families", "/families/"), ("About CMCB", "/about/"), ("Contact", "/about/contact/")]) + f'</ul></noscript></div><script>window.CMCB_INDEX={js(idx)};</script>')
    write(cur, layout(cur, "Search", body))

def page_404():
    cur = "/404/"
    body = facade(cur, t("We couldn’t find that page"), t("This address isn’t on this concept site. It may have a typo, or the page may not exist here."), [("Home", "/")])
    body += f'<div class="wrap band split"><div><h2 style="margin-top:0">Try one of these</h2><ul><li><a href="{rel("/learn/", cur)}">Find a class</a></li><li><a href="{rel("/register/", cur)}">{t("How to register")}</a></li><li><a href="{rel("/events/", cur)}">Events</a></li><li><a href="{rel("/give/", cur)}">Give</a></li><li><a href="{rel("/about/contact/", cur)}">Contact</a></li></ul></div><div><h2 style="margin-top:0">Or search</h2><p><a class="door" href="{rel("/search/", cur)}">Search the site</a></p></div></div>'
    doc = layout(cur, t("Page not found"), body)
    write(cur, doc)
    if LANG != "en":
        return
    root = doc.replace('href="../', 'href="').replace('src="../', 'src="')
    if SITE_BASE:  # 404.html is served at whatever URL was missed, so its links must be absolute
        root = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/)', lambda m: f'{m.group(1)}="{SITE_BASE}', root)
    (DIST / "404.html").write_text(root, encoding="utf-8")

def redirect_pairs():
    m = [("/programs", "/learn/"), ("/classes-and-ensembles", "/learn/group-classes/"), ("/community-music-school", "/learn/"),
         ("/student-pathways", "/learn/pathways/"), ("/tuition-fees", "/register/tuition/"), ("/financial-aid", "/register/financial-aid/"),
         ("/how-to-register", "/register/"), ("/how-to-register/instrucciones-para-registrarse", "/es/register/"), ("/student-resources", "/families/resources/"),
         ("/cmcb-at-bls", "/community/schools/bls/"), ("/programs/cmcb-at-bls", "/community/schools/bls/"), ("/programs/music-therapy", "/music-therapy/"),
         ("/music-therapy-individual-sessions", "/music-therapy/individual-sessions/"), ("/music-therapy-workforce-training", "/music-therapy/training/"),
         ("/community-engagement-at-cmcb", "/community/"), ("/community-engagement-programs/school-partnerships", "/community/schools/"),
         ("/community-engagement-programs/community-partnerships", "/community/partners/"), ("/about/youth-employment-program", "/youth-employment/"),
         ("/our-town", "/youth-employment/"), ("/equity-and-inclusion-at-cmcb", "/about/equity/"), ("/about/staff", "/about/people/"),
         ("/about/faculty-staff", "/about/people/"), ("/staff", "/about/people/"), ("/staff-faculty", "/about/people/?group=leadership"),
         ("/about/board-and-corporation", "/about/people/?group=board"), ("/about/employment-opportunities", "/about/careers/"),
         ("/research-and-findings", "/about/reports/"), ("/support-cmcb/annual-report", "/about/reports/"), ("/fy22-donor-listing", "/about/reports/"),
         ("/marilla-macdill-award", "/about/awards/marilla-macdill/"), ("/videos", "/about/videos/"), ("/valuing-all-voices-campaign", "/about/roxbury/"),
         ("/contact-us", "/about/contact/"), ("/contact-us/thank-you-contact", "/about/contact/"), ("/donate", "/give/"), ("/support-cmcb", "/give/"),
         ("/support-cmcb/donate-monthly", "/give/monthly/"), ("/support-cmcb/giving-societies", "/give/societies/"),
         ("/support-cmcb/legacy-and-innovation-society", "/give/societies/"), ("/support-cmcb/support-from-foundations", "/give/foundations/"),
         ("/support-cmcb/gift-certificates", "/register/gift-certificates/"), ("/in-kind-donations", "/give/in-kind/"), ("/volunteer-opportunities", "/give/volunteer/"),
         ("/performathon-fundraising", "/give/performathon/"), ("/performathon-student-participation", "/give/performathon/"),
         ("/23-24-performathon-student-fundraiser-details", "/give/performathon/"), ("/sign-up-for-updates", "/newsletter/"),
         ("/sign-up-for-updates/thank-you-signup", "/newsletter/"), ("/privacy-policy", "/privacy/"), ("/calendar", "/events/"),
         ("/calendar/*", "/events/"), ("/wp-event/*", "/events/"), ("/event_category/*", "/events/"), ("/category/*", "/news/"),
         ("/news_category/*", "/news/"), ("/venue/*", "/events/"), ("/age/*", "/learn/"), ("/class/*", "/learn/"), ("/department/*", "/learn/"),
         ("/program-category/*", "/learn/"), ("/role/*", "/about/people/")]
    for p in PROGRAMS:
        m.append(("/programs/" + (p.get("old_slug") or p["slug"]), "/learn/" + p["slug"] + "/"))
    for x in PEOPLE:
        m.append(("/staff/" + x["slug"], "/about/people/" + x["slug"] + "/"))
    for e in EVENTS.get("events", []):
        if e.get("old_url"):
            m.append((e["old_url"].replace("https://cmcb.org", "").rstrip("/"), "/events/" + e["slug"] + "/"))
    for name in instruments():
        s = re.sub(r"[^a-z0-9]+", "-", name).strip("-")
        m.append(("/instrument/" + s, "/learn/instruments/" + s + "/"))
    seen, out = set(), []
    for a, b in m:  # first rule wins, so the hand-written exceptions above beat the generated ones
        k = a.rstrip("/")
        if k not in seen:
            seen.add(k); out.append((a, b))
    return out

def write_vercel_json(pairs):
    """vercel.json: real 301s for every old cmcb.org address (wildcards too), and noindex on every file.
    Vercel reads it before building, so commit it whenever it changes."""
    red = []
    for a, b in pairs:
        if a.endswith("/*"):
            red += [{"source": a[:-2] + x, "destination": b, "permanent": True} for x in ("", "/", "/(.*)")]
        else:
            a = a.rstrip("/") or "/"
            red += [{"source": a, "destination": b, "permanent": True}, {"source": a + "/", "destination": b, "permanent": True}]
    cfg = {
        "buildCommand": "python3 -I scripts/validate.py && python3 -I build.py",
        "outputDirectory": "dist", "installCommand": "", "framework": None, "trailingSlash": True,
        "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}],
        "redirects": red,
    }
    out = json.dumps(cfg, indent=1, ensure_ascii=False) + "\n"
    f = ROOT / "vercel.json"
    # Vercel reformats vercel.json in its build machine, so compare the settings, not the text.
    if ON_VERCEL and (not f.exists() or json.loads(f.read_text(encoding="utf-8")) != cfg):
        raise SystemExit("vercel.json is out of date: run python3 -I build.py on your computer and commit vercel.json")
    if not f.exists() or f.read_text(encoding="utf-8") != out:
        f.write_text(out, encoding="utf-8")

def redirects():
    lines = ["# Old cmcb.org URL -> new URL (301 unless noted). Netlify/Cloudflare _redirects format."]
    m = redirect_pairs()
    lines += [f"{a}{'' if a.endswith('*') else '/'}  {b}  301" for a, b in m]
    lines += ["/employee-resources/*  /404.html  410", "/12574-2/  /404.html  410", "/john-kleshinski-luncheon-2021/  /404.html  410"]
    (DIST / "_redirects").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # Hosts that ignore _redirects (GitHub Pages) get a small forwarding page at each old address.
    write_vercel_json(m)
    for a, b in m:
        if a.endswith("*") or ON_VERCEL:  # Vercel uses real redirects from vercel.json instead
            continue
        cur = a.rstrip("/") + "/"
        f = DIST / cur.strip("/") / "index.html"
        if f.exists():
            continue
        t = rel(b, cur)
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Moved</title><meta http-equiv="refresh" content="0; url={t}"><link rel="canonical" href="{t}"></head><body><p>This page has moved: <a href="{t}">continue</a>.</p></body></html>', encoding="utf-8")
    return len(m)

def main():
    KNOWN.update(["/", "/learn/", "/events/", "/news/", "/about/people/", "/search/"], PAGES.keys(),
                 ["/learn/" + p["slug"] + "/" for p in PROGRAMS], ["/news/" + n["slug"] + "/" for n in NEWS],
                 ["/events/" + e["slug"] + "/" for e in EVENTS.get("events", [])], ["/about/people/" + x["slug"] + "/" for x in PEOPLE])
    REDIRS.update({a.rstrip("/"): b for a, b in redirect_pairs() if "*" not in a})
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "assets", DIST / "assets")
    for code in LANGS:
        set_lang(code)
        page_home(); page_learn()
        for p in PROGRAMS: page_program(p)
        for n, ps in instruments().items(): page_instrument(n, ps)
        page_people(); page_events(); page_news(); page_search(); page_404()
        for path, pg in PAGES.items():
            if PFX + path not in BUILT: page_long(path, pg)
    set_lang("en")
    nr = redirects()
    sm = "".join(f"<url><loc>https://cmcb.org{u}</loc></url>" for u in BUILT)
    pdf = ROOT / "docs" / "cmcb-redesign-design-decisions.pdf"
    if pdf.exists():
        shutil.copyfile(pdf, DIST / pdf.name)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    print(f"built {len(BUILT)} pages, {nr} redirects -> {DIST}")

if __name__ == "__main__":
    main()
