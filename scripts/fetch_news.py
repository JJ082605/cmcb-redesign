#!/usr/bin/env python3
"""Build content/news.json from research/raw/news.json (run scripts/fetch_raw.py first). Run: python3 -I scripts/fetch_news.py"""
import json, os, re, html, subprocess, time, urllib.request, importlib.util, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sp = importlib.util.spec_from_file_location('hc', os.path.join(ROOT, 'scripts', 'htmlclean.py')); hc = importlib.util.module_from_spec(sp); sp.loader.exec_module(hc)
RAW = os.path.join(ROOT, 'research', 'raw'); IMG = os.path.join(ROOT, 'assets', 'img'); os.makedirs(os.path.join(RAW, 'img'), exist_ok=True)
N = json.load(open(os.path.join(RAW, 'news.json')))
N.sort(key=lambda n: n['date'], reverse=True)
PRESS = {  # index in newest-first order -> outlet
 'a-j-gaudreau-featured-on-mix-104-1-good-vibe-tribe': 'Mix 104.1 (Audacy)', 'saunders-profiled-in-bay-state-banner': 'Bay State Banner',
 'ceo-dr-saunders-featured-in-the-globe': 'Boston Globe'}
def outlet_for(t, link):
    for k, v in (('Boston Guardian', 'Boston Guardian'), ('Boston Business Journal', 'Boston Business Journal'), ('WBZ', 'WBZ (iHeart)'), ('Boston Globe', 'Boston Globe'), ('the Globe', 'Boston Globe'), ('Bay State Banner', 'Bay State Banner'), ('Mix 104.1', 'Mix 104.1 (Audacy)'), ('Social Prescriptions', 'WBUR')):
        if k in t: return v
    return ''
ANNOUNCE = ('announces', 'seeks new', 'leadership transition', 'building updates', 'washington street updates', 'exterior work', 'early demolition', 'same mission',
            'receives', 'valuing all voices', 'join us for', 'passing of', 'orientation', 'silent auction', 'prize awardees', 'one year later', 'call to action',
            'special message', 'give the gift', 'first week of classes', 'cmcb speaks out', 'annual report', 'new c.p.o', 'honored for', 'welcome back', 'dear cmcb',
            'farewell', 'why the text change', 'welcome to the 110th', 'welcome cmcb new faculty', 'lapin competition', 'continues to connect', 'goodbye')
PRESS_T = ('featured on', 'profiled in', 'featured in the globe', 'boston guardian:', 'boston business journal:', 'wbz:', 'boston globe:', "'social prescriptions' in the news", '‘social prescriptions’ in the news')
def classify(t):
    tl = t.lower()
    if any(k in tl for k in PRESS_T): return 'press'
    if any(k in tl for k in ANNOUNCE): return 'announcement'
    return 'story'
def excerpt(body_html, title):
    ps = re.findall(r'<p>(.*?)</p>', body_html, flags=re.S)
    for p in ps:
        t = hc.text_of(p)
        if len(t) > 40:
            if len(t) <= 220: return t
            cut = t[:220]; k = max(cut.rfind('. '), cut.rfind('? '), cut.rfind('! '))
            return cut[:k + 1] if k > 100 else cut[:219].rsplit(' ', 1)[0] + '…'
    return title
out = []
for i, n in enumerate(N):
    title = html.unescape(re.sub(r'<[^>]+>', '', n['title']['rendered'])).replace('–', '-') if False else html.unescape(re.sub(r'<[^>]+>', '', n['title']['rendered']))
    body = hc.clean_html(n['content']['rendered'])
    typ = classify(title)
    ext = re.findall(r'href="(https?://(?!(?:www\.)?cmcb\.org)[^"]+)"', n['content']['rendered'])
    rec = {'slug': n['slug'], 'title': title, 'date': n['date'][:10], 'type': typ, 'excerpt': excerpt(body, title),
           'outlet': outlet_for(title, '') if typ == 'press' else '', 'external_url': html.unescape(ext[0]) if typ == 'press' and ext else '',
           'body_html': body, 'image': '', 'image_alt': ''}
    if typ == 'press' and not rec['outlet']: rec['outlet'] = ''
    media = (n.get('_embedded', {}).get('wp:featuredmedia') or [{}])[0]
    if i < 24 and media.get('source_url'):
        url = media['source_url']; ext_ = os.path.splitext(url)[1].lower() or '.jpg'
        src = os.path.join(RAW, 'img', f"news-{n['slug'][:50]}{ext_}"); dst = f"assets/img/news-{n['slug'][:50]}.jpg"
        try:
            if url.startswith('https://cmcb.org/wp-content/uploads/'):
                if not os.path.exists(src):
                    open(src, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()); time.sleep(0.4)
                subprocess.run(['magick', src + '[0]', '-auto-orient', '-strip', '-resize', '1600x>', '-quality', '82', os.path.join(ROOT, dst)], check=True, timeout=90, stderr=subprocess.DEVNULL)
                rec['image'] = dst
                alt = hc.text_of(media.get('alt_text', ''))
                rec['image_alt'] = alt or f'Featured image for the story "{title}"'
        except Exception as e:
            print('img fail', n['slug'], e, file=sys.stderr)
    out.append(rec)
# keep the editor's choice of lead story across updates
_path = os.path.join(ROOT, 'content', 'news.json')
_lead = {r['slug'] for r in (json.load(open(_path)) if os.path.exists(_path) else []) if r.get('lead')}
for rec in out:
    if rec['slug'] in _lead: rec['lead'] = True
json.dump(out, open(_path, 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(out), Counter(o['type'] for o in out), 'images', sum(1 for o in out if o['image']))
