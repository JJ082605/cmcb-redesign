# Content notes (programs, people, events, news)

Rebuild with: `python3 -I scripts/fetch_raw.py` (REST data into research/raw/), then `build_programs.py`, `build_people.py`, `fetch_news.py`, `fetch_events.py`, then `validate.py`.
`scripts/htmlclean.py` is the tag sanitizer shared by the builders (load via importlib; scripts run with -I).

## Judgment calls
- Program dates: live pages label several Feb. 2027 sections "Spring 2026". The weekdays only match 2027, so they are shown as Spring 2027, and `stale_note` says so. Sections without dates on the live page have `start`/`end` "" and `weeks` 16 only where the tuition model says a 16-week semester.
- Fields marked `{"value": ..., "unknown": true}`: program location (not on page), section status for the adult bands (page says both "rolling" and "closed"), Tiny Tunes weeks (16 stated, 18 calendar weeks), the Tuesday Beginning Piano I start date (Feb. 3 is not a Tuesday), and the Janet Underhill event venue (missing in live data).
- `department` for cross-cutting programs (Pathways Intensive, Chamber Music, Private Lessons, BLS, adult bands) is my assignment, since the live site has no matching department. Please confirm.
- Extra program keys beyond the schema: `register_url` (program level) and `course` inside sections (for Beginning Piano I/II and the two adult bands).
- Personal emails (hetobias@, rchao@) were removed from program text; rental questions point to registration@cmcb.org. All `people[].email` are empty (live staff emails are personal, not role addresses).
- People: 130 records (4 leadership, 14 staff, 34 faculty, 18 board, 60 corporation). Only the 12 staff pages shown in the live faculty directory were visible there; the other faculty come from /staff/{slug}/ pages (34 of the 35 sitemap URLs; the index /staff/ is not a person). The directory's "Load More" content is not in the REST API, so a few faculty may be missing (e.g. Kathleen Berger, orchestra conductor, has no staff page: 404). Hannah Johnson (Tiny Tunes) redirects to the Hannah Campeau page, so she is not listed under that name.
- Faculty `ages` and `languages` are empty: the live pages do not state them. Faculty `education` is a single raw string from the page.
- Photos: 40 headshots maximum (leadership, staff, then faculty with a real photo). 24 faculty have a photo; the rest use CMCB's placeholder on the live site, so none is set. Many staff/faculty photo alts are generic ("Headshot of ...").
- Board/corporation: the live page marks Janet M. Bailey with a dagger and does not explain it; stored as `"dagger": true`. Board roles come from the live page. No "as of" date exists on the live page.
- News: 109 posts. `type` (story / announcement / press) is my editorial classification from titles (8 press posts). News images: only the newest 24 posts, 15 of which have a featured image; alt text falls back to a generic line when WordPress has none.
- Events: only 19 events from 2026-12-01 onward exist in the live data (no closings, board meetings or make-up weeks are listed). All ends were fixed to the start day (Dec. 31 bug). Performathon (Jan. 29-Feb. 1, 2027, and a recurring Jan. 28-31, 2028 instance) stays multi-day all-day. Costs are "" because the live data has none (not assumed free). Series list is built from event titles and page text; Kleshinski has no events in range.
- Program "Young Composers Festival on Saturday, May 9th" (a 2026 date) was removed from Sound Explorers; Una Voce's passed registration windows were dropped.
- videos.json and pages.json are not part of this task.
