#!/usr/bin/env python3
"""Build the CMCB concept site: content/*.json + templates below -> dist/.
Usage: python3 -I build.py   (no dependencies)"""
import json, re, shutil, datetime, html, os
from zoneinfo import ZoneInfo
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
C = ROOT / "content"
TODAY = datetime.datetime.now(ZoneInfo("America/New_York")).date()  # CMCB's clock, not the build server's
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

UNK = '<span class="unk">(unknown)</span>'
MARK = "\u2063UNK\u2063"
PLAIN_KEYS = {"status", "format", "day", "instruments", "min", "max", "slug", "old_slug", "next", "register_url", "start", "end", "category", "group", "image", "photo", "series", "type", "date", "youtube_id", "external_url", "lang"}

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
PROGRAMS = unwrap(load("programs.json", []))
PEOPLE = unwrap(load("people.json", []))
EVENTS = unwrap(load("events.json", {"series": [], "events": []}))
NEWS = unwrap(load("news.json", []))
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
    if _n.get("slug") == "a-j-gaudreau-featured-on-mix-104-1-good-vibe-tribe":
        _n["image"], _n["image_alt"] = "assets/img/a-j-gaudreau-mt-bc.jpg", "A.J. Gaudreau, CMCB clinical lead and music therapist, smiling in a checked shirt"
PAGES = load("pages.json", {})
VIDEOS = load("videos.json", [])
SCAFFOLD = ('<svg class="scaf" viewBox="0 0 200 520" preserveAspectRatio="none" aria-hidden="true">'
            '<g stroke="#1b1a17" stroke-width="5" stroke-linecap="square"><path d="M14 0V520M100 0V520M186 0V520"/>'
            '<path d="M8 70H192M8 190H192M8 310H192M8 430H192" stroke-width="4"/><path d="M14 190L100 310M100 70L186 190" stroke-width="3"/></g>'
            '<g fill="#b98c4a" stroke="#1b1a17" stroke-width="2"><rect x="4" y="60" width="192" height="12"/><rect x="4" y="300" width="192" height="12"/></g></svg>')
SITE = {
    "phone": "617-482-7494", "address": "34 Warren Avenue, Boston, MA 02116",
    "mail": "P.O. Box 171737, Boston, MA 02117",
    "registration": "registration@cmcb.org", "aid": "financialaid@cmcb.org",
    "asap": "https://cmcb.asapconnected.com/?org=5521",
    "donate_live": "https://cmcb.org/donate/",
    "social": [("Instagram", "https://www.instagram.com/communitymusiccenterofboston"),
               ("Facebook", "https://www.facebook.com/communitymusiccenter"),
               ("YouTube", "https://www.youtube.com/channel/UCOcVkq0OgqxA2od_qHH-iSg"),
               ("X", "https://twitter.com/cmcbdotorg")],
}
NAV = [("Learn", "/learn/"), ("Music Therapy", "/music-therapy/"), ("In the Community", "/community/"),
       ("Events", "/events/"), ("About", "/about/")]

# ---------- helpers ----------
def rel(target, cur):
    """Relative link from page path cur (like /learn/x/) to target (like /give/ or assets/x)."""
    depth = cur.strip("/").count("/") + 1 if cur.strip("/") else 0
    pre = "../" * depth
    if target.startswith(("http:", "https:", "mailto:", "tel:", "#")):
        return target
    t = target.lstrip("/")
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
        super().__init__(convert_charrefs=True); self.out = []; self.cur = cur; self.skip = 0
    def handle_starttag(self, t, a):
        if t in ("script", "style", "iframe"): self.skip += 1; return
        if t not in ALLOWED: return
        d = dict(a)
        if t == "a":
            href = (d.get("href") or "#").strip()
            for pre in ("https://cmcb.org", "http://cmcb.org", "https://www.cmcb.org", "http://www.cmcb.org"):
                if href.startswith(pre + "/"): href = href[len(pre):]
            if href.startswith("/"):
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
            self.out.append('<div class="tw"><table>')
        else:
            self.out.append(f"<{t}>")
    def handle_endtag(self, t):
        if t in ("script", "style", "iframe"): self.skip = max(0, self.skip - 1); return
        if t not in ALLOWED or t in ("br", "span"): return
        self.out.append("</table></div>" if t == "table" else f"</{t}>")
    def handle_data(self, d):
        if not self.skip: self.out.append(E(d, quote=False))

REDIRS = {}
KNOWN = set()

def internal(path, cur):
    """An old or new cmcb.org path -> a working link: new page if we build it, else the live site."""
    p = path.split("#")[0].split("?")[0]
    if re.search(r"\.[a-z0-9]{2,4}$", p, re.I) or p.startswith("/wp-"):
        return E("https://cmcb.org" + path)
    key = "/" + p.strip("/") + "/" if p.strip("/") else "/"
    if key in KNOWN: return rel(key, cur)
    if key.rstrip("/") in REDIRS: return rel(REDIRS[key.rstrip("/")], cur)
    return E("https://cmcb.org" + path)

def clean(h, cur):
    if not h: return ""
    p = Clean(cur); p.feed(h); return "".join(p.out)

def val(v):
    """A fact that may be {"value":..,"unknown":true}."""
    if isinstance(v, dict):
        return E(str(v.get("value", ""))) + (UNK if v.get("unknown") else "")
    return E(str(v)) if v is not None else ""

def fdate(s, fmt="%b %-d, %Y"):
    try: return datetime.date.fromisoformat(s[:10]).strftime(fmt)
    except Exception: return s or ""

def initials(n):
    return "".join(w[0] for w in n.split()[:2]).upper()

def plaque(rows, cls="facts"):
    items = "".join(f"<div><dt>{E(k)}</dt><dd>{v}</dd></div>" for k, v in rows if v)
    return f'<dl class="{cls}">{items}</dl>'

STATUS = {"open": "Open", "few": "Few spots", "waitlist": "Waitlist", "closed": "Closed", "opens": "Opens soon"}

def pstatus(p):
    secs = p.get("sections") or []
    if not secs: return "open" if p.get("format") in ("private", "semi-private", "therapy") else "opens"
    st = [s.get("status", "open") for s in secs]
    for k in ("open", "few", "waitlist", "opens", "closed"):
        if k in st: return k
    return "open"

def pill(s):
    return f'<span class="pill {E(s)}">{STATUS.get(s, s)}</span>'

# ---------- layout ----------
def js(o):
    return json.dumps(o).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")

def closings_json():
    out = []
    for e in EVENTS.get("events", []):
        if e.get("category") == "closing":
            out.append({"t": e.get("title", ""), "s": e.get("start", ""), "e": e.get("end", "")})
    return js(out)

def layout(cur, title, body, desc="", section=None, lang="en"):
    r = lambda t: rel(t, cur)
    nav = "".join(f'<li><a href="{r(u)}"' + (' aria-current="page"' if section == u else "") + f">{n}</a></li>" for n, u in NAV)
    soc = "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in SITE["social"])
    year = TODAY.year
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(title)} | Community Music Center of Boston</title>
<meta name="description" content="{E(desc or 'Community Music Center of Boston: music lessons, classes, ensembles and music therapy for every age, in Boston since 1910.')}">
<link rel="preload" href="{r('assets/fonts/archivo-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r('assets/site.css')}">
<link rel="icon" href="{r('assets/img/cmcb-mark.svg')}" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="concept">Unofficial redesign concept. Not affiliated with or published by CMCB. Facts are from cmcb.org as of {CONTENT_DATE.strftime('%b %-d, %Y')}. <a href="{r('cmcb-redesign-design-decisions.pdf')}">Why it looks like this (PDF)</a></div>
<div class="alert" id="closing" role="status" hidden><div class="wrap"><strong>Closed:</strong> <span id="closing-text"></span> <a href="{r('/families/calendar/')}" style="color:#fff">School calendar</a></div></div>
<div class="utility"><nav class="wrap" aria-label="Utility">
<a href="{r('/families/')}">Current families</a><a href="{r('/es/register/')}" lang="es">Español</a><a href="{r('/about/contact/')}">Contact</a><a href="{r('/search/')}">Search</a><a class="tel" href="tel:+16174827494">{SITE['phone']}</a>
</nav></div>
<header class="masthead"><div class="wrap">
<a class="brand" href="{r('/')}"><img src="{r('assets/img/cmcb-logo-black.svg')}" alt="Community Music Center of Boston home" width="353" height="71"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav aria-label="Main" style="display:contents"><ul class="nav" id="nav">{nav}</ul></nav>
<div class="acts"><a class="btn" href="{r('/give/')}">Give</a><a class="door" href="{r('/register/')}">Register</a></div>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="grid">
<div><h2>Community Music Center of Boston</h2>
<p class="addr">{SITE['address']}<br>In Boston's South End, near Back Bay station<br>Phone <a href="tel:+16174827494">{SITE['phone']}</a><br><a href="mailto:{SITE['registration']}">{SITE['registration']}</a></p>
<form class="news-form" data-demo="newsletter" novalidate><label class="sr" for="nl">Email for the newsletter</label><input id="nl" type="email" placeholder="Email for our newsletter" autocomplete="email"><button class="door" type="submit">Sign up</button><p class="sr" role="status" aria-live="polite"></p></form></div>
<div><h2>Learn</h2><ul><li><a href="{r('/learn/')}">Find a class</a></li><li><a href="{r('/register/')}">How to register</a></li><li><a href="{r('/register/tuition/')}">Tuition</a></li><li><a href="{r('/register/financial-aid/')}">Financial aid</a></li><li><a href="{r('/families/')}">Current families</a></li><li><a href="{r('/music-therapy/')}">Music therapy</a></li></ul></div>
<div><h2>About</h2><ul><li><a href="{r('/about/')}">About CMCB</a></li><li><a href="{r('/about/people/')}">People</a></li><li><a href="{r('/news/')}">News</a></li><li><a href="{r('/events/')}">Events</a></li><li><a href="{r('/about/careers/')}">Careers</a></li><li><a href="{r('/about/accessibility/')}">Accessibility</a></li></ul></div>
<div><h2>Support</h2><ul><li><a href="{r('/give/')}">Give</a></li><li><a href="{r('/give/monthly/')}">Give monthly</a></li><li><a href="{r('/give/volunteer/')}">Volunteer</a></li><li><a href="{r('/about/roxbury/')}">Roxbury campus</a></li></ul><h2 style="margin-top:18px">Follow</h2><ul>{soc}</ul></div>
</div>
<div class="small"><p>Accredited by the Accrediting Commission for Community and Precollegiate Arts Schools, an accredited institutional member of the National Association of Schools of Music, and a full member of the National Guild for Community Arts Education. A 501(c)(3) nonprofit.</p>
<p>© {year} Community Music Center of Boston · <a href="{r('/privacy/')}">Privacy</a> · <a href="{r('/about/accessibility/')}">Accessibility</a></p></div>
</div></footer>
<script>window.CMCB_CLOSINGS={closings_json()};</script>
<script src="{r('assets/site.js')}" defer></script>
</body>
</html>"""

def facade(cur, title, lede="", crumbs=None, extra="", cls=""):
    cr = ""
    if crumbs:
        cr = '<ol class="crumbs">' + "".join(f'<li><a href="{rel(u, cur)}">{E(n)}</a></li>' for n, u in crumbs) + "</ol>"
    ld = f'<p class="lede">{lede}</p>' if lede else ""
    return f'<section class="facade {cls}"><div class="wrap"><nav aria-label="Breadcrumb">{cr}</nav><h1>{E(title)}</h1>{ld}{extra}</div></section>'

LEARN_UP = "../" if CLEAN_URLS else "../index.html"

def write(cur, doc):
    p = DIST / cur.strip("/") / "index.html" if cur.strip("/") else DIST / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    doc = re.sub(r'="([^"]*)"', lambda m: '="' + m.group(1).replace(MARK, "") + '"', doc) if MARK in doc else doc
    p.write_text(doc.replace(MARK, UNK), encoding="utf-8")
    BUILT.append(cur)

BUILT = []

# ---------- data derived ----------
AGES = [("0-3", "Babies & toddlers (0–3)", 0, 3), ("4-6", "Young children (4–6)", 4, 6), ("7-12", "Kids (7–12)", 7, 12),
        ("13-18", "Teens (13–18)", 13, 18), ("adult", "Adults (18+)", 18, 120)]
FORMATS = {"private": "Private lessons", "semi-private": "Semi-private lessons", "group-class": "Group classes",
           "ensemble": "Ensembles", "seminar": "Seminars", "therapy": "Music therapy", "partner": "Partner programs"}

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

def days(p):
    return sorted({(s.get("day") or "").split()[0] for s in p.get("sections") or [] if s.get("day")})

def program_row(p, cur):
    st = pstatus(p)
    a = (p.get("ages") or {}).get("label", "")
    pr = p.get("price") or {}
    d = ", ".join(days(p)) or ("Scheduled with your teacher" if p.get("format") in ("private", "semi-private") else "Days to be announced")
    ghost = " ghost" if st in ("waitlist", "closed") else ""
    data = f'data-age="{" ".join(age_keys(p))}" data-inst="{E("|".join(i.lower() for i in p.get("instruments") or []))}" data-format="{E(p.get("format",""))}" data-day="{E(" ".join(x.lower() for x in days(p)))}" data-open="{1 if st in ("open","few") else 0}"'
    return (f'<li class="row{ghost}" {data}><h3><a href="{rel("/learn/" + p["slug"] + "/", cur)}">{E(p["title"])}</a></h3>'
            f'<p class="meta">{E(a)} · {E(FORMATS.get(p.get("format",""), ""))} · {E(d)} · {E(p.get("location",""))}</p>'
            f'<div class="price"><b>{E(pr.get("amount",""))}</b><span class="note">{E(pr.get("unit",""))}</span><br>{pill(st)}</div></li>')

# ---------- pages ----------
def page_home():
    cur = "/"
    r = lambda t: rel(t, cur)
    inst = instruments()
    io = "".join(f'<option value="{E(k)}">{E(k.capitalize())}</option>' for k in inst)
    ao = "".join(f'<option value="{k}">{E(l)}</option>' for k, l, *_ in AGES)
    dayo = "".join(f'<option value="{d.lower()}">{d}</option>' for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    houses = [
        ("Lessons &amp; classes", "Private lessons in 30+ instruments, group classes and ensembles at our South End home.",
         [("Ages", "5 months to adult"), ("Lessons from", "$61"), ("Classes from", "$480 / semester"), ("Aid", "Every program")],
         "/learn/", "Find a class"),
        ("Music therapy", "Board-certified music therapists working toward goals like communication, movement and well-being.",
         [("Ages", "All ages"), ("First visit", "Free assessment"), ("Cost", "Reduced rates on request")],
         "/music-therapy/", "Start here"),
        ("In schools &amp; neighborhoods", "Music in Boston Public Schools, charter and parochial schools, and community centers.",
         [("Schools and sites", "30+" + UNK), ("When", "In school, after school, summer"), ("Where", "Across Boston")],
         "/community/", "Partner with us"),
        ("Youth employment", "Paid jobs for teens: teaching assistants, event crew and more, with mentoring and college and career prep.",
         [("Who", "Teens"), ("Pay", "$18.20 an hour" + UNK), ("Includes", "Training, mentoring")],
         "/youth-employment/", "Apply"),
    ]
    hh = ""
    for i, (t, d, rows, u, cta) in enumerate(houses):
        no = '<span class="no" aria-hidden="true">34</span>' if i == 0 else ""
        hh += (f'<article class="house h{i}"><div class="cap"></div><div class="dentil"></div><div class="in"><h2>{t}</h2><p>{d}</p>'
               f'<dl class="plaque">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"
               f'{no}<a class="door" href="{r(u)}">{cta}</a></div><div class="step"></div></article>')
    hh += (f'<article class="house scaffold">{SCAFFOLD}<div class="in"><div class="sign"><h2>Roxbury campus</h2><p>A second CMCB home is going up in Nubian Square. <a href="{r("/about/roxbury/")}">See the plans</a>.</p>'
           f'<dl class="plaque"><div><dt>Opens</dt><dd>2027{UNK}</dd></div><div><dt>Goal</dt><dd>$20 million{UNK}</dd></div><div><dt>Raised</dt><dd>$17 million+{UNK}</dd></div></dl>'
           f'<p><a href="{r("/give/volunteer/")}">Or volunteer</a></p></div>'
           f'<a class="door" href="{r("/give/")}">Give to Roxbury</a></div><div class="step"></div></article>')
    upcoming = sorted([e for e in EVENTS.get("events", []) if (e.get("end") or e.get("start") or "")[:10] >= TODAY.isoformat()], key=lambda e: e.get("start", ""))  # the browser hides ones that have finished and shows the next 6
    wins = "".join(event_window(e, cur) for e in upcoming) + '<li class="empty"' + (" hidden" if upcoming else "") + '>No events are listed yet. See the <a href="' + r("/events/") + '">full calendar</a>.</li>'
    stories = NEWS[:5]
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
</div></section>
<section class="block" aria-label="Ways into CMCB"><div class="wrap"><div class="houses">{hh}</div></div><div class="sidewalk" aria-hidden="true"></div></section>
<section class="band iron"><div class="wrap">
<div class="split" style="align-items:end"><div><h2 style="margin-top:0;color:#fff">This week at CMCB</h2><p>Lit windows are happening today. Recitals and concerts are free unless noted.</p></div>
<p style="text-align:right"><a class="door" href="{r('/events/')}">Full calendar</a></p></div>
<ul class="windows" data-max="6">{wins}</ul>
</div></section>
<section class="band"><div class="wrap split">
<div><h2 style="margin-top:0">An ecosystem, not a single class</h2>
<p>A student who walks into CMCB can stay for life: early childhood classes, then lessons and ensembles, then Pathways for serious teens, a paid job in our Youth Employment Program, and adult bands later on. We are the largest outside provider of arts education to Boston Public Schools.</p>
<dl class="plaque wide"><div><dt>Founded</dt><dd>1910</dd></div><div><dt>Students each week</dt><dd>2,500{UNK}</dd></div><div><dt>Schools and sites across Boston</dt><dd>30+{UNK}</dd></div><div><dt>Accredited by</dt><dd>NASM and ACCPAS</dd></div></dl></div>
<figure class="quote"><div><blockquote>“CMCB’s focus on the joy of music and not necessarily where one ends up with music is really important. Anyone can come here and enjoy music. I think so many music schools eliminate people and CMCB brings together.”</blockquote>
<figcaption><b>Catherine Infantino</b>, CMCB parent</figcaption></div></figure>
</div></section>
<section class="band ruled"><div class="wrap">
<div class="split" style="align-items:end"><h2 style="margin-top:0">News</h2><p style="text-align:right"><a class="btn" href="{r('/news/')}">All news</a></p></div>
<div class="stories">{st}</div></div></section>
"""
    write(cur, layout(cur, "Music lessons, classes and therapy in Boston", body))

def story_card(n, cur, lead=False):
    img = f'<img src="{rel(n["image"], cur)}" alt="{E(n.get("image_alt",""))}" loading="lazy">' if n.get("image") else ""
    t = {"story": "Story", "announcement": "Announcement", "press": "In the press"}.get(n.get("type"), "Story")
    bits = [f'<span class="type">{t}</span>']
    if n.get("date"): bits.append(f'<time datetime="{E(n["date"])}">{fdate(n["date"])}</time>')
    if n.get("outlet"): bits.append(E(n["outlet"]))
    return (f'<article class="story{" lead" if lead else ""}{"" if img else " noimg"}">{img}'
            f'<h3><a href="{rel("/news/" + n["slug"] + "/", cur)}">{E(n["title"])}</a></h3><p class="meta">{"".join(f"<span>{x}</span>" for x in bits)}</p><p>{E(n.get("excerpt",""))}</p></article>')

def event_window(e, cur):
    s = e.get("start", ""); en = e.get("end", "") or s
    try: d = datetime.datetime.fromisoformat(s)
    except Exception: d = None
    mon = d.strftime("%b") if d else ""; day = d.strftime("%-d") if d else ""
    tm = "All day" if e.get("all_day") or not d else d.strftime("%-I:%M %p").replace(":00", "").lower()
    wk = d.strftime("%a") if d else ""
    v = (e.get("venue") or {}).get("name", "")
    cls = "closing" if e.get("category") == "closing" else ""
    return (f'<li class="win {cls}" data-start="{E(s)}" data-end="{E(en)}"><div class="when"><span>{mon}</span><b>{day}</b><span>{wk}</span></div>'
            f'<div><h3><a href="{rel("/events/" + e["slug"] + "/", cur)}">{E(e["title"])}</a></h3><p>{E(tm)}{" · " + E(v) if v else ""}{" · " + E(e.get("cost","")) if e.get("cost") else ""}</p><p class="state"></p></div></li>')

def page_learn():
    cur = "/learn/"
    pg = PAGES.get(cur, {})
    inst = instruments()
    rows = "".join(program_row(p, cur) for p in sorted(PROGRAMS, key=lambda p: (pstatus(p) in ("waitlist", "closed"), p["title"])))
    ao = "".join(f'<option value="{k}">{E(l)}</option>' for k, l, *_ in AGES)
    io = "".join(f'<option value="{E(k)}">{E(k.capitalize())}</option>' for k in inst)
    fo = "".join(f'<option value="{k}">{E(v)}</option>' for k, v in FORMATS.items() if any(p.get("format") == k for p in PROGRAMS))
    do = "".join(f'<option value="{d.lower()}">{d}</option>' for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    lede = E(pg.get("lede", "Every class, lesson and ensemble in one list. Filter by age, instrument, format or day; your choices stay in the address bar, so you can share them."))
    sub = [("Private lessons", "/learn/private-lessons/"), ("Group classes", "/learn/group-classes/"), ("Ensembles", "/learn/ensembles/"),
           ("Early childhood", "/learn/early-childhood/"), ("Teens & Pathways", "/learn/teens/"), ("Adults", "/learn/adults/"), ("Summer", "/learn/summer/")]
    chips = '<ul class="chips">' + "".join(f'<li><a href="{rel(u, cur)}">{E(n)}</a></li>' for n, u in sub) + "</ul>"
    body = facade(cur, "Find a class", lede, [("Home", "/")], extra=f'<div style="margin-top:20px">{chips}</div>') + f"""
<div class="wrap finder">
<form class="facets" id="facets" aria-label="Filter classes">
<fieldset><legend><label for="f-age">Age</label></legend><select id="f-age" name="age"><option value="">Any age</option>{ao}</select></fieldset>
<fieldset><legend><label for="f-inst">Instrument or subject</label></legend><select id="f-inst" name="instrument"><option value="">Any</option>{io}</select></fieldset>
<fieldset><legend><label for="f-format">Format</label></legend><select id="f-format" name="format"><option value="">Any format</option>{fo}</select></fieldset>
<fieldset><legend><label for="f-day">Day</label></legend><select id="f-day" name="day"><option value="">Any day</option>{do}</select></fieldset>
<label class="check"><input type="checkbox" name="open" value="1" id="f-open"> Only show classes with spots</label>
<button class="btn" type="reset" id="f-reset">Clear filters</button>
</form>
<section aria-labelledby="count"><h2 class="sr">Results</h2><p class="count" id="count" aria-live="polite">{len(PROGRAMS)} programs</p>
<ul class="results" id="results">{rows}</ul>
<div class="empty" id="none" hidden><h3 style="margin-top:0">Nothing matches all of that</h3><p>Try fewer filters, or ask Student Services: {SITE['phone']} ext 54, <a href="mailto:{SITE['registration']}">{SITE['registration']}</a>. Private lessons can be scheduled around almost any week.</p></div>
<p class="note" style="margin-top:18px">Prices are per student. Financial aid is available for every program. <a href="{rel('/register/financial-aid/', cur)}">How aid works</a>.</p>
</section></div>"""
    write(cur, layout(cur, "Find a class", body, section="/learn/"))
    write("/learn/find/", f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Find a class</title><meta http-equiv="refresh" content="0; url={LEARN_UP}"><script>location.replace("{LEARN_UP}"+location.search)</script></head><body><a href="{LEARN_UP}">Find a class</a></body></html>')

def page_program(p):
    cur = f"/learn/{p['slug']}/"
    st = pstatus(p)
    pr = p.get("price") or {}
    secs = p.get("sections") or []
    reg = next((s.get("register_url") for s in secs if s.get("register_url")), "") or SITE["asap"]
    first = secs[0] if secs else {}
    facts = plaque([("Ages", E((p.get("ages") or {}).get("label", ""))), ("Format", E(FORMATS.get(p.get("format", ""), ""))),
                    ("Term", E(first.get("term", ""))), ("When", E(" ".join(x for x in [first.get("day", ""), first.get("time", "")] if x))),
                    ("Where", E(p.get("location", ""))), ("Price", E(pr.get("amount", "")) + (f'<br><small>{E(pr.get("unit",""))}</small>' if pr.get("unit") else "")),
                    ("Status", pill(st))])
    cta = (f'<p style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap"><a class="door" href="{E(reg)}" rel="noopener">'
           + ("Join the waitlist" if st == "waitlist" else "Register") + f'</a><a class="btn" href="{rel("/register/financial-aid/", cur)}">Financial aid</a></p>')
    parts = []
    if p.get("image"):
        parts.append(f'<img src="{rel(p["image"], cur)}" alt="{E(p.get("image_alt",""))}" style="margin-bottom:24px">')
    parts.append(clean(p.get("description_html", ""), cur))
    if p.get("expect"):
        parts.append("<h2>What to expect</h2><ul>" + "".join(f"<li>{E(x)}</li>" for x in p["expect"]) + "</ul>")
    pq = p.get("prerequisite") or {}
    if pq.get("text") or p.get("audition"):
        parts.append("<h2>Before you join</h2>" + (f"<p>{E(pq.get('text',''))}</p>" if pq.get("text") else "") + (f"<p><strong>Audition:</strong> {E(p['audition'])}</p>" if p.get("audition") else ""))
    if secs:
        rows = "".join(f"<tr><td>{E(s.get('term',''))}</td><td>{E(s.get('day',''))}</td><td class='r'>{E(s.get('time',''))}</td><td class='r num'>{fdate(s.get('start',''),'%b %-d')}–{fdate(s.get('end',''),'%b %-d')}</td><td>{E(s.get('instructor',''))}</td><td>{pill(s.get('status','open'))}</td></tr>" for s in secs)
        parts.append(f'<h2>Sections</h2><div class="table-wrap"><table class="data"><thead><tr><th>Term</th><th>Day</th><th>Time</th><th>Dates</th><th>Teacher</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table></div>')
    if p.get("materials"):
        parts.append(f"<h2>What to bring</h2><p>{E(p['materials'])}</p>")
    if p.get("performance"):
        parts.append(f"<h2>Performances</h2><p>{E(p['performance'])}</p>")
    if pr.get("midyear") or pr.get("dropin"):
        parts.append("<h2>Other ways to join</h2><ul>" + (f"<li>Join mid-year: {E(pr['midyear'])}</li>" if pr.get("midyear") else "") + (f"<li>Drop in: {E(pr['dropin'])}</li>" if pr.get("dropin") else "") + "</ul>")
    if p.get("faq"):
        parts.append("<h2>Questions</h2>" + "".join(f"<details><summary><strong>{E(f.get('q',''))}</strong></summary><p>{E(f.get('a',''))}</p></details>" for f in p["faq"]))
    if p.get("stale_note"):
        parts.append(f'<p class="note"><strong>Note for CMCB:</strong> {E(p["stale_note"])}{UNK}</p>')
    nxt = next((q for q in PROGRAMS if q["slug"] == p.get("next")), None)
    side = f'<h2 style="font-size:1.2rem;margin-top:0">Questions?</h2><p>Student Services<br><a href="tel:+16174827494">{SITE["phone"]} ext 54</a><br><a href="mailto:{SITE["registration"]}">{SITE["registration"]}</a></p>'
    if nxt:
        side += f'<h2 style="font-size:1.2rem">Next step</h2><p><a href="{rel("/learn/" + nxt["slug"] + "/", cur)}">{E(nxt["title"])}</a></p>'
    side += f'<p><a href="{rel("/learn/", cur)}">All classes</a></p>'
    body = facade(cur, p["title"], E(p.get("summary", "")), [("Home", "/"), ("Learn", "/learn/")], extra=facts + cta)
    body += f'<div class="wrap read"><aside class="toc" aria-label="Help">{side}</aside><div class="prose">{"".join(parts)}</div></div>'
    write(cur, layout(cur, p["title"], body, p.get("summary", ""), section="/learn/"))

def page_instrument(name, progs):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    cur = f"/learn/instruments/{slug}/"
    teach = [x for x in PEOPLE if any(name.lower() == i.lower() for i in x.get("instruments") or [])]
    rows = "".join(program_row(p, cur) for p in progs)
    tl = "".join(person_card(x, cur) for x in teach[:12])
    body = facade(cur, name.capitalize(), f"Every way to learn {E(name)} at CMCB: private lessons, classes and ensembles.", [("Home", "/"), ("Learn", "/learn/")])
    body += f'<div class="wrap band"><h2 style="margin-top:0">Programs</h2><ul class="results">{rows}</ul>'
    if tl: body += f'<h2>Teachers</h2><ul class="people">{tl}</ul>'
    body += f'<p style="margin-top:28px"><a class="door" href="{rel("/learn/?instrument=" + name.lower(), cur)}">Filter all classes</a></p></div>'
    write(cur, layout(cur, f"{name.capitalize()} lessons and classes", body, section="/learn/"))
    return slug

def person_card(x, cur):
    ph = f'<img src="{rel(x["photo"], cur)}" alt="{E(x.get("photo_alt",""))}" loading="lazy">' if x.get("photo") else f'<span aria-hidden="true">{E(initials(x["name"]))}</span>'
    sub = x.get("title") or ", ".join(x.get("instruments") or [])
    return f'<li class="person" data-group="{E(x.get("group",""))}"><div class="ph">{ph}</div><h3><a href="{rel("/about/people/" + x["slug"] + "/", cur)}">{E(x["name"])}</a></h3><p>{E(sub)}</p></li>'

def page_people():
    cur = "/about/people/"
    groups = [("leadership", "Leadership"), ("staff", "Staff"), ("faculty", "Faculty"), ("board", "Board"), ("corporation", "Corporation")]
    chips = '<ul class="chips" id="pchips"><li><button type="button" aria-pressed="true" data-g="">Everyone</button></li>' + "".join(f'<li><button type="button" aria-pressed="false" data-g="{k}">{n}</button></li>' for k, n in groups if any(p.get("group") == k for p in PEOPLE)) + "</ul>"
    cards = "".join(person_card(x, cur) for x in sorted(PEOPLE, key=lambda x: ([g for g, _ in groups].index(x.get("group", "staff")) if x.get("group") in [g for g, _ in groups] else 9, x["name"].split()[-1])))
    body = facade(cur, "Our people", "Teachers, therapists, staff and the board who keep CMCB running.", [("Home", "/"), ("About", "/about/")])
    secs = ""
    for k, n in groups:
        mine = [x for x in PEOPLE if x.get("group") == k]
        if mine:
            secs += f'<section class="pgroup" data-group="{k}"><h2>{n}</h2><ul class="people">' + "".join(person_card(x, cur) for x in sorted(mine, key=lambda x: x["name"].split()[-1])) + "</ul></section>"
    body += f'<div class="wrap band">{chips}<div id="plist">{secs}</div></div>'
    write(cur, layout(cur, "Our people", body, section="/about/"))
    for x in PEOPLE:
        c2 = f"/about/people/{x['slug']}/"
        rows = plaque([("Role", E(x.get("title", ""))), ("Teaches", E(", ".join(x.get("instruments") or []))), ("Ages", E(x.get("ages", ""))), ("Languages", E(", ".join(x.get("languages") or [])))])
        bio = clean(x.get("bio_html", ""), c2) or f"<p>{E(x.get('bio',''))}</p>"
        edu = ("<h2>Education</h2><ul>" + "".join(f"<li>{E(e)}</li>" for e in x["education"]) + "</ul>") if x.get("education") else ""
        ph = f'<img src="{rel(x["photo"], c2)}" alt="{E(x.get("photo_alt",""))}">' if x.get("photo") else ""
        progs = [p for p in PROGRAMS if any(x["name"] in (s.get("instructor") or "") for s in p.get("sections") or [])]
        pl = ("<h2>Classes</h2><ul>" + "".join(f'<li><a href="{rel("/learn/" + p["slug"] + "/", c2)}">{E(p["title"])}</a></li>' for p in progs) + "</ul>") if progs else ""
        side = ph + (f'<p style="margin-top:14px"><a href="mailto:{E(x["email"])}">{E(x["email"])}</a></p>' if x.get("email") else "")
        body2 = facade(c2, x["name"], E(x.get("title", "")), [("Home", "/"), ("About", "/about/"), ("People", "/about/people/")], extra=rows)
        body2 += f'<div class="wrap read"><aside class="toc" style="border:0">{side}</aside><div class="prose">{bio}{edu}{pl}</div></div>'
        write(c2, layout(c2, x["name"], body2, x.get("bio", ""), section="/about/"))

def page_events():
    cur = "/events/"
    evs = sorted(EVENTS.get("events", []), key=lambda e: e.get("start", ""))
    up = [e for e in evs if (e.get("end") or e.get("start", ""))[:10] >= TODAY.isoformat()]
    past = [e for e in evs if e not in up][-12:]
    series = EVENTS.get("series", [])
    chips = '<ul class="chips" id="echips"><li><button type="button" aria-pressed="true" data-c="">All</button></li>' + "".join(f'<li><button type="button" aria-pressed="false" data-c="{c}">{n}</button></li>' for c, n in [("concert", "Concerts"), ("recital", "Recitals"), ("community-conversation", "Talks"), ("special", "Special events"), ("closing", "Closings")] if any(e.get("category") == c for e in up)) + "</ul>"
    def wl(lst, here=cur): return "".join(event_window(e, here).replace('<li class="win', f'<li data-cat="{E(e.get("category",""))}" class="win', 1) for e in lst)
    sl = "".join(f'<li><a href="{rel("/events/series/" + s["slug"] + "/", cur)}">{E(s["title"])}</a></li>' for s in series)
    body = facade(cur, "Events", "Recitals, concerts, talks and school closings. Lit windows are today; warm ones are this week.", [("Home", "/")])
    body += f'<section class="band iron"><div class="wrap"><h2 class="sr">Upcoming events</h2>{chips}<ul class="windows" id="ewins">{wl(up) or "<li>No upcoming events are listed.</li>"}</ul></div></section>'
    body += f'<div class="wrap band split"><div><h2 style="margin-top:0">Series</h2><ul>{sl}</ul></div><div><h2 style="margin-top:0">Recently</h2><ul class="windows" id="epast">{wl(past)}</ul></div></div>'
    write(cur, layout(cur, "Events", body, section="/events/"))
    for e in evs:
        c2 = f"/events/{e['slug']}/"
        v = e.get("venue") or {}
        try: d = datetime.datetime.fromisoformat(e.get("start", ""))
        except Exception: d = None
        try: d2 = datetime.datetime.fromisoformat(e.get("end", ""))
        except Exception: d2 = None
        when = (d.strftime("%A, %B %-d, %Y") if d else "") + ("" if e.get("all_day") or not d else " · " + d.strftime("%-I:%M %p").lower() + (("–" + d2.strftime("%-I:%M %p").lower()) if d2 else ""))
        rows = plaque([("When", E(when)), ("Where", E(v.get("name", "")) + (f"<br><small>{E(v.get('address',''))}</small>" if v.get("address") else "")), ("Cost", E(e.get("cost", "") or "Free"))])
        ser = next((s for s in series if s["slug"] == e.get("series")), None)
        x = f'<p>{E(e.get("summary",""))}</p>'
        if e.get("register_url"): x += f'<p><a class="door" href="{E(e["register_url"])}" rel="noopener">Register or get tickets</a></p>'
        if ser: x += f'<p>Part of <a href="{rel("/events/series/" + ser["slug"] + "/", c2)}">{E(ser["title"])}</a>.</p>'
        if v.get("address") and not v.get("online"): x += f'<h2>Getting here</h2><p>{E(v.get("address"))}. Back Bay station (Orange Line, commuter rail) is a 5-minute walk; the #10 bus stops on Warren Ave nearby{UNK}.</p>'
        img = f'<img src="{rel(e["image"], c2)}" alt="{E(e.get("image_alt",""))}">' if e.get("image") else ""
        body2 = facade(c2, e["title"], "", [("Home", "/"), ("Events", "/events/")], extra=rows)
        body2 += f'<div class="wrap read"><aside class="toc">{img}<p><a href="{rel("/events/", c2)}">All events</a></p></aside><div class="prose">{x}</div></div>'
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
    cards = "".join(story_card(n, cur, lead=(i == 0)).replace('<article class="story', f'<article data-t="{E(n.get("type","story"))}" class="story', 1) for i, n in enumerate(NEWS))
    body = facade(cur, "News", "Stories from our students and teachers, announcements, and CMCB in the press.", [("Home", "/")])
    body += f'<div class="wrap band">{chips}<div class="stories" id="nlist">{cards}</div></div>'
    write(cur, layout(cur, "News", body))
    for n in NEWS:
        c2 = f"/news/{n['slug']}/"
        t = {"story": "Story", "announcement": "Announcement", "press": "In the press"}.get(n.get("type"), "Story")
        img = f'<img src="{rel(n["image"], c2)}" alt="{E(n.get("image_alt",""))}" style="margin-bottom:24px">' if n.get("image") else ""
        ext = f'<p><a class="door" href="{E(n["external_url"])}" rel="noopener">Read it at {E(n.get("outlet") or "the source")}</a></p>' if n.get("external_url") else ""
        meta = f'<p class="lede">{t} · <time datetime="{E(n.get("date",""))}">{fdate(n.get("date",""), "%B %-d, %Y")}</time>{(" · " + E(n["outlet"])) if n.get("outlet") else ""}</p>'
        body2 = facade(c2, n["title"], "", [("Home", "/"), ("News", "/news/")], extra=meta)
        body2 += f'<div class="wrap read"><aside class="toc"><p><a href="{rel("/news/", c2)}">All news</a></p></aside><div class="prose">{img}{clean(n.get("body_html",""), c2) or "<p>" + E(n.get("excerpt","")) + "</p>"}{ext}</div></div>'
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
    "/about/contact/": [("name", "Your name", "text", True), ("email", "Email", "email", True), ("phone", "Phone (optional)", "tel", False), ("topic", "What is it about?", "select:Registration|Financial aid|Music therapy|School partnership|Giving|Something else", True), ("msg", "Message", "textarea", True)],
    "/give/volunteer/": [("name", "Your name", "text", True), ("email", "Email", "email", True), ("when", "When can you help?", "select:Weekdays|Evenings|Weekends|Events only", True), ("how", "How would you like to help?", "textarea", False)],
    "/give/in-kind/": [("name", "Your name", "text", True), ("email", "Email", "email", True), ("item", "What would you like to give?", "textarea", True), ("receipt", "Do you need a tax receipt?", "select:Yes|No", True)],
    "/community/bring-cmcb/": [("name", "Your name", "text", True), ("org", "School or organization", "text", True), ("email", "Email", "email", True), ("hood", "Neighborhood", "text", False), ("msg", "What are you hoping for?", "textarea", True)],
    "/newsletter/": [("email", "Email", "email", True), ("lang", "Language", "select:English|Español|中文", False)],
}

def form_html(path, cur):
    fs = ""
    for k, lab, typ, req in FORM_PAGES[path]:
        rq = " required" if req else ""
        star = "" if req else ""
        if typ.startswith("select:"):
            opts = "".join(f"<option>{E(o)}</option>" for o in typ[7:].split("|"))
            ctl = f'<select id="f-{k}" name="{k}"{rq}><option value="">Choose one</option>{opts}</select>'
        elif typ == "textarea":
            ctl = f'<textarea id="f-{k}" name="{k}"{rq}></textarea>'
        else:
            ctl = f'<input id="f-{k}" name="{k}" type="{typ}"{rq} autocomplete="{ {"email":"email","name":"name","tel":"tel"}.get(typ if typ!="text" else k, "off") }">'
        fs += f'<div class="field"><label for="f-{k}">{E(lab)}{star}</label>{ctl}<p class="err" hidden></p></div>'
    return f'<form class="form" data-demo="form" novalidate>{fs}<p><button class="door" type="submit">Send</button></p><div class="success" role="status" hidden><strong>Thanks, that worked.</strong> This concept site doesn\'t send anything; on the live site this form would reach CMCB\'s staff, who reply within two business days{UNK}.</div></form>'

def page_long(path, pg):
    cur = path
    secs = pg.get("sections") or []
    toc = "".join(f'<li><a href="#s{i}">{E(s.get("h",""))}</a></li>' for i, s in enumerate(secs) if s.get("h"))
    content = ""
    if pg.get("image"):
        content += f'<img src="{rel(pg["image"], cur)}" alt="{E(pg.get("image_alt",""))}" style="margin-bottom:24px">'
    for i, s in enumerate(secs):
        content += (f'<h2 id="s{i}">{E(s.get("h",""))}</h2>' if s.get("h") else "") + clean(s.get("body_html", ""), cur)
    if path in FORM_PAGES:
        content += "<h2>Get in touch</h2>" + form_html(path, cur)
    if path == "/families/calendar/":
        cl = [e for e in EVENTS.get("events", []) if e.get("category") in ("closing", "make-up-week")]
        content += "<h2>Closings and make-up weeks</h2>" + (f'<ul class="windows">{"".join(event_window(e, cur) for e in cl)}</ul>' if cl else "<p>No closings are listed right now.</p>")
    if path == "/about/videos/" and VIDEOS:
        content += '<div class="cols3" style="margin-top:20px">' + "".join(f'<figure style="margin:0"><a class="video" href="https://www.youtube.com/watch?v={E(v["youtube_id"])}" rel="noopener"><img src="https://i.ytimg.com/vi/{E(v["youtube_id"])}/hqdefault.jpg" alt="" loading="lazy"><span>Watch on YouTube</span></a><figcaption><strong>{E(v.get("title",""))}</strong>{(" · " + E(v["date"])) if v.get("date") else ""}<br>{E(v.get("caption",""))}</figcaption></figure>' for v in VIDEOS if v.get("youtube_id")) + "</div>"
    hub = hub_children(path, cur)
    if hub:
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
        content += "<h2>Programs</h2>" + (f'<ul class="results">{"".join(program_row(p, cur) for p in lst)}</ul>' if lst else "<p>Nothing is listed for this yet. Call Student Services at " + SITE["phone"] + " ext 54.</p>")
    sec = "/" + path.strip("/").split("/")[0] + "/"
    cls = "therapy" if sec == "/music-therapy/" else ""
    upd = f'<p>Last updated {fdate(pg.get("updated", TODAY.isoformat()), "%B %-d, %Y")}</p>'
    tocb = f'<aside class="toc" aria-label="On this page"><ol>{toc}</ol>{upd}</aside>' if toc else f'<aside class="toc">{upd}</aside>'
    body = facade(cur, pg.get("title", ""), E(pg.get("lede", "")).replace("&lt;span data-unknown&gt;&lt;/span&gt;", UNK), crumbs_for(path), cls=cls)
    if path == "/give/":
        body += give_block(cur)
    body += f'<div class="wrap read">{tocb}<div class="prose">{content}</div></div>'
    write(cur, layout(cur, pg.get("title", ""), body, pg.get("lede", ""), section=SECTION_OF.get(path.strip("/").split("/")[0]), lang=pg.get("lang", "en")))

def hub_children(path, cur):
    kids = [(p, v) for p, v in PAGES.items() if p != path and p.startswith(path) and p.count("/") == path.count("/") + 1]
    if not kids or path == "/":
        return ""
    h = '<div class="houses" style="grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));border:0;margin-bottom:28px">'
    for p, v in kids:
        h += f'<article class="house"><div class="in"><h2 style="font-size:1.15rem">{E(v.get("title",""))}</h2><p>{E((v.get("lede") or "")[:150]).replace("&lt;span data-unknown&gt;&lt;/span&gt;", "")}</p><a class="door" href="{rel(p, cur)}">Go in<span class="sr"> to {E(v.get("title",""))}</span></a></div><div class="step"></div></article>'
    return h + "</div>"

def give_block(cur):
    amts = "".join(f'<label><input type="radio" name="amt" value="{a}"{" checked" if a == 100 else ""}><span>${a}</span></label>' for a in (35, 60, 100, 250, 500, 1000))
    return f"""<section class="band yellow"><div class="wrap split">
<form class="form" data-demo="give" aria-label="Choose a gift">
<fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:800;margin-bottom:8px">How often</legend>
<div class="amounts"><label><input type="radio" name="freq" value="once" checked><span>Once</span></label><label><input type="radio" name="freq" value="monthly"><span>Monthly</span></label></div></fieldset>
<fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:800;margin-bottom:8px">Amount</legend><div class="amounts">{amts}</div></fieldset>
<p><a class="door dark" href="{SITE['donate_live']}" rel="noopener">Continue to secure giving</a></p>
<p class="note">Opens CMCB's current giving page. Gifts are tax-deductible; CMCB is a 501(c)(3).</p>
</form>
<div><h2 style="margin-top:0">Where a gift goes</h2><ul><li>Financial aid for students who couldn't pay full tuition</li><li>Music in Boston Public Schools and community centers</li><li>Paid jobs for teens in the Youth Employment Program</li><li>The new Roxbury campus</li></ul><p class="note">Amount-to-impact examples need CMCB's own figures{UNK}.</p></div>
</div></section>"""

def page_search():
    cur = "/search/"
    idx = [{"t": p["title"], "u": "/learn/" + p["slug"] + "/", "k": "Class"} for p in PROGRAMS]
    idx += [{"t": v.get("title", ""), "u": k, "k": "Page"} for k, v in PAGES.items()]
    idx += [{"t": x["name"], "u": "/about/people/" + x["slug"] + "/", "k": "Person"} for x in PEOPLE]
    idx += [{"t": e["title"], "u": "/events/" + e["slug"] + "/", "k": "Event"} for e in EVENTS.get("events", [])]
    idx += [{"t": n["title"], "u": "/news/" + n["slug"] + "/", "k": "News"} for n in NEWS]
    for it in idx: it["u"] = rel(it["u"], cur)
    (DIST / "search").mkdir(parents=True, exist_ok=True)
    body = facade(cur, "Search", "Classes, people, events, news and pages.", [("Home", "/")])
    body += f'<div class="wrap band"><form class="form" role="search" id="sform"><div class="field"><label for="q">Search the site</label><input id="q" name="q" type="search" autocomplete="off"></div></form><p class="count" id="scount" aria-live="polite"></p><ul class="results" id="sres"></ul></div><script>window.CMCB_INDEX={js(idx)};</script>'
    write(cur, layout(cur, "Search", body))

def page_404():
    cur = "/404/"
    body = facade(cur, "That page has moved", "CMCB's website was reorganized. Most old addresses forward automatically; this one didn't.", [("Home", "/")])
    body += f'<div class="wrap band split"><div><h2 style="margin-top:0">Try one of these</h2><ul><li><a href="{rel("/learn/", cur)}">Find a class</a></li><li><a href="{rel("/register/", cur)}">How to register</a></li><li><a href="{rel("/events/", cur)}">Events</a></li><li><a href="{rel("/give/", cur)}">Give</a></li><li><a href="{rel("/about/contact/", cur)}">Contact</a></li></ul></div><div><h2 style="margin-top:0">Or search</h2><p><a class="door" href="{rel("/search/", cur)}">Search the site</a></p></div></div>'
    doc = layout(cur, "Page not found", body)
    write(cur, doc)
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
    if ON_VERCEL and (not f.exists() or f.read_text(encoding="utf-8") != out):
        import difflib
        old = f.read_text(encoding="utf-8").splitlines() if f.exists() else []
        print("\n".join(list(difflib.unified_diff(old, out.splitlines(), "committed", "generated", n=1, lineterm=""))[:20]))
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
    page_home(); page_learn()
    for p in PROGRAMS: page_program(p)
    for n, ps in instruments().items(): page_instrument(n, ps)
    page_people(); page_events(); page_news(); page_search(); page_404()
    for path, pg in PAGES.items():
        if path not in BUILT: page_long(path, pg)
    nr = redirects()
    sm = "".join(f"<url><loc>https://cmcb.org{u}</loc></url>" for u in BUILT)
    pdf = ROOT / "docs" / "cmcb-redesign-design-decisions.pdf"
    if pdf.exists():
        shutil.copyfile(pdf, DIST / pdf.name)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    print(f"built {len(BUILT)} pages, {nr} redirects -> {DIST}")

if __name__ == "__main__":
    main()
