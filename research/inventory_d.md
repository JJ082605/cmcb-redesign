# CMCB inventory group D: home, news, events, calendar, venues, community engagement

Source: /tmp/claude-1000/s/884558120095/scratchpad/cmcb/groups/d/ (32 txt files). Sitemap counts: sm_tribe_events 363 URLs (126 end in a numeric suffix like -2/-3, 3 are dated recurrence URLs, 1 is /calendar/), sm_wp_events 32 (incl. /wp-event/ index), sm_news 109, sm_tribe_venue 16, sm_tribe_events_cat 10, sm_event_category 4, sm_tribe_organizer 2, sm_category 3, sm_news_categories 1. Today = 2026-12-10.

## Patterns seen in sitemaps
- Same studio recital re-created every semester with new slug suffix (paulius-pancekauskas-studio-recital x14, william-shipley x6, kavita-shankar x5, manuel-garcia-baro x4, vinh-pham x3) = copy/paste instead of recurrence. Slugs like `adult-salon-3`, `alexander-morollo-studio-recital-3`, `ech-elem-culminating-event-2-2` are accidental.
- Three event systems: /event/ (The Events Calendar, "tribe"), /wp-event/ (legacy plugin, 32 URLs, 2023-24 era), plus /news/ used for announcements. Four category systems: /calendar/category/ (10), /event_category/ (4, legacy), /category/ (3 blog, empty), /news_category/ (1, "featured").
- Venues (16): duplicates for the same building: allen-hall, 34-warren-ave, community-music-center-of-boston, community-music-center-of-boston-allen-hall; the-record-co and the-record-co-2. Also one-off external venues (cyclorama, black-market, night-shift-brewing, big-night-live, union-park, st-augustines..., hurley-k-8, mission-grammar-school, richard-j-murphy-k-8-school, online). Organizers duplicated: community-music-center-of-boston and -2.
- News: 109 URLs, archive filter lists months back to April 2018; years in slugs span 2018-2026; only a handful of items per year after 2022.

---
## 1. home.txt  (https://cmcb.org/)
- Purpose/audience: front door; prospective families/students, donors, partners.
- Blocks in order: [H1] "Homepage" (placeholder, not a real headline) -> hero carousel of 3 slides: "Start the school year with CMCB! / Secure your spot in our Fall Classes Now! [Register Today]"; "Student Pathways / Guiding students... [Learn More]"; "We're Expanding! / new campus in Roxbury [Get The Scoop]" -> intro sentence -> 3 program cards (Community Music School, Community Engagement Programs 2,000+ weekly in 20+ sites, Youth Employment Program) -> "Our Impact" 3 testimonials (JeanCaleb youth employee, Tom Kuo capital campaign co-chair, Catherine Infantino parent) -> "Get Involved" [Donate][Volunteer] -> "Events" (heading present, list empty in text) -> News: 3 cards (2026 Annual Benefit, New CEO, Mayor Wu).
- Problems: H1 is "Homepage"; first slide is a "Start the school year / Fall classes" CTA on 10 Dec (stale; spring registration is what matters); 2 of 3 hero images and 3 of 3 news images have empty alt; program cards have no links captured and no CTA text; Events section renders no events (heading orphaned) despite 10+ upcoming; no address/hours/phone/contact, no "find a class"/register path beyond slider; testimonials unattributed in structure (name inline in text); "JeanCaleb" typo (missing space); "Our Impact" has no numbers beyond the one in cards; no donate prominence above the fold.
- Recommendation: KEEP URL, REBUILD. Template: Home (hero with date-aware CTA, audience paths, next 3 events auto, latest 3 news, impact stats, give/volunteer band).

## 2. events.txt  (https://cmcb.org/events/ ; a custom event list, not the /calendar/ TEC view)
- Purpose/audience: list of upcoming events; current families, students, general public.
- Blocks: [H2] Events -> search box -> Month filter (Dec 2026, Jan 2027, Feb 2027, and an unlabeled "January 2028") -> Category filter (Community Conversations, Community Engagement Programs, Community Music School, John Kleshinski Concert Series, Make-Up Week, Recitals/Workshops, Special Events) -> list: Performathon (Jan 29-Feb 1 2027, Community Music School); A Winter Celebration (Vinh Pham) Dec 10; Piano Dept Recital Dec 11; Ensembles Event Dec 12; YJ Jeon Studio Recital Dec 14; ECH/ELEM Culminating 1 Dec 15; Adult Salon Dec 16; ECH/ELEM 2 Dec 17; Alexander Morollo Recital Dec 18; Janet Underhill Recital Dec 19; Lapin Competition Prelim Feb 27 2027.
- Problems: DUPLICATE system vs /calendar/ (TEC) with different category list (this has no Board Meetings, Holidays/Closings, Announcements); every date range is broken: "December 10, 2026 6:30 - December 31, 2026 8:00pm" = end date set to Dec 31 on every event (start time on day X, end time on Dec 31), so each event appears to span 3 weeks; "January 2028" is a stray month with no checkbox label (probably a data error, an event entered with wrong year); all images empty alt; no venue, price, or register link per card; only 1 category printed per event; no pagination/past events.
- Recommendation: MERGE into one /events/ page (TEC list/month/day views kept, this custom list retired); redirect /calendar/ -> /events/. Template: Event Listing with category chips + month filter + search.

## 3. news.txt  (https://cmcb.org/news/)
- Purpose/audience: press and updates; funders, press, community.
- Blocks: banner img (no alt) -> [H1] News -> breadcrumb -> month filter listing 55 months from Apr 2018 to Nov 2026 (gaps; as checkboxes, not links) -> cards (12 shown, each img w/o alt + [H3] + "Learn More"): AJ Gaudreau Mix 104.1; Saunders in Bay State Banner; Dr. Saunders in Globe; Announces new CEO; CMCB seeks new CEO; Boston Guardian HQ moving to Roxbury; BBJ $22M facility; WBZ; Boston Globe Lecolion at H+H; Leadership Transition; Fall Building Updates; Then Now Next: 50 Years of Music Therapy -> "Load More News".
- Problems: 55 month checkboxes is a poor filter (should be year); no dates, categories or excerpts on cards; all images no alt; "Learn More" repeated link text; mixes press mentions (external) with original announcements; titles mix ALL-CAPS and sentence case ("COMMUNITY MUSIC CENTER OF BOSTON ANNOUNCES NEW CHIEF..."); outlet prefix in title for some ("Boston Globe: ...") but not others; "Load More" JS-dependent; news_category "featured" is the only taxonomy and not exposed; the three category archives (/category/) are empty.
- Recommendation: KEEP, REDESIGN. Template: News Index (year filter, type filter: Press / Announcement / Story, dated cards with excerpt).

## 4. news__a-j-gaudreau-featured-on-mix-104-1-good-vibe-tribe.txt
- URL /news/a-j-gaudreau-featured-on-mix-104-1-good-vibe-tribe/. Purpose: press mention of music therapy lead; audience: referrers, funders.
- Blocks: header img, breadcrumb, H2 title, image, 1 paragraph + "click here" link to the audio, decorative "motif design" img, empty H2.
- Problems: 1 paragraph; link text "here"; no date; no byline; empty H2 at end; first image no alt; decorative motif img has alt "motif design for visual presentation" (should be empty alt); title is H2 not H1.
- Recommendation: KEEP as News/Press item (external link), template News Article - Press Mention (outlet, date, external URL as primary CTA).

## 5. news__ceo-dr-saunders-featured-in-the-globe.txt
- Purpose: press mention; Boston Globe 6 Nov (year not stated, 2026 by context).
- Blocks: title, 3 quoted paragraphs, link to Globe article ("Catch up with the Boston Jewish Film Festival..." as the link text), decorative img, empty H2.
- Problems: relative date ("this past Friday, November 6th") with no year; link text is the unrelated article headline; says "116-year-old" and "full-time staff of 20" (will age; stale facts frozen); duplicate subject with entries 4/6 and the CEO announcement; empty H2.
- Recommendation: MERGE into a "New CEO" cluster (announcement + 2 press links), keep as Press Mention records with structured date/outlet.

## 6. news__saunders-profiled-in-bay-state-banner.txt
- Purpose: press mention, Bay State Banner 5 Nov.
- Blocks: title, long quoted block, explainer on the Banner, CTA link to full article.
- Problems: text truncated mid-sentence in capture ("deepening community engagement,"); typo "A accomplished"; no year; link text is headline; empty H2; decorative img alt text issue.
- Recommendation: KEEP as Press Mention; same template as 4.

## 7. news__cmcb-executive-director-lecolion-at-cma-longy.txt
- Purpose: staff news from a past conference; audience: peers, supporters.
- Blocks: title, intro (Lecolion Washington + CAO Sarah Spinella at Chamber Music America), 4 images (no alt), keynote by George Lewis, workshop "Interrogating Excellence", Longy talk, motif img, empty H2.
- Problems: STALE: Lecolion Washington is now at Handel and Haydn (per news list) and the CEO is Ian Saunders; undated (likely 2023-24); 4 content images without alt; mentions "Executive Director" title no longer correct.
- Recommendation: RETIRE from index / archive with "historical" label (noindex optional); do not redirect. Template: News Article - Story.

## 8. news__faculty-stephanie-chen-performs-in-taiwan.txt
- Purpose: faculty achievement; raw YouTube URL as only embed.
- Blocks: title, bare youtube URL, 1 paragraph (cello, Elgar, Taipei Century Symphony), motif img, empty H2.
- Problems: undated; video as plain URL (no embed/captions); "earlier this fall" stale; no alt; empty H2.
- Recommendation: KEEP archived; fold into Faculty Spotlight (the empty /category/faculty-spotlight/ is where this should live). Template: News Article - Story with video embed.

## 9. news__unaccompanied-stephanie-lampreas-new-album.txt
- Purpose: 2020 quarantine interview with voice faculty Stephanie Lamprea.
- Blocks: title, intro, 5 Q&A pairs (not marked up as headings), contact email lamprea@cmcb.org, "About Stephanie" bio (truncated), "Listen to the album here!" link, motif img.
- Problems: STALE (2020, "due to CMCB's closure... quarantine"); personal staff email exposed in body; Q&A in plain paragraphs; H3 empty then CTA; no date; long.
- Recommendation: RETIRE to archive (keep URL, add "2020" date and archive banner) or merge into Faculty Spotlight if Stephanie is still on staff. Template: News Article - Interview.

## 10. category__faculty-spotlight.txt  (/category/faculty-spotlight/)
- Purpose: blog category archive. Blocks: [H3] Archive, "work in progress".
- Problems: empty placeholder live; no posts (Stephanie Chen/Lamprea stories not tagged); indexed by search.
- Recommendation: RETIRE; redirect to /news/?type=story (or the future /community/faculty/). Template: none (taxonomy term on News Index).

## 11. category__student-spotlight.txt
- Same as 10, "work in progress", empty.
- Recommendation: RETIRE; redirect to /news/.

## 12. category__uncategorized.txt
- Same as 10; default WordPress "Uncategorized" archive exposed.
- Recommendation: RETIRE; redirect to /news/; remove the category.

## 13-22. calendar__category__*.txt (10 files, TEC category month views)
All ten are the same page template: TITLE "Events for December 2026 > {Category}", "35 events found." (identical number on every one, meaning the count is the whole-site month count, not the category count), [H1] category name, search form ("Enter Keyword", "Search functionality works for currently selected month only"), Month/List/Day view switcher, "Calendar of Events" grid with every day "0 events", repeated "There are no events on this day" (about 100 empty notices). Rendered text shows no events for any category in December even though events.txt lists 10 in December.
Files and URLs:
- 13 /calendar/category/board-meetings/ - no public events; internal governance. Rec: RETIRE category from public nav (or keep only if board minutes published); redirect to /events/.
- 14 /calendar/category/community-conversations/ - 2023-24 speaker series; 3 legacy wp-event pages. Rec: KEEP as category filter (/events/?category=community-conversations); redirect.
- 15 /calendar/category/community-engagement-programs/ - Rec: MERGE with community-music-school into audience filter; redirect.
- 16 /calendar/category/community-music-school/announcements/ - sub-category used for notices, not events (registration opens, no programming). Rec: RETIRE as event category; become site-wide alert banner/notice.
- 17 /calendar/category/community-music-school/make-up-week/ - Rec: KEEP as a tag, not a page.
- 18 /calendar/category/community-music-school/ - parent; larger file (3 empty states vs 2). Rec: KEEP as filter.
- 19 /calendar/category/holidays-closings/ - Rec: KEEP as "Closings" filter, but feed a closings banner and the academic calendar page.
- 20 /calendar/category/john-kleshinski-concert-series/ - Rec: KEEP (flagship series); gets its own landing page.
- 21 /calendar/category/recitals-workshops/ - Rec: KEEP; label mismatch: sitemap /event_category/recitals-and-performances/ vs "Recitals/Workshops" here.
- 22 /calendar/category/special-events/ - Rec: KEEP.
Common problems: 10 near-identical URLs that are thin when empty (soft 404 risk); "0 events" repeated 35 days = noisy screen-reader output; month grid says Dec 29-Jan 2 with "Notice" repeated; category count 35 identical; no per-category description; duplicate of /event_category/ (4 terms) and of the /events/ custom filter. Template: single Event Listing template with query-string filters; do not create pages per category.

## 23. event__adult-salon-3.txt  (/event/adult-salon-3/)
- Purpose: single event, adult students 18+ bi-annual showcase; audience: adult students, public.
- Blocks: "All Events" back link, H1, date "December 16 @ 6:30 pm - December 31 @ 8:00 pm", description (wine and cheese), "Click here to join us virtually!" link, venue Allen Hall 34 Warren Avenue Boston MA 02116 + Google Map + Add to calendar (Google, iCal, Outlook 365, Outlook Live), prev/next nav.
- Problems: end date wrongly Dec 31 (data bug on all events); slug "-3" = third copy of same event; the "join virtually" link text has no visible URL in capture (vague text); venue name duplicates ("Community Music Center of Boston - Allen Hall", venue slug is one of 4 duplicates); no image; no cost/RSVP/accessibility/parking; "Loading Events" img text leaks into page.
- Recommendation: KEEP content, MIGRATE to new Event template; redirect to /events/adult-salon/ (recurring event with instances).

## 24. event__alexander-morollo-studio-recital-3.txt
- Same structure; piano studio recital Dec 18 6:00-7:30pm (shown as Dec 31); virtual link; Allen Hall. Problems: "-3" slug, end-date bug, reception noted in prose only. Rec: KEEP; migrate; redirect to /events/alexander-morollo-studio-recital/ (also exists as /wp-event/alexander-morollo-studio-recital/).

## 25. event__ech-elem-culminating-event-2-2.txt
- Same structure; ECH/ELEM culminating event 2, Dec 17 5:00-6:30pm; lists teachers and classes. Problems: "-2-2" slug; duplicate legacy pages /wp-event/ech-elem-culminating-event-1, /ech-culminating-event-1, /ech-culminating-event-2 (three naming schemes for the same event); end-date bug. Rec: KEEP; migrate; rename to "Early Childhood and Elementary Winter Culminating Event 2".

## 26. event__music-therapy-department-concert.txt
- Title mismatch: slug "music-therapy-department-concert", H1 "Music Therapy Department Showcase"; date Dec 3 6:30 pm (already past on 10 Dec; shown to Dec 31); no virtual link; prev nav "William Shipley Winter 2026 Showcase" (yet another naming pattern). Problems: PAST event still live; end-date bug; text has hard line breaks mid-sentence. Rec: KEEP in archive as past event; template Event (past state with "this event has ended" notice).

## 27. venue__allen-hall.txt  (/venue/allen-hall/)
- Purpose: venue archive; blocks: "0 events found", H1 Allen Hall, "All Events", address 34 Warren Ave., Boston, MA 02116, Get Directions, "Events at this venue" notice "no results", Today/Upcoming/Previous/Next controls, Subscribe to calendar (Google, iCal, Outlook 365, Outlook Live, .ics, Outlook .ics).
- Problems: says 0 events though ~10 December events happen at Allen Hall; the events are attached to a DIFFERENT duplicate venue (community-music-center-of-boston-allen-hall or -34-warren-ave); address abbreviated "Ave." vs "Avenue"; also the new Roxbury (Nubian Sq / 2164 Washington St) campus has no venue record; no map embed, no transit/parking/accessibility info; "Today/Upcoming" nav leaks into page.
- Recommendation: MERGE 4 CMCB venue records into one canonical "Allen Hall (34 Warren Ave)" and 301 the others; add Roxbury venue; template Venue (address, map, accessibility, parking, upcoming events).

## 28. wp-event__community-conversations.txt  (/wp-event/community-conversations/)
- Purpose: legacy 2023-24 speaker series page. Blocks: header img w/ date "February 15, 2024 06:00-08:00pm", H1, breadcrumb, Details (date Feb 15, time, category, "Click to Register"), series intro, four talks (Oct 19 2023 inti figgis-vizueta; Feb 15 Chris Jenkins + Kleshinski concert; Apr 25 Tasha Golden PhD; Jun 6 Lecolion Washington + faculty panel) each with image and bio, empty H3, closing H3, "More Events" (Tunes Under the Trees, Ensembles Concert).
- Problems: STALE (entire series ended Jun 2024); one record carries four events (violates one-event-one-record); registration link is placeholder text "Click to Register"; images empty alt; "Lecolion Washington... Executive Director" outdated; duplicates /wp-event/community-conversations-music-and-well-being-with-tasha-golden-phd/, /wp-event/community-conversation/, /wp-event/music-theory-community-conversation/ and TEC /event/community-conversations-grants/; two empty H3s.
- Recommendation: RETIRE as event; CONVERT to a Series archive page "Community Conversations" with past talks listed (past-event cards), redirect all 4 wp-event variants here. Template: Series Landing.

## 29. wp-event__young-composers-festival.txt
- Capture failed: TITLE "Your access to this site has been limited" (Wordfence-style block page), no content. Problems: unreadable; cannot judge content; still listed in sitemap. Rec: re-fetch before decision; default RETIRE + redirect to /events/ (legacy wp-event, undated).

## 30. community-engagement-at-cmcb.txt  (/community-engagement-at-cmcb/ ; sitemap shows /community-engagement-programs/)
- Purpose: landing page for partners (schools, agencies) and funders.
- Blocks: H1 Community Engagement Programs -> H2 "Want to bring more music to your community? [Become A CMCB Partner]" -> H2 Our Reach with intro -> three cards (School Partnerships, Community Partnerships, Music Therapy ~240 individuals/year, each with Learn More) -> testimonial (Derrick Ciesla, Principal, William E Russell) -> H2 Programs in Action: Video + quote (Sadye Bobbette, Partners for Youth with Disabilities; The Record Co) -> "CEP in the News" (WBUR Radio Boston, WCVB; "Music and Mental Health at CMCB") -> "Thank You To Our Funders!" long funder list (14 funders + Mass Cultural Council, EdVestors/BPS Arts Expansion, Barr, TBF...) -> 3 logos.
- Problems: headings duplicated (each card H3 twice: School Partnerships, Community Partnerships, Music Therapy); testimonials set as H3 headings; H2 empty; "Video" heading with no title/transcript/caption; "Become A CMCB Partner" button target not in capture (no form/contact); stale: "aftermath of COVID-19" copy; "over the summer" undated; the Music Therapy card links to a page not in this set; 5 images have empty or truncated alt text ("rachel, michael, and lecolion standing in front of a WBUR si" is cut off; others cut at ~60 chars); 3 funder logos with no alt; URL name mismatch (/community-engagement-at-cmcb/ vs menu name vs /community-engagement-programs/ child pages).
- Recommendation: KEEP, rewrite. Template: Program Landing (+ Partner Inquiry form). Fix URL to /community/.

## 31. community-engagement-programs__community-partnerships.txt
- Purpose: description + partner list. Blocks: banner img, H1, breadcrumb, 2-sentence description plus transportation-barrier rationale, H3 "2024-2025 Community Partners" with 11 names (Bay Cove, Berklee, Castle Square, Cooperative Elder Services, Manville, May Institute, Morgan Memorial Goodwill, Price Center, Rogerson, Susan Bailis, Trinity Connects/TEEP).
- Problems: STALE heading "2024-2025" (now 2026-27); landing page says "community centers and social services agencies" while this says "health and human service and family support organizations" (inconsistent); no contact/CTA, no outcomes, no photos beyond banner (alt empty); partner names not linked/logos.
- Recommendation: KEEP; merge into one "Partners" section of the Community landing with year-as-data. Template: Program Detail + Partner List.

## 32. community-engagement-programs__school-partnerships.txt
- Purpose: school partner description and list. Blocks: banner, H1, breadcrumb, description (no tuition, instruments, formats), H3 "2025-2026 School Partners" 9 schools, "Learn More About Our BPS Partners" link, "LATEST SOUNDS from CMCB" with 3 posts (Leadership Transition; Exterior Work at 2164 Washington Street; Interview with Barbara Roberts) each with empty-alt image.
- Problems: partner year header differs from community page (2025-26 vs 2024-25); latest-sounds block is hardcoded news not tied to news feed; BPS link target unknown; "Mission Grammar" vs sitemap venue "mission-grammar-school" inconsistent naming; no CTA to become a partner (the landing page does); Roxbury news on the page of a different program.
- Recommendation: KEEP; same template as 31; use news feed query not manual picks.

---
## A. Homepage section order and critique
1. Hero slider (3 slides): Fall Classes register, Student Pathways, Roxbury expansion
2. Intro sentence (mission)
3. Three program cards (School, Community Engagement, Youth Employment)
4. Our Impact testimonials (3)
5. Get Involved: Donate / Volunteer
6. Events (empty list)
7. News (3 cards)
Critique: (a) the single most urgent action (register for spring classes / find a class) lives only in a slider slide that is out of season; (b) slider hides 2 of 3 messages and is a known low-engagement pattern; (c) no clear audience split (I want to take lessons / school partner / give / get care); (d) events render empty although events exist; (e) no location/hours/contact, no financial aid/tuition info on the home; (f) impact section is anecdotal with no figures (2,000+ weekly and 240 therapy clients and 50 years are buried elsewhere); (g) donate appears after the middle, no persistent Donate button; (h) the big news (CEO, Roxbury campus, capital campaign, $22M) has no dedicated block; (i) H1 reads "Homepage"; (j) no alt text for hero/news images; (k) Youth Employment has no destination page in this set. Proposed order: hero (single message, date-aware), "Choose your path" 4 tiles, next 3 events, Roxbury campus/expansion feature, impact numbers + 1 testimonial, latest news, give/volunteer, footer with address/contact/newsletter.

## B. Fields needed
Event record: title; slug (no numeric suffixes); series (parent, for recurring recitals like "Adult Salon"); start datetime; end datetime (validated: end >= start, same day unless multi-day); all-day flag; timezone; status (scheduled/cancelled/postponed/past); category (single primary + tags: audience, department, series); department/instrument/studio (teacher); description (short 160 chars + long); featured image + alt text; venue (single canonical reference) or Online; online link (labelled, with visible URL) and in-person/virtual/hybrid flag; cost (free/ticketed), registration URL or RSVP form, capacity; accessibility notes; organizer; contact email; related news/post; performers; recording/livestream link; SEO title/meta; sort/featured flag; redirect_from (legacy URL); source_system (event, wp-event) for migration.
News record: title; slug; type (Press mention / Announcement / Story / Interview); publish date (required, shown); author/byline; excerpt; hero image + alt; body blocks; external URL + outlet name (for press); video embed; tags (department, person, program, campus); related programs; featured flag; archive/"historical" flag; review-by date; contact; SEO fields; redirect_from.
Venue record: name, canonical address, lat/long, map, accessibility, parking/transit, capacity, type (CMCB-owned / school partner / external), active flag.

## C. Redirect plan (301)
Events
- /wp-event/ -> /events/ ; /wp-event/{slug}/ -> matching /events/{new-slug}/ if the event is in future/used, else the series page (e.g. all /wp-event/community-conversation*, community-conversations-music-and-well-being-with-tasha-golden-phd, music-theory-community-conversation -> /series/community-conversations/); /wp-event/*-studio-recital*, /adult-salon, /ech-culminating-event-*, /ech-elem-culminating-event-1 -> /events/archive/{series}/ or nearest.
- /wp-event/young-composers-festival/ -> /events/ (re-check content first).
- /event/{slug}-N/ (126 suffixed URLs) -> /events/{slug}/ for the same series; keep the dated recurrence URL /event/performathon/2027-01-29/ as /events/performathon/2027-01-29/.
- /calendar/ -> /events/ ; /calendar/category/{x}/ -> /events/?category={x}; /calendar/category/community-music-school/{announcements|make-up-week}/ -> /events/?category=... (announcements -> /news/ or notices); /calendar/category/board-meetings/ -> /about/board/ or /events/.
- /event_category/community-conversations/ -> /series/community-conversations/ ; /event_category/john-kleshinski-concert-series/ -> /events/?category=john-kleshinski-concert-series ; /event_category/special-events/ -> /events/?category=special-events ; /event_category/recitals-and-performances/ -> /events/?category=recitals-workshops (rename term to one label).
Venues
- /venue/34-warren-ave/, /venue/community-music-center-of-boston/, /venue/community-music-center-of-boston-allen-hall/ -> /venue/allen-hall/ ; /venue/the-record-co-2/ -> /venue/the-record-co/ ; /venue/hurley-k-8/ etc. kept (school sites) but normalise names; one-off pubs/clubs (black-market, night-shift-brewing, big-night-live, cyclorama, union-park) -> keep only if events are archived, else 301 to /events/ ; /venue/online/ -> remove, use online flag. /organizer/community-music-center-of-boston-2/ -> /organizer/community-music-center-of-boston/.
News/categories
- /category/faculty-spotlight/, /category/student-spotlight/, /category/uncategorized/ -> /news/ ; /news_category/featured/ -> /news/?featured=1.
- Community pages: /community-engagement-at-cmcb/ and /community-engagement-programs/ -> /community/ ; keep subpages under /community/school-partnerships/ and /community/community-partnerships/ with 301.
Also: add redirect_from field and test every legacy URL (crawl before launch); set canonical URLs; update XML sitemap to drop /calendar/category/ and /wp-event/.

## D. Top 10 problems
1. Three event systems coexist: /event/ (363 URLs), /wp-event/ legacy (32), and a custom /events/ list, with overlapping content and three naming schemes for the same event (ech-culminating vs ech-elem-culminating).
2. Event dates are corrupted: every current event shows an end date of Dec 31 (e.g. "December 10, 2026 6:30 - December 31, 2026 8:00pm"), so events appear to last weeks; a stray "January 2028" month filter exists.
3. Recurring events are copy/pasted as new records (126 of 363 slugs end in -2/-3; Pancekauskas recital x14), instead of one series with instances.
4. Category taxonomy is split four ways (/calendar/category/ 10, /event_category/ 4, /category/ 3 empty "work in progress", /news_category/ 1) with different labels for the same thing (Recitals/Workshops vs recitals-and-performances).
5. 10 near-identical calendar category pages render "35 events found" and 0 events per day, so they are thin, noisy and misleading; December events do not appear in them.
6. Duplicate venues and organizers: 4 records for Allen Hall/34 Warren Ave, 2 for The Record Co, 2 organizers; the Allen Hall page says 0 events; the new Roxbury campus has no venue record.
7. Stale content live: Fall Classes hero in December, 2020 quarantine interview, "Executive Director Lecolion" posts, Community Conversations 2023-24 series, 2024-25 partner list, COVID-aftermath copy, past Dec 3 event still listed.
8. Homepage: H1 "Homepage", out-of-season slider as the only registration CTA, empty Events section, no audience paths or contact info, no impact numbers.
9. Accessibility and content hygiene: empty or truncated alt on nearly all images (cards, banners, logos, WBUR photo), decorative images with descriptive alt, empty H2/H3 headings, "Click here"/"Learn More"/"here" link text, testimonials as headings, YouTube as bare URL.
10. News has no dates, types or excerpts on cards; 55 month checkboxes back to 2018 instead of year filter; press mentions mixed with originals; one wp-event page (young-composers-festival) is blocked by a security plugin, and wp-event Community Conversations packs four events in one record with placeholder "Click to Register".
