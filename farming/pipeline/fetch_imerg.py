"""Download NASA GPM IMERG V07 monthly rainfall (0.1°) for each region's box, 2001-2024, via NASA Earthdata cloud OPeNDAP (GES DISC).

Usage:
    python pipeline/fetch_imerg.py data/regions/nakhon_sawan.json data/regions/kedah.json ...

Needs an Earthdata user token in .env as EARTHDATA_TOKEN (sent only to GES DISC as a bearer token, never printed),
and the "NASA GESDISC DATA ARCHIVE" application approved in the Earthdata profile.
Writes data/raw/imerg/<region>.csv with one row per month and grid cell: year, month, lat, lon, mm (monthly total).
build_features.py averages the cells within 8 km of each place (harmonising 0.1° rain to the same place windows
as the MODIS and SMAP samples).
"""
import argparse
import calendar
import csv
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/imerg"
# NASA Earthdata cloud OPeNDAP (Hyrax, DAP4); accepts an EDL bearer token
BASE = ("https://opendap.earthdata.nasa.gov/collections/C2723754851-GES_DISC/granules/"
        "GPM_3IMERGM.07%3A3B-MO.MS.MRG.3IMERG.{y}{m:02d}01-S000000-E235959.{m:02d}.V07B.HDF5.dap.csv")
YEARS = range(2001, 2025)   # complete years; IMERG Final monthly ends Sep 2025 in the archive
PAD = 0.15


def env_token() -> str:
    env = dict(re.findall(r"^([A-Z_]+)=([^\s#]*)", (ROOT / ".env").read_text(), re.M))
    tok = env.get("EARTHDATA_TOKEN", "").strip('"')
    if not tok:
        sys.exit("Set EARTHDATA_TOKEN in .env")
    return tok


def idx(v: float, origin: float) -> int:
    return int((v - origin) // 0.1)


def fetch_month(s: requests.Session, y: int, m: int, box: tuple) -> list:
    i0, i1, j0, j1 = box                                   # lon index range, lat index range
    url = BASE.format(y=y, m=m) + f"?dap4.ce=/Grid/precipitation[0:0][{i0}:{i1}][{j0}:{j1}]"
    for attempt in range(5):
        try:
            r = s.get(url, timeout=120)
            if r.status_code == 200 and "precipitation" in r.text:
                break
            if r.status_code in (401, 403):
                sys.exit(f"GES DISC refused the token (HTTP {r.status_code}). Approve 'NASA GESDISC DATA ARCHIVE' in your Earthdata profile.")
        except requests.RequestException:
            pass
        time.sleep(5 * (attempt + 1))
    else:
        raise RuntimeError(f"IMERG {y}-{m:02d} failed")
    hours = calendar.monthrange(y, m)[1] * 24
    rows = []
    # CSV body: lines like "/Grid/precipitation[0][3], v, v, v" (one line per lon index, values along lat)
    for line in r.text.splitlines():
        mm = re.match(r"\s*/Grid/precipitation\[0\]\[(\d+)\],\s*(.*)", line)
        if not mm:
            continue
        li = int(mm.group(1))
        for lj, v in enumerate(mm.group(2).split(",")):
            v = float(v)
            if v < 0:
                continue
            rows.append((y, m, round(-90 + (j0 + lj + 0.5) * 0.1, 2), round(-180 + (i0 + li + 0.5) * 0.1, 2), round(v * hours, 1)))
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("regions", type=Path, nargs="+")
    args = ap.parse_args()
    s = requests.Session()
    s.headers.update({"Authorization": f"Bearer {env_token()}", "User-Agent": "FieldOfView-hackathon/1.0"})
    OUT.mkdir(parents=True, exist_ok=True)
    for rp in args.regions:
        reg = json.loads(rp.read_text())
        f = OUT / f"{reg['id']}.csv"
        if f.exists():
            print(f"  {reg['id']}: cached")
            continue
        lats = [p["lat"] for p in reg["places"]]
        lons = [p["lon"] for p in reg["places"]]
        box = (idx(min(lons) - PAD, -180), idx(max(lons) + PAD, -180), idx(min(lats) - PAD, -90), idx(max(lats) + PAD, -90))
        jobs = [(y, m) for y in YEARS for m in range(1, 13)]
        with ThreadPoolExecutor(4) as ex:
            parts = list(ex.map(lambda ym: fetch_month(s, ym[0], ym[1], box), jobs))
        with f.open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["year", "month", "lat", "lon", "mm"])
            for p in parts:
                w.writerows(p)
        print(f"  {reg['id']}: {len(jobs)} months, {sum(map(len, parts))} cell-months -> {f.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
