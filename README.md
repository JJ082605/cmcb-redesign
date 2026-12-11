# CMCB redesign concept (unofficial)

This is a free, unofficial redesign concept for cmcb.org (Community Music Center of Boston). It is not affiliated with CMCB and has not been published anywhere.

## Open it

The quickest way is to open `dist/index.html` in a browser. The links are relative, so it works straight from disk.

To view it like a real site instead:

```
cd ~/Projects/cmcb-redesign-wt-site
python3 -m http.server -d dist 8000
```

Then go to http://localhost:8000.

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
- Design: "Open House on Warren Avenue". The design system is in `DESIGN.md`, and the full plan is in `../cmcb-redesign/PLAN.md`.
- Forms don't send anything. They show what would happen on the live site.
