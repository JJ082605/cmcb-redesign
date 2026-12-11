# CMCB inventory, group B (63 pages)

Source: /tmp/claude-1000/s/884558120095/scratchpad/cmcb/groups/b/*.txt. Base URL https://cmcb.org. Review date 2026-12-10.
Templates proposed: T-PROGRAM (program detail), T-HUB (landing/overview), T-LISTING (filterable program index), T-ARTICLE (long-form info), T-POLICY (tuition/aid facts), T-FORM-HELP (how-to), T-DOWNLOADS (resource list).

Shared facts for the program pages (from the pages themselves): every program page has breadcrumb "Home > Programs > X", two images, a headline block with day/time/location/instructor, a description, "What to Expect" (templated copy), contact line to registration@cmcb.org, and a "Learn more about tuition ... clicking here" link. None show visible taxonomy tags (department, instrument, program category) even though the archive URLs exist.

---------------------------------------------------------------------
## A. Hubs, info and policy pages (10)

### /programs/ (programs.txt)
- Purpose: top-level "Programs" landing; for all visitors.
- Blocks: image, H1 "Programs", breadcrumb "Home Programs". Nothing else.
- Problems: effectively empty (listing probably JS-rendered or broken). Real listing lives at /community-music-school/ ("Explore Programs"). Overlaps with /community-music-school/ and /classes-and-ensembles/.
- Recommendation: REDIRECT (or rebuild as the one canonical program finder, T-LISTING, and retire the listing on /community-music-school/).

### /community-music-school/ (community-music-school.txt)
- Purpose: CMS hub plus the only working program finder; prospective and current students.
- Blocks: H1 Community Music School; 3 tiles (Private Lessons "20+ instruments", Classes and Ensembles, Music Therapy); Student Pathways promo (brochure); Tuition and Financial Aid links; Student Resources link; Questions (registration@cmcb.org, 617-482-7494 ext 54; New Student Inquiry Form button); "Explore Programs" filter: text search, Age Range checkboxes (0-4, 4-7, 7-12, 12-18, 18+), Class Type (Ensemble, Group Class, Private Lesson), Program Category (Community Music School, Early Childhood - Elementary, Music Therapy, Summer Programs); hidden fields action, count; 25 cards (title + "Learn More"); H4 REGISTER button "Register for Classes".
- Problems: filter has no Department, Instrument, Level, Day, Location, Semester facets. "Summer Programs" category has an archive page but no summer program card is listed. Card order alphabetical by title, mixed with BLS, therapy, private lessons (a service, not a class). Cards titled differently from URL slugs (see program pages). The checkbox labels are not tied to fields in the extract (labels split from inputs: accessibility risk). "Community Music School" is both a section and a program category (self-referential).
- Recommendation: KEEP as the CMS hub (T-HUB); move the finder to /programs/ with real taxonomy facets.

### /classes-and-ensembles/ (classes-and-ensembles.txt)
- Purpose: explains group classes vs ensembles; all ages.
- Blocks: H1; H2 Group Classes (all ages; 45 min weekly; Fall Sep-Jan, Spring Feb-May/June; few full-year; "Click here to learn more and register"); H2 Ensembles (all ages; Orchestra, Adult Beginner/Intermediate Band, Una Voce; 1 to 2.5 hours weekly; full year Sept-June; non-auditioned); H2 Explore (both eligible for financial aid; New Student Inquiry Form button).
- Problems: "Click here" CTAs with no visible target; claims ensembles are non-auditioned but Chamber Music requires audition and Orchestra says "join on rolling basis"; "45 minutes" is true for kids' classes but Pathways Intensive is 60, Seminars 60, Orchestra 2h15. "Group classes ... for our youngest learners" vs Tiny Tunes 60 min. Overlaps /community-music-school/ ("Classes and Ensembles" tile) and the class__ archives.
- Recommendation: KEEP, merge into the program finder as a pre-filtered view (class type = group class / ensemble) with this intro text; T-HUB.

### /cmcb-at-bls/ (cmcb-at-bls.txt)
- Purpose: Boston Latin School on-site lessons; BLS students and families.
- Blocks: H1 CMCB at BLS; partnership text; benefits list (priority times, semi-private, aid, student benefits); BLS faculty list (7 names + photos); other-instrument email; Programs at BLS: private 30/45/60 min $61/$88.50/$116.75; semi-private 45 min $37.50, 60 min $50 per student; New Student Inquiry Form; email. Leaked WordPress sidebar: search field, Recent Posts ("Jancie Lu Studio Recital"), Recent Comments, Archives (May 2025), Categories, Meta (Log in, feeds).
- Problems: DUPLICATE of /programs/cmcb-at-bls/ (differs only by sidebar and "(photos and links to faculty pages below)" line). Blog sidebar and "Log in/WordPress.org" leaking into content; stale blog (May 2025 latest). Semi-private 60 min $50 appears only here, not on /tuition-fees/. No schedule/days/room.
- Recommendation: MERGE with /programs/cmcb-at-bls/ into one T-PROGRAM page; strip sidebar; 301 the other.

### /how-to-register/instrucciones-para-registrarse/ (how-to-register__instrucciones-para-registrarse.txt)
- Purpose: Spanish step-by-step ASAP registration; Spanish-speaking families.
- Blocks: H1; 12 steps (Register/Class Search; "30 Min Private Lessons" add to cart; login; Instrument/Subject, Requested Teacher, Requested Time; view cart; Checkout; "Please Bill Me Later"; Agree; policies; media-release choice; Place Order; confirm); "Register Now" button.
- Problems: mixes Spanish and English UI labels; no English parallel in this group (parent /how-to-register/ is outside this group yet is the link target for "Financial Aid is available ... cmcb.org/how-to-register/" on several program pages: a mislabeled link, should point to /financial-aid/); mixed formal/informal register ("haga"/"su" and "hagas"/"tu"); "policías" should be "políticas". Screens may have changed.
- Recommendation: KEEP, as a language variant of one How to Register page (T-FORM-HELP); fix wording; no separate navigation item.

### /music-therapy/individual-sessions/ (music-therapy-individual-sessions.txt)
- Purpose: individual music therapy sessions; parents/guardians and adults.
- Blocks: H1; focus areas (percussion, songwriting, piano, movement, guitar, improvisation, technology, voice); family role; goals list (7); image alt "People playing music and singing dressed in Santa hats"; free assessment; reduced tuition; New Student Inquiry Form; financial aid link to cmcb.org/tuition-fees.
- Problems: text nearly duplicates the "Individual Sessions" blurb on /programs/music-therapy/; seasonal (Santa hats) image; no days/times, therapist names, or price (pricing lives on /tuition-fees/ "Private Lessons & Music Therapy Pricing"); links to /tuition-fees but other pages link to /how-to-register/.
- Recommendation: KEEP as child page under Music Therapy (T-PROGRAM), with a price box.

### /music-therapy/workforce-training/ (music-therapy-workforce-training.txt)
- Purpose: paid MT-BC internship info; music therapy students and university partners.
- Blocks: H1 Workforce Development; 1,000-hour internship; living wage $18.20/hr; Berklee affiliation (currently Berklee interns only); contact Rachel Chao, Director of Programming, Community Engagement.
- Problems: page title "Workforce Development" vs program page "Music Therapy Internships at CMCB"; wage fact may be stale; no application process or dates; uses first-name link only.
- Recommendation: KEEP (T-ARTICLE) under Music Therapy; label consistently.

### /student-pathways/ (student-pathways.txt)
- Purpose: explains the four Pathways framework; students, families, partners.
- Blocks: H1 (repeated twice); brochure link; intro; four pathways (Musical Explorers, Community Musicians, Citizen Musicians, Performing Musicians) with images; YouTube link; H3 "What does this mean for me"; contacts (Saralyn Klepaczyk sklepaczyk@, Jared Field jfield@, Rachel Chao rchao@); inquiry form; 3 "Learn about" links (CMS, Community Engagement Programs, Youth Development Programs); H3 FAQ (5 Q&As); blog sidebar leak (search, Recent Posts "Jancie Lu Studio Recital", Meta, Log in).
- Problems: duplicated H1; sidebar leak; Pathways are a fifth taxonomy that is not a field on any program page (only Pathways Intensive and Musical Explorers class mention them); label drift ("Musical Explorers" pathway vs "Musical Explorer" in Pathways Intensive vs class names "Musical Explorers: String and Sing!", "Musicianship Essentials for Explorers", "Sound Explorers"); "Youth Development Programs" has no page in this group.
- Recommendation: KEEP (T-ARTICLE); add Pathway as an optional tag on programs; remove sidebar.

### /student-resources/ (student-resources.txt)
- Purpose: documents for current families.
- Blocks: H1 "Student & Family Resources Page"; H2 Handbook (FY27 handbook, Download); H2 Calendar (26-27 Academic Calendar, Download); H2 ASAP User Guide (Download); H2 Instrument Donation Wait List (form link); H4 follow on social (Instagram, Facebook, YouTube, Twitter, Subscribe to YouTube); H3 "NEXT JAMS at CMCB" (empty, probably embed).
- Problems: "Twitter" is dated (X); empty NEXT JAMS widget; empty H2; "Page" in the title; "digital calendar" link text but a PDF-like Download; duplicate registration help (ASAP guide here, how-to-register, and tuition page).
- Recommendation: KEEP (T-DOWNLOADS); rename "Student and Family Resources"; fix widget.

### /tuition-fees/ (tuition-fees.txt)
- Purpose: pricing and payment; prospective and current families.
- Blocks: H1; ASAP link; H3 Tuition & Fees; H3 Registration Fees; H3 Private Lessons & Music Therapy Pricing (effective June 2025); Semi-Private; Ensembles & Group Classes (two H3 price tiers); Payment Methods; Discounts (Family; Pathways Intensive 50% Saturday discount). Full numbers in the facts table below.
- Problems: pricing says "effective as of June 2025" but page is for 26-27; typo "For biweekly lessons are available"; page ends after a Saturday-discount list with a heading "Chamber Music" cut off (list may be truncated); mentions "Music Theory" class that has no program page (likely Musicianship Essentials / Intermediate Musicianship); "Beginning Piano I & II" lists under semester but program pages show "Spring 2026" dates; 60-min semi-private ($50) missing; Orchestra listed full-year but Una Voce/Band mid-year half-price rule not stated here; discount interplay with financial aid undefined here (financial-aid page says aid recipients get no other discounts).
- Recommendation: KEEP, but rebuild as T-POLICY with a structured table; single source of truth that program pages pull from.

### /financial-aid/ (financial-aid.txt)
- Purpose: aid policy and application; families.
- Blocks: H1; About; Current Application Cycle (2026-2027); How to Apply (Google login required; 1040 first two pages + schedules; application; optional letter); application links in English, Spanish, Chinese; submission methods (upload, mail P.O. Box 171737 Boston MA 02117, email financialaid@cmcb.org, in person 34 Warren Ave); process steps; contacts 617-482-7494 x 54.
- Problems: "see example" and application links not visible as URLs; requires Google account; does not state it in tuition-fees duplicate rule consistently ("within four weeks"); no income thresholds; no mention of the 50% Pathways discount conflict; unclear whether aid applies to summer. The program pages link to /how-to-register/ instead of this page.
- Recommendation: KEEP (T-POLICY); add a plain-language checklist and a deadline field per term.

---------------------------------------------------------------------
## B. Program pages (25)

### /programs/adult-beginner-band/ (Adult Beginner & Intermediate Band)
- Purpose: adult beginner and intermediate band ensemble; ages 18+.
- Blocks: two H3 sections. Beginner: Wed 6:00-7:30 PM, Mark Perez, 18+, full year 9/9/26-6/9/27, $685 before February / $342.50 after; Register link. Intermediate: Thu 6:00-7:30 PM, same details 9/10/26-6/10/27. About Beginner / About Intermediate; rental $65/semester or $130/year; "closed for the remainder of this school year"; inquiry form; What to Expect (4 items); contacts; tuition link.
- Problems: contradiction: "join on a rolling basis" but "closed for the remainder of this school year" while Register buttons show; no location; no prerequisites stated formally; two programs in one page, one slug; instrument rental info only here (also needed on other pages). Not in tuition-fees list explicitly except "Adult Intermediate/Beginner Band".
- Recommendation: KEEP, split into two program records sharing one page (T-PROGRAM, multi-section); fix status.

### /programs/beginning-drums-1/ (Beginning Drums I)
- Purpose: young percussion intro; ages 4-7.
- Blocks: Tue 4:30-5:15 PM, South End, Carlos Herrand Pou; Spring 2026: 16 weeks [Feb 2-June 1]; Ages 4-7; $480; "Spring enrollment is open! Register here."; description (max 4 students); What to Expect; materials (instruments provided); contacts; tuition link.
- Problems: stale season "Spring 2026" (today is Dec 2026); weekday/date mismatch (Feb 2 2026 is a Monday for a Tuesday class); class size 4 vs 5 on other pages; no prerequisite field; no Fall listing.
- Recommendation: KEEP (T-PROGRAM), with section records per term.

### /programs/beginning-drums-2/ (Beginning Drums II)
- Purpose: percussion continuation; ages 7-12.
- Blocks: Mon 5:15-6:00 PM, South End, Carlos Herrand Pou; Ages 7-12; $480; Register; description (snare, marimba, xylophone); What to Expect; "Suggested Prerequisite: Beginning Drums I"; materials (drum pad; rentals); contacts; "Did You Know? Financial Aid... cmcb.org/how-to-register/".
- Problems: no semester/date line (unlike Drums I); aid link points to wrong page; ages overlap Drums I (4-7) vs Beginning Drums II (7-12) but no age-banding in naming (Drums "I/II" is level and age at once); contact line lacks "Student Services Team" wording used elsewhere.
- Recommendation: KEEP; merge with Drums I into one "Beginning Drums" page with two class sections (like Beginning Piano).

### /programs/beginning-guitar/ (Beginning Guitar)
- Purpose: classical guitar for ages 4-7.
- Blocks: two sections: Tue 4:30-5:15 PM and Wed 4:15-5:00 PM, South End, Javier Rosario; Ages 4-7; $480; Register; description (max 5); What to Expect; materials; rental contact Hannah Elizabeth hetobias@cmcb.org; contacts; tuition link.
- Problems: no semester/date line; guitar rental contact is a personal email; "classical" guitar only here, while "Fretted Strings" department exists; template text copy-pasted from ukulele ("ukuleles" word in ukulele only, fine).
- Recommendation: KEEP (T-PROGRAM); consider merging Beginning Guitar and Ukulele into a "Beginning Fretted Strings" family.

### /programs/beginning-piano/ (Beginning Piano)
- Purpose: young piano sequence I and II; ages 4-6.
- Blocks: Piano I: Wed 4:30-5:15 South End (Seth Campbell), Tue 5:00-5:45 Roxbury (Jimena Zubieta), Sat 10:00-10:45 South End (Seth Campbell); Spring 2026 16 weeks with dates; Ages 4-6; $480. Piano II: Tue 3:45-4:30 Roxbury, Thu 3:45-4:30 Roxbury (Zubieta), Sat 9:15-10:00 South End (Campbell); Ages 4-6; $480. Descriptions; What to Expect; Requirements (I open; II needs completion of I plus teacher recommendation); materials; contacts.
- Problems: the only page with two locations (South End and Roxbury); "Spring 2026" stale; date vs weekday mismatches (Feb 3 2026 is a Tuesday for Wednesday class); ages 4-6 vs 4-7 on other beginner classes; "Elementary Piano" page says it is the "most advanced group class in the Beginning Piano series" but is a separate page; prerequisites appear in prose only.
- Recommendation: KEEP; model for multi-section classes; merge Elementary Piano in as level III (or keep linked as a series).

### /programs/beginning-ukulele/ (Beginning Ukulele)
- Purpose: ukulele for ages 4-7.
- Blocks: Tue 3:45-4:30 PM, South End, Javier Rosario; Ages 4-7; $480; Register; description (max 5); What to Expect; materials; contacts; tuition link.
- Problems: no semester/dates; no prerequisite; no rental contact (guitar/violin have one).
- Recommendation: KEEP; see Beginning Guitar.

### /programs/beginning-violin/ (Beginning Violin)
- Purpose: violin intro; ages 4-7.
- Blocks: Mon 5:15-6:00 PM, South End, Kavita Shankar; Ages 4-7; $480; Register; description (max 5); What to Expect (typo "Students are encouraged skills learned"); materials (rent; sizing; Hannah Elizabeth hetobias@cmcb.org); contacts.
- Problems: no semester/dates; copy typo; overlaps Musical Explorers: String and Sing! (also Kavita Shankar, violin/viola, ages 4-7).
- Recommendation: KEEP.

### /programs/chamber-music/ (listed as "Chamber Music, Pop & Rock Bands")
- Purpose: placement into chamber/pop/rock groups or coaching for existing groups; all ages.
- Blocks: register/audition link; description; 26-27 audition dates (Mon Sep 14 6-7:30pm; Fri Sep 18 6-7:30pm; Sat Sep 19 10am-12pm); video audition after Sep 19; existing-group coaching; email and inquiry form; Did You Know (aid link to /how-to-register/).
- Problems: audition dates are in the past (today 2026-12-10), no new dates; no price, instructor, day, duration or ages field; slug (chamber-music) differs from title; conflicts with "non-auditioned" on /classes-and-ensembles/; "Click here" CTAs; tuition-fees says Chamber Music is a Saturday program eligible for the Pathways 50% discount but page shows no schedule or price.
- Recommendation: KEEP, with an expired-dates handling rule (hide past dates); T-PROGRAM.

### /programs/cmcb-at-bls/ (CMCB at BLS)
- Purpose: same as /cmcb-at-bls/.
- Blocks: same content, without the sidebar.
- Problems: exact duplicate of /cmcb-at-bls/; both in nav likely.
- Recommendation: KEEP as canonical, redirect /cmcb-at-bls/ to it.

### /programs/cmcb-orchestra/ (CMCB Orchestra)
- Purpose: flagship chamber orchestra; ages 12+.
- Blocks: Sat 3:15-5:30 PM; Kathleen Berger, Conductor; Ages 12+; full year Sep 12-Jun 5; $685; rolling join; Register; inquiry form; intro; embedded piece "She Dwells by Great Kenhawa's Side, Coleridge-Taylor arr. Berger"; What to Expect (Community, Collaboration, Cultural and Neurodiversity, Creativity); "What makes us different from other youth orchestras?" (Size, Time, Inclusivity); fundamentals; contacts.
- Problems: no location; very long prose; "tends to be"/grammar slips; says "youth orchestra" but ages 12+ with no upper limit; no mention of half-year price though other full-year ensembles have one; Concerto Competition not linked.
- Recommendation: KEEP (T-PROGRAM with expandable sections).

### /programs/elementary-piano/ (Elementary Piano)
- Purpose: next step after Beginning Piano II; ages 7-12.
- Blocks: Thu 5:15-6:00 PM, Roxbury, Jimena Zubieta; Spring 2026 16 weeks [Feb 4-May 27]; Ages 7-12; "$4 80" (typo); Register; description (5 students); What to Expect; Prerequisite: Beginning Piano II recommended; materials; contacts.
- Problems: price typo "$4 80"; stale Spring 2026; says "most advanced group class in the Beginning Piano series" but Beginning Piano ages 4-6, gap 6 to 7 not addressed; "Elementary" is also a department name.
- Recommendation: KEEP; merge as level III of piano series.

### /programs/intermediate-musicianship-harmony-through-history/ (title same)
- Purpose: music theory/history class; ages 12+.
- Blocks: Sat 1:15-2:00 PM, South End, Vincent Yang; "Spring 2027: 16 Weeks [Feb 6-June 5]"; Ages 12 and above; $480; blurb; Register; long narrative (Bach, Mozart, Chopin, Armstrong, Taylor Swift, Laufey); contacts.
- Problems: only page with a Spring 2027 label (others still Spring 2026; correct-year inconsistency); no explicit prerequisite although title says Intermediate (text says "you know how to read the notes"); no What to Expect; pitched to "you or your child"; overlaps Musicianship Essentials for Explorers (same instructor, Saturday).
- Recommendation: KEEP; link as sequence with Musicianship Essentials (prerequisite relationship).

### /programs/music-therapy/ (Music Therapy)
- Purpose: music therapy hub; clients, caregivers, agencies, interns.
- Blocks: H1; "Music Therapy at CMCB" (50+ years; South End and partner programs); list of three offerings; H3 Individual Sessions; Group Sessions; Internships; testimonial quote; "Meet Our Music Therapy Faculty" (empty, probably JS); "Let's Have a Conversation" contact Rachel Chao.
- Problems: Individual Sessions blurb duplicates /music-therapy/individual-sessions/; no "Group Sessions" child page in this group; the faculty list is empty; H1 first (unlike the other program pages which use H3); "internists" typo ("interns"); "which helps credential" grammar. Both department and program-category exist for Music Therapy.
- Recommendation: KEEP as hub (T-HUB) with the two child pages; add Group Sessions page.

### /programs/musical-explorers-string-and-sing/ (Musical Explorers: String and Sing!)
- Purpose: violin/viola + singing exploratory class; ages 4-7.
- Blocks: Sat 11:00-11:45 AM, Roxbury, Kavita Shankar; Ages 4-7; $480; Register; description; What to Expect; contacts; tuition link.
- Problems: no semester/dates; the name carries "Musical Explorers" pathway label; overlaps Beginning Violin; class size not stated.
- Recommendation: KEEP.

### /programs/musical-theatre-performance/ (Musical Theatre Performance)
- Purpose: acting/singing/dance class; ages 7-12.
- Blocks: Tuesday 4:30-5:15 PM, South End, Rosario Rivas; Spring 2026 16 weeks [Feb 2-June 1]; Ages 7-12; $480; Register; description; What to Expect; materials; contacts.
- Problems: stale Spring 2026; "Tuesday" singular vs "Tuesdays"; "Tuition $480" without colon; weekday/date mismatch.
- Recommendation: KEEP.

### /programs/musicianship-essentials-for-explorers/ (title same)
- Purpose: beginner music-fundamentals/history class; ages 12+.
- Blocks: Sat 9:30-10:15 AM, South End, Vincent Yang; Spring 2027 16 weeks [Feb 6-June 5]; Ages 12 and above; $480; Register; long narrative; "No experience required"; contacts.
- Problems: ages 12+ but copy says "you or your child" (adult intent unclear); overlaps Intermediate Musicianship (same instructor, Saturday); label "Explorers" ambiguous.
- Recommendation: KEEP; sequence with Intermediate Musicianship.

### /programs/pathways-intensive/ (Pathways Intensive)
- Purpose: Saturday program for dedicated teen musicians built on the four Pathways.
- Blocks: Sat 2:00-3:00 PM; Kevin Sullivan; Ages 12-18; full year Sep 12-Jun 5; $685; intro; "Registration is now open!"; four Pathways description; What to Expect (monthly themes, performance, personal choice projects, 50% discount on Saturday classes); sample schedule link.
- Problems: tuition page says grades 6-12 vs here ages 12-18; no location; no Register button visible (only text); discount list (Musicianship Essentials, Intermediate Musicianship, Orchestra) differs from tuition page (Orchestra, Music Theory, Chamber Music); "Musical Explorer" singular vs "Musical Explorers".
- Recommendation: KEEP.

### /programs/private-and-group-instruction/ (title "Private Lessons")
- Purpose: private lessons request page; ages 5+.
- Blocks: "available for students ages 5+ and all levels"; Request Private Lessons button; text; New Student Inquiry Form; benefit list (Saturday workshops, recitals, Performathon, Lapin Competition, paid external gigs, free rehearsal space, free concerts, family discount); current students summer request form; age/length/instrument table: 5-8 30 min (composition, dulcimer, guitar, music production, percussion, piano, recorder, tin whistle, ukulele, violin, voice); 9-11 30 or 45 min (+ banjo, cello, clarinet, double bass, flute, harp, saxophone, songwriting, trombone, trumpet, viola); 12+ 30/45/60 (+ bassoon, music theory, oboe); faculty link.
- Problems: slug (private-and-group-instruction) does not match title/content; says "up to 20 different instruments" while hub says "20+"; the table omits brass such as tuba/horn/guitar types and does not list prices; "Suggested Instruments" label is confusing (it is the offered list); includes a summer lessons form (summer category has no page); the instrument list is the only instrument taxonomy in the group; "Lapin Competition" mentioned unexplained.
- Recommendation: KEEP; rename slug /programs/private-lessons/; rebuild the instrument table as filterable instrument records.

### /programs/string-seminar/ (String Seminar)
- Purpose: advanced string performance class; ages 12+.
- Blocks: Sat 1:00-2:00 PM; William Shipley; Ages 12+; full year Sep 12-Jun 5; $685; "Registration is Now Open!"; description; Did You Know (aid link).
- Problems: no location; no level/audition requirement (Wind Seminar says intermediate-advanced); ages 12+ vs Wind 12-18; no Register button; "focus may vary" vague; aid link wrong page.
- Recommendation: KEEP; align with Wind Seminar in a Seminars family.

### /programs/the-basics-of-beat-making/ (title "The Modern Producer: Beats & Vocal Recording")
- Purpose: teen production class; 12-18.
- Blocks: Wed 6:00-6:45 PM, Roxbury, Dominic Glaude; Spring 2027: 16 weeks [Feb 3-May 26]; "Age: 12-18"; $480; Register; description (max 5); Did You Know (aid link).
- Problems: slug (the-basics-of-beat-making) differs from title; "Age:" vs "Ages:"; no What to Expect; "Dominic" vs "Dom" Glaude across pages; overlaps the other two production classes.
- Recommendation: KEEP as part of a "Music Technology and Production" series.

### /programs/introduction-to-music-production-and-live-recording/ (title "Studio Fundamentals: Track Creation from Start to Finish")
- Purpose: adult production class; 18+.
- Blocks: Wed 7:00-7:45 PM, Roxbury, Dominic Glaude; Spring 2027 16 weeks [Feb 3-May 26]; "Age: 18+"; $480; Register; description (max 5); Did You Know (aid link).
- Problems: slug is the old title; same wording issues as above; "Roxbury" spelled with trailing space before comma.
- Recommendation: KEEP, same series.

### /programs/intro-to-music-production/ (title "Sound Explorers: Studio Discovery")
- Purpose: children's studio class; 7-12.
- Blocks: Wed 5:00-5:45 pm, Roxbury, Dom Glaude; Spring 2027 16 weeks [Feb 3-May 26]; Ages 7-12; $480; Register; description; What to Expect (iPads, GarageBand; culminating events; "Young Composers Festival on Saturday, May 9th"); contacts.
- Problems: slug is the old title (and is confusingly nearly identical to the 18+ page's slug); May 9 is a Saturday in 2026 but a Sunday in 2027, so the date is stale; "pm" lowercase inconsistent.
- Recommendation: KEEP, same series.

### /programs/little-notes/ (title "Tiny Tunes")
- Purpose: infant/toddler + caregiver music-therapist-led class; ages 0-4.
- Blocks: Fri 10:30-11:30 AM; Hannah Johnson; Ages 0-4 with caregiver; Fall 2026: Sep 11-Jan 15, drop in or weekly; $480 for 16 weeks (prorated); drop-in $30 per session; description (board-certified music therapists); caregiver requirement; Register; What to Expect (class limited to 5); contacts.
- Problems: slug (little-notes) differs from title (Tiny Tunes); no location; drop-in price only here (not on /tuition-fees/); Sep 11 to Jan 15 is 18 weeks vs "all 16 weeks"; "Classes are limited to 5 students" with caregivers unclear; Fall-vs-Spring labelling differs from other pages (this one is current).
- Recommendation: KEEP.

### /programs/una-voce/ (Una Voce)
- Purpose: adult non-auditioned chorus; 18+.
- Blocks: Tue 6:30-8:00 PM; Kavita Shankar (Director) and YJ Jeon (Accompanist); Ages 18+; full year Sep 15-Jun 8; $685; Feb-June join price $342.50; Register; inquiry form; description (no auditions); 2026-2027 registration windows (priority May 6; general June 8); contacts.
- Problems: registration windows are past (stale); no location; "Sep 15 through Jun 8" wording differs from other full-year lines; mid-year half price shown here and on Adult Band but not on Orchestra.
- Recommendation: KEEP.

### /programs/wind-seminar/ (Wind Seminar)
- Purpose: intermediate/advanced wind players; ages 12-18.
- Blocks: Sat 2:30-3:30 PM; Janet Underhill; Ages 12-18; full year [Sep 12-Jun 5]; $685; "Registration is now open!"; description; contacts.
- Problems: no location; no Register button; ages 12-18 vs String Seminar 12+; "ways practice efficiently" grammar; Janet Underhill also BLS bassoon.
- Recommendation: KEEP with String Seminar.

---------------------------------------------------------------------
## C. Archive/taxonomy pages (28 files; all identical "[H3] Archive / work in progress")
All render only the title and a "work in progress" stub: empty archive templates, no program list, no description. Recommendation for every one: RETIRE the archive URL as a page and replace with filter state on the program finder (e.g. /programs/?age=4-7); 301 each to the finder, with the facet pre-selected, unless noted.

| URL | Taxonomy | Specific note |
|---|---|---|
| /age/0-4-years/ | age | maps to filter "0-4 years" |
| /age/4-7-years/ | age | same |
| /age/7-12-years/ | age | same |
| /age/12-18-years/ | age | same |
| /age/18/ | age | "18+" slug is just "18"; inconsistent with other slugs |
| /class/ensemble/ | class type | same as filter "Ensemble" |
| /class/group-class/ | class type | same |
| /class/private-lesson/ | class type | same; private lessons are a service not a class |
| /department/piano/ | department | also /instrument/piano/ |
| /department/voice/ | department | |
| /department/strings/ | department | overlaps fretted-strings |
| /department/fretted-strings/ | department | nested in strings? |
| /department/percussion/ | department | overlaps winds-brass-percussion |
| /department/winds-brass-percussion/ | department | same |
| /department/elementary/ | department | overlaps early-childhood and program category "Early Childhood - Elementary" |
| /department/early-childhood/ | department | same |
| /department/boston-latin-school/ | department | location/partner, not a discipline |
| /department/performance-ensembles/ | department | overlaps class/ensemble |
| /department/jazz-popular-music/ | department | |
| /department/music-technology-production-composition/ | department | holds the 3 production classes |
| /department/community-engagement-programs/ | department | partner/outreach, not a discipline |
| /department/music-therapy/ | department | duplicates /program-category/music-therapy/ |
| /instrument/piano/ | instrument | duplicate of /department/piano/; only instrument archive; private-lesson table lists ~35 other instruments with no archive |
| /program-category/community-music-school/ | program category | self-referential with the CMS section |
| /program-category/early-childhood/ | program category | title "Early Childhood - Elementary" vs slug early-childhood |
| /program-category/music-therapy/ | program category | duplicate of department |
| /program-category/summer-programs/ | program category | no summer program page exists in the group |

(That is 5 age + 3 class + 14 department + 1 instrument + 4 program-category = 27 archive files; plus /programs/ stub = 28 near-empty pages.)

---------------------------------------------------------------------
## D. Summary sections

### (1) Fields a "program" record needs
Observed on the program pages (use name, then source examples):
- title (display) and slug (these currently differ on 5 pages); short summary; long description; images (2, alt rarely set)
- program type: private lesson / semi-private / group class / ensemble / seminar / audition-placement / therapy / partner program
- department(s), instrument(s), pathway(s) (optional), program category
- age min, age max (+ "with caregiver"); grade range (only on tuition page for Pathways Intensive)
- level (beginner, intermediate, advanced) and sequence order (Piano I, II, Elementary; Drums I, II; Musicianship Essentials then Intermediate)
- prerequisite (text + required/recommended flag + teacher recommendation flag)
- one or more sections (a section = day, start/end time, location [South End, Roxbury, BLS], instructor(s), term, start/end date, weeks, capacity)
- term (Fall/Spring/Full year/Summer, with year); start and end date; number of weeks; rolling enrollment flag; drop-in price
- instructor(s) with role (conductor, director, accompanist)
- price (amount, unit: per semester, per year, per lesson), pro-rated or mid-year price, price tier linking to tuition table
- class size cap
- materials / instrument requirements; rental available; rental contact
- performance/culminating event; audition required (+ dates)
- registration status (open/closed/waitlist), register URL (ASAP), inquiry-form URL, contact email
- discounts that apply (family, Pathways Intensive 50%), financial aid eligible flag
- "What to Expect" bullets; FAQ; related programs (next level)
- Language/accessibility flags (not on pages; optional).

### (2) Taxonomy and overlaps
- Department (14): piano, voice, strings, fretted-strings, percussion, winds-brass-percussion, elementary, early-childhood, boston-latin-school, performance-ensembles, jazz-popular-music, music-technology-production-composition, community-engagement-programs, music-therapy.
- Instrument (1 archive, piano) plus an ad hoc instrument list on /programs/private-and-group-instruction/ (about 35 instruments by age band).
- Age (5): 0-4, 4-7, 7-12, 12-18, 18+; overlapping boundaries (4 and 7 and 12 and 18 each appear in two bands); actual programs use 4-6, 5+, 12+, 12-18, grade 6-12.
- Class type (3): Ensemble, Group Class, Private Lesson. Missing: Seminar, Semi-private, Therapy session, Audition-placed group.
- Program category (4): Community Music School, Early Childhood - Elementary, Music Therapy, Summer Programs.
- Pathway (4, on /student-pathways/): not a taxonomy in the site.
Overlaps: department Music Therapy = category Music Therapy; department Piano = instrument Piano; Percussion vs Winds-Brass-Percussion; Elementary + Early Childhood departments = category Early Childhood - Elementary (the filter's own label is "Early Childhood - Elementary"; archive title matches but slug is early-childhood); Boston Latin School and Community Engagement are audience/location, not subject; Performance Ensembles department = Class Type Ensemble; Community Music School is the parent of nearly everything. Suggested simplification: Audience age band (one field), Format (private, semi-private, group class, ensemble, seminar, therapy), Instrument/Subject (multi), Department (collapse to about 7: Strings, Winds-Brass-Percussion, Piano-Keys, Voice, Jazz-Popular-Tech, Early Childhood-Elementary, Music Therapy), Location (South End, Roxbury, BLS), Term, optional Pathway; drop Program Category.

### (3) Tuition and financial aid facts
| Item | Fact | Source |
|---|---|---|
| Registration fee | $50 individual / $65 family, annual, non-refundable, all programming; NOT aid-eligible | tuition-fees, financial-aid |
| Private lesson 30 min | $61 per lesson (effective June 2025) | tuition-fees, cmcb-at-bls |
| Private lesson 45 min | $88.50 per lesson | same |
| Private lesson 60 min | $116.75 per lesson | same |
| Music therapy | Same pricing table as private lessons; reduced tuition on request; free assessment | tuition-fees, individual-sessions |
| Lesson schedule | Weekly from enrollment to end of year; 26-27 last day Thu June 17 (2027); biweekly at teacher discretion | tuition-fees |
| Semi-private 45 min | $37.50 per student per lesson ($1,312.50 for 35 weeks); students not paired by CMCB | tuition-fees |
| Semi-private (BLS) | 45 min $37.50; 60 min $50 per student | cmcb-at-bls |
| Semester class (16 weeks) | $480 (e.g. Beginning Piano, Drums, Guitar, Musical Theatre, Musicianship, Production classes, Tiny Tunes) | tuition-fees, program pages |
| Full-year class/ensemble (32-36 weeks) | $685 (Una Voce, Orchestra, Adult Bands, Pathways Intensive, Seminars) | same |
| Mid-year join | $342.50 after February (Una Voce, Adult Bands) | program pages |
| Tiny Tunes | $480/16 weeks prorated by start date; drop-in $30/session | little-notes |
| Instrument rental | $65/semester, $130/full year (adult band page); not aid-eligible | adult-beginner-band, financial-aid |
| Payment | Full or monthly installments; credit card via ASAP (preferred), phone, in person; autopay via "Save Credit Card for Future Purchases" then contact office; exact cash only (no change); check to 34 Warren Ave, Boston MA 02116 | tuition-fees |
| Family discount | 10% off private lessons if 2+ people from one household; not automatic; ask Student Services | tuition-fees |
| Pathways Intensive discount | 50% off other Saturday group programs (Orchestra, Music Theory/Musicianship, Chamber Music) | tuition-fees, pathways-intensive |
| Aid availability | Any age or ability; limited funds; no 100% scholarships; recipients not eligible for other discounts | financial-aid |
| Aid deadline | New application every year, within 4 weeks of first day of programming; rolling review for 26-27 | tuition-fees, financial-aid |
| Aid documents | First two pages of latest 1040 + schedules, completed application (English, Spanish, Chinese), optional letter; redact SSN | financial-aid |
| Aid submission | Upload (last form question), mail to P.O. Box 171737 Boston MA 02117 ATTN Financial Aid Committee, email financialaid@cmcb.org, or front office | financial-aid |
| Aid process | Confirmation email, processed in order received, decision allow 2+ weeks, applied to invoice | financial-aid |
| Contacts | registration@cmcb.org; 617-482-7494 ext 54; financialaid@cmcb.org | various |
| Intern wage (workforce) | $18.20/hr (not tuition; for context) | music-therapy-workforce-training |

### (4) The 10 most important problems
1. 28 empty "work in progress" archive pages (/age/, /class/, /department/, /instrument/, /program-category/) are live, indexable dead ends; plus /programs/ itself is an empty page.
2. The only working program finder is buried on /community-music-school/ and filters on 3 of 6 taxonomies; no department, instrument, level, location, day or term facets, and "Summer Programs" lists no programs.
3. Stale dates: most beginner pages still say "Spring 2026" (Feb 2026), Chamber Music audition dates (Sep 2026) and Una Voce registration windows (May/June) have passed; Young Composers Festival "Saturday, May 9th" is wrong for 2027; the private-lesson price is "effective June 2025"; weekday/start-date mismatches (e.g. Tuesday class starting Feb 2, a Monday).
4. Inconsistent program fields: some pages lack term/dates (Drums II, Guitar, Ukulele, Violin, Musical Explorers), location (Orchestra, bands, seminars, Pathways Intensive, Una Voce, Tiny Tunes), Register button (seminars, Pathways Intensive), "Age"/"Ages", class size 4 vs 5, ages 4-6 vs 4-7, prerequisite only in prose.
5. Slug and title mismatches on five program pages (little-notes = Tiny Tunes, the-basics-of-beat-making = The Modern Producer, intro-to-music-production = Sound Explorers, introduction-to-music-production-and-live-recording = Studio Fundamentals, private-and-group-instruction = Private Lessons); the two production slugs are near-identical and for different age groups.
6. Duplicate pages: /cmcb-at-bls/ vs /programs/cmcb-at-bls/; Music Therapy hub vs /music-therapy/individual-sessions/; department Music Therapy vs category Music Therapy; department Piano vs instrument Piano.
7. Wrong or inconsistent link targets: "Financial Aid is available... cmcb.org/how-to-register/" on 6 pages (should be /financial-aid/); individual-sessions links to /tuition-fees/; many "Click here" CTAs with no visible target; "Pathways Intensive" lacks a Register button.
8. Contradictory rules: aid recipients get "no other discounts" vs the Pathways 50% discount; Adult Band "rolling basis" vs "closed for remainder of school year" with live Register links; ensembles "non-auditioned" vs Chamber Music audition; Pathways Intensive ages 12-18 vs "grades 6-12"; discount list names "Music Theory" and "Chamber Music" while classes have different names.
9. Tuition and pricing are scattered and partial: mid-year price, drop-in, rental, 60-min semi-private only on individual pages; tuition-fees has typos ("For biweekly lessons are available"), ends in a truncated discount list, and has no structured table feeding the program pages.
10. Leaked WordPress blog sidebar (search, "Jancie Lu Studio Recital", May 2025 archive, Meta/Log in/WordPress.org) in /cmcb-at-bls/ and /student-pathways/; stale blog, duplicate H1 on Student Pathways, empty H2s and empty widgets (NEXT JAMS, faculty list) on Student Resources and Music Therapy; Spanish registration page uses mixed English/Spanish and has typos ("policías"), "Twitter" icon is dated.
