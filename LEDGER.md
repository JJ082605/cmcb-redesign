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
- [ ] Content pipeline: scripts/fetch.py → content/*.json (Sonnet helper)
- [ ] Design system CSS + layout + home (Opus, me)
- [ ] Templates: hub, finder, program, instrument, long-read, fee table, events, event, series, news, story, people, person, give, form, campaign, search/404
- [ ] All pages generated per PLAN.md section 5, plus a redirect map file (dist/_redirects)
- [ ] impeccable detect + first-viewport captures
- [ ] Codex code review + impeccable finish review, fixes
- [ ] DESIGN.md via impeccable-documenter
- [ ] Morning report for the user

## Log
- 2026-12-11 night: project created, ledger started.
