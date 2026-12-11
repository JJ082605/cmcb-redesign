#!/usr/bin/env python3
"""Build content/programs.json from research/raw/programs.json + the hand-checked SPEC below.
Run: python3 -I scripts/build_programs.py   (needs research/raw/programs.json, program_media.json)"""
import json, os, re, html, subprocess, time, urllib.request, importlib.util, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sp = importlib.util.spec_from_file_location('hc', os.path.join(ROOT, 'scripts', 'htmlclean.py')); hc = importlib.util.module_from_spec(sp); sp.loader.exec_module(hc)
RAW = os.path.join(ROOT, 'research', 'raw'); os.makedirs(os.path.join(RAW, 'img'), exist_ok=True)
SRC = {p['slug']: p for p in json.load(open(os.path.join(RAW, 'programs.json')))}
MEDIA = json.load(open(os.path.join(RAW, 'program_media.json')))
def U(v): return {'value': v, 'unknown': True}
SP = 'Spring 2027'; FY = '2026–27 full year'
def sec(term, day, time_, start, end, weeks, inst, cap, status, url, loc=None, **kw):
    d = {'term': term, 'day': day, 'time': time_, 'start': start, 'end': end, 'weeks': weeks, 'instructor': inst, 'capacity': cap, 'status': status, 'register_url': url}
    if loc: d['location'] = loc
    d.update(kw); return d
A = 'https://go.asapconnected.com/?org=5521#'
SEM = {'amount': '$480', 'unit': 'per 16-week semester', 'midyear': '', 'dropin': ''}
FULL = {'amount': '$685', 'unit': 'per full year', 'midyear': '', 'dropin': ''}
NOPRE = {'type': 'none', 'text': ''}
SPEC = {
 'cmcb-at-bls': dict(slug='cmcb-at-bls', title='CMCB at BLS', summary='Private and semi-private music lessons at Boston Latin School. Open to the public; BLS students get priority for lesson times.',
   ages={'min': None, 'max': None, 'label': 'Boston Latin School students have priority; open to the public'}, format='private',
   instruments=['clarinet', 'flute', 'violin', 'viola', 'percussion', 'cello', 'bass', 'bassoon'], department='winds-brass-percussion', level='all', next='', prerequisite=NOPRE, audition='',
   location='Boston Latin School', price={'amount': '$61', 'unit': 'per 30-minute private lesson ($88.50 for 45 minutes, $116.75 for 60 minutes; semi-private $37.50 per student for 45 minutes, $50 for 60 minutes)', 'midyear': '', 'dropin': ''},
   sections=[], register_url='https://forms.monday.com/forms/86b1f13b89af25949ceee0351d6dcb5b?r=use1',
   expect=['Lessons in your school, starting right after classes end', 'Priority on lesson times for BLS students', 'Semi-private lessons with a friend or classmate on the same instrument', 'Eligible to apply for CMCB financial aid', 'Access to all CMCB student benefits, including free concerts, events and competitions'],
   materials='', performance='', stale_note='Live page has no schedule, days or room. A duplicate of this page also exists at /cmcb-at-bls/.', skip_expect=True),
 'pathways-intensive': dict(slug='pathways-intensive', title='Pathways Intensive', summary='A full-year Saturday program for teens who love music: four pathways, monthly themes, performances and a personal choice project.',
   ages={'min': 12, 'max': 18, 'label': 'Ages 12–18'}, format='group-class', instruments=[], department='jazz-popular-tech', level='all', next='', prerequisite=NOPRE, audition='',
   location=U('South End'), price=FULL, register_url=A + 'EventID=3024530',
   sections=[sec(FY, 'Saturday', '2:00–3:00 pm', '2026-09-12', '2027-06-05', None, 'Kevin Sullivan', None, 'open', A + 'EventID=3024530')],
   materials='', performance='Students end the year with a personal choice project.', stale_note='Live page says registration is "now open" although the year began on Sept. 12, 2026. It gives no location. The tuition page says grades 6–12; this page says ages 12–18.'),
 'musical-explorers-string-and-sing': dict(slug='musical-explorers-string-and-sing', title='Musical Explorers: String and Sing!', summary='A group class for ages 4–7 that mixes violin and viola with singing, solfege and ear training.',
   ages={'min': 4, 'max': 7, 'label': 'Ages 4–7'}, format='group-class', instruments=['violin', 'viola', 'voice'], department='strings', level='beginner', next='', prerequisite=NOPRE, audition='',
   location='Roxbury', price=SEM, register_url=A + 'CourseID=326676',
   sections=[sec(SP, 'Saturday', '11:00–11:45 am', '', '', 16, 'Kavita Shankar', None, 'open', A + 'CourseID=326676')],
   materials='', performance='A culminating event each semester, plus other performance opportunities at CMCB.', stale_note='Live page says "Spring enrollment" but gives no dates, year or class size.'),
 'beginning-violin': dict(slug='beginning-violin', title='Beginning Violin', summary='A small group class for ages 4–7 that teaches violin technique, rhythm, ear training and basic note reading.',
   ages={'min': 4, 'max': 7, 'label': 'Ages 4–7'}, format='group-class', instruments=['violin'], department='strings', level='beginner', next='', prerequisite=NOPRE, audition='',
   location='South End', price=SEM, register_url=A + 'CourseID=320583',
   sections=[sec(SP, 'Monday', '5:15–6:00 pm', '', '', 16, 'Kavita Shankar', 5, 'open', A + 'CourseID=320583')],
   materials='Students need at least one violin at home or can rent one through CMCB, and will be sized for the right violin. For rental questions, contact Student Services at registration@cmcb.org.',
   performance='Each semester ends with an in-class performance.', stale_note='Live page gives no dates or year for the spring term. Its rental contact is a personal address, replaced here with registration@cmcb.org.'),
 'adult-beginner-band': dict(slug='adult-beginner-band', title='Adult Beginner & Intermediate Band', summary='Two weekly adult bands: a no-experience beginner band on Wednesdays and an intermediate band on Thursdays, both led by Mark Perez.',
   ages={'min': 18, 'max': None, 'label': 'Ages 18+'}, format='ensemble', instruments=['keyboard', 'guitar', 'bass', 'horns', 'voice'], department='jazz-popular-tech', level='all', next='',
   prerequisite={'type': 'none', 'text': 'Beginner band: no prior experience needed. Intermediate band: for people who already play an instrument or sing.'}, audition='',
   location=U('South End'), price={'amount': '$685', 'unit': 'per full year', 'midyear': '$342.50 if you join after February', 'dropin': ''}, register_url=A + 'CourseID=314219',
   sections=[sec(FY, 'Wednesday', '6:00–7:30 pm', '2026-09-09', '2027-06-09', None, 'Mark Perez', None, U('closed'), A + 'CourseID=314219', course='Adult Beginner Band'),
             sec(FY, 'Thursday', '6:00–7:30 pm', '2026-09-10', '2027-06-10', None, 'Mark Perez', None, U('closed'), A + 'CourseID=326130', course='Adult Intermediate Band')],
   materials='Instrument rentals are $65 per semester or $130 for the full year. CMCB can also recommend where to buy an instrument.', performance='Performance opportunities every semester, with solo spots for members who want them.',
   stale_note='Live page says the group "may be joined on a rolling basis" and also "closed for the remainder of this school year", while still showing register buttons. It gives no location.'),
 'musicianship-essentials-for-explorers': dict(slug='musicianship-essentials-for-explorers', title='Musicianship Essentials for Explorers', summary='A friendly, jargon-free music theory and history class for ages 12 and up. No experience required.',
   ages={'min': 12, 'max': None, 'label': 'Ages 12 and above'}, format='group-class', instruments=['music theory'], department='piano-keys', level='beginner', next='intermediate-musicianship-harmony-through-history', prerequisite=NOPRE, audition='',
   location='South End', price=SEM, register_url=A + 'CourseID=328490',
   sections=[sec(SP, 'Saturday', '9:30–10:15 am', '2027-02-06', '2027-06-05', 16, 'Vincent Yang', None, 'open', A + 'CourseID=328490')],
   materials='', performance='', stale_note='', skip_expect=True),
 'introduction-to-music-production-and-live-recording': dict(slug='studio-fundamentals', old_slug='introduction-to-music-production-and-live-recording', title='Studio Fundamentals: Track Creation from Start to Finish', summary='A hands-on studio course for adults: learn a DAW, signal flow and miking, and finish a track from start to finish.',
   ages={'min': 18, 'max': None, 'label': 'Ages 18+'}, format='group-class', instruments=['music production'], department='jazz-popular-tech', level='beginner', next='', prerequisite=NOPRE, audition='',
   location='Roxbury', price=SEM, register_url=A + 'CourseID=379467',
   sections=[sec(SP, 'Wednesday', '7:00–7:45 pm', '2027-02-03', '2027-05-26', 16, 'Dominic Glaude', 5, 'open', A + 'CourseID=379467')],
   materials='', performance='', stale_note='', skip_expect=True),
 'the-basics-of-beat-making': dict(slug='the-modern-producer', old_slug='the-basics-of-beat-making', title='The Modern Producer: Beats & Vocal Recording', summary='A studio course for teens: beatmaking, drum programming, arrangement and optional vocal recording across hip-hop, R&B, Afrobeats and pop.',
   ages={'min': 12, 'max': 18, 'label': 'Ages 12–18'}, format='group-class', instruments=['music production', 'voice'], department='jazz-popular-tech', level='beginner', next='', prerequisite=NOPRE, audition='',
   location='Roxbury', price=SEM, register_url=A + 'CourseID=379465',
   sections=[sec(SP, 'Wednesday', '6:00–6:45 pm', '2027-02-03', '2027-05-26', 16, 'Dominic Glaude', 5, 'open', A + 'CourseID=379465')],
   materials='', performance='', stale_note='', skip_expect=True),
 'elementary-piano': dict(slug='elementary-piano', title='Elementary Piano', summary='The most advanced group class in the Beginning Piano series, for ages 7–12 who already have a piano foundation.',
   ages={'min': 7, 'max': 12, 'label': 'Ages 7–12'}, format='group-class', instruments=['piano'], department='piano-keys', level='intermediate', next='',
   prerequisite={'type': 'recommended', 'text': 'Completion of Beginning Piano II is recommended.'}, audition='',
   location='Roxbury', price=SEM, register_url=A + 'CourseID=307090',
   sections=[sec(SP, 'Thursday', '5:15–6:00 pm', '2027-02-04', '2027-05-27', 16, 'Jimena Zubieta', 5, 'open', A + 'CourseID=307090')],
   materials='Students must have a keyboard or piano at home. Inexpensive electronic toy keyboards are fine for beginners.', performance='',
   stale_note='Live page labels these dates "Spring 2026" (Feb. 4–May 27). The weekdays match 2027, so they are shown as Spring 2027. The live price read "$4 80" (typo).'),
 'chamber-music': dict(slug='chamber-music', title='Chamber Music, Pop & Rock Bands', summary='Small-group chamber music for all ages, levels, instruments and styles. Bring a group or be placed in one after a short audition.',
   ages={'min': None, 'max': None, 'label': 'All ages'}, format='ensemble', instruments=[], department='strings', level='all', next='',
   prerequisite={'type': 'audition', 'text': 'Play for one of our teachers at the start of the year so we can match you to a group.'},
   audition='2026–27 audition dates: Monday, Sept. 14, 6–7:30 pm; Friday, Sept. 18, 6–7:30 pm; Saturday, Sept. 19, 10 am–12 pm. Registrations after Sept. 19 are asked to send a short video audition.',
   location=U('South End'), price={'amount': '', 'unit': 'not stated on the live page', 'midyear': '', 'dropin': ''}, register_url=A + 'EventID=3091738', sections=[],
   materials='', performance='', stale_note='The audition dates listed on the live page have passed (Sept. 2026). The page gives no price, schedule, instructor or location.', skip_expect=True),
 'beginning-ukulele': dict(slug='beginning-ukulele', title='Beginning Ukulele', summary='A small group class for ages 4–7 that teaches string names, finger positions and rhythm on the ukulele.',
   ages={'min': 4, 'max': 7, 'label': 'Ages 4–7'}, format='group-class', instruments=['ukulele'], department='strings', level='beginner', next='', prerequisite=NOPRE, audition='',
   location='South End', price=SEM, register_url=A + 'CourseID=272097',
   sections=[sec(SP, 'Tuesday', '3:45–4:30 pm', '', '', 16, 'Javier Rosario', 5, 'open', A + 'CourseID=272097')],
   materials='Students should have a personal or rental ukulele at home to practice. CMCB has ukuleles for rent.', performance='A culminating event at the end of the semester, with other performance chances at CMCB.',
   stale_note='Live page gives no dates or year for the spring term.'),
 'beginning-piano': dict(slug='beginning-piano', title='Beginning Piano', summary='Two small group classes for ages 4–6: Beginning Piano I introduces rhythm, melody and the music alphabet; II builds on them.',
   ages={'min': 4, 'max': 6, 'label': 'Ages 4–6'}, format='group-class', instruments=['piano'], department='piano-keys', level='beginner', next='elementary-piano',
   prerequisite={'type': 'referral', 'text': 'Beginning Piano I is open to all new students. Beginning Piano II requires completing Beginning Piano I and a teacher recommendation.'}, audition='',
   location='South End', price=SEM, register_url=A + 'CourseID=260603',
   sections=[
     sec(SP, 'Wednesday', '4:30–5:15 pm', '2027-02-03', '2027-05-26', 16, 'Seth Campbell', 5, 'open', A + 'CourseID=260603', 'South End', course='Beginning Piano I'),
     sec(SP, 'Tuesday', '5:00–5:45 pm', U('2027-02-03'), '2027-05-26', 16, 'Jimena Zubieta', 5, 'open', A + 'CourseID=260603', 'Roxbury', course='Beginning Piano I'),
     sec(SP, 'Saturday', '10:00–10:45 am', '2027-02-06', '2027-06-05', 16, 'Seth Campbell', 5, 'open', A + 'CourseID=260603', 'South End', course='Beginning Piano I'),
     sec(SP, 'Tuesday', '3:45–4:30 pm', '2027-02-02', '2027-06-01', 16, 'Jimena Zubieta', 5, 'open', A + 'CourseID=271719', 'Roxbury', course='Beginning Piano II'),
     sec(SP, 'Thursday', '3:45–4:30 pm', '2027-02-04', '2027-05-27', 16, 'Jimena Zubieta', 5, 'open', A + 'CourseID=271719', 'Roxbury', course='Beginning Piano II'),
     sec(SP, 'Saturday', '9:15–10:00 am', '2027-02-06', '2027-06-05', 16, 'Seth Campbell', 5, 'open', A + 'CourseID=271719', 'South End', course='Beginning Piano II')],
   materials='Students should have a keyboard or piano at home. Electronic toy keyboards are fine for beginners.', performance='Each semester ends with an in-class performance.',
   stale_note='Live page labels these dates "Spring 2026". The weekdays match 2027, so they are shown as Spring 2027. The Tuesday Beginning Piano I section lists a Feb. 3 start, which is a Wednesday in 2027 (flagged unknown).'),
 'beginning-guitar': dict(slug='beginning-guitar', title='Beginning Guitar', summary='A small group class for ages 4–7 that teaches classical guitar basics: string names, finger positions and hand coordination.',
   ages={'min': 4, 'max': 7, 'label': 'Ages 4–7'}, format='group-class', instruments=['guitar'], department='strings', level='beginner', next='', prerequisite=NOPRE, audition='',
   location='South End', price=SEM, register_url=A + 'CourseGroupID=64831',
   sections=[sec(SP, 'Tuesday', '4:30–5:15 pm', '', '', 16, 'Javier Rosario', 5, 'open', A + 'CourseGroupID=64831'), sec(SP, 'Wednesday', '4:15–5:00 pm', '', '', 16, 'Javier Rosario', 5, 'open', A + 'CourseGroupID=64831')],
   materials='Students need a guitar at home to practice. CMCB has guitars for rent. For rental questions, contact Student Services at registration@cmcb.org.', performance='A culminating event at the end of the semester, with other performance chances at CMCB.',
   stale_note='Live page gives no dates or year for the spring term. Its rental contact is a personal address, replaced here with registration@cmcb.org.'),
 'beginning-drums-1': dict(slug='beginning-drums-1', title='Beginning Drums I', summary='An introductory percussion class for ages 4–7 to explore rhythm and musicianship hands-on. Instruments are provided in class.',
   ages={'min': 4, 'max': 7, 'label': 'Ages 4–7'}, format='group-class', instruments=['percussion', 'drums'], department='winds-brass-percussion', level='beginner', next='beginning-drums-2', prerequisite=NOPRE, audition='',
   location='South End', price=SEM, register_url=A + 'EventID=3141782',
   sections=[sec(SP, 'Tuesday', '4:30–5:15 pm', '2027-02-02', '2027-06-01', 16, 'Carlos Herrand Pou', 4, 'open', A + 'EventID=3141782')],
   materials='Students use percussion instruments provided by CMCB in class. Practice at home is encouraged.', performance='A culminating event, with other performance chances at CMCB.',
   stale_note='Live page labels these dates "Spring 2026" (Feb. 2–June 1). The weekday matches 2027, so they are shown as Spring 2027.'),
 'intro-to-music-production': dict(slug='sound-explorers', old_slug='intro-to-music-production', title='Sound Explorers: Studio Discovery', summary='A recording-studio introduction for ages 7–12: microphones, found sounds, MIDI controllers and group rhythm tracks.',
   ages={'min': 7, 'max': 12, 'label': 'Ages 7–12'}, format='group-class', instruments=['music production'], department='jazz-popular-tech', level='beginner', next='the-modern-producer', prerequisite=NOPRE, audition='',
   location='Roxbury', price=SEM, register_url=A + 'CourseID=315214',
   sections=[sec(SP, 'Wednesday', '5:00–5:45 pm', '2027-02-03', '2027-05-26', 16, 'Dominic Glaude', None, 'open', A + 'CourseID=315214')],
   materials='CMCB provides iPads for use in class.', performance='Students can present their work at a culminating event each semester and join the annual Young Composers Festival.',
   stale_note='Live page names "Saturday, May 9th" for the Young Composers Festival, a 2026 date; the date was dropped here.'),
 'string-seminar': dict(slug='string-seminar', title='String Seminar', summary='A weekly Saturday seminar on playing and composing for strings, with audition and performance practice and peer feedback.',
   ages={'min': 12, 'max': None, 'label': 'Ages 12+'}, format='seminar', instruments=['violin', 'viola', 'cello', 'bass'], department='strings', level='all', next='', prerequisite=NOPRE, audition='',
   location=U('South End'), price=FULL, register_url=A + 'CourseID=260600',
   sections=[sec(FY, 'Saturday', '1:00–2:00 pm', '2026-09-12', '2027-06-05', None, 'William Shipley', None, 'open', A + 'CourseID=260600')],
   materials='', performance='', stale_note='Live page gives no location or prerequisite.', skip_expect=True),
 'beginning-drums-2': dict(slug='beginning-drums-2', title='Beginning Drums II', summary='A percussion class for ages 7–12: snare drum, marimba, xylophone and ensemble skills. A good step toward private drum lessons.',
   ages={'min': 7, 'max': 12, 'label': 'Ages 7–12'}, format='group-class', instruments=['percussion', 'drums'], department='winds-brass-percussion', level='beginner', next='',
   prerequisite={'type': 'recommended', 'text': 'Beginning Drums I is suggested.'}, audition='',
   location='South End', price=SEM, register_url=A + 'CourseID=270043',
   sections=[sec(SP, 'Monday', '5:15–6:00 pm', '', '', 16, 'Carlos Herrand Pou', None, 'open', A + 'CourseID=270043')],
   materials='Students should have a drum pad at home to practice. CMCB has instruments for rent.', performance='The semester ends with a performance for family and friends.',
   stale_note='Live page gives no dates or year for the spring term.'),
 'wind-seminar': dict(slug='wind-seminar', title='Wind Seminar', summary='A weekly seminar for intermediate to advanced wind players, ages 12–18, with a focus on audition and performance skills.',
   ages={'min': 12, 'max': 18, 'label': 'Ages 12–18'}, format='seminar', instruments=['flute', 'clarinet', 'oboe', 'bassoon', 'saxophone'], department='winds-brass-percussion', level='intermediate', next='',
   prerequisite={'type': 'recommended', 'text': 'Intended for intermediate to advanced wind players.'}, audition='',
   location=U('South End'), price=FULL, register_url=A + 'EventID=3008986',
   sections=[sec(FY, 'Saturday', '2:30–3:30 pm', '2026-09-12', '2027-06-05', None, 'Janet Underhill', None, 'open', A + 'EventID=3008986')],
   materials='', performance='', stale_note='Live page gives no location.', skip_expect=True),
 'musical-theatre-performance': dict(slug='musical-theatre-performance', title='Musical Theatre Performance', summary='A high-energy class for ages 7–12 who love to sing, act and dance: improv, storytelling and songs from Broadway and movie musicals.',
   ages={'min': 7, 'max': 12, 'label': 'Ages 7–12'}, format='group-class', instruments=['voice'], department='voice-theatre', level='beginner', next='', prerequisite={'type': 'none', 'text': 'No experience needed.'}, audition='',
   location='South End', price=SEM, register_url=A + 'CourseID=294169',
   sections=[sec(SP, 'Tuesday', '4:30–5:15 pm', '2027-02-02', '2027-06-01', 16, 'Rosario Rivas', None, 'open', A + 'CourseID=294169')],
   materials='No special materials needed.', performance='Each semester ends with a recital for family and friends.',
   stale_note='Live page labels these dates "Spring 2026" (Feb. 2–June 1). The weekday matches 2027, so they are shown as Spring 2027.'),
 'una-voce': dict(slug='una-voce', title='Una Voce', summary="CMCB's adult chorus: casual, energetic and social. No auditions and no experience required.",
   ages={'min': 18, 'max': None, 'label': 'Ages 18+'}, format='ensemble', instruments=['voice'], department='voice-theatre', level='all', next='', prerequisite={'type': 'none', 'text': 'No auditions and no experience required.'}, audition='',
   location=U('South End'), price={'amount': '$685', 'unit': 'per full year', 'midyear': '$342.50 to join February–June', 'dropin': ''}, register_url=A + 'EventID=3008982',
   sections=[sec(FY, 'Tuesday', '6:30–8:00 pm', '2026-09-15', '2027-06-08', None, 'Kavita Shankar (Director), YJ Jeon (Accompanist)', None, 'open', A + 'EventID=3008982')],
   materials='', performance='', stale_note='Live page still lists 2026–27 registration windows (priority May 6, general June 8), which have passed; they were dropped. It gives no location.', skip_expect=True),
 'cmcb-orchestra': dict(slug='cmcb-orchestra', title='CMCB Orchestra', summary="CMCB's flagship chamber orchestra for string, woodwind, brass and percussion players ages 12 and up. Join at any time during the year.",
   ages={'min': 12, 'max': None, 'label': 'Ages 12+'}, format='ensemble', instruments=['violin', 'viola', 'cello', 'bass', 'woodwinds', 'brass', 'percussion'], department='strings', level='all', next='', prerequisite=NOPRE, audition='',
   location=U('South End'), price=FULL, register_url=A + 'EventID=3008882',
   sections=[sec(FY, 'Saturday', '3:15–5:30 pm', '2026-09-12', '2027-06-05', None, 'Kathleen Berger (Conductor)', None, 'open', A + 'EventID=3008882')],
   materials='', performance='Concerto Competition: members can audition to perform as a soloist with the orchestra.', stale_note='Live page gives no location. No staff page exists for the conductor.', skip_expect=True),
 'private-and-group-instruction': dict(slug='private-lessons', old_slug='private-and-group-instruction', title='Private Lessons', summary='One-on-one lessons on 20+ instruments for ages 5 and up, all levels. Student Services matches you with the right teacher.',
   ages={'min': 5, 'max': None, 'label': 'Ages 5+'}, format='private', instruments=['piano', 'violin', 'viola', 'cello', 'guitar', 'voice', 'flute', 'clarinet', 'saxophone', 'trumpet', 'trombone', 'percussion', 'harp', 'composition', 'music production', 'songwriting', 'music theory'],
   department='piano-keys', level='all', next='', prerequisite=NOPRE, audition='', location=U('South End'),
   price={'amount': '$61', 'unit': 'per 30-minute lesson ($88.50 for 45 minutes, $116.75 for 60 minutes)', 'midyear': '', 'dropin': ''}, sections=[], register_url='https://forms.monday.com/forms/86b1f13b89af25949ceee0351d6dcb5b?r=use1',
   materials='', performance='Department and studio recitals every semester, Performathon, the annual Lapin Competition, and invitations to perform at outside events.',
   expect=['Access to special Saturday workshops and events', 'Department and studio recitals every semester', 'Multiple performance opportunities each year, including Performathon and the annual Lapin Competition', 'Invitations to perform at external events around Boston (paid)', 'Free access to rehearsal space when available', 'Free admission to Community Conversations, Kleshinski concerts, the Young Composers Festival and more', 'A discount for family members when you register other children or adults'],
   faq=[{'q': 'Which instruments and lesson lengths suit each age?', 'a': 'Ages 5–8: 30 minutes; composition, dulcimer, guitar, music production, percussion (drums, xylophone), piano, recorder, tin whistle, ukulele, violin and voice. Ages 9–11: 30 or 45 minutes; all of those plus banjo, cello, clarinet, double bass, flute, harp, saxophone, songwriting, trombone, trumpet and viola. Ages 12+: 30, 45 or 60 minutes; all of those plus bassoon, music theory and oboe. Exceptions are often made, so ask Student Services.'},
        {'q': 'I am a current student. How do I ask for summer lessons?', 'a': 'Current students fill out the "Current Students: Request Summer Private Lessons" form. New students use the New Student Inquiry Form.'}],
   stale_note='Instrument list and age bands come from the live page snapshot. No location is given on the live page.', skip_expect=True),
 'music-therapy': dict(slug='music-therapy', title='Music Therapy', summary='Individual and group music therapy with board-certified music therapists, plus paid music therapy internships.',
   ages={'min': None, 'max': None, 'label': 'Children, adults and seniors'}, format='therapy', instruments=['music therapy'], department='music-therapy', level='all', next='', prerequisite=NOPRE, audition='',
   location='South End', price={'amount': '', 'unit': 'priced like private lessons; reduced tuition available on request', 'midyear': '', 'dropin': ''}, sections=[], register_url='',
   materials='', performance='', stale_note='Live page gives no days, times, therapist names or price. Individual sessions are priced on the tuition page. Its contact line uses a personal email address; here it names the contact (Rachel Chao, Director of Programming, Community Engagement) without the address.', skip_expect=True,
   expect=['Individual sessions with a board-certified music therapist at the South End campus', 'Group sessions in partnership with social services agencies across Boston', 'Paid music therapy internships at CMCB, toward board certification']),
 'intermediate-musicianship-harmony-through-history': dict(slug='intermediate-musicianship-harmony-through-history', title='Intermediate Musicianship: Harmony Through History', summary='An intermediate music theory and history class for ages 12 and up: harmony, form and chromaticism, from Bach to Taylor Swift.',
   ages={'min': 12, 'max': None, 'label': 'Ages 12 and above'}, format='group-class', instruments=['music theory'], department='piano-keys', level='intermediate', next='',
   prerequisite={'type': 'recommended', 'text': 'You should already be able to read notes, count rhythm and hear major and minor keys. Musicianship Essentials for Explorers is a good lead-in.'}, audition='',
   location='South End', price=SEM, register_url=A + 'CourseID=328489',
   sections=[sec(SP, 'Saturday', '1:15–2:00 pm', '2027-02-06', '2027-06-05', 16, 'Vincent Yang', None, 'open', A + 'CourseID=328489')],
   materials='', performance='', stale_note='', skip_expect=True),
 'little-notes': dict(slug='tiny-tunes', old_slug='little-notes', title='Tiny Tunes', summary='Movement-based music for infants, toddlers and their caregivers, led by a board-certified music therapist. Drop in or enroll weekly.',
   ages={'min': 0, 'max': 4, 'label': 'Ages 0–4, with a caregiver'}, format='group-class', instruments=[], department='early-childhood', level='beginner', next='', prerequisite={'type': 'none', 'text': 'Each child must be accompanied by at least one dedicated caregiver.'}, audition='',
   location=U('South End'), price={'amount': '$480', 'unit': 'for 16 weeks, prorated by start date', 'midyear': '', 'dropin': '$30 per session'}, register_url='https://cmcb.asapconnected.com/#CourseID=314217',
   sections=[sec('Fall 2026', 'Friday', '10:30–11:30 am', '2026-09-11', '2027-01-15', U(16), 'Hannah Johnson', 5, 'open', 'https://cmcb.asapconnected.com/#CourseID=314217')],
   materials='', performance='', stale_note='Live page says "all 16 weeks" but Sept. 11 to Jan. 15 is 18 calendar weeks (weeks flagged unknown). It gives no location. Drop-in price appears only on this page.', skip_expect=False),
}
JUNK = re.compile(r'^(For questions|Learn more about tuition|Did You Know|Financial Aid is avail|Curious about|Looking to sign up|Current Students: Priority|New Students: General|Click here if you want|Participants (normally )?may join|Interested in registering|Questions\? Email|Register |New Student Inquiry Form$|Request Private|Current Students: Request|Spring enrollment|Registration is|Class size|Do you play a different|Our BLS Faculty|Benefits as a|\w+ ?(Band)?(Mondays|Tuesdays|Wednesdays|Thursdays|Fridays|Saturdays))', re.I)
def blocks(src):
    s = hc.clean_html(src)
    return [(m.group(1), m.group(0)) for m in re.finditer(r'<(p|h2|h3|ul|ol|blockquote)>.*?</\1>', s, flags=re.S)]
def build(key):
    p = SRC[key]; sp_ = dict(SPEC[key]); sp_.setdefault('old_slug', '')
    bl = blocks(p['content']['rendered']); desc = []; expect = []; mode = 'desc'
    for tag, b in bl:
        t = hc.text_of(b)
        if not t: continue
        if re.match(r'^What to Expect', t):
            mode = 'desc' if SPEC[key].get('skip_expect') else 'expect'; continue
        if re.search(r'\b(Mondays?|Tuesdays?|Wednesdays?|Thursdays?|Fridays?|Saturdays?)\b[, ]+\d{1,2}:\d\d', t) or re.match(r'^(Beginning Piano I{1,2}$|26-27 Audition|(Monday|Friday|Saturday), September|Registrations after|Below is a snapshot|AgesRecommended|She Dwells)', t): continue
        if re.match(r'^(Materials|Prerequisite|Suggested Prerequisite|Requirements)\b', t): mode = 'after'; continue
        if JUNK.match(t) or ('Tuition' in t and ('Age' in t)) or re.search(r'hetobias|rchao@|isaunders', t) or re.match(r'^(Start|Hands-On|Exciting|Skill Dev|Small Group|Pathways for|Interactive|Practice at|Start Creating)', t) and mode == 'desc':
            if mode == 'expect' and re.match(r'^[A-Z][^:]{2,40}:', t): expect.append(t)
            continue
        if mode == 'expect' and (tag == 'ul' or re.match(r'^[A-Z][^:]{2,40}:', t)):
            if tag == 'ul': expect += [hc.text_of(x) for x in re.findall(r'<li>(.*?)</li>', b, flags=re.S)]
            else: expect.append(t)
            continue
        if mode == 'after': continue
        desc.append(b)
    out = dict(sp_)
    skip_expect = out.pop('skip_expect', False)
    if 'expect' not in out: out['expect'] = [] if skip_expect else [re.sub(r'\s+', ' ', x) for x in expect]
    # clean known-stale phrases
    out['expect'] = [re.sub(r'\s*,? and are invited to participate in our annual Young Composers Festival on Saturday, May 9th!?', '', x).strip() for x in out['expect']]
    d = '\n'.join(desc)
    d = re.sub(r'<a href="mailto:(?:rchao|hetobias)@cmcb\.org">(.*?)</a>', r'\1', d)
    for a, b in (('https://cmcb.org/tuition-fees/', '/register/tuition/'), ('https://cmcb.org/financial-aid/', '/register/financial-aid/'), ('https://cmcb.org/how-to-register/', '/register/'),
                 ('https://cmcb.org/about/faculty-staff/', '/about/people/'), ('/about/faculty-staff', '/about/people/')):
        d = d.replace(f'href="{a}"', f'href="{b}"')
    d = re.sub(r'href="https://cmcb\.org/staff/([a-z0-9-]+)/?"', r'href="/about/people/\1/"', d)
    out['description_html'] = d
    out['faq'] = out.get('faq', [])
    m = MEDIA.get(key) or {}
    out['image'] = ''; out['image_alt'] = ''
    url = m.get('url', '')
    if url.startswith('https://cmcb.org/wp-content/uploads/') and not re.search(r'logo|Screenshot', url, re.I):
        name = 'program-' + out['slug']; src = os.path.join(RAW, 'img', name + os.path.splitext(url)[1].lower())
        try:
            if not os.path.exists(src):
                open(src, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()); time.sleep(0.4)
            subprocess.run(['magick', src + '[0]', '-auto-orient', '-strip', '-resize', '1400x>', '-quality', '82', os.path.join(ROOT, 'assets', 'img', name + '.jpg')], check=True, timeout=90, stderr=subprocess.DEVNULL)
            out['image'] = f'assets/img/{name}.jpg'
            out['image_alt'] = (m.get('alt') or '').strip() or f"Students and teachers in the {out['title']} program at Community Music Center of Boston"
        except Exception as e: print('img fail', key, e, file=sys.stderr)
    order = ['slug', 'old_slug', 'title', 'summary', 'description_html', 'ages', 'format', 'instruments', 'department', 'level', 'next', 'prerequisite', 'audition', 'expect', 'materials', 'performance', 'location', 'price', 'sections', 'register_url', 'faq', 'image', 'image_alt', 'stale_note']
    return {k: out[k] for k in order}
res = [build(k) for k in SRC]
assert set(SRC) == set(SPEC), set(SRC) ^ set(SPEC)
json.dump(res, open(os.path.join(ROOT, 'content', 'programs.json'), 'w'), ensure_ascii=False, indent=1)
print(len(res), 'programs;', sum(1 for r in res if r['image']), 'images')
