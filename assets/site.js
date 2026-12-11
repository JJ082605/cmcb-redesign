{
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const now = new Date();
const day0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
const parse = s => { if (!s) return null; const d = new Date(s.length <= 10 ? s + 'T00:00' : s); return isNaN(d) ? null : d; };

// menu
const mb = $('.menu-btn'), nav = $('#nav');
if (mb && nav) mb.addEventListener('click', () => { const o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); });

// closings alert: today or tomorrow
const cl = (window.CMCB_CLOSINGS || []).find(c => { const s = parse(c.s), e = parse(c.e) || s; if (!s) return false; const end = new Date(e); end.setHours(23, 59); return end >= now && s <= new Date(day0.getTime() + 2 * 864e5); });
if (cl) { $('#closing-text').textContent = cl.t; $('#closing').hidden = false; }

// windows lit tonight: lit = on now or today, warm = within 7 days, past = over
for (const w of $$('.win[data-start]')) {
  const s = parse(w.dataset.start); let e = parse(w.dataset.end) || new Date(s); if (!s) continue; if ((w.dataset.end || w.dataset.start).length <= 10) e.setHours(23, 59);
  const st = $('.state', w); let label = '';
  const sd = new Date(s.getFullYear(), s.getMonth(), s.getDate());
  if (e < now && !(sd.getTime() === day0.getTime() && w.classList.contains('closing'))) { w.classList.add('past'); label = 'Already happened'; }
  else if (sd.getTime() === day0.getTime() || (s <= now && e >= now)) { label = s <= now ? 'On now' : 'Today'; w.classList.add('lit'); }
  else if (sd - day0 <= 7 * 864e5) { w.classList.add('warm'); label = 'This week'; }
  if (st) st.textContent = label;
}

// short lists (homepage) show only events still to come, so the page stays right between rebuilds
for (const ul of $$('ul.windows[data-max]')) {
  let n = 0;
  for (const w of $$('.win', ul)) { if (w.classList.contains('past') || n >= +ul.dataset.max) w.hidden = true; else n++; }
}

// finder: filters live in the query string so every view has an address
const facets = $('#facets'), res = $('#results');
if (facets && res) {
  const rows = $$('.row', res), count = $('#count'), none = $('#none');
  const q = new URLSearchParams(location.search);
  for (const el of facets.elements) { if (!el.name) continue; const v = q.get(el.name); if (v != null) { if (el.type === 'checkbox') el.checked = v === '1'; else el.value = v; } }
  const apply = push => {
    const f = Object.fromEntries(new FormData(facets));
    let n = 0;
    for (const r of rows) {
      const ok = (!f.age || r.dataset.age.split(' ').includes(f.age)) && (!f.instrument || r.dataset.inst.split('|').includes(f.instrument)) &&
        (!f.format || r.dataset.format === f.format) && (!f.day || r.dataset.day.split(' ').includes(f.day) || r.dataset.day === '') && (!f.open || r.dataset.open === '1');
      r.classList.toggle('dim', !ok); if (ok) n++;
    }
    count.textContent = n === 1 ? '1 program' : n + ' programs';
    none.hidden = n > 0;
    if (push) { const p = new URLSearchParams(); for (const [k, v] of Object.entries(f)) if (v) p.set(k, v); history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : '')); }
  };
  facets.addEventListener('change', () => apply(true));
  facets.addEventListener('reset', () => setTimeout(() => apply(true)));
  facets.addEventListener('submit', e => e.preventDefault());
  apply(false);
}

// chip filters (people, news, events)
const chipFilter = (chipSel, listSel, attr, itemSel) => {
  const chips = $(chipSel), list = $(listSel); if (!chips || !list) return;
  chips.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    $$('button', chips).forEach(x => x.setAttribute('aria-pressed', x === b));
    const v = b.dataset[attr];
    $$(itemSel, list).forEach(i => { i.hidden = !!v && i.dataset[attr === 'c' ? 'cat' : attr === 'g' ? 'group' : 't'] !== v; });
  });
  const pre = new URLSearchParams(location.search).get(attr === 'g' ? 'group' : attr === 'c' ? 'series' : 'type');
  if (pre) { const b = $(`button[data-${attr}="${CSS.escape(pre)}"]`, chips); if (b) b.click(); }
};
chipFilter('#pchips', '#plist', 'g', '.pgroup');
chipFilter('#nchips', '#nlist', 't', '.story');
chipFilter('#echips', '#ewins', 'c', '.win');

// search
const sf = $('#sform');
if (sf && window.CMCB_INDEX) {
  const inp = $('#q'), out = $('#sres'), sc = $('#scount');
  const run = () => {
    const t = inp.value.trim().toLowerCase(); out.textContent = '';
    if (!t) { sc.textContent = ''; return; }
    const hits = window.CMCB_INDEX.filter(i => i.t.toLowerCase().includes(t)).slice(0, 60);
    sc.textContent = hits.length ? hits.length + ' results' : 'No results. Try a shorter word, or call 617-482-7494.';
    for (const h of hits) { const li = document.createElement('li'); li.className = 'row'; const h3 = document.createElement('h3'); const a = document.createElement('a'); a.href = h.u; a.textContent = h.t; h3.append(a); const m = document.createElement('p'); m.className = 'meta'; m.textContent = h.k; li.append(h3, m); out.append(li); }
  };
  inp.value = new URLSearchParams(location.search).get('q') || ''; run();
  inp.addEventListener('input', () => { run(); history.replaceState(null, '', location.pathname + (inp.value ? '?q=' + encodeURIComponent(inp.value) : '')); });
  sf.addEventListener('submit', e => e.preventDefault());
}

// demo forms: validate in words, confirm inline, send nothing
for (const f of $$('form[data-demo]')) {
  f.addEventListener('submit', e => {
    e.preventDefault();
    if (f.dataset.demo === 'newsletter') { const i = $('input', f), s = $('[role=status]', f); s.classList.remove('sr'); s.style.flexBasis = '100%'; s.textContent = i.value.includes('@') ? 'Thanks. (This concept site doesn’t store emails.)' : 'Please enter an email address with an @.'; return; }
    if (f.dataset.demo !== 'form') return;
    let bad = null;
    for (const el of $$('input,select,textarea', f)) {
      const err = el.parentElement.querySelector('.err'); if (!err) continue;
      let msg = '';
      if (el.required && !el.value.trim()) msg = 'Please fill this in.';
      else if (el.type === 'email' && el.value && !/^\S+@\S+\.\S+$/.test(el.value)) msg = 'That email doesn’t look complete. Check for an @ and a dot.';
      err.textContent = msg; err.hidden = !msg; el.setAttribute('aria-invalid', !!msg);
      if (msg && !bad) bad = el;
    }
    if (bad) { bad.focus(); return; }
    $('.success', f).hidden = false;
  });
}
}
