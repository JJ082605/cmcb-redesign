"""Write content/i18n/source.json: every translatable text field from content/, in the shape the
translation files (content/i18n/es.json, zh.json) use. build.py lays a translation over the English
record field by field, so a translation file only needs the fields it changes.

Run: python3 -I scripts/i18n_extract.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
C = ROOT / "content"
TEXT = {"title", "lede", "h", "body_html", "image_alt", "note", "summary", "description_html", "expect",
        "label", "unit", "midyear", "dropin", "text", "materials", "performance", "audition", "next",
        "q", "a", "cost", "sections", "faq", "ages", "price", "prerequisite", "eligibility", "paths", "course_notes"}
ALLTEXT = {"paths", "course_notes"}  # dicts whose every value is text (their keys stay English)
CONTAINERS = {"sections", "faq", "ages", "price", "prerequisite"}


def pick(o, key=None):
    """Keep only translatable text, keeping list positions so a translation lines up with its source."""
    if isinstance(o, dict):
        if "value" in o and "unknown" in o:  # {"value": ..., "unknown": true}
            return {"value": o["value"]} if isinstance(o["value"], str) and o["value"].strip() else None
        out = {}
        for k, v in o.items():
            if k in ALLTEXT and isinstance(v, dict):
                p = {kk: vv for kk, vv in v.items() if isinstance(vv, str) and vv.strip()}
            elif k in TEXT:
                p = pick(v, k)
            else:
                continue
            if p not in (None, "", [], {}):
                out[k] = p
        return out
    if isinstance(o, list):
        return [pick(v, key) if isinstance(v, (dict, list)) else v for v in o]
    if isinstance(o, str):
        return o if o.strip() and key not in CONTAINERS else None
    return None


def main():
    pages = json.loads((C / "pages.json").read_text(encoding="utf-8"))
    programs = json.loads((C / "programs.json").read_text(encoding="utf-8"))
    events = json.loads((C / "events.json").read_text(encoding="utf-8"))
    src = {
        "pages": {p: pick(v) for p, v in pages.items() if not p.startswith("/es/")},
        "programs": {p["slug"]: pick(p) for p in programs},
        "events": {e["slug"]: pick(e) for e in events.get("events", [])},
        "series": {s["slug"]: pick(s) for s in events.get("series", [])},
    }
    out = C / "i18n" / "source.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(src, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    main()
