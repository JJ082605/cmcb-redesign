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
// keep the reader's place: if the page in the other language has the same section id, go there with the #fragment
for (const a of langLinks) a.addEventListener('click', e => {
  const id = decodeURIComponent(location.hash.slice(1));
  if (!id || !document.getElementById(id) || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  const go = h => { location.href = a.href.split('#')[0] + h; };
  fetch(a.href.split('#')[0]).then(r => r.ok ? r.text() : '').then(t => {
    const d = new DOMParser().parseFromString(t, 'text/html');
    go(d.getElementById(id) ? '#' + encodeURIComponent(id) : '');
  }).catch(() => go('#' + encodeURIComponent(id)));  // can't check (e.g. opened from disk): pages share their section ids, so keep it
});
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
  // the menu folds away only now that the button works; without this script the links stay visible
  document.documentElement.classList.add('navjs');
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
const ca = $('#closing'); if (ca) { ca.hidden = !cl; if (cl) $('#closing-text').textContent = ((document.documentElement.lang || '').startsWith('zh') ? '' : ' ') + cl.t; }

// windows lit tonight: lit = on now or today, warm = within 7 days, past = over.
// Event times are Boston wall-clock times, so compare them in Boston time whatever the visitor's timezone.
// an all-day or date-only event lasts until midnight after its last Boston date
const endOf = (de, allday) => { if (de.length > 10 && !allday) return bosInstant(de); const x = bosInstant(de.slice(0, 10) + 'T23:59'); return x && new Date(+x + 60000); };
const bosInstant = s => { // "2026-12-11T18:00" in Boston -> real Date
  const guess = new Date(s + 'Z'); if (isNaN(guess)) return null;
  const p = bosParts(guess), asBos = Date.UTC(+p.year, p.month - 1, +p.day, p.hour % 24, +p.minute);
  return new Date(guess.getTime() - (asBos - guess.getTime()));
};
for (const w of $$('.win[data-start]')) {
  const ds = w.dataset.start, de = w.dataset.end || ds;
  const s = bosInstant(ds.length <= 10 ? ds + 'T00:00' : ds), e = endOf(de, w.dataset.allday);
  if (!s || !e) continue;
  w.classList.remove('past', 'lit', 'warm');
  const st = $('.state', w); let label = ''; const dd = dayDiff(ds.slice(0, 10));
  if (e < now && !(dd === 0 && w.classList.contains('closing'))) { w.classList.add('past'); label = T('Already happened'); }
  else if (dd === 0 || (s <= now && e >= now)) { label = s <= now ? T('On now') : T('Today'); w.classList.add('lit'); }
  else if (dd <= 7) { w.classList.add('warm'); label = T('Next 7 days'); }
  if (st) st.textContent = label;
}
for (const p of $$('.evstat[data-start]')) {
  const ds = p.dataset.start, de = p.dataset.end || ds;
  const s = bosInstant(ds.length <= 10 ? ds + 'T00:00' : ds), e = endOf(de, p.dataset.allday);
  if (!s || !e) continue;
  const dd = dayDiff(ds.slice(0, 10)), over = e < now;
  const st = over ? 'past' : (dd <= 0 && s <= now) || dd === 0 ? 'lit' : dd <= 7 ? 'warm' : '';
  p.className = 'evstat ' + st; p.hidden = !st;
  p.textContent = st === 'past' ? T('This event has already happened.') : st === 'lit' ? (s <= now ? T('On now') : T('Today')) : st === 'warm' ? T('Next 7 days') : '';
  for (const x of $$('.ev-tix')) x.hidden = over;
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

// F03: class sessions end on Boston time, checked when the page is viewed, not when it was built
const bostonDay = () => { try { const p = bosParts(new Date()); return `${p.year}-${p.month}-${p.day}`; } catch (e) { return new Date().toISOString().slice(0, 10); } };
const today = bostonDay();
// availability copied from cmcb.org more than three weeks ago is too old to lean on
const staleSnap = d => d && /^\d{4}-\d{2}-\d{2}$/.test(d) && (Date.parse(today) - Date.parse(d)) / 864e5 > 21;
for (const c of $$('li.section[data-end]')) {
  if (!c.dataset.end || c.dataset.end >= today || $('.facts .pill.past', c)) continue;
  c.classList.add('ended'); c.dataset.open = '0';
  const pl = $('.facts .pill', c), sm = pl && pl.parentElement.querySelector('small.unsure');
  if (pl) { pl.className = 'pill past'; pl.textContent = T('Ended'); }
  if (sm) sm.textContent = '';
  for (const x of $$('.door, .btn, .copysec, .copied, .snote, .acts-row', c)) x.remove();
  const n = document.createElement('p'); n.className = 'note snote'; n.textContent = T('This session has ended. Ask Student Services when the next one starts.'); c.append(n);
}
{ const ra = $('.regarea'), d = ra && ra.dataset.asof;
  if (staleSnap(d)) for (const sm of $$('li.section:not(.ended) small.unsure')) sm.textContent = T('Check current availability in ASAP'); }
// F12: several sessions share one ASAP course link: copy this session's details to paste or read back there
document.documentElement.classList.add('copyjs');
for (const b of $$('button.copysec')) b.addEventListener('click', async () => {
  const txt = b.dataset.copy, live = b.closest('li') && $('.copied', b.closest('li'));
  let ok = false;
  try { await navigator.clipboard.writeText(txt); ok = true; } catch (e) {
    const ta = document.createElement('textarea'); ta.value = txt; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.append(ta); ta.select();
    try { ok = document.execCommand('copy'); } catch (x) {} ta.remove(); b.focus(); }
  if (live) live.textContent = ok ? TF('Copied: {x}', { x: txt }) : TF('Could not copy. The session is: {x}', { x: txt });
});

// finder: filters live in the query string so every view has an address
const facets = $('#facets'), res = $('#results');
if (facets && res) {
  const rows = $$('.row', res), count = $('#count'), none = $('#none'), flexhead = $('#flexhead'), askhead = $('#askhead');
  // F03: sessions that have ended since the build no longer count as open; a class whose sessions have all ended waits for new dates
  const stale = staleSnap(res.dataset.asof);
  for (const r of rows) {
    if (r.dataset.secs) { r.dataset.secs = r.dataset.secs.split(' ').map(x => { const [d, l, o, e] = x.split('@'); return [d, l, e && e < today ? '0' : o, e].join('@'); }).join(' ');
      r.dataset.open = r.dataset.secs.split(' ').some(x => x.split('@')[2] === '1') ? '1' : '0'; }
    const pl = $('.price .pill', r);
    if (pl && r.dataset.ends && r.dataset.ends < today) { pl.className = 'pill tba'; pl.textContent = T('Dates to come'); for (const x of $$('.price .rep', r)) x.remove(); }
    else if (stale) for (const x of $$('.price .rep', r)) x.textContent = T('Check current availability in ASAP');
  }
  const q = new URLSearchParams(location.search);
  const okAge = v => /^\d{1,3}$/.test(v) && +v <= 120;
  // values from a shared link are checked against the real choices; one that can't be used is left out, and the page says so
  const bad = [];
  for (const el of facets.elements) {
    if (!el.name) continue; const v = q.get(el.name); if (v == null || v === '') continue;
    let ok = true;
    if (el.type === 'checkbox') { ok = v === '1'; el.checked = ok; }
    else if (el.tagName === 'SELECT') { ok = [...el.options].some(o => o.value && o.value === v); el.value = ok ? v : ''; }
    else if (el.type === 'number') { ok = okAge(v); el.value = ok ? v : ''; }
    else el.value = v;
    if (!ok) bad.push(v);
  }
  const badq = $('#badq');
  if (badq && bad.length) { badq.textContent = TF('A filter in this link could not be used (“{v}”), so it was left out.', { v: bad.join('”, “') }); badq.hidden = false; }
  // F20: the years each age group covers, so a class that only touches a group at its edge can say so
  const band = k => { const m = /^(\d+)-(\d+)$/.exec(k || ''); return m ? [+m[1], +m[2]] : k === 'adult' ? [18, 120] : null; };
  const optText = (sel, v) => { const o = sel && [...sel.options].find(o => o.value === v); return o ? o.textContent.trim() : v; };
  let lastYears = null;
  const apply = push => {
    const f = Object.fromEntries(new FormData(facets));
    const yel = facets.elements.years, asel = facets.elements.age;
    const vy = facets.elements.years && facets.elements.years.validity;
    const malformed = !!vy && (vy.badInput || vy.rangeOverflow || vy.rangeUnderflow || vy.stepMismatch);
    let years = !malformed && okAge(f.years || '') ? f.years : '';
    if (yel) { let ye = $('#years-err'); if (!ye) { ye = document.createElement('p'); ye.id = 'years-err'; ye.className = 'err'; ye.hidden = true; yel.after(ye); yel.setAttribute('aria-describedby', (yel.getAttribute('aria-describedby') || '') + ' years-err'); }
      // F22: say what the field takes; while the entry can't be used, the last working age stays applied
      if ((f.years || malformed) && !years) { yel.setAttribute('aria-invalid', 'true'); ye.textContent = T('Enter a whole number of years from 0 to 120, like 7. For a baby under 1, enter 0.'); ye.hidden = false; years = lastYears || ''; }
      else { yel.removeAttribute('aria-invalid'); ye.hidden = true; }
      if (years) f.years = years; else delete f.years; }
    // F6: an exact age replaces the age group, which is set aside until the age is cleared
    if (asel) { asel.disabled = !!years; if (years) delete f.age; else if (asel.value) f.age = asel.value;
      const o0 = asel.options[0]; if (o0) { if (!o0.dataset.base) o0.dataset.base = o0.textContent; o0.textContent = years ? TF('Using exact age {n}', { n: years }) : o0.dataset.base; }
      if (years && asel.value) { asel.dataset.keep = asel.value; asel.value = ''; } else if (!years && asel.dataset.keep) { asel.value = asel.dataset.keep; delete asel.dataset.keep; if (asel.value) f.age = asel.value; } }
    const al = $('#age-live');
    if (al && lastYears !== null && (years || '') !== (lastYears || '')) al.textContent = years ? TF('Age filter on: {n}. The age group is set aside.', { n: years }) : T('Age filter removed.');
    lastYears = years || '';
    let n = 0;
    // F08: "Strings: all" and the other family choices match any instrument in the family
    const io = f.instrument && facets.elements.instrument && [...facets.elements.instrument.options].find(o => o.value === f.instrument);
    const ikeys = io && io.dataset.keys ? io.dataset.keys.split('|') : f.instrument ? [f.instrument] : [];
    // F04: with no age range on record, an exact age is neither a match nor a miss: those go under "Ask about eligibility"
    const ageUnknown = r => years && r.dataset.amin === '';
    for (const r of rows) {
      const ok = (!f.age || r.dataset.age.split(' ').includes(f.age)) && (!f.instrument || r.dataset.inst.split('|').some(i => ikeys.includes(i))) &&
        (!f.format || r.dataset.format === f.format) && (!f.day || r.dataset.day.split(' ').includes(f.day) || r.dataset.flex === '1') && (!f.open || r.dataset.open === '1') &&
        (!f.location || (r.dataset.loc || '').split(' ').includes(f.location)) &&
        (!f.day || !f.location || r.dataset.flex === '1' || !(r.dataset.slots || '') || r.dataset.slots.split(' ').includes(f.day + '@' + f.location)) &&
        // day, campus and "with spots" must all hold for the same section
        (!(f.open && (f.day || f.location)) || r.dataset.flex === '1' || !(r.dataset.secs || '') || r.dataset.secs.split(' ').some(x => { const [d, l, o] = x.split('@'); return o === '1' && (!f.day || d === f.day) && (!f.location || l === f.location); })) &&
        (!years || ageUnknown(r) || (+r.dataset.amin <= +years && +years <= +r.dataset.amax));
      r.classList.toggle('dim', !ok); if (ok) n++;
      // F16/F20: a filtered card says which of its times and places match, and when it only touches an age group at the edge
      const bits = [];
      if (ok && (f.day || f.location) && r.dataset.flex !== '1' && r.dataset.secs) {
        const m = [...new Set(r.dataset.secs.split(' ').filter(x => { const [d, l, o] = x.split('@'); return (!f.day || d === f.day) && (!f.location || l === f.location) && (!f.open || o === '1'); })
          .map(x => { const [d, l] = x.split('@'); return [d && optText(facets.elements.day, d), l && optText(facets.elements.location, l)].filter(Boolean).join(document.documentElement.lang.startsWith('zh') ? '、' : ', '); }))].filter(Boolean);
        if (m.length) bits.push(TF('Matches your search: {x}', { x: m.join(document.documentElement.lang.startsWith('zh') ? '；' : '; ') }));
      }
      const bd = ok && f.age && band(f.age);
      if (bd) { const lo = Math.max(bd[0], +r.dataset.amin), hi = Math.min(bd[1], +r.dataset.amax); if (lo === hi && bd[1] > bd[0]) bits.push(TF('Only age {n} in this group', { n: lo })); }
      let fm = $('.fmatch', r);
      if (bits.length && !fm) { fm = document.createElement('p'); fm.className = 'meta fmatch'; $('.price', r).before(fm); }
      if (fm) { fm.textContent = bits.join(' · '); fm.hidden = !bits.length; }
    }
    // a chosen day: classes that meet that day first, then lessons and therapy set with the teacher on any day
    const isAsk = r => ageUnknown(r) && !r.classList.contains('dim');
    const isFlex = r => f.day && r.dataset.flex === '1' && !r.classList.contains('dim') && !isAsk(r);
    const exact = rows.filter(r => !r.classList.contains('dim') && !isFlex(r) && !isAsk(r)), flex = rows.filter(isFlex), ask = rows.filter(isAsk);
    if (flexhead) {
      for (const r of [...exact, flexhead, ...flex, ...(askhead ? [askhead] : []), ...ask, ...rows.filter(r => r.classList.contains('dim'))]) res.append(r);
      flexhead.hidden = !flex.length; if (askhead) askhead.hidden = !ask.length;
      // F09: the second group names the chosen day and says it is not yet confirmed
      const fh = $('h3', flexhead); if (fh) { if (!fh.dataset.base) fh.dataset.base = fh.textContent; fh.textContent = f.day ? TF('Ask about a time on {day}', { day: optText(facets.elements.day, f.day) }) : fh.dataset.base; }
    }
    count.textContent = n === 1 ? T('1 program') : TF('{n} programs', { n });
    const fv = $('#fview'); if (fv) fv.textContent = n === 1 ? T('Show 1 program') : TF('Show {n} programs', { n });
    // a chosen day or campus travels to the class page, which then shows the matching times first
    const carry = new URLSearchParams(); if (f.day) carry.set('day', f.day); if (f.location) carry.set('location', f.location); if (f.open && (f.day || f.location)) carry.set('open', '1');
    for (const r of rows) { const a = $('h3 a', r); if (!a) continue; if (!a.dataset.base) a.dataset.base = a.getAttribute('href'); a.setAttribute('href', a.dataset.base + (carry.toString() && r.dataset.flex !== '1' ? '?' + carry : '')); }
    none.hidden = n > 0;
    // one-tap recovery: drop a single filter, keep the rest
    const uf = $('#unfilter'); if (uf) {
      uf.textContent = '';
      if (!n) for (const el of facets.elements) {
        if (!el.name || !(el.type === 'checkbox' ? el.checked : el.value)) continue;
        const label = el.type === 'checkbox' ? el.parentElement.textContent.trim() : el.type === 'number' ? TF('Age {n}', { n: el.value }) : el.selectedOptions[0].textContent;
        const b = document.createElement('button'); b.type = 'button'; b.className = 'btn';
        b.textContent = TF('Remove “{f}”', { f: label });
        b.addEventListener('click', () => { if (el.type === 'checkbox') el.checked = false; else el.value = ''; apply(true); const first = $('#count'); if (first) first.focus(); });
        uf.append(b);
      }
    }
    // the closed Filters control and the Edit filters button name the active filters, not just how many
    const act = [...facets.elements].filter(el => el.name && (el.type === 'checkbox' ? el.checked : el.type === 'number' ? years : el.value)).map(el => el.type === 'checkbox' ? (el.dataset.short || el.parentElement.textContent.trim()) : el.type === 'number' ? TF('Age {n}', { n: el.value }) : el.selectedOptions[0].textContent);
    const zhp = document.documentElement.lang.startsWith('zh');
    const sum = act.length ? '(' + act.length + ')' + (zhp ? '：' : ': ') + act.join(zhp ? '、' : ', ') : '';
    const fs = $('#fsum'); if (fs) fs.textContent = sum;
    // F10: the floating button stays short; the active filters show as removable chips by the count
    const fj = $('#fjsum'); if (fj) fj.textContent = act.length ? '(' + act.length + ')' : '';
    const ac = $('#achips');
    if (ac) { ac.textContent = '';
      for (const el of [...facets.elements].filter(el => el.name && (el.type === 'checkbox' ? el.checked : el.type === 'number' ? years : el.value))) {
        const label = el.type === 'checkbox' ? (el.dataset.short || el.parentElement.textContent.trim()) : el.type === 'number' ? TF('Age {n}', { n: years }) : el.selectedOptions[0].textContent;
        const b = document.createElement('button'); b.type = 'button'; b.className = 'achip';
        b.setAttribute('aria-label', TF('Remove filter: {f}', { f: label })); b.textContent = label;
        b.addEventListener('click', () => { if (el.type === 'checkbox') el.checked = false; else el.value = ''; if (el.name === 'age') delete el.dataset.keep; apply(true); count.focus(); });
        ac.append(b);
      }
      ac.hidden = !ac.children.length; }
    const qs = new URLSearchParams(); for (const [k, v] of Object.entries(f)) if (v) qs.set(k, v);
    if (push) history.replaceState(null, '', location.pathname + (qs.toString() ? '?' + qs : ''));
    try { sessionStorage.setItem('cmcb-results-' + document.documentElement.lang, location.pathname + (qs.toString() ? '?' + qs : '')); } catch (e) {}
  };
  // on phones, filters fold away under one button so the results come first
  const disc = $('#fdisc');
  const mq = matchMedia('(max-width: 860px)');
  if (disc) { disc.open = !mq.matches; mq.addEventListener('change', e => { disc.open = !e.matches; }); }
  count.tabIndex = -1;
  // phones: a button at the end of the open filters closes them and goes to the updated count
  const fview = $('#fview');
  if (fview && disc) {
    const sv = () => { fview.hidden = !mq.matches; }; sv(); mq.addEventListener('change', sv);
    fview.addEventListener('click', () => { disc.open = false; count.scrollIntoView({ block: 'start' }); count.focus(); });
    // a focused field and its hint are lifted clear of the sticky "Show N programs" bar (and the phone keyboard)
    let ft; facets.addEventListener('focusin', e => {
      const el = e.target; if (!mq.matches || !disc.open || !el.matches('input,select')) return;
      clearTimeout(ft); ft = setTimeout(() => {
        if (document.activeElement !== el) return;
        const fs = el.closest('fieldset'), hint = el.getAttribute('aria-describedby') && document.getElementById(el.getAttribute('aria-describedby').trim().split(/\s+/)[0]);
        const vv = window.visualViewport, mh = $('.masthead'), top = Math.max(vv ? vv.offsetTop : 0, mh && getComputedStyle(mh).position === 'sticky' ? mh.getBoundingClientRect().bottom : 0) + 12, bar = fview.closest('.fview-bar');
        const bottom = Math.min(vv ? vv.offsetTop + vv.height : innerHeight, bar && !fview.hidden ? bar.getBoundingClientRect().top : Infinity) - 12;
        const f = el.getBoundingClientRect(), h = hint && fs && fs.contains(hint) ? hint.getBoundingClientRect() : f;
        // the whole fieldset when it fits, else the field with its hint, else the field alone
        let r = fs ? fs.getBoundingClientRect() : f; if (r.bottom - r.top > bottom - top) r = { top: Math.min(f.top, h.top), bottom: Math.max(f.bottom, h.bottom) };
        if (r.bottom - r.top > bottom - top) r = f;
        const dy = r.bottom > bottom ? Math.min(r.bottom - bottom, r.top - top) : r.top < top ? r.top - top : 0;
        if (dy) scrollBy({ top: dy, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      }, 350);
    });
  }
  // F14: remember which result was opened, so "Back to your results" returns to it
  res.addEventListener('click', e => { const a = e.target.closest('.row h3 a'); if (a) try { sessionStorage.setItem('cmcb-last-' + document.documentElement.lang, a.closest('.row').id); } catch (x) {} });
  facets.addEventListener('change', () => apply(true));
  // B4: an exact age filters as it is typed, after a short pause
  { const ye = facets.elements.years; let tm; if (ye) ye.addEventListener('input', () => { clearTimeout(tm); tm = setTimeout(() => apply(true), 300); }); }
  facets.addEventListener('reset', () => { if (facets.elements.age) delete facets.elements.age.dataset.keep; setTimeout(() => apply(true)); });
  facets.addEventListener('submit', e => e.preventDefault());
  // F07: a link with a value that could not be used is tidied to the filters actually applied
  apply(bad.length > 0);
  // back from a class page: bring the card the visitor opened back into view and focus its link
  if (/^#r-[\w-]+$/.test(location.hash)) { const r = document.getElementById(location.hash.slice(1)); const a = r && $('h3 a', r); if (a) { if (disc && mq.matches) disc.open = false; const go = () => { r.scrollIntoView({ block: 'center' }); a.focus({ preventScroll: true }); }; go(); addEventListener('load', () => setTimeout(() => { if (document.activeElement === a) r.scrollIntoView({ block: 'center' }); }, 0), { once: true }); } }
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
  if (announce) { live = document.createElement('p'); live.className = 'chipcount'; live.setAttribute('role', 'status'); live.setAttribute('aria-live', 'polite'); chips.after(live); }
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
  if (pre) { const b = $(`button[data-${attr}="${CSS.escape(pre)}"]`, chips) || $$(`button[data-${attr}]`, chips).find(x => x.dataset.also && x.dataset.also.split(' ').includes(pre)); if (b) b.click(); }
};
chipFilter('#pchips', '#plist', 'g', '.pgroup');
chipFilter('#nchips', '#nlist', 't', '.story', true);
// events: a category whose events have all moved to Recently loses its chip; an empty view says so and offers a way back
if (ewins) {
  const chips = $('#echips'), enone = $('#enone');
  window.pruneChips = () => { if (chips) for (const b of $$('button[data-c]', chips)) if (b.dataset.c && b.getAttribute('aria-pressed') !== 'true' && !$$('.win', ewins).some(w => w.dataset.cat === b.dataset.c && !w.classList.contains('past'))) {
    if (document.activeElement === b) { const on = $('button[aria-pressed="true"]', chips); if (on) on.focus(); }
    b.parentElement.remove(); } };
  // nothing left at all: say so and point to the school calendar and series; the reset button is only for an emptied category
  const showNone = (n, cat) => { if (!enone) return; enone.hidden = n > 0; const c = $('#enone-cat'), a = $('#enone-all'); if (c) c.hidden = !cat; if (a) a.hidden = !!cat; };
  window.eNone = showNone;
  ewins.addEventListener('filtered', e => { const b = chips && $('button[aria-pressed="true"]', chips); showNone(e.detail, b && b.dataset.c); setTimeout(pruneChips); });
  showNone($$('.win', ewins).filter(w => !w.classList.contains('past')).length, '');
  const all = $('#eall'); if (all && chips) all.addEventListener('click', () => { const b = $('button[data-c=""]', chips); if (b) { b.click(); b.focus(); } });
}
chipFilter('#echips', '#ewins', 'c', '.win', true);
if (window.pruneChips) pruneChips();
// F37: the category buttons appear only now that they work; without this script the full lists stay as they are
document.documentElement.classList.add('chipjs');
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

// event and news pages opened from a filtered list: the back link returns to that filtered list
for (const a of $$('a[data-back-index]')) {
  try {
    const ref = document.referrer ? new URL(document.referrer) : null, to = new URL(a.href, location.href);
    if (ref && ref.origin === location.origin && ref.search && ref.pathname.replace(/index\.html$/, '') === to.pathname.replace(/index\.html$/, '')) { a.href = ref.pathname + ref.search; a.textContent = T('Back to filtered results'); }
  } catch (e) {}
}

// tables wider than the page scroll sideways: then (only then) the scroll box is a named, focusable region
const twFit = () => { for (const w of $$('.tw[data-label]')) { const o = w.scrollWidth > w.clientWidth + 1;
  if (o) { w.setAttribute('role', 'region'); w.setAttribute('aria-label', w.dataset.label); w.tabIndex = 0; } else { w.removeAttribute('role'); w.removeAttribute('aria-label'); w.removeAttribute('tabindex'); }
  w.classList.toggle('over', o); } };
twFit(); addEventListener('resize', twFit);
// web fonts and late layout change table widths: check again once they settle
if (document.fonts && document.fonts.ready) document.fonts.ready.then(twFit);
if (window.ResizeObserver) { const ro = new ResizeObserver(() => twFit()); for (const w of $$('.tw[data-label]')) { ro.observe(w); if (w.firstElementChild) ro.observe(w.firstElementChild); } }

// news: a year heading hides when the chosen type has nothing that year, and so does its jump link
const nl2 = $('#nlist');
if (nl2) { const yrs = () => { for (const h of $$('h3.yr', nl2)) { const y = h.id.slice(2), any = $$('.story[data-y="' + y + '"]:not(.lead)', nl2).some(x => !x.hidden); h.hidden = !any; for (const l of $$('.yrs a[href="#' + h.id + '"]')) l.parentElement.hidden = !any; } }; nl2.addEventListener('filtered', yrs); yrs(); }

// class pages: "Back to all classes" returns to the filtered list the visitor came from
// only when this visit came straight from the finder in this tab; other entry points keep "Back to all classes"
for (const a of $$('a[data-back-results]')) {
  try {
    const u = sessionStorage.getItem('cmcb-results-' + document.documentElement.lang), ref = document.referrer ? new URL(document.referrer) : null;
    // F18: unfiltered visits get their row back too; only a filtered list changes the link's words
    if (u && ref && ref.origin === location.origin && ref.pathname === u.split('?')[0]) { let last = ''; try { last = sessionStorage.getItem('cmcb-last-' + document.documentElement.lang) || ''; } catch (x) {} a.href = ref.pathname + ref.search + (/^r-[\w-]+$/.test(last) ? '#' + last : ''); if (ref.search) a.textContent = T('Back to your results'); }
  } catch (e) {}
}

// class pages opened from a filtered list: sections on the chosen day and campus come first, the rest under "Other times and locations"
{
  const qp = new URLSearchParams(location.search), wd = qp.get('day') || '', wl = qp.get('location') || '', wo = qp.get('open') === '1';
  const cards = $$('li.section[data-day]');
  const hit = c => (!wd || c.dataset.day === wd) && (!wl || c.dataset.loc === wl) && (!wo || c.dataset.open === '1');
  const first = cards.length && $$('ul.sections')[0];
  if ((wd || wl) && first && cards.some(hit) && !cards.every(hit)) {
    const multi = $$('.sec-h').length > 0;
    const h = document.createElement('h3'); h.className = 'sec-h match-h';
    h.textContent = T('Times that match your search');
    const ul = document.createElement('ul'); ul.className = 'sections match';
    for (const c of cards.filter(hit)) {
      if (multi && c.dataset.course) { const p = document.createElement('p'); p.className = 'sec-course'; p.textContent = c.dataset.course; c.prepend(p);
        if (c.dataset.req) { const r = document.createElement('p'); r.className = 'note sec-pre'; r.textContent = c.dataset.req; p.after(r); } }
      ul.append(c);
    }
    const anchor = first.previousElementSibling && first.previousElementSibling.matches('.sec-h, .sec-pre') ? ($$('.sec-h')[0] || first) : first;
    const oh = document.createElement('h3'); oh.className = 'sec-h'; oh.textContent = T('Other times and locations');
    anchor.before(h, ul, oh);
    // a course whose sections all moved up loses its now-empty heading and list
    for (const u of $$('ul.sections:not(.match)')) if (!u.children.length) { let p = u.previousElementSibling; while (p && p.matches('.sec-pre, .sec-h') && p !== oh) { const q = p.previousElementSibling; p.remove(); if (!p.matches('.sec-pre')) break; p = q; } u.remove(); }
  }
}

// search
const sf = $('#sform');
if (sf && window.CMCB_INDEX) {
  const inp = $('#q'), out = $('#sres'), sc = $('#scount'), st = $('#stypes');
  const F = i => i._f || (i._f = { t: fold(i.t), h: fold(i.h), s: fold(i.s), b: fold(i.b) });
  // optimal string alignment distance (Damerau-Levenshtein with adjacent swaps): "gitar" is 1 from "guitar", "violn" 1 from "violin"
  const dist = (a, b) => { const m = a.length, n = b.length; if (Math.abs(m - n) > 2) return 9; const d = []; for (let i = 0; i <= m; i++) { d[i] = [i]; for (let j = 1; j <= n; j++) d[i][j] = i ? 0 : j; }
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) { const c = a[i - 1] === b[j - 1] ? 0 : 1; d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c); if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); }
    return d[m][n]; };
  const CJK = /[\u3400-\u9fff]/;
  const CJK_STOP = '的和与及班课程年月日人中心音乐会';  // single characters too common in titles to suggest anything
  // closest matches: each query word against the words of titles (boosted) and of English names and instruments; weak ones dropped
  const fuzzy = (words, raw) => {
    const sc2 = i => { const f = i._f, tw = f.t.split(/[^\p{L}\p{N}]+/u).filter(Boolean), ew = fold(i.e || '').split(/[^\p{L}\p{N}]+/u).filter(Boolean); let n = 0;
      if (CJK.test(raw)) { // Chinese: the query's 1- and 2-character pieces found in the title
        const q = raw.replace(/\s+/g, ''); const seen = new Set(); for (let k = 0; k < q.length; k++) for (const len of [2, 1]) { const piece = q.substr(k, len); if (piece.length === len && CJK.test(piece) && !(len === 1 && CJK_STOP.includes(piece)) && !seen.has(piece) && f.t.includes(piece)) { seen.add(piece); n += len; } }
        return n; }
      for (const w of words) { if (w.length < 4) continue; const lim = w.length >= 5 ? 2 : 1; let best = 0;
        for (const x of tw) { const d = x.includes(w) ? 0 : dist(w, x); if (d <= lim) best = Math.max(best, 3 - d); }
        for (const x of ew) { const d = x.includes(w) ? 0 : dist(w, x); if (d <= lim) best = Math.max(best, 2.5 - d); }
        n += best; }
      return n; };
    const all = window.CMCB_INDEX.map((i, k) => (F(i), [sc2(i), i, k])).filter(x => x[0] >= 1);
    const top = Math.max(0, ...all.map(x => x[0]));
    // ties go to the shorter, more specific title ("Beginning Guitar" before a longer class that also names guitar)
    return all.filter(x => x[0] >= top / 2).sort((a, b) => b[0] - a[0] || a[1].t.length - b[1].t.length || a[2] - b[2]).map(x => x[1]); };
  // F53: type shortcuts with counts, only when the results mix more than one type
  const TYPES = [['class', 'Classes'], ['person', 'People'], ['page', 'Pages'], ['news', 'News'], ['event', 'Events']];
  let ty = '';
  const showTypes = (all) => { if (!st) return; st.textContent = ''; const c = {}; for (const i of all) c[i.y] = (c[i.y] || 0) + 1;
    const have = TYPES.filter(([k]) => c[k]); st.hidden = have.length < 2; if (st.hidden) { ty = ''; return; }
    if (ty && !c[ty]) ty = '';
    const ul = document.createElement('ul'); ul.className = 'chips'; ul.setAttribute('aria-label', T('Show only'));
    for (const [k, n] of [['', 'All results']].concat(have)) { const li = document.createElement('li'), b = document.createElement('button'); b.type = 'button'; b.dataset.y = k; b.setAttribute('aria-pressed', ty === k);
      b.textContent = (k ? T(n) : T('All results')) + ' (' + (k ? c[k] : all.length) + ')'; li.append(b); ul.append(li); }
    st.append(ul); };
  if (st) st.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; ty = b.dataset.y; run(); const nb = $('button[data-y="' + ty + '"]', st); if (nb) nb.focus(); });
  const run = () => {
    const t = fold(inp.value.trim()); out.textContent = '';
    const sn = $('#snone'); if (sn) sn.hidden = true;
    if (!t) { sc.textContent = ''; if (st) { st.hidden = true; st.textContent = ''; } return; }
    const words = t.split(/\s+/);
    // every word must be somewhere; title matches rank first, then section headings, then keywords (lede, aliases), then body text
    const score = i => { const f = F(i), all = f.t + ' ' + f.h + ' ' + f.s + ' ' + f.b; if (!words.every(w => all.includes(w))) return 0;
      const has = x => words.every(w => x.includes(w));
      return f.t.includes(t) ? 6 : has(f.t) ? 5 : (f.h.includes(t) || has(f.h)) ? 4 : has(f.t + ' ' + f.h + ' ' + f.s) ? 3 : 1; };
    const found = window.CMCB_INDEX.map(i => [score(i), i]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1]);
    showTypes(found);
    const all = ty ? found.filter(i => i.y === ty) : found, hits = all.slice(0, 60);
    sc.textContent = all.length > hits.length ? TF('Showing {shown} of {n} results. Add a word to narrow them.', { shown: hits.length, n: all.length }) : all.length === 1 ? T('1 result') : all.length ? TF('{n} results', { n: all.length }) : TF('No results for “{q}”.', { q: inp.value.trim() });
    if (sn) sn.hidden = all.length > 0;
    const row = (h, to) => { const li = document.createElement('li'); li.className = 'row'; const h3 = document.createElement('h3'); const a = document.createElement('a'); a.href = h.u; if (h.l) { a.lang = h.l; a.textContent = h.t; } else { const mm = /^(.*?[（(])([A-Za-z][^（）()]*)([）)].*)$/.exec(h.t); if (mm && document.documentElement.lang !== 'en') { const s = document.createElement('span'); s.lang = 'en'; s.textContent = mm[2]; a.append(mm[1], s, mm[3]); } else a.textContent = h.t; } h3.append(a); const m = document.createElement('p'); m.className = 'meta'; m.textContent = h.k; li.append(h3, m); to.append(li); };
    for (const h of hits) row(h, out);
    // nothing found: the pages that match some of the words, or a shorter form of a single word ("wheelchairs" -> "wheelchair")
    const near = $('#snear'), nl = $('#snear-l');
    if (near && nl) {
      nl.textContent = ''; let sug = [];
      if (!all.length) sug = fuzzy(words, t);
      if (!all.length && !sug.length) {
        const part = i => { const f = F(i), x = f.t + ' ' + f.h + ' ' + f.s; return words.reduce((n, w) => n + (w.length < 3 ? 0 : x.includes(w) ? 2 : f.b.includes(w) ? 1 : 0), 0); };
        if (words.length > 1) sug = window.CMCB_INDEX.map(i => [part(i), i]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1]);
        else for (let n = t.length - 1; n >= 4 && !sug.length; n--) { const w = t.slice(0, n); const key = i => { const f = F(i); return (f.t + ' ' + f.h + ' ' + f.s).includes(w) ? 2 : f.b.includes(w) ? 1 : 0; }; sug = window.CMCB_INDEX.map(i => [key(i), i]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1]); }
      }
      for (const h of sug.slice(0, 5)) row(h, nl);
      near.hidden = !nl.children.length;
    }
  };
  inp.value = new URLSearchParams(location.search).get('q') || ''; run();
  inp.addEventListener('input', () => { ty = ''; run(); history.replaceState(null, '', location.pathname + (inp.value ? '?q=' + encodeURIComponent(inp.value) : '')); });
  sf.addEventListener('submit', e => e.preventDefault());
}

// demo forms: validate in words, confirm inline, send nothing
for (const f of $$('form[data-demo]')) {
  const ok = $('.success', f), sum = $('.form-errs', f);
  // the check button ships disabled so a page without JavaScript can't submit the preview; turn it on now the handler is here
  for (const b of $$('[data-demo-btn]', f)) b.disabled = false;
  const reset = () => { if (ok) ok.hidden = true; };
  // one field: show or clear its message; returns true when it needs fixing
  const check = el => {
    const err = el.parentElement.querySelector('.err'); if (!err) return false;
    let msg = '';
    if (el.required && !el.value.trim()) msg = T('Please fill this in.');
    else if (el.type === 'email' && el.value && (el.validity.typeMismatch || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()))) msg = T('That email doesn’t look complete. Check for an @ and a dot.');
    err.textContent = msg; err.hidden = !msg;
    if (msg) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid');
    return !!msg;
  };
  const summarize = n => { if (sum) { sum.textContent = n ? (n === 1 ? T('1 answer needs fixing. The message under it says how.') : TF('{n} answers need fixing. The message under each says how.', { n })) : ''; sum.hidden = !n; } };
  const fields = () => $$('input,select,textarea', f).filter(el => el.parentElement.querySelector('.err'));
  // after a failed check, a field that had an error is re-checked as it is corrected, and the summary count follows
  let tried = false;
  const recheck = e => { const el = e.target; if (tried && el.parentElement && el.parentElement.querySelector('.err')) { check(el); summarize(fields().filter(x => x.getAttribute('aria-invalid') === 'true').length); } };
  f.addEventListener('input', e => { reset(); recheck(e); });
  f.addEventListener('change', recheck);
  f.addEventListener('submit', e => {
    e.preventDefault();
    if (f.dataset.demo !== 'form') return;
    reset();
    tried = true;
    let bad = null, n = 0;
    for (const el of fields()) { if (check(el)) { n++; if (!bad) bad = el; } }
    summarize(n);
    if (bad) { bad.focus(); return; }
    // re-insert the confirmation so screen readers announce it again; keep the original text once, so a double submit can't blank it
    // F49 (round 5): a plain-text summary of the answers, shown and copyable, so nothing has to be typed twice in the real form or an email
    const lab = el => { const l = f.querySelector('label[for="' + el.id + '"]'); if (!l) return ''; const c = l.cloneNode(true); for (const o of $$('.opt', c)) o.remove(); return c.textContent.trim(); };
    // join label and answer with the page's colon; a label that already ends in ? or : gets just a space (zh: no space)
    const zhf = (document.documentElement.lang || '').startsWith('zh');
    const join = l => /[?？:：]$/.test(l) ? l + (zhf ? '' : ' ') : l + (zhf ? '：' : ': ');
    const answers = fields().map(el => join(lab(el)) + (el.value || '').trim()).join('\n');
    if (ok) { if (ok.dataset.html == null) ok.dataset.html = ok.innerHTML; const h = ok.dataset.html; ok.innerHTML = ''; ok.hidden = false;
      setTimeout(() => {
        ok.innerHTML = h;
        const pre = $('[data-form-sum]', ok), cb = $('[data-copy-answers]', ok), msg = $('[data-copy-msg]', ok);
        if (pre) pre.textContent = answers;
        if (cb && navigator.clipboard) {
          cb.hidden = false;
          cb.addEventListener('click', () => navigator.clipboard.writeText(answers).then(
            () => { msg.textContent = T('Copied. Paste your answers into the real form or an email.'); },
            () => { msg.textContent = T('Couldn’t copy. Select your answers above and copy them instead.'); }));
        }
      }, 50); }
  });
}
// register: the "Have ready for ASAP" list can be copied (same field names as ASAP) or printed on its own
for (const box of $$('.asap-ready')) {
  const acts = $('.ready-acts', box); if (!acts) continue;
  const msg = $('[role=status]', acts), cp = $('[data-copy]', acts), pr = $('[data-print-ready]', acts);
  acts.hidden = false;
  const say = m => { msg.textContent = ''; setTimeout(() => { msg.textContent = m; }, 50); };
  if (cp) {
    if (!navigator.clipboard) cp.hidden = true;
    else cp.addEventListener('click', () => navigator.clipboard.writeText(cp.dataset.copy).then(() => say(T('Copied. Paste it into a note or message and fill it in.')), () => say(T('Couldn’t copy. Select the list and copy it instead.'))));
  }
  if (pr) pr.addEventListener('click', () => {
    document.documentElement.classList.add('print-ready');
    addEventListener('afterprint', () => document.documentElement.classList.remove('print-ready'), { once: true });
    print();
  });
}
}
