#!/usr/bin/env python3
"""Fetch raw WP REST data into research/raw/. Run: python3 -I scripts/fetch_raw.py"""
import json, time, urllib.request, urllib.error, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RAW = os.path.join(ROOT, 'research', 'raw')
os.makedirs(RAW, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0'}
def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read(), dict(r.headers)
        except Exception as e:
            print('retry', url, e, file=sys.stderr); time.sleep(2)
    return None, {}
def paged(base, name, sep='?'):
    out = []; p = 1
    while True:
        b, h = get(f'{base}{sep}per_page=100&page={p}')
        if b is None: break
        d = json.loads(b)
        if not d: break
        out += d
        h = {k.lower(): v for k, v in h.items()}; tp = int(h.get('x-wp-totalpages', 1))
        if p >= tp: break
        p += 1; time.sleep(0.5)
    json.dump(out, open(os.path.join(RAW, name + '.json'), 'w'))
    print(name, len(out))
if __name__ == '__main__':
    b, _ = get('https://cmcb.org/wp-json/wp/v2/types'); open(os.path.join(RAW,'types.json'),'wb').write(b or b'{}')
    paged('https://cmcb.org/wp-json/wp/v2/programs', 'programs')
    paged('https://cmcb.org/wp-json/wp/v2/news?_embed=wp:featuredmedia', 'news', '&')
    # events
    ev = []; url = 'https://cmcb.org/wp-json/tribe/events/v1/events?start_date=2026-12-01&per_page=50&page=1'
    while url:
        b, _ = get(url)
        if not b: break
        d = json.loads(b); ev += d.get('events', []); url = d.get('next_rest_url'); time.sleep(0.5)
    json.dump(ev, open(os.path.join(RAW, 'events.json'), 'w')); print('events', len(ev))
