"""List the interface strings (labels, buttons, headings written in build.py and site.js) that the
translation files' "ui" tables need. Writes content/i18n/ui-source.json (sorted). Run after build.py.

Run: python3 -I scripts/i18n_ui_strings.py
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
src = ROOT / "build.py"

# 1. every literal passed to t() / tf() in build.py, and the JS strings
code = src.read_text(encoding="utf-8")
keys = set(re.findall(r'\bt\(\s*"((?:[^"\\]|\\.)+)"\s*\)', code)) | set(re.findall(r"\bt\(\s*'((?:[^'\\]|\\.)+)'\s*\)", code))
keys |= set(re.findall(r'\btf\(\s*"((?:[^"\\]|\\.)+)"', code))
for name in ("STATUS", "FORMATS"):
    m = re.search(name + r" = \{(.*?)\}", code, re.S)
    keys |= set(re.findall(r':\s*"([^"]+)"', m.group(1)))
keys |= {l for l in re.findall(r'\("[^"]+", "([^"]+)", \d+, \d+\)', code)}  # AGES labels
js = re.search(r"JS_STRINGS = \[(.*?)\]", code, re.S).group(1)
keys |= set(re.findall(r'"([^"]+)"', js))
fam = re.search(r"FAMILIES = \[(.*?)\]\n\n", code, re.S).group(1)
keys |= set(re.findall(r'\("([^"]+)", \[', fam)) | {"Other"}
keys |= {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"}

literal = set(keys)

# 2. whole text nodes on English pages that don't come from content
content = " ".join(html.unescape(p.read_text(encoding="utf-8")) for p in (ROOT / "content").glob("*.json"))
pages = [p for p in DIST.rglob("index.html") if not str(p.relative_to(DIST)).startswith(("es/", "zh/"))]
for p in pages:
    s = re.sub(r"<script\b.*?</script>", "", p.read_text(encoding="utf-8"), flags=re.S)
    if re.search(r"/(news|about/people)/[^/]+/index\.html$", str(p)):
        s = s.split('<main id="main">')[0] + s.split("</main>")[-1]  # chrome only
    for m in re.finditer(r">([^<]+)<", s):
        x = html.unescape(m.group(1)).strip()
        if x and re.search(r"[A-Za-z]{2}", x) and x not in content and not re.fullmatch(r"[\d\s:.,–\-$+/()apm·]+", x):
            keys.add(x)
    for m in re.finditer(r'\b(?:aria-label|placeholder|alt|title)="([^"]+)"', s):
        x = html.unescape(m.group(1)).strip()
        if x and x not in content and re.search(r"[A-Za-z]{2}", x):
            keys.add(x)
# drop what is really content: page titles, excerpts and alt text of records, dates, schedules
DAYS = r"(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)days?"
def is_content(x):
    return (" | Community Music Center of Boston" in x or x[:40] in content or x.startswith(("Headshot of", "Photo of", "Picture for", "Every way to learn", "Last updated ", "Join mid-year:", "Drop in:", "to ", "Home News"))
            or x.endswith("…")
            or re.fullmatch(r"[A-Z][a-z]{2} \d{1,2}(, \d{4})?", x) or re.match(DAYS + r"\b", x) or x.startswith("· ")
            or re.search(r"\d(:\d\d)? ?[ap]m · ", x) or re.fullmatch(r"(All day|Until .+) · .+", x)
            or re.fullmatch(r".+ · .+ · .+ · .+", x)
            or re.fullmatch(r"[A-Z]{2}", x) or x.startswith(("Featured image for", "Annual report FY20"))
            or re.fullmatch(r"[A-Z][a-z]{2} \d{1,2}–[A-Z][a-z]{2} \d{1,2}", x) or re.fullmatch(r"[A-Z][a-z]{2} \d{4}", x)
            or (x.startswith("See ") and x not in literal))
keys = {k for k in keys if "{" in k or k in literal or not is_content(k)}
# instrument names
inst = sorted({i.lower() for p in json.loads((ROOT / "content/programs.json").read_text()) for i in p.get("instruments") or []})
keys |= {i.capitalize() for i in inst}
out = ROOT / "content" / "i18n" / "ui-source.json"
out.write_text(json.dumps(sorted(keys), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
print(len(keys), "strings ->", out)
