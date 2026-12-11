# CMCB redesign concept (unofficial)

This is a free, unofficial redesign concept for cmcb.org (Community Music Center of Boston). It is not affiliated with CMCB.

- **Live demo:** https://jj082605.github.io/cmcb-redesign/
- **Why it's designed this way (PDF):** [docs/cmcb-redesign-design-decisions.pdf](docs/cmcb-redesign-design-decisions.pdf)
- **How to change events, prices and other content:** [EDITING.md](EDITING.md)

## Open it

The quickest way is to open `dist/index.html` in a browser. The links are relative, so it works straight from disk.

To view it like a real site instead:

```
python3 -I build.py
python3 -m http.server -d dist 8000
```

Then go to http://localhost:8000.

## Publishing

Every push to `main` rebuilds the site and publishes it to GitHub Pages (`.github/workflows/pages.yml`). It also rebuilds once a day so the event list stays current. The demo has a `noindex` tag and a `robots.txt` so search engines don't list it next to the real cmcb.org.

The design-decisions PDF is generated from `docs/design-decisions.html` by printing it to PDF in Chrome (Letter size).

## Rebuild

```
python3 -I build.py                 # content/*.json -> dist/ (no dependencies)
python3 -I scripts/validate.py      # check the content files
```

To refresh the content from cmcb.org, run the scripts in `scripts/`. The steps are in `briefs/content-notes.md`.

## What's in it

- 371 pages: home, a class finder, 25 programs, instrument pages, 130 people, events, 109 news posts, about/give/register/families/community/therapy pages, search, a 404 page, and two Spanish pages.
- `dist/_redirects`: 262 redirects from old cmcb.org addresses to the new ones.
- Facts that CMCB needs to confirm show a small "(unknown)" note.
- Design: "Open House on Warren Avenue". The design system is in `DESIGN.md`, and the full plan is in `PLAN.md`.
- Forms don't send anything. They show what would happen on the live site.
