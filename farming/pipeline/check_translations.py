"""Check that every piece of user-facing text exists in all four languages (en, th, id, ms).

Usage:
    python pipeline/check_translations.py        # exits 1 and lists gaps if anything is missing

Checks: interface strings (app/i18n.js), region forms (I18N_REGION) against the questions in data/regions/*.json,
option text in data/rotations (+ data/rotations/i18n overlays, via the built app/data.js), crop names used by any
option, and the landing page (app/landing_i18n.js). Needs Node.js to read the JS files.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ["en", "th", "id", "ms"]
FARMER_FIELDS = ["title", "idea", "start", "need", "labour", "risks", "ask", "why_people", "caveat"]


def load_js(*files):
    code = "global.window={};" + "".join(f"require({json.dumps(str(ROOT / 'app' / f))});" for f in files) + \
           "process.stdout.write(JSON.stringify({I18N:window.I18N,R:window.I18N_REGION,L:window.LANDING,D:window.FOV_DATA}))"
    return json.loads(subprocess.run(["node", "-e", code], capture_output=True, text=True, check=True).stdout)


def keys(o, prefix=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from keys(v, f"{prefix}.{k}" if prefix else k)
    else:
        yield prefix, o


def main() -> int:
    js = load_js("i18n.js", "landing_i18n.js", "data.js")
    gaps = []
    # 1. interface strings and landing page: same keys, non-empty, same list lengths
    for name, table in (("app/i18n.js I18N", js["I18N"]), ("app/landing_i18n.js", js["L"])):
        en = dict(keys(table["en"]))
        for lang in LANGS[1:]:
            other = dict(keys(table.get(lang, {})))
            for k, v in en.items():
                if k.startswith("_") or k in ("draft", "draft_note", "draft_short"):
                    continue
                if k not in other or (v and other[k] in ("", None)):
                    gaps.append(f"{name}: {lang} missing '{k}'")
                elif isinstance(v, list) and len(v) != len(other[k]):
                    gaps.append(f"{name}: {lang} '{k}' has {len(other[k])} items, en has {len(v)}")
    # 2. region forms
    for rp in sorted((ROOT / "data/regions").glob("*.json")):
        reg = json.loads(rp.read_text()); rid = reg["id"]; rr = js["R"].get(rid)
        if not rr:
            gaps.append(f"I18N_REGION: no entry for region {rid}"); continue
        for field in ("area", "system"):
            for lang in LANGS:
                if not (rr.get(field) or {}).get(lang):
                    gaps.append(f"I18N_REGION.{rid}.{field}: missing {lang}")
        for q in reg["questions"]:
            qt = rr.get("q", {}).get(q["id"])
            if not qt:
                gaps.append(f"I18N_REGION.{rid}: no text for question '{q['id']}'"); continue
            for lang in LANGS:
                if not qt.get(lang):
                    gaps.append(f"I18N_REGION.{rid}.q.{q['id']}: missing {lang}")
                for o in q["options"]:
                    if not qt.get("o", {}).get(o["v"], {}).get(lang):
                        gaps.append(f"I18N_REGION.{rid}.q.{q['id']}.{o['v']}: missing {lang}")
        for g in reg.get("goals", []):
            for lang in LANGS:
                if g not in js["I18N"][lang].get("goals", {}) and not (rr.get("goals", {}).get(g) or {}).get(lang):
                    gaps.append(f"goal '{g}' ({rid}): missing {lang}")
        for p in reg.get("places", []):
            if not p["name"].get("en"):
                gaps.append(f"{rid} place {p['id']}: no English name")
    # 3. option text (from the built data, so overlays are included)
    for rid, r in js["D"]["regions"].items():
        for rot in r["rotations"]:
            for f in FARMER_FIELDS:
                v = rot["text"].get(f)
                if v is None:
                    continue
                en = v.get("en")
                for lang in LANGS:
                    if not v.get(lang):
                        gaps.append(f"{rid}/{rot['id']}.{f}: missing {lang}")
                    elif isinstance(en, list) and len(v[lang]) != len(en):
                        gaps.append(f"{rid}/{rot['id']}.{f}: {lang} has {len(v[lang])} items, en has {len(en)}")
            for c in rot["added"] + [r["context"]["main_crop"]]:
                for lang in LANGS:
                    if c not in js["I18N"][lang]["crops"]:
                        gaps.append(f"crop name '{c}': missing {lang}")
    gaps = sorted(set(gaps))
    if gaps:
        print(f"{len(gaps)} translation gaps:")
        print("\n".join("  " + g for g in gaps))
        return 1
    print("All user-facing text is present in en, th, id and ms.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
