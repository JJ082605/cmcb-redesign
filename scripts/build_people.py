#!/usr/bin/env python3
"""Build content/people.json from research/raw (staff HTML, about/staff, board page) and download headshots.
Run: python3 -I scripts/build_people.py [--no-images]"""
import re, html, json, os, glob, subprocess, sys, time, urllib.request
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RAW = os.path.join(ROOT, 'research', 'raw'); IMG = os.path.join(ROOT, 'assets', 'img')
os.makedirs(IMG, exist_ok=True); os.makedirs(os.path.join(RAW, 'img'), exist_ok=True)
MAXPHOTOS = 40
DEPT = {'piano': 'piano-keys', 'strings': 'strings', 'fretted-strings': 'strings', 'winds-brass-percussion': 'winds-brass-percussion',
        'percussion': 'winds-brass-percussion', 'voice': 'voice-theatre', 'jazz-popular-music': 'jazz-popular-tech',
        'music-technology-production-composition': 'jazz-popular-tech', 'early-childhood': 'early-childhood',
        'elementary': 'early-childhood', 'music-therapy': 'music-therapy'}
PLACEHOLDER = 'washington.png'
def slugify(s):
    s = html.unescape(s).lower()
    s = re.sub(r'[’\']', '', s); s = re.sub(r'[^a-z0-9]+', '-', s).strip('-'); return s
def esc(s): return html.escape(s, quote=False)
def clean(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()
def short(text, n=300):
    text = clean(text)
    if len(text) <= n: return text
    cut = text[:n]; k = max(cut.rfind('. '), cut.rfind('! '))
    return cut[:k + 1] if k > 80 else cut[:n - 1].rsplit(' ', 1)[0] + '…'
def paras(block):
    parts = re.split(r'(?:<br\s*/?>\s*){2,}|</p>\s*<p[^>]*>', block)
    return [clean(p) for p in parts if clean(p)]
people = []; seen = set()
def add(p):
    base = p['slug']; i = 2
    while p['slug'] in seen: p['slug'] = f'{base}-{i}'; i += 1
    seen.add(p['slug']); people.append(p)
def person(slug, name, group, title, depts=(), inst=(), ps=(), edu=(), photo_url=''):
    ps = list(ps)
    return {'slug': slug, 'name': name, 'group': group, 'title': title, 'departments': list(depts), 'instruments': list(inst),
            'ages': '', 'languages': [], 'bio': short(ps[0]) if ps else '',
            'bio_html': ''.join(f'<p>{esc(x)}</p>' for x in ps), 'education': list(edu), 'email': '',
            'photo': '', 'photo_alt': '', '_photo_url': photo_url}
# 1. leadership + staff (/about/staff/)
h = open(os.path.join(RAW, 'staff.html')).read()
h2 = h.find('id="h-staff"')
for m in re.finditer(r'<h3 id="[^"]*" class="wp-block-heading">(.*?)</h3>(.*?)(?=<h3 id=|<h2 |\Z)', h, flags=re.S):
    hd, body = m.group(1), m.group(2)
    tt = re.search(r'<em>(.*?)</em>', hd)
    name = clean(re.split(r'<br\s*/?>', hd)[0])
    if not name: continue
    title = clean(tt.group(1)) if tt else ''
    img = re.search(r'<img[^>]*src="([^"]+)"', body)
    pm = re.search(r'wp-block-media-text__content">(.*?)</div></div>', body, flags=re.S)
    edu = [clean(x) for x in re.findall(r'<em>(.*?)</em>', pm.group(1))] if pm else []
    bm = re.search(r'<p class="cmcb-text-small">(.*?)</p>', body, flags=re.S)
    ps = paras(bm.group(1)) if bm else []
    group = 'staff' if (h2 > 0 and m.start() > h2) else 'leadership'
    add(person(slugify(name), name, group, title, edu=edu, ps=ps, photo_url=img.group(1) if img else ''))
# 2. faculty (/staff/{slug}/)
for f in sorted(glob.glob(os.path.join(RAW, 'staff', '*.html'))):
    s = open(f).read(); slug = os.path.basename(f)[:-5]
    nm = re.search(r'hero-name">([^<]*)', s); lab = re.search(r'hero-label">([^<]*)', s)
    if not nm: continue
    art = re.search(r'<article[^>]*class="([^"]*)"', s[s.find('site-content'):])
    cls = art.group(1).split() if art else []
    depts = sorted({DEPT[c[12:]] for c in cls if c.startswith('departments-') and c[12:] in DEPT})
    inst = [c[12:].replace('-', ' ') for c in cls if c.startswith('instruments-') and c[12:] not in ('community-engagement-programs', 'early-childhood-elementary-group-classes', 'music-therapy', 'ensembles')]
    imgs = [u for u in re.findall(r'<img src="([^"]+)" class="cmcb-staff__hero-img"', s) if PLACEHOLDER not in u]
    bm = re.search(r'cmcb-main--635">\s*<p class="cmcb-text">(.*?)</div>', s, flags=re.S)
    ps = paras(bm.group(1)) if bm else []
    edu = []
    if ps and ps[-1].startswith('Education'):
        edu = [ps.pop()[len('Education'):].lstrip(' :').strip()]
    name = clean(nm.group(1)); group = 'faculty'
    url = imgs[0] if imgs else ''
    if url.startswith('/'): url = 'https://cmcb.org' + url
    add(person(slug, name, group, clean(lab.group(1)) if lab else '', depts, inst, ps, edu=edu, photo_url=url))
# 3. board + corporation
b = open(os.path.join(RAW, 'board-and-corporation.html')).read()
i = b.find('Board Members'); j = b.find('Corporation Members'); k = b.find('LATEST SOUNDS')
def names(seg):
    seg = re.sub(r'<(script|style).*?</\1>', '', seg, flags=re.S)
    seg = re.sub(r'</(p|li|div|h\d|span)>|<br\s*/?>', '\n', seg)
    return [clean(x) for x in seg.split('\n') if clean(x)]
ROLES = ['BOARD PRESIDENT', 'CO-VICE PRESIDENT', 'TREASURER', 'CLERK']
for grp, seg in (('board', b[i:j]), ('corporation', b[j:k if k > j else j + 6000])):
    for n in names(seg):
        if n in ('Board Members', 'Corporation Members') or len(n) > 60 or n.startswith(('Board', 'Corporation')): continue
        t = ''
        for r in ROLES:
            if n.endswith(r): n, t = n[:-len(r)].strip(), r.title().replace('Co-Vice', 'Co-Vice')
        dagger = n.endswith('†'); n = n.rstrip('† ').strip()
        p = person(slugify(n), n, grp, t); 
        if dagger: p['dagger'] = True
        add(p)
# 4. photos (cap)
nphoto = 0
order = sorted(people, key=lambda p: {'leadership': 0, 'staff': 1, 'faculty': 2}.get(p['group'], 9))
for p in order:
    url = p.pop('_photo_url', '')
    if not url or nphoto >= MAXPHOTOS or '--no-images' in sys.argv: continue
    if not url.startswith('https://cmcb.org/wp-content/uploads/'): continue
    ext = os.path.splitext(url)[1].lower() or '.jpg'; src = os.path.join(RAW, 'img', p['slug'] + ext)
    try:
        if not os.path.exists(src):
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            open(src, 'wb').write(urllib.request.urlopen(req, timeout=60).read()); time.sleep(0.4)
        out = os.path.join(IMG, p['slug'] + '.jpg')
        subprocess.run(['magick', src + '[0]', '-auto-orient', '-strip', '-resize', '900x>', '-quality', '82', out], check=True, timeout=60)
        p['photo'] = f"assets/img/{p['slug']}.jpg"; p['photo_alt'] = f"Headshot of {p['name']}"; nphoto += 1
    except Exception as e:
        print('photo fail', p['slug'], e, file=sys.stderr)
for p in people: p.pop('_photo_url', None)
json.dump(people, open(os.path.join(ROOT, 'content', 'people.json'), 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(people), Counter(p['group'] for p in people), 'photos', nphoto)
