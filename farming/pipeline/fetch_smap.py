"""NASA SMAP enhanced L3 surface soil moisture (SPL3SMP_E v006, 9 km EASE-Grid 2.0) at each district, via cloud OPeNDAP.

Usage:
    python pipeline/fetch_smap.py data/regions/nakhon_sawan.json data/regions/kedah.json ...

Needs EARTHDATA_TOKEN in .env (bearer token, sent only to NASA Earthdata hosts, never printed).
For each region and every STEP-th day from 2015-04-01 to 2025-12-31 it requests a small box of the AM (6 am) retrieval
covering the region's districts, and keeps the 9 km cell that contains each district centre.
Writes data/raw/smap/<region>.csv: date, place, sm (m3/m3, -9999 = no retrieval), flag (retrieval_qual_flag).
Daily SMAP sees a given cell about every 2-3 days, so every 3rd day still gives ~10 samples a month before quality
filtering; build_features.py averages the good ones by month.
"""
import argparse
import csv
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import requests
from rasterio.warp import transform

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/smap"
CMR = "https://cmr.earthdata.nasa.gov/search/granules.json"
COLL = "C2938664763-NSIDC_CPRD"
VAR = "/Soil_Moisture_Retrieval_Data_AM/"
# EASE-Grid 2.0 global, 9 km (EPSG:6933)
CELL, X0, Y0, NCOL, NROW = 9008.055210146, -17367530.445161372, 7314540.830638504, 3856, 1624
STEP = 3
START, END = date(2015, 4, 1), date(2025, 12, 31)


def env_token() -> str:
    env = dict(re.findall(r"^([A-Z_]+)=([^\s#]*)", (ROOT / ".env").read_text(), re.M))
    tok = env.get("EARTHDATA_TOKEN", "").strip('"')
    if not tok:
        sys.exit("Set EARTHDATA_TOKEN in .env")
    return tok


def cell(lat: float, lon: float) -> tuple[int, int]:
    xs, ys = transform("EPSG:4326", "EPSG:6933", [lon], [lat])
    return int((Y0 - ys[0]) // CELL), int((xs[0] - X0) // CELL)


def granules() -> dict:
    """{date: opendap url} for SPL3SMP_E v006 (first granule per day)."""
    out, headers = {}, {}
    while True:
        r = requests.get(CMR, params={"collection_concept_id": COLL, "temporal": f"{START}T00:00:00Z,{END}T23:59:59Z",
                                      "page_size": 2000, "sort_key": "start_date"}, headers=headers, timeout=120)
        r.raise_for_status()
        es = r.json()["feed"]["entry"]
        for e in es:
            d = e["time_start"][:10]
            url = next((l["href"] for l in e["links"] if l["href"].startswith("https://opendap.earthdata.nasa.gov")), None)
            if url and d not in out:
                out[d] = url
        sa = r.headers.get("CMR-Search-After")
        if not es or not sa:
            break
        headers = {"CMR-Search-After": sa}
    return out


def parse(text: str, name: str) -> dict:
    vals = {}
    for line in text.splitlines():
        m = re.match(rf"\s*{re.escape(VAR + name)}\[(\d+)\],\s*(.*)", line)
        if m:
            vals[int(m.group(1))] = [float(v) for v in m.group(2).split(",")]
    return vals


def fetch_box(s, url, box):
    r0, r1, c0, c1 = box
    ce = f"{VAR}soil_moisture[{r0}:{r1}][{c0}:{c1}];{VAR}retrieval_qual_flag[{r0}:{r1}][{c0}:{c1}]"
    for attempt in range(5):
        try:
            r = s.get(url + ".dap.csv", params={"dap4.ce": ce}, timeout=120)
            if r.status_code == 200 and "soil_moisture" in r.text:
                return parse(r.text, "soil_moisture"), parse(r.text, "retrieval_qual_flag")
            if r.status_code in (401, 403):
                sys.exit(f"Earthdata refused the token (HTTP {r.status_code}).")
        except requests.RequestException:
            pass
        time.sleep(5 * (attempt + 1))
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("regions", type=Path, nargs="+")
    args = ap.parse_args()
    s = requests.Session()
    s.headers.update({"Authorization": f"Bearer {env_token()}", "User-Agent": "FieldOfView-hackathon/1.0"})
    gs = granules()
    days = sorted(gs)[::STEP]
    print(f"{len(gs)} SMAP granules found; using every {STEP}rd day: {len(days)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    for rp in args.regions:
        reg = json.loads(rp.read_text())
        f = OUT / f"{reg['id']}.csv"
        if f.exists():
            print(f"  {reg['id']}: cached")
            continue
        cells = {p["id"]: cell(p["lat"], p["lon"]) for p in reg["places"]}
        rows = [c[0] for c in cells.values()]
        cols = [c[1] for c in cells.values()]
        box = (min(rows), max(max(rows), min(rows) + 1), min(cols), max(max(cols), min(cols) + 1))   # >= 2x2 (1-cell slices come back empty)

        def one(d):
            res = fetch_box(s, gs[d], box)
            if res is None:
                return []
            sm, fl = res
            out = []
            for pid, (r, c) in cells.items():
                try:
                    out.append((d, pid, sm[r - box[0]][c - box[2]], int(fl[r - box[0]][c - box[2]])))
                except (KeyError, IndexError):
                    pass
            return out

        with ThreadPoolExecutor(8) as ex:
            parts = list(ex.map(one, days))
        n_ok = sum(1 for p in parts if p)
        with f.open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["date", "place", "sm", "flag"])
            for p in parts:
                w.writerows(p)
        print(f"  {reg['id']}: {n_ok}/{len(days)} days fetched, box {box} -> {f.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
