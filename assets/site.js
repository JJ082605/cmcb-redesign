{
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
let now = new Date();
let day0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
const T = k => (window.CMCB_T || {})[k] || k;
const TF = (k, o) => T(k).replace(/\{(\w+)\}/g, (_, x) => o[x]);
// language links carry the current filters or search to the same page in the other language
const langLinks = $$('a[data-lang-link]');
for (const a of langLinks) a.dataset.base = a.getAttribute('href');
const syncLang = () => { for (const a of langLinks) a.setAttribute('href', a.dataset.base + location.search); };
{ const rs = history.replaceState.bind(history); history.replaceState = (...x) => { rs(...x); syncLang(); }; }
syncLang();
const setParam = (k, v) => { const p = new URLSearchParams(location.search); if (v) p.set(k, v); else p.delete(k); history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : '') + location.hash); };
// matching ignores case and accents ("Jose" finds "José"); displayed text keeps its spelling
const fold = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const parse = s => { if (!s) return null; const d = new Date(s.length <= 10 ? s + 'T00:00' : s); return isNaN(d) ? null : d; };

// long pages: the contents list folds away on phones so the page itself comes first
if (matchMedia('(max-width: 860px)').matches) for (const d of $$('details.tocd')) d.open = false;

// menu
const mb = $('.menu-btn'), nav = $('#nav');
if (mb && nav) {
  mb.addEventListener('click', () => { const o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); });
  // Escape closes the open menu from the button or any link in it, and puts focus back on Menu
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape' || !nav.classList.contains('open') || !(e.target === mb || nav.contains(e.target))) return;
    nav.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); mb.focus();
  });
}
// phones: Give/Register sit next to Menu on screen, so they come right after it in the tab order too (desktop keeps nav first)
const acts = $('.masthead .acts'), navw = nav && nav.parentElement;
if (mb && acts && navw) {
  const mq = matchMedia('(max-width: 1060px)');
  const place = () => { if (mq.matches) mb.after(acts); else navw.after(acts); };
  place(); mq.addEventListener('change', place);
}

// time-dependent labels are worked out on load, every minute and when the tab comes back, so a tab left open stays right
const BOS = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' });
const bosParts = d => Object.fromEntries(BOS.formatToParts(d).map(p => [p.type, p.value]));
const ewins = $('#ewins'), epast = $('#epast');
let np;
// whole days from today in Boston to a YYYY-MM-DD date
const dayDiff = d => (Date.UTC(+d.slice(0, 4), d.slice(5, 7) - 1, +d.slice(8, 10)) - Date.UTC(+np.year, np.month - 1, +np.day)) / 864e5;
const paint = () => {
now = new Date(); day0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
np = bosParts(now);
// closings alert: a closing that covers today or tomorrow on Boston's calendar, whatever the visitor's timezone
const cl = (window.CMCB_CLOSINGS || []).find(c => { if (!parse(c.s)) return false; const e = (c.e || c.s).slice(0, 10); return dayDiff(c.s.slice(0, 10)) <= 1 && dayDiff(e) >= 0; });
const ca = $('#closing'); if (ca) { ca.hidden = !cl; if (cl) $('#closing-text').textContent = cl.t; }

// windows lit tonight: lit = on now or today, warm = within 7 days, past = over.
// Event times are Boston wall-clock times, so compare them in Boston time whatever the visitor's timezone.
const bosInstant = s => { // "2026-12-11T18:00" in Boston -> real Date
  const guess = new Date(s + 'Z'); if (isNaN(guess)) return null;
  const p = bosParts(guess), asBos = Date.UTC(+p.year, p.month - 1, +p.day, p.hour % 24, +p.minute);
  return new Date(guess.getTime() - (asBos - guess.getTime()));
};
for (const w of $$('.win[data-start]')) {
  const ds = w.dataset.start, de = w.dataset.end || ds;
  const s = bosInstant(ds.length <= 10 ? ds + 'T00:00' : ds), e = bosInstant(de.length <= 10 ? de + 'T23:59' : de);
  if (!s || !e) continue;
  w.classList.remove('past', 'lit', 'warm');
  const st = $('.state', w); let label = ''; const dd = dayDiff(ds.slice(0, 10));
  if (e < now && !(dd === 0 && w.classList.contains('closing'))) { w.classList.add('past'); label = T('Already happened'); }
  else if (dd === 0 || (s <= now && e >= now)) { label = s <= now ? T('On now') : T('Today'); w.classList.add('lit'); }
  else if (dd <= 7) { w.classList.add('warm'); label = T('Next 7 days'); }
  if (st) st.textContent = label;
}
// short lists (homepage) show only the next events still to come, so the page stays right between rebuilds
for (const ul of $$('ul.windows[data-max]')) {
  let n = 0;
  for (const w of $$('.win', ul)) { w.hidden = false;
    if (w.classList.contains('past') || n >= +ul.dataset.max) w.hidden = true; else n++; }
  const em = $('.empty', ul); if (em) em.hidden = n > 0;
}
// events page: finished events move from Upcoming to Recently
// newest finished first, like the built Recently list
let moved = 0;
if (ewins && epast) for (const w of $$('.win.past', ewins)) { w.hidden = false; epast.prepend(w); moved++; }
return moved;
};
paint();

// finder: filters live in the query string so every view has an address
const facets = $('#facets'), res = $('#results');
if (facets && res) {
  const rows = $$('.row', res), count = $('#count'), none = $('#none'), flexhead = $('#flexhead');
  const q = new URLSearchParams(location.search);
  for (const el of facets.elements) { if (!el.name) continue; const v = q.get(el.name); if (v != null) { if (el.type === 'checkbox') el.checked = v === '1'; else el.value = v; } }
  const apply = push => {
    const f = Object.fromEntries(new FormData(facets));
    let n = 0;
    for (const r of rows) {
      const ok = (!f.age || r.dataset.age.split(' ').includes(f.age)) && (!f.instrument || r.dataset.inst.split('|').includes(f.instrument)) &&
        (!f.format || r.dataset.format === f.format) && (!f.day || r.dataset.day.split(' ').includes(f.day) || r.dataset.flex === '1') && (!f.open || r.dataset.open === '1') &&
        (!f.location || (r.dataset.loc || '').split(' ').includes(f.location)) &&
        (!f.day || !f.location || r.dataset.flex === '1' || !(r.dataset.slots || '') || r.dataset.slots.split(' ').includes(f.day + '@' + f.location));
      r.classList.toggle('dim', !ok); if (ok) n++;
    }
    // a chosen day: classes that meet that day first, then lessons and therapy set with the teacher on any day
    const isFlex = r => f.day && r.dataset.flex === '1' && !r.classList.contains('dim');
    const exact = rows.filter(r => !r.classList.contains('dim') && !isFlex(r)), flex = rows.filter(isFlex);
    if (flexhead) { for (const r of [...exact, flexhead, ...flex, ...rows.filter(r => r.classList.contains('dim'))]) res.append(r); flexhead.hidden = !flex.length; }
    count.textContent = n === 1 ? T('1 program') : TF('{n} programs', { n });
    none.hidden = n > 0;
    // one-tap recovery: drop a single filter, keep the rest
    const uf = $('#unfilter'); if (uf) {
      uf.textContent = '';
      if (!n) for (const el of facets.elements) {
        if (!el.name || !(el.type === 'checkbox' ? el.checked : el.value)) continue;
        const label = el.type === 'checkbox' ? el.parentElement.textContent.trim() : el.selectedOptions[0].textContent;
        const b = document.createElement('button'); b.type = 'button'; b.className = 'btn';
        b.textContent = TF('Remove “{f}”', { f: label });
        b.addEventListener('click', () => { if (el.type === 'checkbox') el.checked = false; else el.value = ''; apply(true); const first = $('#count'); if (first) first.focus(); });
        uf.append(b);
      }
    }
    // the closed Filters control and the Edit filters button name the active filters, not just how many
    const act = [...facets.elements].filter(el => el.name && (el.type === 'checkbox' ? el.checked : el.value)).map(el => el.type === 'checkbox' ? (el.dataset.short || el.parentElement.textContent.trim()) : el.selectedOptions[0].textContent);
    const sum = act.length ? '(' + act.length + '): ' + act.join(', ') : '';
    const fs = $('#fsum'); if (fs) fs.textContent = sum;
    const fj = $('#fjsum'); if (fj) fj.textContent = sum;
    const qs = new URLSearchParams(); for (const [k, v] of Object.entries(f)) if (v) qs.set(k, v);
    if (push) history.replaceState(null, '', location.pathname + (qs.toString() ? '?' + qs : ''));
    try { sessionStorage.setItem('cmcb-results-' + document.documentElement.lang, location.pathname + (qs.toString() ? '?' + qs : '')); } catch (e) {}
  };
  // on phones, filters fold away under one button so the results come first
  const disc = $('#fdisc');
  const mq = matchMedia('(max-width: 860px)');
  if (disc) { disc.open = !mq.matches; mq.addEventListener('change', e => { disc.open = !e.matches; }); }
  count.tabIndex = -1;
  facets.addEventListener('change', () => apply(true));
  facets.addEventListener('reset', () => setTimeout(() => apply(true)));
  facets.addEventListener('submit', e => e.preventDefault());
  apply(false);
  // phones: once the filters scroll away, a small button brings them back, open
  const fjump = $('#fjump');
  if (fjump && disc && 'IntersectionObserver' in window) {
    // hidden while the filters are on screen, above them, or once the footer comes into view (so it never covers footer links)
    let atDisc = true, atFoot = false; const upd = () => { fjump.hidden = !mq.matches || atDisc || atFoot; };
    new IntersectionObserver(([e]) => { atDisc = e.isIntersecting || e.boundingClientRect.top > 0; upd(); }).observe(disc);
    const foot = $('footer'); if (foot) new IntersectionObserver(([e]) => { atFoot = e.isIntersecting; upd(); }).observe(foot);
    fjump.addEventListener('click', () => { disc.open = true; disc.scrollIntoView({ block: 'start' }); const s = $('summary', disc); if (s) s.focus(); fjump.hidden = true; });
  }
}

// chip filters (people, news, events)
const chipFilter = (chipSel, listSel, attr, itemSel, announce) => {
  const chips = $(chipSel), list = $(listSel); if (!chips || !list) return;
  let live = null;
  if (announce) { live = document.createElement('p'); live.className = 'sr'; live.setAttribute('role', 'status'); live.setAttribute('aria-live', 'polite'); chips.after(live); }
  chips.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    $$('button', chips).forEach(x => x.setAttribute('aria-pressed', x === b));
    const v = b.dataset[attr];
    let shown = 0;
    $$(itemSel, list).forEach(i => { i.hidden = (!!v && !(i.dataset[attr === 'c' ? 'cat' : attr === 'g' ? 'group' : 't'] || '').split(' ').includes(v)) || i.classList.contains('past'); if (!i.hidden) shown++; });
    setParam(param, v);
    list.dispatchEvent(new CustomEvent('filtered', { detail: shown }));
    if (live) live.textContent = (shown === 1 ? T('1 result') : TF('{n} results', { n: shown })) + ': ' + b.textContent.trim();
  });
  const param = attr === 'g' ? 'group' : attr === 'c' ? 'category' : 'type';
  const pre = new URLSearchParams(location.search).get(param);
  if (pre) { const b = $(`button[data-${attr}="${CSS.escape(pre)}"]`, chips); if (b) b.click(); }
};
chipFilter('#pchips', '#plist', 'g', '.pgroup');
chipFilter('#nchips', '#nlist', 't', '.story', true);
// events: a category whose events have all moved to Recently loses its chip; an empty view says so and offers a way back
if (ewins) {
  const chips = $('#echips'), enone = $('#enone');
  window.pruneChips = () => { if (chips) for (const b of $$('button[data-c]', chips)) if (b.dataset.c && !$$('.win', ewins).some(w => w.dataset.cat === b.dataset.c && !w.classList.contains('past'))) { if (b.getAttribute('aria-pressed') === 'true') { const a = $('button[data-c=""]', chips); if (a) a.click(); } b.parentElement.remove(); } };
  pruneChips();
  // nothing left at all: say so and point to the school calendar and series; the reset button is only for an emptied category
  const showNone = (n, cat) => { if (!enone) return; enone.hidden = n > 0; const c = $('#enone-cat'), a = $('#enone-all'); if (c) c.hidden = !cat; if (a) a.hidden = !!cat; };
  window.eNone = showNone;
  ewins.addEventListener('filtered', e => { const b = chips && $('button[aria-pressed="true"]', chips); showNone(e.detail, b && b.dataset.c); });
  showNone($$('.win', ewins).filter(w => !w.classList.contains('past')).length, '');
  const all = $('#eall'); if (all && chips) all.addEventListener('click', () => { const b = $('button[data-c=""]', chips); if (b) { b.click(); b.focus(); } });
}
chipFilter('#echips', '#ewins', 'c', '.win', true);
// a tab left open: relabel windows, and re-apply the chosen chip if events just finished
const repaint = () => { if (!paint() || !ewins) return; if (window.pruneChips) pruneChips(); const b = $('#echips button[aria-pressed="true"]'); if (b) b.click(); else if (window.eNone) eNone($$('.win', ewins).filter(w => !w.classList.contains('past')).length, ''); };
setInterval(repaint, 60000);
document.addEventListener('visibilitychange', () => { if (!document.hidden) repaint(); });

// people: find by name or instrument, inside the chosen group
const pq = $('#pq'), plist = $('#plist');
if (pq && plist) {
  // each word may match anywhere in the name or instruments ("kavita violin")
  const run = fromChip => {
    const v = fold(pq.value.trim()), words = v.split(/\s+/).filter(Boolean); let n = 0;
    for (const li of $$('.person', plist)) { const q = fold(li.dataset.q); li.hidden = !!v && !words.every(w => q.includes(w)); if (!li.hidden && !li.closest('.pgroup').hidden) n++; }
    for (const g of $$('.pgroup', plist)) g.classList.toggle('nomatch', !$$('.person', g).some(li => !li.hidden));
    const none = $('#pnone'), gb = $('#pchips button[aria-pressed="true"]'), scoped = gb && gb.dataset.g;
    // a group chip on its own also says how many people it shows
    $('#pcount').textContent = v ? (n === 1 ? T('1 result') : TF('{n} results', { n })) : fromChip === true ? (scoped ? TF('{n} people in {group}', { n, group: gb.textContent.trim() }) : TF('{n} people', { n })) : '';
    none.hidden = !v || n > 0;
    if (!none.hidden) {
      $('#pnone-msg').textContent = scoped ? TF('Nobody in {group} matches “{q}”.', { group: gb.textContent, q: pq.value.trim() }) : TF('Nobody matches “{q}”.', { q: pq.value.trim() });
      $('#pnone-all').hidden = !scoped;
    }
  };
  pq.addEventListener('input', () => { run(); setParam('q', pq.value.trim()); });
  plist.addEventListener('filtered', () => run(true));
  $('#pnone-all').addEventListener('click', () => { const b = $('#pchips button[data-g=""]'); if (b) b.click(); pq.focus(); });
  $('#pnone-clear').addEventListener('click', () => { pq.value = ''; run(); setParam('q', ''); pq.focus(); });
  pq.value = new URLSearchParams(location.search).get('q') || ''; run();
}

// class pages: "Back to all classes" returns to the filtered list the visitor came from
// only when this visit came straight from the finder in this tab; other entry points keep "Back to all classes"
for (const a of $$('a[data-back-results]')) {
  try {
    const u = sessionStorage.getItem('cmcb-results-' + document.documentElement.lang), ref = document.referrer ? new URL(document.referrer) : null;
    if (u && u.includes('?') && ref && ref.origin === location.origin && ref.pathname === u.split('?')[0] && ref.search) { a.href = ref.pathname + ref.search; a.textContent = T('Back to your results'); }
  } catch (e) {}
}

// search
const sf = $('#sform');
if (sf && window.CMCB_INDEX) {
  const inp = $('#q'), out = $('#sres'), sc = $('#scount');
  const run = () => {
    const t = fold(inp.value.trim()); out.textContent = '';
    const sn = $('#snone'); if (sn) sn.hidden = true;
    if (!t) { sc.textContent = ''; return; }
    const words = t.split(/\s+/);
    const score = i => { const tt = fold(i.t), all = tt + ' ' + fold(i.s); if (!words.every(w => all.includes(w))) return 0; return tt.includes(t) ? 3 : words.every(w => tt.includes(w)) ? 2 : 1; };
    const all = window.CMCB_INDEX.map(i => [score(i), i]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1]), hits = all.slice(0, 60);
    sc.textContent = all.length > hits.length ? TF('Showing {shown} of {n} results. Add a word to narrow them.', { shown: hits.length, n: all.length }) : all.length === 1 ? T('1 result') : all.length ? TF('{n} results', { n: all.length }) : TF('No results for “{q}”.', { q: inp.value.trim() });
    if (sn) sn.hidden = all.length > 0;
    for (const h of hits) { const li = document.createElement('li'); li.className = 'row'; const h3 = document.createElement('h3'); const a = document.createElement('a'); a.href = h.u; a.textContent = h.t; h3.append(a); const m = document.createElement('p'); m.className = 'meta'; m.textContent = h.k; li.append(h3, m); out.append(li); }
  };
  inp.value = new URLSearchParams(location.search).get('q') || ''; run();
  inp.addEventListener('input', () => { run(); history.replaceState(null, '', location.pathname + (inp.value ? '?q=' + encodeURIComponent(inp.value) : '')); });
  sf.addEventListener('submit', e => e.preventDefault());
}

// demo forms: validate in words, confirm inline, send nothing
for (const f of $$('form[data-demo]')) {
  const ok = $('.success', f), sum = $('.form-errs', f);
  const reset = () => { if (ok) ok.hidden = true; };
  // one field: show or clear its message; returns true when it needs fixing
  const check = el => {
    const err = el.parentElement.querySelector('.err'); if (!err) return false;
    let msg = '';
    if (el.required && !el.value.trim()) msg = T('Please fill this in.');
    else if (el.type === 'email' && el.value && !/^\S+@\S+\.\S+$/.test(el.value)) msg = T('That email doesn’t look complete. Check for an @ and a dot.');
    err.textContent = msg; err.hidden = !msg;
    if (msg) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid');
    return !!msg;
  };
  const summarize = n => { if (sum) { sum.textContent = n ? (n === 1 ? T('1 answer needs fixing. The message under it says how.') : TF('{n} answers need fixing. The message under each says how.', { n })) : ''; sum.hidden = !n; } };
  const fields = () => $$('input,select,textarea', f).filter(el => el.parentElement.querySelector('.err'));
  // after a failed check, a field that had an error is re-checked as it is corrected, and the summary count follows
  const recheck = e => { const el = e.target; if (el.getAttribute && el.getAttribute('aria-invalid') === 'true') { check(el); summarize(fields().filter(x => x.getAttribute('aria-invalid') === 'true').length); } };
  f.addEventListener('input', e => { reset(); recheck(e); });
  f.addEventListener('change', recheck);
  f.addEventListener('submit', e => {
    e.preventDefault();
    if (f.dataset.demo !== 'form') return;
    reset();
    let bad = null, n = 0;
    for (const el of fields()) { if (check(el)) { n++; if (!bad) bad = el; } }
    summarize(n);
    if (bad) { bad.focus(); return; }
    // re-insert the confirmation so screen readers announce it again; keep the original text once, so a double submit can't blank it
    if (ok) { if (ok.dataset.html == null) ok.dataset.html = ok.innerHTML; const h = ok.dataset.html; ok.innerHTML = ''; ok.hidden = false; setTimeout(() => { ok.innerHTML = h; }, 50); }
  });
}
}
