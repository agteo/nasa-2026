"""Screen a country (default Indonesia) for the districts/provinces where farm-linked burning is highest.

    python pipeline/screen_indonesia.py --iso THA --adm ADM1 --years 2023 2024

Usage:
    set -a; source .env; set +a
    python pipeline/screen_indonesia.py --years 2019 2022 2023

Steps
1. NASA FIRMS VIIRS (S-NPP, standard processing) active-fire detections for an Indonesia bounding box, per year
   (cached in data/raw/screen/firms_idn_<year>.csv). Vegetation fires only, low-confidence dropped.
2. ESA WorldCover 2021 land-cover class at each detection, read from ESA's public cloud-optimised GeoTIFFs at
   reduced resolution (~270 m) — cached per 3°x3° tile in data/raw/screen/wc/.
3. Detections binned to 0.1° cells; each cell assigned to a district by its centre point using
   geoBoundaries ADM2 (simplified) — data/raw/screen/idn_adm2.geojson.
4. Writes data/processed/screen_idn_districts.csv and prints the top districts.

Caveats (say these when presenting results):
- WorldCover 2021 is AFTER the 2019 fires: land that burned and was then farmed may show as cropland/grassland.
- Oil palm and pulpwood plantations are mostly "tree cover", so plantation fires are NOT counted as farm-linked.
- Shrub/grassland and herbaceous wetland on peat are often degraded peat, fallow or land being cleared — farm-linked
  only in part. We report them separately from cropland.
- Cells whose centre is offshore are dropped; that slightly undercounts coastal districts.
"""
import argparse
import csv
import json
import math
import os
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

import numpy as np
import rasterio
import requests

sys.path.insert(0, str(Path(__file__).parent))
from fetch_firms import fetch  # noqa: E402  (5-day chunks, retries, waits out the rate limit)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/screen"
COUNTRIES = {  # bounding boxes for the FIRMS area query
    "IDN": {"west": 95.0, "south": -11.0, "east": 141.0, "north": 6.0},
    "THA": {"west": 97.3, "south": 5.6, "east": 105.7, "north": 20.5},
    "MYS": {"west": 99.6, "south": 0.8, "east": 119.3, "north": 7.4},
}
IDN_BBOX = COUNTRIES["IDN"]
CELL = 0.1
WC_URL = "https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_{tile}_Map.tif"
WC_PX = 1125   # pixels per 3° tile side when reading (~267 m)
GROUP = {10: "tree", 20: "shrub_grass", 30: "shrub_grass", 40: "cropland", 90: "wetland", 95: "wetland"}
GB_API = "https://www.geoboundaries.org/api/current/gbOpen/{iso}/{adm}/"


def firms_year(key: str, year: int, iso: str = "IDN") -> list[dict]:
    f = RAW / f"firms_{iso.lower()}_{year}.csv"
    if f.exists():
        return list(csv.DictReader(f.open()))
    rows = fetch(key, "VIIRS_SNPP_SP", COUNTRIES[iso], date(year, 1, 1), date(year, 12, 31))
    f.parent.mkdir(parents=True, exist_ok=True)
    with f.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"  {year}: {len(rows)} detections fetched", flush=True)
    return rows


def tile_name(lat: float, lon: float) -> str:
    la, lo = math.floor(lat / 3) * 3, math.floor(lon / 3) * 3
    return f"{'N' if la >= 0 else 'S'}{abs(la):02d}{'E' if lo >= 0 else 'W'}{abs(lo):03d}"


def wc_tile(name: str):
    f = RAW / "wc" / f"{name}.npy"
    if f.exists():
        return np.load(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    try:
        with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR"):
            with rasterio.open("/vsicurl/" + WC_URL.format(tile=name)) as src:
                a = src.read(1, out_shape=(WC_PX, WC_PX))
    except Exception as e:  # tile absent (open ocean)
        print(f"  WorldCover {name}: {type(e).__name__}", flush=True)
        a = np.zeros((1, 1), dtype=np.uint8)
    np.save(f, a)
    return a


def landcover(lat: float, lon: float, cache: dict) -> int:
    name = tile_name(lat, lon)
    if name not in cache:
        cache[name] = wc_tile(name)
    a = cache[name]
    if a.shape == (1, 1):
        return 0
    la0, lo0 = math.floor(lat / 3) * 3, math.floor(lon / 3) * 3
    row = min(WC_PX - 1, int((la0 + 3 - lat) / 3 * WC_PX))
    col = min(WC_PX - 1, int((lon - lo0) / 3 * WC_PX))
    return int(a[row, col])


def districts(iso: str = "IDN", adm: str = "ADM2") -> list[dict]:
    f = RAW / ("idn_adm2.geojson" if (iso, adm) == ("IDN", "ADM2") else f"{iso.lower()}_{adm.lower()}.geojson")
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        meta = requests.get(GB_API.format(iso=iso, adm=adm), timeout=60).json()
        url = meta["simplifiedGeometryGeoJSON"]
        f.write_bytes(requests.get(url, timeout=300).content)
    gj = json.loads(f.read_text())
    out = []
    for ft in gj["features"]:
        g = ft["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        xs = [p[0] for poly in polys for p in poly[0]]
        ys = [p[1] for poly in polys for p in poly[0]]
        out.append({"name": ft["properties"].get("shapeName", "?"), "polys": polys,
                    "bbox": (min(xs), min(ys), max(xs), max(ys))})
    return out


def in_ring(x, y, ring):
    inside, j = False, len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-15) + xi:
            inside = not inside
        j = i
    return inside


def which_district(x, y, ds):
    for d in ds:
        b = d["bbox"]
        if not (b[0] <= x <= b[2] and b[1] <= y <= b[3]):
            continue
        for poly in d["polys"]:
            if in_ring(x, y, poly[0]) and not any(in_ring(x, y, h) for h in poly[1:]):
                return d["name"]
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", type=int, nargs="+", default=[2019, 2022, 2023])
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--iso", default="IDN", choices=sorted(COUNTRIES))
    ap.add_argument("--adm", default="ADM2", help="geoBoundaries level: ADM1 = provinces, ADM2 = districts")
    args = ap.parse_args()
    key = os.environ.get("FIRMS_MAP_KEY")
    if not key:
        raise SystemExit("Set FIRMS_MAP_KEY.")

    ds = districts(args.iso, args.adm)
    print(f"{len(ds)} districts loaded", flush=True)
    wc_cache: dict = {}
    # cell -> year -> group -> count
    cells = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for y in args.years:
        rows = firms_year(key, y, args.iso)
        kept = 0
        for r in rows:
            if r.get("type") not in (None, "", "0") or r.get("confidence") == "l":
                continue
            lat, lon = float(r["latitude"]), float(r["longitude"])
            g = GROUP.get(landcover(lat, lon, wc_cache), "other")
            cells[(math.floor(lat / CELL), math.floor(lon / CELL))][y][g] += 1
            kept += 1
        print(f"  {y}: {kept} vegetation detections classified", flush=True)

    groups = ["cropland", "shrub_grass", "wetland", "tree", "other"]
    dist = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for (ci, cj), by_year in cells.items():
        name = which_district((cj + 0.5) * CELL, (ci + 0.5) * CELL, ds)
        if not name:
            continue
        for y, gs in by_year.items():
            for g, n in gs.items():
                dist[name][y][g] += n

    out = ROOT / "data/processed" / ("screen_idn_districts.csv" if (args.iso, args.adm) == ("IDN", "ADM2") else f"screen_{args.iso.lower()}_{args.adm.lower()}.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, by_year in dist.items():
        row = {"district": name}
        for y in args.years:
            for g in groups:
                row[f"{y}_{g}"] = by_year[y][g]
            row[f"{y}_total"] = sum(by_year[y].values())
        row["farm_linked_all_years"] = sum(by_year[y]["cropland"] + by_year[y]["shrub_grass"] for y in args.years)
        row["cropland_all_years"] = sum(by_year[y]["cropland"] for y in args.years)
        row["total_all_years"] = sum(row[f"{y}_total"] for y in args.years)
        rows.append(row)
    rows.sort(key=lambda r: -r["farm_linked_all_years"])
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {out.relative_to(ROOT)}")
    hdr = f"{'district':28} {'farm-linked':>11} {'cropland':>9} {'all':>8} " + " ".join(f"{y:>7}" for y in args.years)
    print(hdr)
    for r in rows[: args.top]:
        print(f"{r['district'][:28]:28} {r['farm_linked_all_years']:>11} {r['cropland_all_years']:>9} {r['total_all_years']:>8} "
              + " ".join(f"{r[f'{y}_total']:>7}" for y in args.years))


if __name__ == "__main__":
    main()
