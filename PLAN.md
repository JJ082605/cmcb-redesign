# CMCB.org redesign plan (plan only, nothing built)

Source: full crawl of cmcb.org on 2026-12-10 via its Yoast sitemaps: 55 pages, 25 programs, 35 staff, 363 events (The Events Calendar), 32 legacy wp-events, 109 news posts, 16 venues, 14 departments, 25 instruments, 5 ages, 3 class types, 4 program categories, 10+4+3+1 category archives. About 700 URLs in total, 137 read in full.

## 1. What's wrong today (top findings)

1. **Registering is hard.** The only real call to action is a "Fall classes" hero slide that is still live in December. /programs/ is an empty page with just an H1. The only working finder is buried on /community-music-school/ and filters on just 3 facets. The 27 taxonomy archives (/age/, /instrument/, /department/, /class/, /program-category/) all say "Archive – work in progress".
2. **Facts conflict.** Weekly students are given as 2,000, 2,500 and 4,000. Partners are 20+ or 30+. The phone number is 617-482-7494 on most pages but 617-782-7494 on one. Youth wage is $18 or $18.20. The Legacy society is defined two ways. Pathways Intensive is "ages 12-18" on one page and "grades 6-12" on another. Ensembles are "non-auditioned", but Chamber Music needs an audition.
3. **Stale content is live.** This includes "Spring 2026" dates, audition windows that have passed, the "$20M by 2025" campaign, the former ED quoted as current, a 2020 quarantine interview, the FY22 donor list, a 2021 award page, CARES-Act-era foundation copy and the 2019 copyright.
4. **Three event systems.** /event/ (TEC), /wp-event/ (legacy aggregator) and /events/ all coexist. Every event ends "Dec 31", and 126 of the 363 event slugs are -2/-3 copies (one recital has 14 copies). Venues are duplicated too: Allen Hall has 4 records.
5. **Giving is split.** /donate/ and /support-cmcb/ are two hubs, plus a separate monthly page, and none has an embedded form or suggested amounts. Performathon is spread over 3 pages that disagree. Two placeholder pages are live (/12574-2/ "Front Title Here" and the 2021 luncheon).
6. **People pages are a maze.** There are 6 overlapping URLs: /about/staff/, /about/faculty-staff/, /staff/, /staff-faculty/ (titled "Leadership"), /role/teacher/ and /staff/{name}/. The faculty directory renders by JS and shows only A–J.
7. **Internal material is public.** Faculty/staff resources expose an ASAP org ID, finance procedures and personal emails.
8. **Accessibility is below the WCAG 2.1 AA the site claims.** Nearly all images have no alt text, including the restroom map on the Accessibility page. There are multiple H1s, the homepage H1 is "Homepage", links read "Click here/Learn more", and testimonials are marked up as headings.
9. **Page hygiene.** A blog sidebar (search, archives, "Meta / Log in") leaks into /cmcb-at-bls/ and /student-pathways/. Empty widgets are shown, and a news strip is pasted onto unrelated pages. The homepage news images don't load, leaving a large white gap. The testimonial block is half-width with blank space beside it.
10. **Spanish is half done.** One registration page in Spanish mixes English in and has typos. The aid form exists in English, Spanish and Chinese, but the site around it doesn't.

## 2. Goals

- Every visitor reaches their next step in two clicks: find a class, register, pay, apply for aid, check the school calendar, give, book therapy, partner with us.
- One source of truth per fact. Anything dated shows its date, or it leaves.
- Equitable access is visible: price, aid, language and accessibility sit next to every class.
- Real CMCB photography only.
- Meet WCAG 2.2 AA for real. Make the family journey work in English, Spanish and Chinese (Simplified).
- Keep: the CMCB logo, CMCB yellow #FFCD00, ASAP Connected, Givebutter, Gravity Forms, Constant Contact, The Events Calendar, WordPress on WP Engine.

## 3. Audiences and their top task

| Audience | Arrives from | Top task | Lands on |
|---|---|---|---|
| Parent of a child 0–18 | Google "music lessons Boston kids", a school flyer, word of mouth | Find a class at the right age, day and price, then register | Home finder → Class page → ASAP |
| Adult learner | Search, social | Find lessons or Adult Band | Finder (age 18+) |
| Current family | Bookmark, email | Is CMCB closed? When is make-up week or the recital? | Family hub / school calendar |
| Family needing aid | Teacher or school | Can I afford it? How do I apply? | Tuition & aid page (ES/ZH) |
| Therapy client / referrer | Clinician, search | Is it right for us, and how do we start? | Music Therapy |
| School / community partner | Network, BPS | What do you offer schools, and who do I talk to? | In the Community |
| Teen job seeker | School, Instagram | Apply to Youth Employment | Youth Employment |
| Donor / foundation | Benefit, email, annual report | Give now, or see impact | Give |
| Concert-goer | Instagram, email | What's on, and is it free? | Events |
| Job seeker | Job boards | Open roles | Careers |
| Faculty / staff | Bookmark | Forms and procedures | Off-site intranet (not public) |

## 4. New information architecture

Primary nav (5 + 2 buttons): **Learn · Music Therapy · In the Community · Events · About** · [Give] [Register]

Utility bar: Families · Español · 中文 · Contact · Search · a closings alert (when active)

```
/                                   Home
/learn/                             Learn hub + full finder
  /learn/find/?age=&instrument=&format=&day=&location=&term=   (shareable URL state)
  /learn/private-lessons/
  /learn/group-classes/
  /learn/ensembles/
  /learn/early-childhood/           (0–7)
  /learn/teens/                     (Pathways, Pathways Intensive, seminars)
  /learn/adults/
  /learn/summer/                    (SummerARTS & MUSIC)
  /learn/instruments/{instrument}/  (generated landing pages, 25)
  /learn/{program}/                 (program detail, 25 records, renamed slugs)
  /learn/pathways/                  (Student Pathways)
/register/                          How to register (EN/ES/ZH), step by step
  /register/tuition/                one fee table
  /register/financial-aid/
  /register/policies/               attendance, make-ups, withdrawals, refunds
  /register/gift-certificates/
/families/                          current families hub
  /families/calendar/               school calendar: terms, closings, make-up weeks
  /families/resources/              practice, recitals, forms, rentals
/music-therapy/
  /music-therapy/individual-sessions/
  /music-therapy/groups-and-partners/
  /music-therapy/training/          (workforce training and internships)
/community/                         In the Community
  /community/schools/               school partnerships, including CMCB at BLS
  /community/partners/              community partnerships
  /community/map/                   partner map (all sites, by neighborhood)
  /community/bring-cmcb/            partner inquiry form
/youth-employment/                  (merges Our Town)
/events/                            list + month view, filter by series/audience
  /events/{event}/
  /events/series/{series}/          Kleshinski Concert Series, Community Conversations, Recitals, Annual Benefit, Performathon
  /events/venues/{venue}/
/news/                              Stories, Announcements, In the press
  /news/{story}/
/about/                             Mission, history since 1910, numbers
  /about/equity/
  /about/people/                    one directory: leadership, staff, faculty, board
  /about/people/{person}/
  /about/roxbury/                   new campus + Valuing All Voices campaign
  /about/reports/                   annual reports, research, archived donor lists
  /about/videos/
  /about/accessibility/
  /about/careers/
  /about/contact/                   contact + visit (address, hours, transit, map)
/give/                              Give hub with embedded Givebutter form
  /give/monthly/                    (anchor of the hub, its own URL for campaigns)
  /give/societies/                  giving societies + planned giving
  /give/foundations/                institutional and corporate
  /give/in-kind/
  /give/volunteer/
  /give/performathon/
/newsletter/ (inline form + inline thanks)   /privacy/   /search/   /404
```

Retired from the public site: /employee-resources/* (moves to a staff intranet; meanwhile noindex + password), /12574-2/, /john-kleshinski-luncheon-2021/, all thank-you pages (inline confirmations instead), the 27 empty taxonomy archives (replaced by finder URLs and instrument pages), /calendar/category/*, /event_category/*, /wp-event/*, /category/*.

## 5. Old → new page map (all 55 pages)

| Old URL | New home | Action |
|---|---|---|
| / | / | Rebuild |
| /programs/ (empty) | /learn/ | 301 |
| /classes-and-ensembles/ | /learn/group-classes/ + /learn/ensembles/ | Split, 301 to /learn/ |
| /community-music-school/ | /learn/ | Merge (its finder becomes the main finder) |
| /student-pathways/ | /learn/pathways/ | Move, remove leaked sidebar, fix double H1 |
| /tuition-fees/ | /register/tuition/ | Rewrite as one table |
| /financial-aid/ | /register/financial-aid/ | Rewrite, ES/ZH |
| /how-to-register/instrucciones-para-registrarse/ | /es/register/ | Proper translation |
| /student-resources/ | /families/resources/ | Move, drop empty widgets |
| /cmcb-at-bls/ and /programs/cmcb-at-bls/ | /community/schools/bls/ | Merge duplicates |
| /music-therapy-individual-sessions/ | /music-therapy/individual-sessions/ | Move |
| /music-therapy-workforce-training/ | /music-therapy/training/ | Move |
| /community-engagement-at-cmcb/ | /community/ | Move |
| /community-engagement-programs/school-partnerships/ | /community/schools/ | Move |
| /community-engagement-programs/community-partnerships/ | /community/partners/ | Move |
| /about/youth-employment-program/ + /our-town/ | /youth-employment/ | Merge; get consent for minors' details |
| /about/ | /about/ | Rewrite with confirmed numbers |
| /equity-and-inclusion-at-cmcb/ | /about/equity/ | Move; take DEI stats out of /videos/ |
| /about/staff/, /about/faculty-staff/, /staff/, /staff-faculty/, /role/* | /about/people/ | Merge into one filterable directory |
| /staff/{name}/ (35) | /about/people/{name}/ | 301 each |
| /about/board-and-corporation/ | /about/people/?group=board | Merge; add "as of" date, explain the dagger |
| /about/accessibility/ | /about/accessibility/ | Rewrite; add alt text to the map, plus a text version |
| /about/employment-opportunities/ | /about/careers/ | Remove the stale CEO search |
| /research-and-findings/ | /about/reports/#research | Merge, add dates |
| /support-cmcb/annual-report/ | /about/reports/ | Replace flipbook with HTML summary + PDF |
| /fy22-donor-listing/ | /about/reports/fy22-donors/ | Archive, noindex, check consent |
| /marilla-macdill-award/ | /about/awards/marilla-macdill/ | Archive, or update if active |
| /videos/ | /about/videos/ | Titles, dates, captions |
| /valuing-all-voices-campaign/ | /about/roxbury/ | Rewrite with current status |
| /contact-us/ | /about/contact/ | Rebuild form; remove "LinkedIn" honeypot label |
| /contact-us/thank-you-contact/ | (inline) | 301 → /about/contact/ |
| /donate/ + /support-cmcb/ | /give/ | Merge; embedded form |
| /support-cmcb/donate-monthly/ | /give/monthly/ | Merge into hub (keeps URL) |
| /support-cmcb/giving-societies/ + /support-cmcb/legacy-and-innovation-society/ | /give/societies/ | Merge; one Legacy definition |
| /support-cmcb/support-from-foundations/ | /give/foundations/ | Rewrite; drop CARES Act copy |
| /support-cmcb/gift-certificates/ | /register/gift-certificates/ | Move; add price + H1 |
| /in-kind-donations/ | /give/in-kind/ | Simplify the form |
| /volunteer-opportunities/ | /give/volunteer/ | Simplify the form |
| /performathon-fundraising/, /performathon-student-participation/, /23-24-performathon-student-fundraiser-details/ | /give/performathon/ | Merge into one evergreen hub |
| /sign-up-for-updates/ (+ thank-you) | /newsletter/ + footer form | Inline confirmation |
| /news/ | /news/ | Rebuild: dates, types, excerpts |
| /events/ | /events/ | Rebuild on TEC |
| /employee-resources/* (4) | intranet | Remove from public; noindex now |
| /12574-2/, /john-kleshinski-luncheon-2021/ | – | Delete, 410 |
| /privacy-policy/ | /privacy/ | Review |

Plus template redirects: /programs/{slug}/ → /learn/{new-slug}/ (5 slugs renamed to match titles: little-notes → tiny-tunes, the-basics-of-beat-making → the-modern-producer, intro-to-music-production → sound-explorers, introduction-to-music-production-and-live-recording → studio-fundamentals, private-and-group-instruction → private-lessons). Taxonomy archives map to finder URLs: /age/7-12-years/ → /learn/find/?age=7-12, /instrument/violin/ → /learn/instruments/violin/. /event/{slug}-N/ maps to the series or the canonical event. /wp-event/* maps to the matching event or series. /calendar/* → /events/?series=. Duplicate venues map to their canonical venue. All redirects live in the Redirection plugin, and the old sitemap gets crawled before launch to confirm nothing 404s.

## 6. Content model

**Program.** Title (the slug matches it), summary (160 characters), description, audience age min/max, "with caregiver" flag, format (private, semi-private, group class, ensemble, seminar, therapy), subjects/instruments, level + sequence (next class in the series), prerequisite (none / recommended / audition / teacher referral), audition dates, What to Expect (bullets), materials and rentals, culminating performance, FAQ, photo + alt text, and related programs. **Sections** (repeater): term, day, time, location (South End / Roxbury / BLS / partner), instructor(s), start and end dates, weeks, capacity, status (Open / Few spots / Waitlist / Closed / Opens on date), ASAP deep link, price, mid-year price, drop-in price. Each program also gets a review-by date and an owner.

**Taxonomy (simplified).** Age band (0–3, 4–6, 7–12, 13–18, adult; no overlapping edges), format, instrument/subject, department (7: Strings · Winds, Brass & Percussion · Piano & Keys · Voice & Musical Theatre · Jazz, Popular & Technology · Early Childhood & Elementary · Music Therapy), location, term, pathway. The "Program category" taxonomy is dropped.

**Event** (on TEC with real recurrence/series). Title, series, start and end (validated), status (scheduled / cancelled / postponed), audience, department, venue (canonical) or online link, cost/RSVP/ticket link, performers, accessibility notes, image + alt, recording link, related story.

**Person.** Name, pronouns (optional), role group (leadership / staff / faculty / board / corporation), title, departments, instruments taught, ages taught, languages spoken, short bio, long bio, education, photo + alt, email (role addresses only), "book a lesson" link.

**Story.** Type (Story / Announcement / In the press), date (required, shown), byline, excerpt, hero + alt, outlet + external link (press), tags (program, person, campus).

**Venue.** Name, address, neighborhood, map, transit, accessibility, type (CMCB / school / external).

**Global facts** (one options page, used everywhere). Phone, address, hours, emails, weekly students, partners, founded 1910, accreditations, current term dates, aid deadline, registration fee, and a closing alert. *Every number on the site reads from here, so the 2,000/2,500/4,000 problem can't come back.*

## 7. Page templates (every page uses one of these)

1. **Home**
   - utility bar with closings alert
   - header
   - hero: a one-line welcome with the finder working inside it ("I'm looking for music for **[age]** · **[instrument or anything]** · **[any day]** → Show classes"), plus Register as the primary button and Give as secondary
   - "Four ways in" doors: Lessons & classes · Music therapy · In schools & neighborhoods · Youth employment. Each door has a plaque: who it's for, where, from $ or free, and the next step.
   - This week at CMCB: the next 3 events and any closing
   - Roxbury campus feature, with current status and the campaign
   - Proof: 3 confirmed numbers from global facts, 1 rotating real quote with a photo, accreditations
   - Latest 3 stories (dated)
   - Give/volunteer band
   - footer: address, hours, phone, transit, map link, newsletter form, socials (X instead of Twitter), accreditation text, © current year
2. **Section hub** (Learn, Music Therapy, Community, Give, About, Families): intro, 2–6 "doors", a key-facts band, a featured item, contact for the section.
3. **Finder** (/learn/find/): facets in plain words (age, instrument, format, day, location, term, "has spots"). Result rows sit in fixed slots, so the layout doesn't jump. Full classes stay visible as ghost "Waitlist" rows. The URL state is shareable. There is an empty state with "Talk to Student Services", and no-JS fallback = server-rendered list.
4. **Program detail**
   - breadcrumbs
   - title + one-line summary
   - plaque band: Ages · Format · Term · Day/time · Where · Price + "Aid available" · Status
   - Register (ASAP deep link) or Join waitlist / Inquire
   - What to Expect
   - Prerequisites / audition
   - Instructor cards
   - Sections table (when there's more than one)
   - Materials & rentals
   - FAQ
   - Next class in the series
   - Related events
   - "Questions? registration@cmcb.org · 617-482-7494 ext 54"
5. **Instrument landing** (25): intro, private lesson options by age, group classes, teachers who teach it, rental info, a related story.
6. **Long read** (policies, tuition, aid, accessibility, privacy, equity, history): on-page table of contents, a last-updated date, anchor links, a print style, and a language switch.
7. **Fee table** (/register/tuition/): one table with the registration fee, private lessons (30/45/60), semi-private, semester class, full-year class, mid-year join, drop-in, rentals, family discount and Pathways discount. Each row shows its effective date, and a footnote links to aid.
8. **Events list/month**: list by default, month toggle, filters (series, audience, free, at CMCB/off-site), an "Add to calendar" ICS link, past events in an archive.
9. **Event detail**: date block, time (true end time), venue + map + transit, cost/RSVP, performers, accessibility, series link, and "More in this series".
10. **Series**: description, upcoming, past (with recordings).
11. **News list + story**: type chips, date on every card, excerpt; story with byline, date, related program/person; press items link out with the outlet name.
12. **People directory + profile**: server-rendered A–Z with filters (group, department, instrument, ages, language). Profile: photo, title, instruments, ages, languages, bio, "Lessons with {name}" link, stories.
13. **Give hub**: embedded Givebutter form (one-time/monthly, amounts with real impact lines confirmed by CMCB, tribute gift, employer match). Other ways to give (stock, DAF, check, wire, in-kind, planned), societies, a funders strip, and a development contact.
14. **Form page** (contact, volunteer, in-kind, partner inquiry, feedback): short fields, inline validation, inline success state, and a privacy note.
15. **Campaign / Roxbury**: progress with an as-of date, renderings or photos, timeline, naming opportunities, Give.
16. **Utility**: search results (programs, people, events and stories grouped), 404 with finder + popular links, closings banner.

## 8. Visual direction

Impeccable's direction round ran (seed:8474cdc4afaf9f9c). The two locked brand commitments apply to every option: the CMCB logo and yellow #FFCD00. The hand:

### Assigned direction: "Open House on Warren Avenue"
- **World:** a South End brick rowhouse block on a summer block-party evening, like the one 34 Warren Ave actually sits on. Front doors stand open and music spills onto the stoop. Ground is limestone cream and warm brick. Iron-black railings serve as rules and borders, CMCB yellow is the painted door and the lit window, and gilt transom numerals handle dates, times, prices and addresses.
- **Type:** the logo's heavy extended grotesk voice for headlines (for example Archivo Expanded Black, free and variable), a sturdy legible sans for text (for example Atkinson Hyperlegible Next, which has full Spanish and Vietnamese coverage; pair Noto Sans SC for Chinese), and transom-style serif numerals (for example Young Serif) used only for numbers.
- **First viewport:** the stoop holds the working finder sentence, and Register is the painted yellow door. Below it, the "Four ways in" are four doorways along one block, each with a brass plaque of facts. A fifth facade reads "Roxbury · opening" with the campaign status.
- **Visitor path:** stoop (finder) → a door (a section) → the plaque (facts) → register. Every inside page keeps one facade strip at the top (the building it belongs to) and plain, quiet content below. The world carries the frame, not the forms.
- **Signature interaction:** "Windows lit tonight." On Events and on the homepage band, each upcoming event is a window. It glows yellow while it's on or today, is warm when it's this week, and goes dark once it's past. This reads as state, not decoration, and the text always states the date too.
- **Cross-surface reach:** Learn = the school house; Music Therapy = a quieter door with a calmer palette and no lit-window motion; Community = the block extends into a neighborhood map of partner sites; Give = the house under construction (Roxbury); Families = the bulletin board inside the front hall.
- **Raises taken from the challengers it beat:**
  - *Raise (from the seven-segment display):* fixed slots. Finder rows and calendar cells never reflow when filters change; only their state changes. Full classes stay as designed ghost rows instead of vanishing.
  - *Raise (from the HyperCard stack):* every state is addressable. Each finder query, filtered calendar and directory filter has a shareable URL, and Back retraces the exact path.
  - *Raise (from the pickling brine calendar):* the plaque discipline. Every program, event and person carries the same short fact band in the same order, so families compare like with like.
  - *Raise (from the pastel character-sheet border):* the whole-unit module. Layout snaps to a brick-course rhythm (one spacing unit), so sections tile in whole units at every width.
  - *Raise (from the bioluminescent wake):* light means now. Glow is used only for live or current things, never as decoration.
- **Honest risk:** the world centres one building, while most of CMCB's work happens in 20+ schools and partner sites across Boston. The Community map and the neighborhood framing have to carry that truth, or the site undersells what CMCB is. There's also a risk that a literal facade becomes a picture: the doors must be real links with real text.

### Impeccable's pick: "Serigraph"
A screen-printed poster tradition: Boston's own pop-art serigraphs of joy and justice. Flat CMCB yellow with two overprint inks (a hot magenta and an ultramarine), slightly misregistered. Student and faculty words are set huge as the image. Hand-set wood-type energy is held to the headlines, and each page reads like one print. *Risk:* it's familiar, since many arts nonprofits go "bold poster", so it would land near where most redesigns in this category land. Its biggest strength is that it can carry voices and justice messaging louder than the rowhouse.

### Competitive challenger: "Flyer wall" (from the torn-photocopy club wall)
Events and the Kleshinski Concert Series as a stapled flyer wall: the newest night is on top, and tearing a strip reveals past nights and their recordings. It holds up on audience identification (Boston teens, gigs at The Record Co and Black Market), but loses on clarity for parents checking a closing. It works best if scoped to Events only, which would break "one world owns the page", so it stays an alternate, not a raise.

### Declined: pastel character sheet (wrong register for a children's school and music therapy); bioluminescent sea (dark, motion-heavy, poor for a family audience); pickling brine calendar (no audience tie); HyperCard (no audience tie); seven-segment display (cold, signage-only). Each one's discipline is kept above as a named raise.

### Category standard (always an option)
A clean, conventional nonprofit-school site: a white ground, a photo hero, yellow buttons and card grids. It's the safe choice, done well. If chosen, the craft bar comes from 2–3 named peer sites you choose.

## 9. Design system (for the assigned direction)

- **Colour:** Yellow #FFCD00 (brand: doors, primary buttons, lit state) · Iron #1B1A17 (text, rules, railings) · Limestone #F4EEE3 (page ground) · Brick #8A3A2B (section headers, footer) · Lamp #FFE27A (soft lit, today) · Slate #5E6670 (secondary text, ≥4.5:1 on limestone) · Ivy #2F6B4F (success/open) · Signal red #B3261E (closings/errors). Never set yellow text on limestone; yellow is a surface, with iron text on it (about 14:1).
- **Type scale:** 6 steps, fluid. Headlines are extended black, body 18 px minimum, line length 60–72 characters, and numerals use the transom serif only in plaques and date blocks.
- **Spacing:** one "course" unit of 8 px; sections are whole multiples of 9 courses. The grid is 12 columns on desktop and 4 on mobile.
- **Components:** facade strip, door card, plaque (fact band), status pill (Open / Few spots / Waitlist / Closed / Opens on date), finder sentence, result row, date block, window (event state), person card, quote (with photo, never as a heading), number stat (from global facts), fee table, alert banner (closings), language switch, breadcrumb, accordion (FAQ), form field set, inline success, footer.
- **Motion:** door opens slightly on hover/focus (120 ms), window lights on scroll-in once, and nothing loops. Everything turns off under prefers-reduced-motion. No sliders or carousels anywhere.
- **Imagery:** real CMCB photos with art-directed crops; every image gets alt text, or is marked decorative; a photo consent check for minors.
- **Icons:** one line-icon set, used only next to text.

## 10. Accessibility, language, performance

- WCAG 2.2 AA: one H1 per page, logical headings, visible focus (iron 3 px outline + yellow offset), 44 px targets, link text that names its destination, captions and transcripts on all videos, accessible map alternatives, forms with labels and error text, and a skip link.
- Run automated checks with Equalize Digital Accessibility Checker in the editor and axe in CI, plus a manual screen reader pass (NVDA + VoiceOver) on the 6 key templates.
- Languages: English, Español, 中文 for Home, Learn, Register/Tuition/Aid, Families and Contact. Use human translation, not machine translation, and keep the language switch in the utility bar.
- Performance: LCP < 2.0 s on 4G, under 150 KB of JS on content pages, images in AVIF/WebP with srcset, self-hosted subset fonts, and no Instagram feed embed.

## 11. Plugins: keep / add / remove

| Plugin | Decision |
|---|---|
| The Events Calendar + Pro | Keep: migrate legacy, use real recurrence/series, fix end dates |
| WP Event Aggregator | Remove after migrating the 32 /wp-event/ records |
| Gravity Forms | Keep: rebuild forms short, with inline confirmation |
| Constant Contact Forms | Keep: newsletter in the footer |
| Yoast SEO | Keep: schema for Organization, Course, Event |
| Mega Menu, Menu Image | Remove: native block navigation |
| Slider Blocks | Remove: no carousels |
| Flipbox, Melete testimonial block | Remove: replace with theme block patterns |
| 3D FlipBook (dflip) | Remove: HTML annual report summary + PDF download |
| Instagram Feed | Remove: link out instead (performance, privacy) |
| Simple Banner | Replace: closings alert driven by the global facts page |
| Heroic Table of Contents | Keep for long reads (or theme TOC block) |
| **Add:** ACF Pro | Program sections repeater, global facts options page |
| **Add:** FacetWP (or Search & Filter Pro) | Finder facets with URL state and a server-rendered fallback |
| **Add:** Redirection | All 301s/410s with 404 monitoring |
| **Add:** Polylang Pro (or WPML) | ES / ZH |
| **Add:** Equalize Digital Accessibility Checker | Editor-time a11y checks |
| **Add:** Relevanssi | Better grouped site search |
| Theme | New custom block theme (theme.json tokens) replacing /themes/cmcb |

External systems stay: ASAP Connected (deep links per class section), Givebutter (embedded form and Performathon pages), Monday.com/Google Forms are moved into Gravity Forms where public, and the staff intranet moves to Google Workspace or SharePoint.

## 12. Before anything is designed: facts CMCB must confirm

Weekly participants · number of partner sites · correct phone · current Legacy society definition · youth wage · Roxbury campus status and opening date · campaign total and as-of date · Pathways Intensive age vs grade · whether Marilla MacDill award is active · which faculty appear publicly · photo/consent status for minors on /our-town/ · FY22 donor list consent · current-term dates and audition windows.

## 13. Phases

0. **Content audit and fact sign-off** (2–3 weeks): owner and review-by date per page; global facts page filled in; stale items removed now, before redesign.
1. **IA, content model, wireframes** for the 16 templates; test the finder with 5 parents (including Spanish speakers) on phones.
2. **Visual design** in the chosen direction: Home, Program detail, Finder, Event detail, Give, and People first.
3. **Build** (block theme + ACF + FacetWP), program data entered as structured sections.
4. **Events migration** (TEC series, de-duplication, venues merged) and redirects.
5. **People, News, Give, About.**
6. **QA:** accessibility audit, translation review, redirect crawl of all ~700 old URLs, performance budget.
7. **Launch, then 30 days of monitoring:** 404 log, registration starts, donation conversion, search terms with no results.

## 14. How to tell it worked

Measure against the current site before launch: share of visitors who reach an ASAP registration link, time from landing to the register click, donation conversion on /give/, Spanish/Chinese page use, 404s per week, accessibility checker errors (target 0), and Student Services calls asking "is it closed?" (should drop).
