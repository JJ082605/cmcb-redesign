# Inventory C: giving, fundraisers, campaigns, volunteer, awards, signup (20 pages)
Source: /tmp/claude-1000/s/884558120095/scratchpad/cmcb/groups/c/*.txt. Date of audit: 2026-12-10. Giving-level figures come only from /support-cmcb/giving-societies/ (no donor-level amounts on /donate/).

## Per-page entries

### 1. /donate/  (donate.txt)
- Purpose/audience: main donation hub; prospective individual donors.
- Blocks: H1 "Support CMCB Today"; hero image; H2 "Will You Support Our Students?" (claims 2,000+ BPS students/week); five method cards (H3): Online (Donate Online), Monthly/Recurring (Donate Monthly), In-Kind (Donate In-Kind), Mail a Check (34 Warren Ave, Boston MA 02116), Stock/Wire (call 617-482-7494); 501(c)3 + EIN 04-2437973 tax line; funder list (Mass Cultural Council, NEA, Cummings, Hearst, Lynch, Liberty Mutual, Yawkey Foundations). No embedded form on page; "Donate Online" is a link-out. No suggested amounts, no one-time vs monthly choice inline.
- Problems: no giving levels/impact amounts; 5 equal-weight methods bury the primary ask; overlaps /support-cmcb/ (also describes ways to give), /support-cmcb/donate-monthly/, /in-kind-donations/; funder name drop duplicates /support-cmcb/support-from-foundations/; images are decorative with generic alt.
- Recommendation: KEEP as THE giving page; rebuild (donation template: embedded form with one-time/monthly toggle, amounts + impact, "other ways to give" accordion for check/stock/in-kind/DAF/matching).

### 2. /support-cmcb/  (support-cmcb.txt)
- Purpose/audience: giving landing page; donors browsing "ways to support".
- Blocks: H1 Support CMCB; paragraph linking Annual Fund, corporate matching, event sponsorships, memorial contributions, instrument donation, estate planning; H2 "other giving opportunities": Development Office, 617-482-7494, development@cmcb.org, EIN.
- Problems: near-duplicate of /donate/ in purpose; text-only; "Annual Fund" link target is unclear (likely /donate/); sponsorship/memorial/matching links may be dead or thin; no CTA button.
- Rec: MERGE into /donate/ (301 redirect). Move contact + matching/memorial/sponsorship text into "other ways to give" section. Keep URL /support-cmcb/ as parent nav label only.

### 3. /support-cmcb/donate-monthly/  (support-cmcb__donate-monthly.txt)
- Purpose/audience: recurring donor conversion.
- Blocks: H1 "Fund our students & the arts"; pitch paragraph; H2 "Donation Form" with a decorative image only (form is an embed not captured in text; assumed external widget).
- Problems: form not visible in extract (verify embed works); same ecosystem sentence copied from /donate/; no amounts or impact examples; no monthly-donor benefits named.
- Rec: MERGE into /donate/ as default monthly toggle; redirect /support-cmcb/donate-monthly/ to /donate/?freq=monthly. Keep as campaign landing (short template) only if used in email campaigns.

### 4. /support-cmcb/giving-societies/  (support-cmcb__giving-societies.txt)
- Purpose/audience: recognition program for major/annual donors.
- Blocks: H1 Giving Societies; intro; four levels: Rutland Society $10,000+; Settlement Society $5,000-$9,999; Warren Avenue Society $2,500-$4,999; Lapin Club $1,000-$2,499 (each with history blurb + image); second H1 "LEGACY AND INNOVATION SOCIETY" (planned gift or $50,000+ lifetime; contact Zach Sheets, sheets@cmcb.org, 617-482-7494; link to Planned Giving); H2 "Thank you to our members!" (benefits: annual report recognition, events; link to full benefits list); H2 "Would you like to join us?" with development@cmcb.org, 617-482-7494.
- Problems: no donate CTA/button, join path is email only; two H1s; Legacy text duplicated almost verbatim on /support-cmcb/legacy-and-innovation-society/ and defines society differently ($50,000 lifetime appears here only); level names are history-heavy with no benefits table on page ("full list" link); naming inconsistent (Society vs Club); no society for under $1,000; staff title inconsistent: "Senior Director of Major & Institutional Gifts" here vs "Manager of Institutional Giving" on foundations page; phone 617-482-7494 vs 617-782-7494 elsewhere.
- Rec: KEEP, rework (template: program/tier page with benefits comparison table, join via giving form with society auto-select). Fold Legacy summary into a link only.

### 5. /support-cmcb/legacy-and-innovation-society/  (support-cmcb__legacy-and-innovation-society.txt)
- Purpose/audience: planned-giving prospects and existing bequest donors.
- Blocks: H2 society intro; hero image; five FAQ H3s (how to leave legacy gift, bequest how-to, paperwork/one-page form, learn more -> Zach Sheets, already included -> notify); H4 "Make A Donation Today!" Donate button.
- Problems: page title is "Planned Giving at CMCB" but heading is society name (mismatch); the "one-page form" is mentioned but no link/form on page; $50,000 lifetime criterion missing (differs from giving-societies page); no legal bequest language/EIN/tax ID; last CTA is a generic Donate (wrong for planned giving).
- Rec: KEEP as the Planned Giving page; rename /planned-giving/ with redirect; template: FAQ/long-form with downloadable intent form and sample bequest language.

### 6. /support-cmcb/support-from-foundations/  (support-cmcb__support-from-foundations.txt)
- Purpose/audience: acknowledge institutional funders; foundation prospects.
- Blocks: H1; NEFA/New England Arts Resilience Fund/Mellon/NEA CARES Act credit; Mass Cultural Facilities Fund credit; 3 logos; H2 Companies and Corporate Foundations with 5 logos; contact Zach Sheets, 617-782-7494 ext. 33 (title "Manager of Institutional Giving").
- Problems: pandemic-era (CARES Act) credits likely stale; logos have no alt text so funder names are invisible to search/screen readers; phone number differs (617-782 vs 617-482); title differs from other pages; overlaps /donate/ funder sentence and /fy22-donor-listing/.
- Rec: MERGE into a single "Our Funders and Partners" section (on /about/ or /donate/ footer); 301 redirect. Keep required legal acknowledgments as text with alt-tagged logos; review whether CARES credit is still required.

### 7. /support-cmcb/gift-certificates/  (support-cmcb__gift-certificates.txt)
- Purpose/audience: people buying lessons as gifts.
- Blocks: image; one paragraph; Gravity Form: Name (first/last), Email*, Phone*, CAPTCHA, Submit.
- Problems: no price, no what-it-covers, no turnaround; page is not linked from /donate/ (sales, not a gift - belongs with registration); no confirmation message captured; heading missing (no H1).
- Rec: KEEP but MOVE under Programs/Register (/register/gift-certificates/); template: simple form page with H1 and FAQ; add price/validity.

### 8. /support-cmcb/annual-report/  (support-cmcb__annual-report.txt)
- Purpose/audience: transparency; donors, funders.
- Blocks: H1 Annual Report; FY2026 (H1-level label), then H2 FY2025, FY2024, FY2023, FY2022, FY2021, FY2020; each one cover image with alt text (7 reports).
- Problems: inconsistent heading level for FY2026; alt text says "Annual Report 2024" vs "FY2025" style; no link text/file type/size visible; FY2026 listed on 2026-12-10 although the fiscal year ended 6/30/2026 (confirm it is final, not draft); overlaps /fy22-donor-listing/ (FY22 list lives separately, no other years).
- Rec: KEEP as the report archive (template: document archive/cards, newest first, PDF + accessible HTML summary). Put FY22 donor list inside this archive.

### 9. /fy22-donor-listing/  (fy22-donor-listing.txt)
- Purpose/audience: public donor recognition for FY2022.
- Blocks: H1; "current as of July 11, 2022"; 11 level bands ($100,000+ down to $50-$99) with about 370 donor/organization names in plain text; footnote "*includes in-kind"; no FY later lists.
- Problems: stale (FY2022, over 4 years old); names of individuals published in perpetuity without current consent check; no later FY lists so it is an orphan; bands ($2500 - $4,999) formatting inconsistent; overlaps annual report PDF.
- Rec: ARCHIVE: move to annual-report archive (FY22 report PDF), noindex or redirect to /support-cmcb/annual-report/. Template: none (document). Privacy review before keeping any individual names live.

### 10. /in-kind-donations/  (in-kind-donations.txt)
- Purpose/audience: instrument and goods donors.
- Blocks: H1; accepted instrument list (7 categories: brass, digital keyboards/stands, guitars, percussion, strings, ukuleles, woodwinds); exclusion (needs significant repair); grand pianos notice tied to "Nubian Square campus"; How to Donate; tax rules ($5,000+ needs qualified appraisal + IRS Form 8283; under $5,000 contact via form); Other Goods and Services; H2 "Make an In-Kind Donation Today" form: Item Name*, Item Description*, needs repair? (checkbox Yes/No/Unsure), repair details, file upload (jpg/png/pdf, 5 files, 512 MB), Estimated Value*, wants tax receipt* (free text), Name* (first/last), Email*, Phone*, Address (with country list), Annual Report Listing* (free text), Submit.
- Problems: Nubian Square campus / grand pianos is time-sensitive (campus "by 2026" per Valuing All Voices) and may be stale or open; "scroll to the bottom" wording; "tax receipt" should be a yes/no control, not text; Annual Report Listing required even for people wanting anonymity; the "100% tax deductible at the value" wording is legally risky, needs review; overlap with /donate/ In-Kind card.
- Rec: KEEP; template: form page. Simplify form (conditional fields: appraisal only if value >= $5,000; piano branch), fix required fields, link from /donate/ "Other ways to give".

### 11. /valuing-all-voices-campaign/  (valuing-all-voices-campaign.txt)
- Purpose/audience: capital campaign case for major donors/foundations.
- Blocks: image; H1; H3 "A new century of music education"; history (immigrant families, 1950s music therapy, 1970s busing); five investments (new/expanded programs, Educational Framework, Student Pathways, Youth employment, purchase/renovate facility with second HQ by 2026); goal: raise $20 million by 2025; "already raised over $17 million"; CTAs Contact Us, Donate Today; PDF "CMCB_Case for Support_V2C" Download; H4 "Add Your Voice Today" Donate.
- Problems: STALE: goal deadline "by 2025" has passed (today Dec 2026), "second headquarters by 2026" - outcome not stated; $17M is undated; no progress meter, no outcomes or closing results; Donate CTA appears twice; "Contact Us" has no target in text; PDF filename "V2C" is a draft version name; overlaps /in-kind-donations/ (Nubian Square) and annual reports.
- Rec: KEEP only after rewrite (campaign template: goal, raised-to-date as dated stat, stories, case PDF, form to contact major gifts). If campaign closed, convert to "Campaign results" and archive the ask.

### 12. /23-24-performathon-student-fundraiser-details/  (23-24-performathon-student-fundraiser-details.txt)
- Purpose/audience: students/families fundraising for Performathon 2024.
- Blocks: H1; breadcrumb; H2 FAQs (create page via GiveButter - 5 steps; support a student; give directly; questions: performathon@cmcb.org); second H2 event description: Feb 1-3, 2024; reward (wristband, merch drawing, "pie Lecolion" for top fundraiser and top donor count); goal $10,000; development@cmcb.org (different contact).
- Problems: STALE: event Feb 2024, nearly 3 years ago; goal $10,000 only; second email contact differs from first; FAQ steps duplicated on /performathon-fundraising/; "Sign up here" link target unclear; two different H2s with same title.
- Rec: ARCHIVE (noindex or fold into Performathon past-events). MERGE the evergreen FAQ into a single /performathon/ page. Redirect to the new Performathon page.

### 13. /performathon-fundraising/  (performathon-fundraising.txt)
- Purpose/audience: students/families; undated year ("this year").
- Blocks: H1; reward (drawstring bag, merch drawing, top fundraisers); H2 Creating a Fundraising Page (same 5 GiveButter steps); H2 Supporting Student Fundraisers; H2 Making a Gift Directly (Performathon/YCF campaign); H2 Additional Questions (performathon@cmcb.org).
- Problems: no year or dates ("this year"); mentions "Performathon & YCF" with no explanation of YCF; steps are duplicated from /23-24-.../ and differ (wristband vs drawstring bag); no goal or deadline; GiveButter embed is a link-out.
- Rec: MERGE into one evergreen /performathon/ hub (event details, how to perform, how to fundraise, give). Use one dated "current year" block that staff update.

### 14. /performathon-student-participation/  (performathon-student-participation.txt)
- Purpose/audience: performing students and families.
- Blocks: H1; sign-up intro; Step-by-step (5 steps); Accompaniment (4 days, 3 named faculty accompanists; Saturday workshops 2-3 PM Allen Hall); Deadlines: sign-up Tue Jan 24, confirmation Sat Jan 28.
- Problems: STALE: Performathon 2023 (Jan 24 / 28 / Feb 1-4 dates, a Tuesday in 2023); no sign-up form shown (link text "sign-up sheet" only); fundraising cross-reference "see the Fundraising section" points to another page; no year displayed.
- Rec: MERGE into /performathon/ hub as the "How to perform" section; keep as evergreen with dates in a single callout; template: event page with dated callout.

### 15. /marilla-macdill-award/  (marilla-macdill-award.txt)
- Purpose/audience: faculty recognition history; donors of the MacDill fund, staff, press.
- Blocks: H1; H3 about the Prize for Teaching Excellence and Community Service (named for board member, fund established by daughter Jean MacDill Dougherty; Richard Dougherty board president 1996-2000, Treasurer); biography; H2 Past recipients: roughly 35 year headings from 2021 back to 1991, about 45 named recipients; "not presented" for 1993, 2003, 2006, 2008-09, 2015, 2018-20.
- Problems: latest year 2021 (5 years stale; unclear whether the award is still given); inconsistent heading structure (names in H3, years in H3); no nomination info, no amount; mismatch: "cash prize" vs "annual stipends"; no Donate link though funded by a named fund.
- Rec: KEEP as history page under About > Awards (template: profile/timeline). Add status (active/paused), nomination or fund note.

### 16. /john-kleshinski-luncheon-2021/  (john-kleshinski-luncheon-2021.txt)
- Purpose: unknown (title only: past luncheon event from 2021).
- Blocks: none. EMPTY PAGE (title only).
- Problems: empty, past event (2021), no content, no heading; likely orphan; John Kleshinski not explained anywhere in this group.
- Rec: RETIRE with 410/301 to /donate/ or /about/history/ (after checking inbound links and whether a named fund exists).

### 17. /12574-2/  (12574-2.txt)
- Purpose: appears to be an unfinished template / test page (placeholder text).
- Blocks: H2 "Interested in bringing music to your school? Become A CMCB Partner"; H3 "Community Music Center of Boston"; "Quote goes here Persons name"; H3 Support CMCB; 12 flip-card pairs of "Front Title Here / Front Content Here / Back Title Here / Back Content Here"; images without alt.
- Problems: lorem-style placeholders live on production site; numeric URL; no real content; title has no page name ("- Community Music Center of Boston"); could be indexed.
- Rec: RETIRE immediately (delete; 301 to /schools/ or /donate/ if inbound links exist). Reuse the "flip card" idea only if designed properly.

### 18. /volunteer-opportunities/  (volunteer-opportunities.txt)
- Purpose/audience: prospective adult volunteers (not student interns).
- Blocks: H1; H2 "Become A CMCB Volunteer"; welcome copy; 2 testimonials (Leslie, Allyson); mission blurb; disclaimer: no unpaid internships; contact Taylor Rogers trogers@cmcb.org; Volunteer Form (Name*, Email*, Reasons*, About you, Age range* (4 checkboxes), Eligibility check* (3 checkboxes), Schedule/time commitment*, Opportunities* (7 types + Other with free text), Languages, Questions, hidden message "Youth Employment Program" shown conditionally (duplicated twice), Submit.
- Problems: no phone or date/time info; no current needs listed; form is long (10+ fields) and has unclear eligibility logic; duplicated conditional message block twice; age and eligibility questions overlap; the message names "Taylor Rogers" as Youth Development Manager but the earlier line gives no title; checkbox used where radio is appropriate (age); questions about the contact development@cmcb.org vs trogers@; no Spanish/Mandarin version although translation volunteers requested; no confirmation page in group.
- Rec: KEEP; template: form page with testimonial sidebar. Shorten form (radio for age, show eligibility branch only if student), put current opportunities as cards, add "Youth Employment Program" link.

### 19. /sign-up-for-updates/  (sign-up-for-updates.txt)
- Purpose/audience: newsletter capture; anyone.
- Blocks: H1; one sentence "Get the latest on events, news, and class registration." No form fields captured (form is likely an external embed e.g. Mailchimp/Constant Contact; check).
- Problems: looks empty in extract: no fields visible, so possibly broken/unrendered embed; no frequency, privacy note, or interest choices.
- Rec: KEEP as a modal/footer component plus a fallback page; template: simple form page with preference choices (events, classes, giving). Verify the embed.

### 20. /sign-up-for-updates/thank-you-signup/  (sign-up-for-updates__thank-you-signup.txt)
- Purpose/audience: confirmation after newsletter signup.
- Blocks: H1 Thank You; sentence + links to Twitter, Instagram, Facebook; upcoming events link; contact line.
- Problems: "Twitter" (now X); "Check out our upcoming events here" has generic link text; grammar ("interest for signing up"); no next-step to donate or register; should be noindex.
- Rec: KEEP as confirmation state (noindex); fold into the form's inline success message; update social links.

## Proposed simplified giving structure
Collapse 20 pages into 8 destinations:
1. /donate/ (hub): single embedded form (one-time/monthly toggle, amounts with impact, dedication/memorial, matching gift lookup, DAF/stock/check/wire accordion, in-kind link, contact). Absorbs /support-cmcb/, /support-cmcb/donate-monthly/ (and a short funders strip from /support-from-foundations/).
2. /donate/giving-societies/ (tiers + benefits table + join), with Legacy and Innovation as a card linking to:
3. /donate/planned-giving/ (from legacy page).
4. /donate/in-kind/ (simplified form).
5. /campaign/ (Valuing All Voices; rewritten as results or active campaign).
6. /performathon/ (one evergreen event hub: perform, fundraise, give; dated current-year callout). Absorbs the three Performathon pages; 2023 and 2024 versions archived.
7. /about/reports/ (annual reports archive including FY22 donor listing) and /about/awards/marilla-macdill/ (history).
8. /get-involved/volunteer/ and the newsletter signup as a footer component plus thank-you state; gift certificates move to /register/.
Retire: /12574-2/, /john-kleshinski-luncheon-2021/. Redirect map required for every retired/merged URL.

## Top 10 problems
1. Two overlapping giving hubs (/donate/ and /support-cmcb/) plus a separate /donate-monthly/, with no embedded form or amounts on /donate/: weak primary ask.
2. Valuing All Voices campaign is stale: "$20 million by 2025" deadline passed, "$17 million raised" undated, second HQ "by 2026" status unknown.
3. Performathon content split across 3 pages with duplicated GiveButter instructions, inconsistent rewards, undated "this year", and 2023/2024 dates still live.
4. Empty/placeholder pages live: /12574-2/ (12 "Front Title Here" cards, "Quote goes here") and /john-kleshinski-luncheon-2021/ (title only).
5. FY22 donor listing (about 370 named donors, as of July 2022) is stale and orphaned, with privacy/consent risk; other years not published.
6. Contact inconsistency: phone 617-482-7494 vs 617-782-7494 ext. 33; Zach Sheets titled "Senior Director of Major & Institutional Gifts" vs "Manager of Institutional Giving"; development@ vs performathon@ vs sheets@ emails.
7. Giving Societies and Legacy pages duplicate each other and define the Legacy society differently ($50,000 lifetime vs bequests only); no join form or Donate CTA; planned-giving form referenced but not linked.
8. Foundation/funder page is pandemic-era (CARES Act credits), logos lack alt text, and funders are listed in 3 places (/donate/, foundations, donor list).
9. Marilla MacDill award page last updated 2021 (status unknown), plus time-sensitive in-kind page (Nubian Square grand pianos) and annual report FY2026 listed possibly before final.
10. Forms are weak: volunteer form is long with duplicated conditional text and checkbox misuse; in-kind form uses free text for yes/no and forces Annual Report name; gift certificate form has no price/H1; newsletter page shows no form (verify embed), thank-you uses "Twitter" and a generic link.
