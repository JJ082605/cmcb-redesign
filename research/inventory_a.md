# cmcb.org inventory, group A (22 pages). Source: /groups/a/*.txt
Template names used: T-Info (text page), T-Directory (card grid + filters), T-Profile (person detail), T-Roster (name list), T-Story (long-form feature), T-Form, T-Legal, T-Intranet (staff/faculty resources, noindex, login-gated), T-Gallery/Video, T-Hub (link list).

Shared problem on 6 pages: a "LATEST SOUNDS from CMCB / NEXT JAMS" news strip is stitched into the end of unrelated pages (board, research, our-town, about, youth-employment, employee faculty). Its cards (Leadership Transition, Exterior Work at 2164 Washington St, Interview with Barbara Roberts) are undated and the images have no alt. Make it a single global "News" component fed by the CMS.

## 1. /about/ 
- Purpose: org overview, mission, programs, history. For prospective families, funders, partners.
- Blocks: H1 About CMCB; intro (founded 1910, mission, "over 2,500 students every week", largest external arts-ed provider to Boston Public Schools); second paragraph (ecosystem, board-certified Music Therapy, national equity role); H2 Programs (two divisions, 30+ partners; map image "partners as of June 30, 2020", click to enlarge); H3 Community Engagement Programs (School Partnerships, Community Partnerships, Music Therapy) + CTA button; H3 Community Music School (Private & Group Instruction at 34 Warren Ave; Early Childhood 5 mo-5 yr; Elementary 7-12) + CTA; H2 History ("over 110 years", WWII/Korea music therapy, 1970s school integration; 2 photos, 1 alt-less); pull quote from Lecolion Washington, Former Executive Director; H2 Future (4 core beliefs as dash list); CTA "CMCB's Commitment to Equity and Inclusion"; news strip.
- Problems: STAT CONFLICT: 2,500 students/week here vs 4,000 on /staff-faculty/. Map dated June 30, 2020. "over 110 years" is vague (1910 = 116 in 2026). Gap: Elementary ages 7-12 skips 5-7 (likely error). Dash-list rendered as plain text. Duplicates equity page (/equity-and-inclusion-at-cmcb/). Buttons named identically to their headings. Some images no alt. Programs overlap with the program pages (other groups).
- Recommend: KEEP as About hub; rewrite with a stat block (single source of truth for numbers), program cards linking to the program pages, timeline for History, current partner map. Template: T-Info/landing with stat + card components.

## 2. /about/accessibility/
- Purpose: physical and web accessibility info. Visitors with disabilities.
- Blocks: H1 Accessibility; H1 Entrances (one accessible entrance 537 Tremont St, shared with BCA; stairs or elevator, press "B"; buzzer on right wall; "Click here" link to full entry description; map with accessible restrooms); H1 Parking (no lot, street parking on Clarendon/Tremont; accessible spots: 15 Warren Ave 1, 80 Warren Ave 1, 537 Tremont 2, 565 Tremont 1; image); H1 Public Transportation (Back Bay Station 0.3 mi); H1 Website (WCAG 2.1 AA, modern browsers); H1 Accessibility Coordinator (Rachel Chao, (617) 482-7494 x26, rchao@cmcb.org; image); pledge sentence.
- Problems: every section is an H1 (multiple H1s, broken outline). Two or three images with empty alt, including the map that carries critical info (restroom locations) with no text alternative. "Click here / here" link labels. Contact page says only "Accessibility page details entrances" (fine). Rachel Chao also titled Community Engagement and Clinical Manager on /videos/ (title mismatch with coordinator role). Only Back Bay station named, no bus/Orange Line wording (Contact page says Orange Line). No statement on how to request accommodations.
- Recommend: KEEP, move under "Visit" (Visit > Getting here & accessibility). Fix headings, add alt/text description of map, descriptive links, add accessibility-statement date. Template: T-Info with icon sections.

## 3. /about/board-and-corporation/
- Purpose: list governance. Donors, press, prospective board.
- Blocks: H1; banner image; H3 Board Members (5 named officers with roles: George Blount President, Evelyn Tate & Dawn Petersen Co-VPs, Edwine Alphonse Treasurer, Ann-Marie Pucillo Clerk; 13 more members); H3 Corporation Members (~62 names, dagger on Janet M. Bailey, no key for the dagger); news strip.
- Problems: names only, no bios/photos/affiliations; dagger unexplained (presumably deceased/emerita); no "as of" date; no link to join (contact form has "Interested in joining Board / Corporation"); H3 used as top-level headings; Martin Thomson/Brenda Ross appear as "Former" president/VP in /videos/ but current members here (check status). Leadership page (/staff-faculty/) links to it.
- Recommend: KEEP, merge with staff + faculty into one "Leadership" section (/about/leadership/ with tabs Board, Corporation, Staff). Template: T-Roster, plus "become a board member" CTA.

## 4. /about/employment-opportunities/
- Purpose: job listings pointer. Job seekers.
- Blocks: H1; empty H2; "Join CMCB!" EEO statement; link to cmcb.isolvedhire.com; CEO search pointer to ACG (artsconsulting.com), contact Josyanne Roche, CMCB@ArtsConsulting.com.
- Problems: STALE: CEO search notice conflicts with /about/staff/ which lists Ian Saunders as CEO (and "CMCB Leadership Transition" story). Empty H2. Bare URLs as text. No listing embedded; Youth Employment page also leads to the same isolvedhire site. Near-empty page.
- Recommend: KEEP but rewrite as "Careers" (embed or card list of openings feed, benefits, EEO, link to Youth Employment). Remove CEO search block. Template: T-Info + job-list embed.

## 5. /about/faculty-staff/ (title "Faculty")
- Purpose: filterable faculty directory. Prospective students/families.
- Blocks: H1 Faculty; breadcrumb "Home Faculty"; H2 Explore Faculty; text search (faculty_text_search); instrument checkbox filter, 26 options (Bass, Bassoon, Cello, Clarinet, Community Engagement Programs, Dulcimer, Early Childhood/Elementary Group Classes, Ensembles, Flute, Guitar, Harp, Music Production, Music Theory, Music Therapy, Percussion, Piano, Recorder, Saxophone, Songwriting, Trombone, Trumpet, Ukulele, Viola, Violin, Voice) + hidden action/count; 12 cards shown (Seth Campbell Piano; Ting Chang Clarinet; Yunwen Chen Cello; Kate Davison Flute; Santiago Diaz Guitar; Anthony Douglass Community Engagement Faculty; Manuel Garcia-Baro Piano & Technology/Theory Faculty Instructional Lead; Dominic Glaude CE Faculty, Percussion, Music Production; Earl Grant-Lawrence Sax/Flute/Clarinet; Andrew Gretzinger Violin/Viola; Brenda Herrera CE Instructional Lead; YJ Jeon Piano) each with "Learn More"; "Load More Faculty" button; H4 REGISTER "Register for Classes".
- Problems: only 12 of N shown (JS load-more; rest not crawlable, alphabetical by last name only, stops at J). Only first headshot has alt; the others empty. Card subtitle mixes instrument, role and program ("Community Engagement Faculty"). Filter mixes instruments with programs/age groups. "Learn More" repeated. Heading levels H3/H4 inverted semantics. URL /about/faculty-staff/ vs title "Faculty" vs staff-faculty vs /staff/ and /role/teacher/ = overlapping.
- Recommend: KEEP as the single Faculty directory (/faculty/), redirect /role/teacher/ and /about/faculty-staff/. Template: T-Directory with server-rendered full list, filters by instrument/program/age, T-Profile cards.

## 6. /about/staff/
- Purpose: administrative staff directory with full bios. Public, press, funders.
- Blocks: H1 Staff; H2 Leadership: Ian Saunders (CEO; email isaunders@; DMA Maryland, MM/BM Penn State; 4-paragraph bio: Project STEP, Longy, Equity Arc, Sphinx LEAD, double bass), Charles Bent (Interim CFO, MA Sotheby's, BA Hamilton), Cori Bodley, Zachary Sheets (Chief Advancement Officer per /contact-us/), one empty H3; H2 Staff: 14 people (Michelle Bozzi, Elizabeth Cai, Rachel Chao, Jordan Chrispin, June Chung, Julia Fan, Jared Field, Saralyn Klepaczyk, Rena Marthaler, Taylor Hope Rogers, Sahomi Santana, Hannah Elizabeth Tobias, Julia Williams, Kenneth Wilson) each with title, email, degrees, bio. ~20 KB.
- Problems: wall of text (all bios inline, no collapse); 17 images but only 1 has alt (Ian Saunders); empty H3 in Leadership; dated references (2018, 2022-2027 appear in bios); names/titles differ between pages (Taylor Rogers vs Taylor Hope Rogers; "Youth Development Manager" on YEP page); Charles Bent "Interim CFO" may be stale; direct emails exposed (spam). Overlaps /about/faculty-staff/, /staff/, /staff-faculty/, /staff__ profile pages.
- Recommend: KEEP, restructure: grid of cards (photo, name, title) linking to a T-Profile page or modal; only leaders get a long bio. Template: T-Directory + T-Profile.

## 7. /about/youth-employment-program/
- Purpose: describes and recruits for paid youth jobs. Teens 14+ and parents.
- Blocks: H1; H2 Come work at CMCB!; H3 Program Information (ages 14+, 5-25 hrs/week, flexible, 3 departments: Advancement, Programs, Finance & Operations; on-site/hybrid/remote; $18.20/hour); H3 Why Apply?; H3 Apply Today! (cmcb.isolvedhire.com; resume required, cover letter optional addressed to Taylor Rogers; contact trogers@cmcb.org); H3 Program History (SummerARTS/SummerMUSIC counselors; 20-30 youth per year at "$18/hour"; 2019 Sphinx pilot with Lecolion Washington; 2022-23 NEA lead grantee, Mayor's Office of Arts and Culture + 6 nonprofits; SuccessLink, EdVestors Bloomberg Arts Internship); news strip.
- Problems: wage conflict $18.20 vs $18 in the same page; ED named is Lecolion Washington (former). No application deadline/open-closed status. Relationship to /our-town/ (same NEA program) unexplained. "Taylor Rogers" vs "Taylor Hope Rogers". Placed under About, not under Programs/Youth.
- Recommend: KEEP, move to Programs > Youth Employment; merge /our-town/ in as "Our Town cohort stories". Template: T-Info with facts block (age, hours, pay) and apply CTA.

## 8. /contact-us/
- Purpose: contact info, hours, form. Everyone.
- Blocks: banner image; H1; intro (lessons link to /community-music-school, student services 617-482-7494 x54; registration@cmcb.org; press: Chief Advancement Officer Zach Sheets sheets@cmcb.org x33); newsletter link; H2 Address and Hours (34 Warren Ave / 537 Tremont St (elevator), Boston MA 02116; EIN 04-2437973; phone 617-482-7494; fax 617-482-6267; hours Sun closed, Mon-Fri 10-8, Sat 9-5:30); H2 Contact Form (hidden honeypot "LinkedIn"; Name first/last*, Email*, Reason for Contact* dropdown [Registration Question, Music Therapy, Donation Question/Comment, Media Request, Interested in joining Board/Corporation, Interested in volunteering, Interested in school or community partnerships, Interested in sponsorship, General Comment], Message*, CAPTCHA, Submit); Back Bay Station (Orange Line) note.
- Problems: Gravity Forms; honeypot label "LinkedIn" leaks as visible text; "Sheets" vs "Zachary" naming; EIN and fax in the main block; no map; hours not marked up; mixes 34 Warren and 537 Tremont addresses with no explanation; sent to a Thank-You page rather than inline.
- Recommend: KEEP. Template: T-Form with address/hours side card and embedded map; route by reason.

## 9. /contact-us/thank-you-contact/
- Purpose: form confirmation. Form submitters.
- Blocks: H1 Thank You; message ("Thank you contacting us! Your messages has been forwarded"); mailing-list link; Twitter/Instagram/Facebook links; upcoming events link.
- Problems: typos ("Thank you contacting", "Your messages has"); Twitter naming (now X); "here" links; should not be indexable.
- Recommend: RETIRE as a page: replace with inline confirmation on /contact-us/ (or keep as noindex T-Confirmation).

## 10. /employee-resources/cmcb-faculty/
- Purpose: internal faculty handbook/portal. Current faculty.
- Blocks: banner; H1 Faculty; table of contents; H2 All about ASAP (last updated September 2026; attendance in ASAP by Vanco, Raw Hours; logins admin.asapconnected.com, org ID 5521); H2 General Resources (H3 Events, Handbooks, Faculty Travel Time & Expense Policy); H2 Faculty Professional Development; H2 CMS-Specific (H3 Faculty Absence/Makeup/Substitute Procedure; Teaching and Classroom Materials; Instrument Rentals and Repairs); news strip (irrelevant for staff).
- Problems: INTERNAL content on the public site, including org ID 5521 and tool links; title "Faculty" duplicates the public faculty directory title; H1 appears twice; news strip is noise; dated "2025/2026" notes need ownership; many links are to docs (not shown).
- Recommend: MOVE behind login or to an intranet (noindex); name "Faculty Resources". Template: T-Intranet. Keep out of public nav.

## 11. /employee-resources/cmcb-faculty/website-feedback-form/
- Purpose: faculty request bio/photo edits and send news. Faculty.
- Blocks: H1; Name* (first, last); Email*; Pronouns; Department/Instrument; Feedback* checkboxes (Suggestion, Concern, Website Edit, Other); Feedback* text (bio paste instructions); Upload headshot (max 256 MB); Something to Share? (appearances, videos, albums); Submit.
- Problems: two fields both labelled "Feedback *"; checkbox group marked required but should be radio/select; 256 MB limit for a headshot; public form with file upload (spam risk); internal tool on public URL.
- Recommend: KEEP as internal tool; move to intranet; template T-Form (labelled once, radio for type, 5 MB image limit).

## 12. /employee-resources/cmcb-staff-resources/ (title "Staff")
- Purpose: staff finance/operations procedures. Staff.
- Blocks: banner; H1 Staff; H2 Finance & Operations Processes (Last Update: December 2025): Expense tracking (receipts to jchrispin@cmcb.org with 4 data points), Expense Reimbursement via Ramp (setup contact Meghan Jasani, 4 submission routes incl. text 447-267, email reimbursements@ramp.com, required fields Merchant/Amount/Date/Memo/QuickBooks Category/Class; ACH in 3-5 days), Office Supply Order (supply closet 34 Warren, printer 23A, Staples link, weekly orders); links Expense Reimbursement Instructions, Office Supply Order; H2 Technology Guides (in progress!): Allen Hall Tech Videos, Allen Hall Tech Guide.
- Problems: internal and public; title "Staff" same as the public /about/staff/; Meghan Jasani not on the staff list; "in progress!" public placeholder; "Last Update December 2025" now almost a year old; personal emails exposed.
- Recommend: MOVE to intranet (T-Intranet), tidy into accordion steps; retitle "Staff Resources".

## 13. /equity-and-inclusion-at-cmcb/
- Purpose: DEI statement and commitments. Funders, community.
- Blocks: banner; H1 + repeated H2 same title; Land Acknowledgement (Massachusett, Nipmuc, Mashpee Wampanoag); Values Statement (est. 1910); H2 "We commit to:" 10 bullets; note on Feb 5, 2020 first Community Conversation (Lecolion Washington); link to Videos.
- Problems: STALE: latest dated event is Feb 2020; ED named is the former ED; duplicate heading (H1+H2); no progress/outcomes (the /videos/ page has stats: 150% board, 400% staff leadership...); "Our commitments" are not measurable; this URL is at root while related pages are under /about/.
- Recommend: KEEP, move to /about/equity-and-inclusion/, merge in the DEI stats and Community Conversations. Template: T-Info with commitments list/accordion.

## 14. /our-town/
- Purpose: report on the NEA-funded Our Town Youth Arts Leadership Initiative. Funders, youth, partners.
- Blocks: banner; H1 Our Town; H2 Youth Arts Leadership Initiative; H2 About the Program (Valuing All Voices campaign; over $150,000; 15 young arts leaders from CMCB, Center for Teen Empowerment (CTE), Boston Chinatown Neighborhood Center (BCNC); fall training then placements); H2 Ongoing Projects (BCNC interns at Pao Arts Center; exhibits "Call and Response: Illustrations During Uncertain Times" curated by Rachel Liang, Christina Yang, Steven Zhu; "Workers Statues in Chinatown" Wen-ti Tsen; Teen Empowerment conversation); H2 Meet Our Youth Arts Leaders: 8 profiles (Bibiana, JeanCaleb, Kyle, Annie, Ashlee, Kenny, Ramsey) with Q&A "What excites you..." + "About" bio; news strip.
- Problems: STALE/undated: "this year", "this month's cohort meeting", "April shows", "rising senior"; program is 2022-23 per YEP page. Long text, no dates. 8 images, alt empty. Contains minors' names and personal details (age, town: JeanCaleb 17, Mattapan) with no visible consent note. Overlaps /about/youth-employment-program/.
- Recommend: MERGE into Youth Employment as an archived case study "Our Town 2022-23" (T-Story with T-Profile cards); add dates; review for minors' privacy.

## 15. /privacy-policy/
- Purpose: legal text. Everyone.
- Blocks: H2 Privacy Policy; H3 Introduction; Information (donation page, newsletter, web forms); Cookies; Third Party Systems; Third Party Websites; Additional information.
- Problems: no effective date or "last updated"; first heading is H2 (no H1); text only; third-party list may be outdated.
- Recommend: KEEP; add date, H1, link in footer. Template: T-Legal.

## 16. /research-and-findings/
- Purpose: showcases evaluation reports. Funders, researchers.
- Blocks: banner; H1; H3 Student Pathways at CMCB (Creative Inquiry Labs, Tavis N. Linsin PhD; report co-authored; Read more); H3 Many Paths to a Life of Music (WolfBrown: Emma Terrell M.Ed., Dr. Dennie Palmer Wolf; student self-evaluation survey, strategic plan 5 years; Read more); news strip.
- Problems: no dates on reports or years; "Read more" labels twice (should name the report/PDF); no key numbers pulled out; images no alt; "Tavis Linsin" vs "Linsin" spelling (Tavis N. Linsin vs Tavis Linsin).
- Recommend: KEEP, move under About > Impact; T-Story card list with date, authors, PDF download and 3 key findings.

## 17. /role/teacher/
- Purpose: WordPress taxonomy archive (role = teacher); no real use.
- Blocks: title "teacher Archives"; H3 Archive; text "work in progress".
- Problems: near-empty, placeholder, leaked CMS taxonomy; indexable.
- Recommend: RETIRE; 301 to /faculty/.

## 18. /staff/
- Purpose: WordPress archive for the staff post type.
- Blocks: title "Staff Archive"; H3 Archive; "work in progress".
- Problems: near-empty placeholder (88 bytes); collides with /about/staff/ and /staff-faculty/.
- Recommend: RETIRE; 301 to /about/staff/ (new leadership hub).

## 19. /staff-faculty/ (title "Leadership")
- Purpose: hub for Leadership pages. Visitors.
- Blocks: banner; H1 Leadership; H2 CMCB Leadership (mission sentence, "Over 4,000 students participate every week"); H2 Board & Corporation Members (link + button); H2 Staff Bios and Headshots (link + button "Staff"); H2 Faculty Member Bios and Headshots (link + button "Faculty").
- Problems: STAT CONFLICT 4,000 vs 2,500 on /about/. URL is /staff-faculty/ but title Leadership (label confusion); "Click here" copy; four sections all repeating link and button; no content of its own.
- Recommend: MERGE into the new /about/leadership/ landing (tabs: Board, Staff, Faculty). T-Hub, then redirect.

## 20. /staff/anthony-douglass/ (listed as staff__anthony-douglass)
- Purpose: faculty profile. Families, partners.
- Blocks: breadcrumb Home / Faculty / Anthony Douglass; H2 Community Engagement Faculty; H3 name; photo; bio (elementary music teacher, MM Boston Conservatory, MFA CalArts African drumming and dance, BM Berklee; 20+ years across LA, Oakland, Somerville, Boston public schools; taught CalArts, Cal State Long Beach); Education list.
- Problems: degree conflict: bio says MM Boston Conservatory, MFA CalArts, BM Berklee, but Education list says M.M. CalArts and B.F.A. Berklee. "has been been" typo. Under /staff/ though he is faculty. Photo alt empty. No instrument, no contact/book CTA.
- Recommend: KEEP as /faculty/anthony-douglass/ using T-Profile (photo, role, instruments, programs, bio, education, CTA).

## 21. /staff/john-ray/
- Purpose: faculty profile (Community Engagement Faculty, flute).
- Blocks: breadcrumb; H2 Community Engagement Faculty; H3 John Ray; photo; 3 bio paragraphs (flutist, Hartt BM, Longy MM, DuBois Orchestra, El Sistema Somerville, Margarita Muniz Academy, Berklee City Music fellowship, hobbies); Education (MM Longy, BM Hartt).
- Problems: bio is dated ("his reputation is growing", "excited to be added to the roster"); photo alt empty; no CTA; unclear if still on faculty (not in the 12 cards shown).
- Recommend: KEEP if current, as /faculty/john-ray/ T-Profile; otherwise retire. Confirm with CMCB.

## 22. /videos/
- Purpose: video gallery and event recaps. Community, funders.
- Blocks: H1; intro; ~10 items, each text only (embeds not in text): PYD/TRC songwriting workshop April break (Mark Perez, Carlos Herrand Pou); Russell School Multicultural Night March 2023; Yo-Yo Ma visit June 2022; "The Epic of Sunjata" at Allen Hall (Rubenite Grandoit); Community Conversation "Listening In" youth mental health (Rachel Chao, Chris Perry); Rasa String Quartet; Stephanie McKay; Dunamis talk (Jasmine Garcia); "Leaders of Color and Nonprofit Boards" talk (Lecolion Washington, Martin Thomson, Brenda Ross: 150% board BIPOC, 400% staff leadership, 140% staff, 100% faculty); link to YouTube channel.
- Problems: no video titles (no headings), no dates on most, newest is 2023; video embeds aren't in the text so may be iframes without titles/captions/transcripts; stats about BCNC etc. are buried; names ex-leaders. PYD and TRC acronyms unexplained.
- Recommend: KEEP, restructure into a gallery with titles, dates, categories (Concerts, Community Conversations, Partnerships), transcripts, and relocate DEI stats to the equity page. Template: T-Gallery/Video.

## Reusable content types
1. Person profile (photo, name, title, email, degrees, bio) used for staff, faculty, leaders.
2. Directory card + filters (faculty).
3. Name roster (board/corporation, with role label).
4. Stat/fact block (students per week, $ wage, age, hours, % growth).
5. Program card (title, one-line description, ages, CTA).
6. News/story card ("Latest Sounds", "Read the Story").
7. Pull quote/testimonial (Lecolion Washington; youth Q&A).
8. Youth Q&A profile (What excites you / About).
9. Report/research card (author, org, summary, Read more).
10. Video/event recap card.
11. Form (contact, feedback) with routing dropdown.
12. Policy/statement text (privacy, accessibility, land acknowledgement, EEO).
13. Procedure step list/accordion (staff and faculty resources).
14. Contact block (address, hours, phone, EIN).
15. Timeline (history, program history).
16. CTA button/banner (Register for Classes, Apply, Sign up).

## Top 10 problems across the group
1. Conflicting facts: students per week 2,500 (/about/) vs 4,000 (/staff-faculty/); youth wage $18 vs $18.20 on one page; degrees conflict on the Anthony Douglass profile. Needs one source of truth.
2. Stale leadership references: former ED Lecolion Washington as current in About quote, YEP, Equity and Videos; the Employment page still advertises a CEO search while the Staff page lists a CEO.
3. Internal staff/faculty resources (with org ID 5521, personal emails, finance steps) sit on the public site with titles identical to public pages ("Faculty", "Staff"); need an intranet and noindex.
4. Overlapping/placeholder URLs for people: /about/staff/, /about/faculty-staff/, /staff/, /staff-faculty/, /role/teacher/, /staff/{name}/ (faculty living under /staff/); two near-empty "work in progress" archives; need one structure and redirects.
5. Faculty directory is JS-loaded: only 12 of the roster visible; filters mix instruments with programs/ages; card subtitles inconsistent.
6. Accessibility: nearly all images lack alt (only 2 headshots have it), including the accessibility page's critical map; multiple H1s on Accessibility; "Click here"/"Read more"/"Learn More" link labels; undeclared fields in forms; this on a page promising WCAG 2.1 AA.
7. Walls of text with no dates: /about/staff/ (20 KB, bios inline), /our-town/ (relative dates "this year/this month"), Youth pages, Videos with no titles or dates, research without dates.
8. "Latest Sounds" news strip pasted onto unrelated pages (board, research, our-town, youth, about, faculty intranet) with undated cards and no alt.
9. Duplicated or confusing structure: /our-town/ vs YEP vs NEA program; /equity-and-inclusion-at-cmcb/ at root and duplicates About; /staff-faculty/ titled "Leadership"; Board page lacks dagger key and date; Videos holds the DEI stats.
10. Forms and conversion gaps: Contact form leaks honeypot "LinkedIn" label, thank-you page has typos and should be inline; website-feedback form has duplicate "Feedback *" labels and 256 MB upload; no clear careers/openings content; minors' names and details published on /our-town/ without a visible consent note.
