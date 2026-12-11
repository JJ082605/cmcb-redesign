"""List interface text still in English on the built /zh/ or /es/ pages (after a build).
For zh: any text without Chinese characters. For es: text identical to the same English page.
Skips anything inside lang="en" (news, bios), names and addresses are reviewed by hand."""
import re, html, glob, json, collections, sys, os
from html.parser import HTMLParser
LANG = sys.argv[1] if len(sys.argv) > 1 else "zh"
class P(HTMLParser):
    def __init__(s, keep_en=False): super().__init__(); s.stack = []; s.out = []; s.keep_en = keep_en
    def handle_starttag(s, tag, a):
        if tag in ("br", "img", "input", "meta", "link", "hr", "source", "wbr"):
            a = dict(a)
            for k in ("alt", "aria-label", "placeholder", "title"):
                if a.get(k) and not any(s.stack): s.out.append(a[k])
            return
        a = dict(a); s.stack.append((a.get("lang") == "en" and not s.keep_en) or tag in ("script", "style"))
        for k in ("aria-label", "placeholder", "title"):
            if a.get(k) and not any(s.stack): s.out.append(a[k])
    def handle_endtag(s, tag):
        if s.stack and tag not in ("br", "img", "input", "meta", "link", "hr", "source", "wbr"): s.stack.pop()
    def handle_data(s, d):
        if not any(s.stack): s.out.append(d)
def texts(f, keep_en=False):
    p = P(keep_en); p.feed(open(f, encoding="utf-8").read()); return p.out
c = collections.Counter()
for f in glob.glob(f"dist/{LANG}/**/index.html", recursive=True):
    out = texts(f)
    if LANG != "zh":
        en = f.replace(f"dist/{LANG}/", "dist/", 1)
        same = {html.unescape(x).strip() for x in texts(en, True)} if os.path.exists(en) else set()
        out = [x for x in out if html.unescape(x).strip() in same]
    for x in out:
        x = html.unescape(x).strip()
        if not x or not re.search(r"[A-Za-z]{3}", x): continue
        if LANG == "zh" and re.search(r"[一-鿿]", x): continue
        c[x] += 1
for x, n in c.most_common(): print(n, x)
