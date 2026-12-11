# How to update the site

You don't need to edit HTML. Every event, class, price, person and news post is stored as plain text in the `content/` folder. When you save a change to the `main` branch, Vercel rebuilds the site and publishes it in about a minute.

| To change… | Edit this file |
|---|---|
| Events and concert series | `content/events.json` |
| Classes, prices, ages, register links | `content/programs.json` |
| Faculty and staff | `content/people.json` |
| News posts | `content/news.json` |
| About, Give, Register, Families and other pages | `content/pages.json` |
| Videos | `content/videos.json` |
| Pictures | `assets/img/` |

## The easy way: in the browser on github.com

1. Open the repository on github.com, then open the file you want, for example `content/events.json`.
2. Click the pencil icon ("Edit this file").
3. Make the change (see the examples below).
4. Click **Commit changes…**, write a short note such as "Spring recital date", and commit to `main`.
5. Go back to the repository's front page. After about a minute, a green check next to your commit means the site is updated. A red X means the change has a mistake (usually a missing comma or quote). When that happens the live site keeps the old version, so nothing breaks. Click the red X, then "Details", to see which line is wrong.

## Examples

**Change a price.** In `content/programs.json`, find the class by its `"title"` and edit `"price"`:

```json
"price": {
  "amount": "$61",
  "unit": "per 30-minute private lesson",
  "midyear": "",
  "dropin": ""
}
```

Some prices also appear as text in `content/pages.json`, for example the private lessons overview and the tuition page (`"/register/tuition/"`). Search that file for the old amount (for example `$61`) and change every copy.

**Add an event.** In `content/events.json`, copy an existing event inside `"events": [ … ]`, paste it after it (with a comma between the two), and change the details:

```json
{
  "slug": "spring-showcase-2027",
  "title": "Spring Showcase",
  "series": "studio-recitals",
  "start": "2027-04-10T18:30",
  "end": "2027-04-10T20:00",
  "all_day": false,
  "category": "recital",
  "venue": { "name": "Allen Hall", "address": "34 Warren Ave, Boston, MA 02116", "online": false },
  "cost": "Free",
  "summary": "One or two sentences about the event.",
  "register_url": "",
  "image": "",
  "image_alt": "",
  "old_url": ""
}
```

- `slug` becomes the web address (`/events/spring-showcase-2027/`). Use lowercase words joined by hyphens, and don't reuse one that already exists.
- Dates use the form `YYYY-MM-DDTHH:MM` with the 24-hour clock.
- `series` must match a `"slug"` in the `"series"` list at the top of the file, or be `""`.
- The site works out by itself whether an event is today (lit window), this week or past.

**Cancel or remove an event.** Delete its `{ … }` block and one comma next to it: the comma before it, or the comma after it if it's the first event in the list. If you get this wrong, a red X appears next to the commit and the live site stays as it was.

**Choose the lead news story.** The big story at the top of News and on the home page is the one with `"lead": true` in `content/news.json` (add it after the story's `"slug"` line, with a comma). Only one story should have it; remove it from the old one. With no `"lead"`, the newest story leads. The update scripts rewrite `news.json`, so add it again after pulling news.

**Mark a fact as not confirmed.** Write the value like this and a small grey source note ("per cmcb.org, Dec 2026") appears next to it, so readers know where the number came from and how old it is:

```json
"amount": { "value": "$61", "unknown": true }
```

Write the plain value again (`"amount": "$61"`) once it's confirmed.

**Translations (Spanish and Chinese).** The site is built three times: English at `/`, Spanish at `/es/`, Simplified Chinese at `/zh/`. The translations live in `content/i18n/es.json` and `content/i18n/zh.json`:

- `"ui"`: buttons, labels and notes, as `"English text": "translation"`. Keep `{n}`, `{x}`, `{date}` and other words in braces exactly as they are.
- `"pages"`, `"programs"`, `"events"`, `"series"`: the translated text of each record, keyed by its address or slug. Only the fields that are listed are translated; everything else (prices, dates, links) comes from the English file, so a price change in `programs.json` shows up in all three languages at once.

When you change English wording, the old translation stays until someone updates it. Anything with no translation simply shows in English. To list what needs translating, run `python3 -I scripts/i18n_extract.py` (content) and `python3 -I scripts/i18n_ui_strings.py` (interface). The style rules and glossary for translators are in `briefs/translation-brief.md`. News posts and staff bios stay in English and say so.

**Add a picture.** Upload it to `assets/img/` (Add file → Upload files), then use `"image": "assets/img/your-file.jpg"` and describe the picture in `"image_alt"`.

## On your own computer

```
git clone <this repository>
cd cmcb-redesign
python3 -I scripts/validate.py   # checks the content files and names any mistake
python3 -I build.py              # builds the site into dist/
python3 -m http.server -d dist 8000
```

Then open http://localhost:8000. You only need Python 3, nothing else. Commit and push to `main` to publish.

## Pulling fresh content from cmcb.org

The scripts in `scripts/` copy the current events, news, classes and people from the live cmcb.org. They overwrite the files in `content/`, so commit any manual edits first. The order is in `briefs/content-notes.md`. After pulling news, run `python3 -I scripts/news_images.py` to download each post's main picture (it needs ImageMagick's `magick` command). Afterwards, set `CONTENT_DATE` near the top of `build.py` to that day. It's the "Facts are from cmcb.org as of" date in the banner.

## If CMCB adopted this for real

Editing JSON works for someone technical. For staff who aren't technical, the next step would be a free visual editor such as Decap CMS or Pages CMS. Either gives a form ("Event title", "Date", "Price") that saves into these same files, with no change to the design.
