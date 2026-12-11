"""Give every news post its picture: the post's featured image on cmcb.org, or else the first picture
in the article. Updates content/news.json in place and saves images to assets/img/news-*.jpg.
Press items (links to outside coverage) keep no picture, as before.

Run: python3 -I scripts/news_images.py   (needs ImageMagick's `magick`)
"""
import html
import json
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEWS = ROOT / "content" / "news.json"
TMP = ROOT / "research" / "raw" / "img"
UA = {"User-Agent": "Mozilla/5.0 (concept-site image fetch)"}
API = "https://cmcb.org/wp-json/wp/v2/news?per_page=100&page={}&_embed=wp:featuredmedia&_fields=slug,content,_links,_embedded"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def main():
    news = json.loads(NEWS.read_text(encoding="utf-8"))
    live = {}
    for page in range(1, 5):
        try:
            batch = json.loads(get(API.format(page)))
        except Exception:
            break
        if not batch:
            break
        for n in batch:
            live[n["slug"]] = n
        time.sleep(0.5)
    TMP.mkdir(parents=True, exist_ok=True)
    added = 0
    for rec in news:
        if rec.get("image") or rec.get("type") == "press" or rec["slug"] not in live:
            continue
        n = live[rec["slug"]]
        media = ((n.get("_embedded") or {}).get("wp:featuredmedia") or [{}])[0]
        url, alt = media.get("source_url"), text(media.get("alt_text", ""))
        if not url:
            m = re.search(r'<img[^>]+src="(https://cmcb\.org/wp-content/uploads/[^"]+)"[^>]*>', n["content"]["rendered"])
            if m:
                url = m.group(1)
                a = re.search(r'alt="([^"]*)"', m.group(0))
                alt = text(a.group(1)) if a else ""
        if not url or not url.startswith("https://cmcb.org/wp-content/uploads/"):
            continue
        name = f"news-{rec['slug'][:50]}"
        src = TMP / (name + (Path(url).suffix.lower() or ".jpg"))
        dst = ROOT / "assets" / "img" / (name + ".jpg")
        try:
            if not src.exists():
                src.write_bytes(get(url))
                time.sleep(0.4)
            subprocess.run(["magick", f"{src}[0]", "-auto-orient", "-strip", "-resize", "1200x>", "-quality", "78", str(dst)],
                           check=True, timeout=90, stderr=subprocess.DEVNULL)
        except Exception as e:
            print("skip", rec["slug"], e, file=sys.stderr)
            continue
        rec["image"] = f"assets/img/{name}.jpg"
        rec["image_alt"] = alt or f'Picture for the story "{rec["title"]}"'
        added += 1
    NEWS.write_text(json.dumps(news, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"added {added} pictures; {sum(1 for r in news if r.get('image'))} of {len(news)} posts now have one")


if __name__ == "__main__":
    main()
