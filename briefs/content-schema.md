# Content schema (contract between content helpers and templates)

All files are UTF-8 JSON in `content/`. Text fields are plain text unless named `*_html`. `*_html` may only use these tags: p, h2, h3, ul, ol, li, a (href only), strong, em, blockquote, table, thead, tbody, tr, th, td. No inline styles and no classes. Facts come only from cmcb.org (REST API or research/pages-text). Never invent a fact. If cmcb.org pages disagree on a fact, use the most recent or most specific value and add `"unknown": true` next to it, as `{"value": "...", "unknown": true}`.

Images go in `assets/img/` as JPEG, at most 1600px wide (`magick in -resize '1600x>' -quality 82 out.jpg`), with lowercase-hyphen filenames. Every image field has a matching `*_alt` (write a real description; use "" only for decorative images). Image paths are relative, like `assets/img/tiny-tunes.jpg`.

## programs.json: an array, one item per /programs/ record (25)
{ "slug": "tiny-tunes", "old_slug": "little-notes", "title": "Tiny Tunes",
  "summary": "<=160 chars", "description_html": "...",
  "ages": {"min": 0, "max": 4, "label": "Ages 5 months–4 years, with a caregiver"},
  "format": "private|semi-private|group-class|ensemble|seminar|therapy|partner",
  "instruments": ["piano"], "department": "piano-keys|strings|winds-brass-percussion|voice-theatre|jazz-popular-tech|early-childhood|music-therapy",
  "level": "beginner|intermediate|advanced|all", "next": "slug-or-empty",
  "prerequisite": {"type": "none|recommended|audition|referral", "text": ""},
  "audition": "text or empty",
  "expect": ["bullet", "..."], "materials": "text or empty", "performance": "text or empty",
  "location": "South End|Roxbury|Boston Latin School|Partner site|Online",
  "price": {"amount": "$480", "unit": "per 16-week semester", "midyear": "", "dropin": ""},
  "sections": [ {"term": "Spring 2027", "day": "Saturday", "time": "10:00–10:45 am", "start": "2027-01-24", "end": "2027-05-16", "weeks": 16, "instructor": "Name", "capacity": 8, "status": "open|few|waitlist|closed|opens", "register_url": "https://cmcb.asapconnected.com/..."} ],
  "faq": [{"q": "", "a": ""}],
  "image": "", "image_alt": "", "stale_note": "say what was out of date on the live page, e.g. 'live page still lists Spring 2026 dates'" }
Notes: `slug` matches the title (renames are in PLAN.md section 5). If the live page has no dates, use `"sections": []`. Keep the real ASAP links from the page HTML in research/raw (fetch it again if needed). If the live dates have passed, keep them and set `stale_note`; never move dates forward yourself.

## people.json: an array
{ "slug": "anthony-douglass", "name": "", "group": "leadership|staff|faculty|board|corporation", "title": "", "departments": [], "instruments": [], "ages": "", "languages": [], "bio": "<=300 chars", "bio_html": "", "education": [], "email": "role addresses only (e.g. registration@cmcb.org), never a personal one", "photo": "", "photo_alt": "" }
Sources: /staff/{name}/ records, /about/staff/, /about/faculty-staff/, /about/board-and-corporation/, and /staff-faculty/ (leadership). Ian Saunders is the CEO. Lecolion Washington is the former ED: leave him out of people.json.

## events.json
{ "series": [{"slug": "kleshinski-concert-series", "title": "", "summary": ""}, ...],
  "events": [{ "slug": "", "title": "", "series": "slug-or-empty", "start": "2026-12-12T14:00", "end": "2026-12-12T15:30", "all_day": false, "category": "recital|concert|community-conversation|special|closing|make-up-week|board|benefit", "venue": {"name": "Allen Hall", "address": "34 Warren Ave, Boston, MA 02116", "online": false}, "cost": "Free", "summary": "<=200 chars", "register_url": "", "image": "", "image_alt": "", "old_url": "" }] }
Source: `https://cmcb.org/wp-json/tribe/events/v1/events?start_date=2026-12-01&per_page=50&page=N` (follow `next_rest_url`), covering 2026-12-01 through the end of the data. Fix the end date: live data ends every event on Dec 31. If the end is on a different day than the start and the event isn't multi-day, set the end to the same day as the start, keeping its time. Holidays and closings get `"category": "closing"`. Merge duplicate venues (Allen Hall, 34 Warren Ave and "Community Music Center of Boston" are all one venue, Allen Hall at 34 Warren Ave).

## news.json: an array of all posts, newest first
{ "slug": "", "title": "", "date": "2026-11-20", "type": "story|announcement|press", "excerpt": "<=220 chars", "outlet": "for press, e.g. Boston Globe", "external_url": "", "body_html": "", "image": "", "image_alt": "" }
Source: `https://cmcb.org/wp-json/wp/v2/news?per_page=100&page=N&_embed=wp:featuredmedia` (it has 109 posts). Clean `content.rendered` down to the allowed tags. Download featured images only for the newest 24 posts; the rest get "".

## pages.json: an object keyed by new URL path (see PLAN.md sections 4–5)
{ "/about/": { "title": "", "lede": "1–2 sentences", "sections": [{"h": "heading", "body_html": "..."}], "updated": "2026-12-11", "source": ["/about/"], "image": "", "image_alt": "" }, ... }
One entry for every new non-record page in the PLAN.md section 4 tree:
- /learn/ (intro only), /learn/private-lessons/, /learn/group-classes/, /learn/ensembles/, /learn/early-childhood/, /learn/teens/, /learn/adults/, /learn/summer/, /learn/pathways/
- /register/, /register/tuition/, /register/financial-aid/, /register/policies/, /register/gift-certificates/
- /families/, /families/calendar/, /families/resources/
- /music-therapy/, /music-therapy/individual-sessions/, /music-therapy/groups-and-partners/, /music-therapy/training/
- /community/, /community/schools/, /community/schools/bls/, /community/partners/, /community/map/, /community/bring-cmcb/
- /youth-employment/
- /about/, /about/equity/, /about/roxbury/, /about/reports/, /about/videos/, /about/accessibility/, /about/careers/, /about/contact/, /about/awards/marilla-macdill/
- /give/, /give/monthly/, /give/societies/, /give/foundations/, /give/in-kind/, /give/volunteer/, /give/performathon/
- /newsletter/, /privacy/
- /es/register/ and /es/register/financial-aid/: plain, correct Spanish versions of those two pages. Mark them `"lang": "es"`; the copy says "Traducción automática revisada; pendiente de revisión humana".

How to write it: rewrite the live copy so it's clear and short, in plain words. Keep every fact (prices, deadlines, emails, steps, names). Drop stale items (CARES Act, a former ED quoted as current, past deadlines) and list what you dropped in `"dropped": [...]`. Use real link targets on the new site (e.g. aid links go to /register/financial-aid/). Don't write marketing slogans. Tuition goes in a `table` in body_html, with the figures listed in PLAN.md section 7 / research/inventory_b.md (3). Get the community map's partner list from research/pages-text (school and community partnerships pages) and include it as a table of name and neighborhood (when known).

## videos.json (optional): [{ "title": "", "youtube_id": "", "date": "", "caption": "" }], taken from research/pages-text/videos.txt and the raw HTML.
