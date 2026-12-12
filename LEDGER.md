# CMCB redesign build ledger

Read this first if you are a fresh session. It is the single source of truth for this build.

## The ask (user's words, 2026-12-10/11)
- Redesign https://cmcb.org/ with every page and detail, using plugins and the impeccable skill. The first ask was plan only (done: private artifact https://claude.ai/artifact/VGLv4xxKh4y34vVrtydKni, source in PLAN.md).
- 2026-12-11: "Continue and build out the website." The user went to bed. Watch token usage: pick models, token budgets and time limits carefully. If usage runs out, restart, behave as a new session (run all startup steps), and continue from this ledger.
- It's an unofficial concept the user may offer CMCB for free. **Don't publish or deploy it anywhere** (it uses CMCB's name and logo). Build locally; the user decides on hosting.
- Facts CMCB must confirm: show the best current number with a small, quiet "(unknown)" under it. It shouldn't be too obvious.
- Helpers may be granted any permissions, as long as the user's rules (~/.claude/CLAUDE.md) and the brain are followed.

## Decisions (rulings)
- Brand: keep the CMCB logo and yellow #FFCD00. Everything else is new.
- Direction: "Open House on Warren Avenue" (assigned by the impeccable roll, seed:8474cdc4afaf9f9c; the choice has been logged). The contract is in .impeccable/surfaces/site.md.
- Stack: dependency-free Python `build.py` that turns `content/*.json` into static `dist/`. Plain CSS and vanilla JS. Fonts: Archivo, Atkinson Hyperlegible Next, Young Serif (self-hosted in assets/fonts).
- Content comes from the cmcb.org WordPress REST API (`/wp-json/wp/v2/...`, `/wp-json/tribe/events/v1/events`) plus research/pages-text/*.txt.
- Git: local repo only, no remote. Commit as JJ082605 with no Claude trailer. Work happens on branch `site-v1` in a worktree at ~/Projects/cmcb-redesign-wt-site.
- Reviews: builder is Claude, so the code review goes to Codex (codex-second-opinion skill) and the design review to impeccable-finish-reviewer.

## Status
- [x] Crawl, inventories (research/), plan (PLAN.md), PRODUCT.md, direction contract
- [x] Content: pages 48, programs 25, people 130, events 19, news 109, 101 images (scripts/ refresh them; notes in briefs/content-notes.md)
- [x] Design system assets/site.css, assets/site.js, build.py (home, finder, program, instrument, people, events, news, long-read, forms, give, search, 404, _redirects)
- [x] Templates all built
- [x] 371 pages + 262 redirects (dist/_redirects)
- [x] impeccable detect + first-viewport captures (.impeccable/review/; preview needs Chromium at ~/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome via IMPECCABLE_BROWSER; serve dist with python3 -m http.server 8766)
- [x] Codex review (10 findings, all fixed; link check 0 broken) + finish review 1 (disposition fix, 8 fixes applied)
- [x] Finish review: disposition SHIP for all scored fixes (2 rounds + verdict); scope = captured pages (home, learn, program, events, people), not a whole-site re-review
- [x] DESIGN.md + .impeccable/design.json written; merged site-v1 into main (ba92632)
- [x] Morning report given

## Standing instruction (user, 2026-12-11 evening, while away)
Loop until impeccable gives a full score: run the impeccable critique as its creator instructs → apply all suggested changes (skip only if bad or against an earlier user instruction; ask via notify-send only when it's truly their call) → full bug fix, both in code AND by walking the real site (desktop AND mobile, en/es/zh) → PR → Codex review (builder ≠ reviewer) → merge → check the Vercel deploy → next critique. Mobile gets the same treatment as desktop. Follow ~/.claude/CLAUDE.md + brain workflow. Also: regenerate docs/cmcb-redesign-design-decisions.pdf when finished.

## Open / next (for the user to decide)
- Ask CMCB: the (unknown) facts list in PLAN.md section 12 + briefs/content-notes.md
- [x] Hosting: Vercel (PR #2), https://cmcb-redesign.vercel.app; main = production, branches = previews. Real 301s incl. wildcards, X-Robots-Tag noindex on every file. GitHub Pages removed.
- [x] Languages: English, Español (/es/), 中文 (/zh/), the two the real site offers. content/i18n/{es,zh}.json; Opus translations against briefs/translation-brief.md. News + staff bios stay English (marked). A native-speaker review is still worth doing before CMCB uses it.
- [x] Impeccable critique 1 (score 20/40, .impeccable/critique/) — user chose: fix all 59; numbers get a dated source note; Roxbury door goes to the Roxbury page.
- Optional: full-site finish review of uncaptured pages (/give, /register, /learn subpages); human Spanish review; remaining detector notes (dark-glow is the intended lit window)

## Log
- 2026-12-11 night: project created, ledger started.
- 2026-12-11 ~01:30: build.py runs (320 pages before programs.json). Next: programs data, preview, impeccable detect + first-viewport, reviews.
- 2026-12-11 ~02:15: all content in, reviews launched.
- 2026-12-11 ~03:00: fix round done and committed; verdict pass + documenter launched.
- 2026-12-11 ~03:40: done. 371 pages, 0 broken links, reviews passed, merged to main.
- 2026-12-11 ~14:45: PR #1 merged: Pages deploy, EDITING.md, design-decisions PDF (docs/), redirect stubs, Boston-time date, CONTENT_DATE. Codex review: 8 of 9 fixed (P1 'hosting needs OK' moot, user asked). Live checks passed.
- 2026-12-11 ~16:00: PR #2 merged: Vercel hosting. Codex review 5 of 5 fixed.
- 2026-12-11 evening: i18n branch: full es/zh build (1,107 pages), critique fixes (Give without fake picker, Register paths, section cards, finder disclosure + one-tap Remove, Back to results, people search, event empty state, CJK fonts, Roxbury house redrawn as under construction), news pictures 15 → 51, report PDFs linked, validator image rule changed from "newest 24 only" to a per-file 600 KB cap + 40 MB total.
- 2026-12-11 ~16:00: PR #3 merged (i18n + 59 critique fixes + Codex 11 fixes); production checked (188/188 live walk). Critique round 2 started on branch critique-2 (worktree ../cmcb-redesign-wt-c2, server :8770 pid 2925009).
- 2026-12-11 Round 2 (critique 22/40, 75 findings): fixed in batches A–D, translations merged, Codex review (2 P2, 7 P3) fixed, walk 188/188, link check 0 broken. Design-decisions PDF updated. Next: critique round 3.
- 2026-12-11 Round 3 (critique 25/40, 61 findings + detector items): fixed in batches A–D, translations merged, Codex review (3 P2, 7 P3) fixed, visual pass fixes, walk 188/188, link check 0 broken. Next: critique round 4.
- 2026-12-11 Round 4 (critique 23/40, 55 findings; stricter fresh reviewer): fixed in batches A–D, translations merged, Codex review (10 findings) fixed, visual pass fixes (course headings, alt text, events header, half-translated articles), walk 188/188, link check 0 broken. Design-decisions PDF updated. Next: critique round 5.
- 2026-12-11 Round 5 (critique 24/40, 56 findings + 6 walk items): batches A–D merged, translations merged, Codex review (8 findings) fixed, visual pass + /learn/ polish fixed, walk 188/188, link check 0 broken. Design-decisions PDF: fifth review; scored review loop stopped at the user's request (plateau ~24/40). Next: demo trailer.
