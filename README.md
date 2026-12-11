# CMCB redesign concept (unofficial)

![The redesigned homepage: a class finder under a yellow sky, with a brick house for each section of CMCB](docs/img/new-desk.png)

This is a free, unofficial redesign concept for cmcb.org (Community Music Center of Boston). It is not affiliated with CMCB.

- **Live demo:** https://cmcb-redesign.vercel.app
- **Why it's designed this way (PDF):** [docs/cmcb-redesign-design-decisions.pdf](docs/cmcb-redesign-design-decisions.pdf)
- **How to change events, prices and other content:** [EDITING.md](EDITING.md)

## What's different from cmcb.org today

| Today | Redesign |
|---|---|
| A "Fall classes" slide still up in December | A class finder first: age, instrument, day |
| 27 empty archive pages and a buried finder | One Learn page that filters all 25 programs, with shareable links |
| Three event systems; every event "ends Dec 31" | One events list drawn as windows: lit today, warm this week, dark when past |
| Six overlapping staff directories | One People page with 130 profiles |
| Numbers that disagree (2,000 / 2,500 / 4,000 students) | Each fact stored once; unconfirmed ones carry a dated source note |
| Two donation hubs, no form | One Give section, led by the Roxbury campus |
| An "Español" link that always goes to one Spanish page | The whole site in English, Spanish and Simplified Chinese, with a switch that keeps you on the same page |
| Most images without descriptions | Described images, one heading per page, skip link, reduced motion |

The full reasoning, with before/after screenshots, is in the [design-decisions PDF](docs/cmcb-redesign-design-decisions.pdf).

## Open it locally

The quickest way is to open `dist/index.html` in a browser. The links are relative, so it works straight from disk.

To view it like a real site instead:

```
python3 -I build.py
python3 -m http.server -d dist 8000
```

Then go to http://localhost:8000.

## Publishing

The site is hosted on Vercel, set up the way CMCB would host it for real. Every push to `main` rebuilds and publishes it, and other branches get a preview link. `vercel.json` (written by `build.py`; commit it when it changes) holds a real 301 redirect for every old cmcb.org address, including whole groups such as `/age/…`, and an `X-Robots-Tag: noindex` header on every file so search engines don't list the demo next to the real cmcb.org. A failed build never replaces the live site. The homepage hides events that have already happened in the visitor's browser, so it stays right between rebuilds.

The design-decisions PDF is generated from `docs/design-decisions.html` by printing it to PDF in Chrome (Letter size).

## Rebuild

```
python3 -I build.py                 # content/*.json -> dist/ (no dependencies)
python3 -I scripts/validate.py      # check the content files
```

To refresh the content from cmcb.org, run the scripts in `scripts/`. The steps are in `briefs/content-notes.md`.

## What's in it

- About 370 pages in each of three languages (English, Español at `/es/`, 中文 at `/zh/`): home, a class finder, 25 programs, instrument pages, 130 people, events, 109 news posts, about/give/register/families/community/therapy pages, search and a 404 page. News posts and staff bios stay in English and say so.
- `vercel.json`: 260 redirects from old cmcb.org addresses to the new ones.
- Facts that CMCB still needs to confirm show a small dated source note ("per cmcb.org, Dec 2026").
- Design: "Open House on Warren Avenue". The design system is in `DESIGN.md`, and the full plan is in `PLAN.md`.
- Forms don't send anything. They show what would happen on the live site.
