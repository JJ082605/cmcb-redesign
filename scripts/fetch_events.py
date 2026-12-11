#!/usr/bin/env python3
"""Build content/events.json from research/raw/events.json (see fetch_raw.py). Run: python3 -I scripts/fetch_events.py"""
import json, os, re, html, subprocess, time, urllib.request, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RAW = os.path.join(ROOT, 'research', 'raw'); os.makedirs(os.path.join(RAW, 'img'), exist_ok=True)
E = json.load(open(os.path.join(RAW, 'events.json'))); E.sort(key=lambda e: e['start_date'])
ALLEN = {'name': 'Allen Hall', 'address': '34 Warren Ave, Boston, MA 02116', 'online': False}
def txt(h):
    h = re.sub(r'<(script|style).*?</\1>', '', h, flags=re.S)
    h = re.sub(r'Add to calendar.*$', '', re.sub(r'<[^>]+>', ' ', h), flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()
def summ(t, n=200):
    t = re.sub(r'^@\s*', '', t.strip())
    t = re.sub(r'\s*Click here to join us virtually ?!?\s*', ' ', t).strip()
    if len(t) <= n: return t
    cut = t[:n]; k = max(cut.rfind('. '), cut.rfind('! '))
    return cut[:k + 1] if k > 60 else cut[:n - 1].rsplit(' ', 1)[0] + '…'
def category(t):
    tl = t.lower()
    if 'gala' in tl or 'benefit' in tl: return 'benefit'
    if any(k in tl for k in ('closed', 'closing', 'holiday')): return 'closing'
    if 'make-up' in tl: return 'make-up-week'
    if any(k in tl for k in ('performathon', 'lapin')): return 'special'
    if any(k in tl for k in ('recital', 'showcase', 'salon', 'celebration by')): return 'recital'
    if 'conversation' in tl: return 'community-conversation'
    return 'concert'
def series_of(t):
    tl = t.lower()
    for k, s in (('performathon', 'performathon'), ('lapin', 'lapin-competition'), ('studio recital', 'studio-recitals'), ('department recital', 'studio-recitals'),
                 ('adult salon', 'adult-salon'), ('culminating event', 'ech-elem-culminating-events'), ('winter celebration by', 'studio-recitals'), ('winter 2026 showcase', 'studio-recitals')):
        if k in tl: return s
    return ''
SERIES = [
 {'slug': 'kleshinski-concert-series', 'title': 'John Kleshinski Concert Series', 'summary': "CMCB's flagship concert series, named for John Kleshinski."},
 {'slug': 'community-conversations', 'title': 'Community Conversations', 'summary': 'A speaker series on arts education, community building, equity and health. The 2023-24 series ended in June 2024.'},
 {'slug': 'performathon', 'title': 'Performathon', 'summary': 'A festival of continuous performances where students showcase their talents and help fundraise for CMCB.'},
 {'slug': 'lapin-competition', 'title': 'Lapin Competition', 'summary': 'A solo competition where students of all instruments and genres perform for a panel of judges and get feedback.'},
 {'slug': 'studio-recitals', 'title': 'Studio and department recitals', 'summary': 'End-of-semester recitals by teacher studios and departments, held at Allen Hall.'},
 {'slug': 'adult-salon', 'title': 'Adult Salon', 'summary': 'A recurring informal performance evening for adult students.'},
 {'slug': 'ech-elem-culminating-events', 'title': 'Early Childhood and Elementary culminating events', 'summary': 'End-of-semester performances by early childhood and elementary group classes.'},
]
def iso(d): return d.replace(' ', 'T')[:16]
events = []
imgs = {}
for e in E:
    title = html.unescape(re.sub(r'<[^>]+>', '', e['title'])).replace('’', '’')
    s, en = iso(e['start_date']), iso(e['end_date'])
    if not e['all_day'] and s[:10] != en[:10]: en = s[:10] + en[10:]
    v = e.get('venue') or {}
    name = html.unescape(v.get('venue', '')) if isinstance(v, dict) else ''
    ven = dict(ALLEN)
    if 'big night live' in name.lower(): ven = {'name': 'Big Night Live', 'address': f"{v.get('address','110 Causeway St')}, {v.get('city','Boston')}, MA {v.get('zip','02114')}", 'online': False}
    elif not name: ven['unknown'] = True
    d = txt(e['description'])
    rec = {'slug': e['slug'], 'title': title, 'series': series_of(title), 'start': s, 'end': en, 'all_day': bool(e['all_day']),
           'category': category(title), 'venue': ven, 'cost': html.unescape(e['cost'] or ''), 'summary': summ(d) or title,
           'register_url': e.get('website') or '', 'image': '', 'image_alt': '', 'old_url': e['url']}
    im = e.get('image') or {}
    if im.get('url', '').startswith('https://cmcb.org/wp-content/uploads/'):
        u = im['sizes'].get('2048x2048', {}).get('url') if False else im['url']
        if u not in imgs:
            dst = f"assets/img/event-{e['slug'][:45]}.jpg"; src = os.path.join(RAW, 'img', 'event-' + e['slug'][:45] + os.path.splitext(u)[1].lower())
            try:
                if not os.path.exists(src):
                    open(src, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()); time.sleep(0.4)
                subprocess.run(['magick', src + '[0]', '-auto-orient', '-strip', '-resize', '1200x>', '-quality', '82', os.path.join(ROOT, dst)], check=True, timeout=90, stderr=subprocess.DEVNULL)
                imgs[u] = dst
            except Exception as ex: print('img fail', e['slug'], ex, file=sys.stderr)
        if u in imgs:
            rec['image'] = imgs[u]; rec['image_alt'] = f'Promotional image for {title}'
    events.append(rec)
used = {e['series'] for e in events}
json.dump({'series': SERIES, 'events': events}, open(os.path.join(ROOT, 'content', 'events.json'), 'w'), ensure_ascii=False, indent=1)
print(len(events), 'events', len(SERIES), 'series', len(imgs), 'images')
