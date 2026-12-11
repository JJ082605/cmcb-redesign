#!/usr/bin/env python3
"""Validate content/*.json against briefs/content-schema.md. Run: python3 -I scripts/validate.py"""
import json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(ROOT, 'content'); errs = []
def err(m): errs.append(m)
def load(n, required=True):
    p = os.path.join(C, n)
    if not os.path.exists(p):
        if required: err(f'{n}: missing')
        return None
    try: return json.load(open(p, encoding='utf-8'))
    except Exception as e: err(f'{n}: invalid JSON {e}'); return None
def val(v): return v['value'] if isinstance(v, dict) and 'value' in v and v.get('unknown') else v
def chk(where, o, key, types, allow_unknown=True):
    if key not in o: return err(f'{where}: missing {key}')
    v = val(o[key]) if allow_unknown else o[key]
    if not isinstance(v, types) or (isinstance(v, bool) and bool not in (types if isinstance(types, tuple) else (types,))): err(f'{where}.{key}: bad type {type(v).__name__}')
    return v
ALLOWED = {'p', 'h2', 'h3', 'ul', 'ol', 'li', 'a', 'strong', 'em', 'blockquote', 'table', 'thead', 'tbody', 'tr', 'th', 'td'}
def chk_html(where, h):
    if not isinstance(h, str): return
    for t in re.findall(r'</?([a-zA-Z][a-zA-Z0-9]*)', h):
        if t.lower() not in ALLOWED: err(f'{where}: disallowed tag <{t}>'); break
    if re.search(r'<[^>]+\s(style|class|id|onclick)=', h): err(f'{where}: style/class/id attribute')
    for m in re.finditer(r'<a\s([^>]*)>', h):
        if not re.fullmatch(r'href="[^"]*"', m.group(1).strip()): err(f'{where}: <a> with extra attrs'); break
def chk_img(where, o, key='image'):
    p = o.get(key, '')
    if p:
        if not os.path.exists(os.path.join(ROOT, p)): err(f'{where}: image file missing {p}')
        if not p.islower() and p != p.lower(): err(f'{where}: image path not lowercase {p}')
        if not o.get(key + '_alt'): err(f'{where}: image without {key}_alt')
        if p.startswith('/') or '..' in p: err(f'{where}: image path not relative')
        if not p.lower().endswith('.jpg'): err(f'{where}: image not .jpg')
    elif key + '_alt' not in o: err(f'{where}: missing {key}_alt')
# programs
P = load('programs.json')
if P is not None:
    if len(P) != 25: err(f'programs: expected 25, got {len(P)}')
    slugs = set()
    for p in P:
        w = 'program ' + str(p.get('slug'))
        slugs.add(p.get('slug'))
        for k in ('slug', 'old_slug', 'title', 'summary', 'description_html', 'next', 'audition', 'materials', 'performance', 'image', 'image_alt', 'stale_note', 'register_url'): chk(w, p, k, str)
        if not re.fullmatch(r'[a-z0-9-]+', p.get('slug', '')): err(w + ': bad slug')
        if len(p.get('summary', '')) > 160: err(w + ': summary > 160')
        chk_html(w, p.get('description_html'))
        a = chk(w, p, 'ages', dict)
        if isinstance(a, dict):
            for k in ('min', 'max'):
                if k not in a or not (a[k] is None or isinstance(a[k], int)): err(f'{w}.ages.{k}')
            if not a.get('label'): err(w + ': ages.label')
        if chk(w, p, 'format', str) not in ('private', 'semi-private', 'group-class', 'ensemble', 'seminar', 'therapy', 'partner'): err(w + ': format')
        chk(w, p, 'instruments', list)
        if chk(w, p, 'department', str) not in ('piano-keys', 'strings', 'winds-brass-percussion', 'voice-theatre', 'jazz-popular-tech', 'early-childhood', 'music-therapy'): err(w + ': department')
        if chk(w, p, 'level', str) not in ('beginner', 'intermediate', 'advanced', 'all'): err(w + ': level')
        pr = chk(w, p, 'prerequisite', dict)
        if isinstance(pr, dict) and pr.get('type') not in ('none', 'recommended', 'audition', 'referral'): err(w + ': prerequisite.type')
        chk(w, p, 'expect', list)
        if val(p.get('location')) not in ('South End', 'Roxbury', 'Boston Latin School', 'Partner site', 'Online'): err(w + f": location {p.get('location')}")
        pc = chk(w, p, 'price', dict)
        if isinstance(pc, dict):
            for k in ('amount', 'unit', 'midyear', 'dropin'):
                if not isinstance(val(pc.get(k)), str): err(f'{w}.price.{k}')
        for i, s in enumerate(chk(w, p, 'sections', list) or []):
            ws = f'{w}.sections[{i}]'
            for k in ('term', 'day', 'time', 'instructor', 'register_url'): chk(ws, s, k, str)
            for k in ('start', 'end'):
                v = chk(ws, s, k, str)
                if v and not re.fullmatch(r'\d{4}-\d\d-\d\d', v): err(f'{ws}.{k}: bad date {v}')
            chk(ws, s, 'weeks', (int, type(None))); chk(ws, s, 'capacity', (int, type(None)))
            if val(s.get('status')) not in ('open', 'few', 'waitlist', 'closed', 'opens'): err(ws + ': status')
            if s.get('register_url') and not s['register_url'].startswith('https://'): err(ws + ': register_url')
        for i, f in enumerate(chk(w, p, 'faq', list) or []):
            if not (isinstance(f, dict) and f.get('q') and f.get('a')): err(f'{w}.faq[{i}]')
        chk_img(w, p)
        if p.get('next') and p['next'] not in {x.get('slug') for x in P}: err(w + ': next slug unknown ' + p['next'])
    for old, new in (('little-notes', 'tiny-tunes'), ('the-basics-of-beat-making', 'the-modern-producer'), ('intro-to-music-production', 'sound-explorers'), ('introduction-to-music-production-and-live-recording', 'studio-fundamentals'), ('private-and-group-instruction', 'private-lessons')):
        if new not in slugs: err('programs: missing renamed slug ' + new)
# people
PE = load('people.json')
if PE is not None:
    seen = set()
    for p in PE:
        w = 'person ' + str(p.get('slug'))
        if p.get('slug') in seen: err(w + ': duplicate slug')
        seen.add(p.get('slug'))
        for k in ('slug', 'name', 'title', 'ages', 'bio', 'bio_html', 'email', 'photo', 'photo_alt'): chk(w, p, k, str)
        if p.get('group') not in ('leadership', 'staff', 'faculty', 'board', 'corporation'): err(w + ': group')
        for k in ('departments', 'instruments', 'languages', 'education'): chk(w, p, k, list)
        if len(p.get('bio', '')) > 300: err(w + ': bio > 300')
        chk_html(w, p.get('bio_html'))
        if p.get('email') and not re.fullmatch(r'(registration|info|giving|contact|development)@cmcb\.org', p['email']): err(w + ': non-role email')
        if 'Washington' in p.get('name', '') and 'Lecolion' in p.get('name', ''): err(w + ': former ED must be omitted')
        chk_img(w, p, 'photo')
    if sum(1 for p in PE if p.get('photo')) > 40: err('people: more than 40 photos')
    if not any(p['name'] == 'Ian Saunders' and p['title'] == 'Chief Executive Officer' for p in PE): err('people: Ian Saunders CEO missing')
# events
EV = load('events.json')
if EV is not None:
    ss = {s['slug'] for s in EV.get('series', [])}
    for s in EV.get('series', []):
        for k in ('slug', 'title', 'summary'): chk('series ' + str(s.get('slug')), s, k, str)
    seen = set()
    for e in EV.get('events', []):
        w = 'event ' + str(e.get('slug'))
        if e.get('slug') in seen: err(w + ': dup slug')
        seen.add(e.get('slug'))
        for k in ('slug', 'title', 'series', 'start', 'end', 'category', 'cost', 'summary', 'register_url', 'image', 'image_alt', 'old_url'): chk(w, e, k, str)
        if e.get('series') and e['series'] not in ss: err(w + ': unknown series')
        for k in ('start', 'end'):
            if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d', e.get(k, '')): err(f'{w}.{k}: bad datetime')
        if e.get('end', '') < e.get('start', ''): err(w + ': end before start')
        if e.get('start', '')[:10] != e.get('end', '')[:10] and not e.get('all_day'): err(w + ': multi-day but not all_day')
        if len(e.get('summary', '')) > 200: err(w + ': summary > 200')
        if e.get('category') not in ('recital', 'concert', 'community-conversation', 'special', 'closing', 'make-up-week', 'board', 'benefit'): err(w + ': category')
        v = e.get('venue', {})
        if not (isinstance(v, dict) and v.get('name') and 'address' in v and isinstance(v.get('online'), bool)): err(w + ': venue')
        elif 'allen hall' in v['name'].lower() and v['address'] != '34 Warren Ave, Boston, MA 02116': err(w + ': venue address')
        chk_img(w, e)
# news
N = load('news.json')
if N is not None:
    if len(N) != 109: err(f'news: expected 109, got {len(N)}')
    ds = [n.get('date') for n in N]
    if ds != sorted(ds, reverse=True): err('news: not newest first')
    seen = set()
    for n in N:
        w = 'news ' + str(n.get('slug'))
        if n.get('slug') in seen: err(w + ': dup')
        seen.add(n.get('slug'))
        for k in ('slug', 'title', 'date', 'excerpt', 'outlet', 'external_url', 'body_html', 'image', 'image_alt'): chk(w, n, k, str)
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', n.get('date', '')): err(w + ': date')
        if n.get('type') not in ('story', 'announcement', 'press'): err(w + ': type')
        if len(n.get('excerpt', '')) > 220: err(w + f": excerpt {len(n['excerpt'])} > 220")
        if n.get('type') == 'press' and not n.get('external_url'): err(w + ': press without external_url')
        chk_html(w, n.get('body_html')); chk_img(w, n)
    # every post may have its own picture (scripts/news_images.py); the size budget below keeps the site light
# image budget
d = os.path.join(ROOT, 'assets', 'img')
files = [f for f in os.listdir(d)] if os.path.isdir(d) else []
tot = sum(os.path.getsize(os.path.join(d, f)) for f in files)
if len(files) >= 250: err(f'assets/img: {len(files)} files (limit < 250)')
big = [f for f in files if os.path.getsize(os.path.join(d, f)) > 600 * 1024]
if big: err(f'assets/img: over 600 KB each: {big[:5]}')
if tot >= 40 * 1024 * 1024: err(f'assets/img: {tot/1e6:.1f} MB (limit < 40)')
for f in files:
    if f != f.lower() or ' ' in f: err('assets/img: bad filename ' + f)
if errs:
    print(f'{len(errs)} problems'); [print(' -', e) for e in errs[:80]]; sys.exit(1)
print('OK: programs', len(P), 'people', len(PE), 'events', len(EV['events']), 'news', len(N), '| images', len(files), f'{tot/1e6:.1f} MB')
