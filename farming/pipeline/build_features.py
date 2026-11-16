"""Harmonise NASA land, water and soil data to one analysis grid: place (8 km around it, farm land only) x calendar month.

Usage:
    python pipeline/build_features.py data/regions/nakhon_sawan.json ...

Inputs (any missing source is skipped, so the app still builds):
    data/processed/feature_points.csv     farm sample points (fetch_appeears.py points)
    data/raw/appeears/fov_land/*.csv      MODIS NDVI 250 m/16-day, LST 1 km/8-day, ET+PET 500 m/8-day
    data/raw/appeears/fov_smap/*.csv      SMAP enhanced L3 surface soil moisture, 9 km/daily (AM overpass)
    data/raw/appeears/fov_ecostress/*.csv ECOSTRESS LST 70 m, irregular (coverage check only)
    data/raw/imerg/<region>.csv           GPM IMERG V07 monthly rain, 0.1° (fetch_imerg.py)
    data/raw/soilgrids/<region>/*.tif     SoilGrids 2.0 topsoil, 250 m (fetch_soilgrids.py)

How each resolution is brought to the grid
    space: point products are sampled at the same farm points (up to 16 per place) and averaged;
           gridded products (IMERG 0.1°, SoilGrids 250 m) are averaged over cells/pixels inside the 8 km disc,
           SoilGrids only on farm-type ESA WorldCover pixels.
    time:  each composite is assigned to the month containing its middle day (8-day +4 d, 16-day +8 d);
           daily SMAP is averaged per month; then each calendar month is averaged over 2015-2025 (rain 2001-2025)
           and a dry-year value is taken as the 20th percentile across years (80th for temperature).
    quality: MODIS pixel reliability 0-1 only; LST QC bits 0-1 <= 1; ET fill values dropped;
           SMAP retrieval_qual_flag bit 0 == 0 (recommended quality) only.
Output: data/processed/features/<region>.json, read by build_explorer_data.py.
"""
import argparse
import calendar
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import rasterio

sys.path.insert(0, str(Path(__file__).resolve().parent))
from screen_indonesia import GROUP, landcover  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
OUT = ROOT / "data/processed/features"
RADIUS_KM = 8
FARM_DEFAULT = ["cropland", "shrub_grass"]
DRY_PCTL = 0.2


def km(la1, lo1, la2, lo2):
    k = math.cos(math.radians((la1 + la2) / 2))
    return math.hypot((la1 - la2) * 111.32, (lo1 - lo2) * 111.32 * k)


def pctl(vals, q):
    v = sorted(vals)
    return v[max(0, math.ceil(q * len(v)) - 1)] if v else None


def r(x, nd=1):
    return None if x is None else round(x, nd)


def climatology(by_ym: dict, dry_q: float | None = DRY_PCTL, nd=1) -> dict:
    """by_ym[(year, month0)] = value -> 12 monthly means (+ dry/hot-year percentile), with year counts."""
    out, dry, nyrs = [], [], []
    for m in range(12):
        vals = [v for (y, mm), v in by_ym.items() if mm == m]
        out.append(r(statistics.fmean(vals), nd) if vals else None)
        dry.append(r(pctl(vals, dry_q), nd) if vals and dry_q is not None else None)
        nyrs.append(len(vals))
    years = sorted({y for y, _ in by_ym})
    res = {"mean": out, "years": [years[0], years[-1]] if years else None, "n_years": nyrs}
    if dry_q is not None:
        res["pctl"] = dry
    return res


# ---------- AppEEARS point CSVs ----------
def read_appeears(task: str) -> dict:
    """{product: rows} from the task's CSVs."""
    d = RAW / "appeears" / task
    out = {}
    for f in sorted(d.glob("*.csv")) if d.exists() else []:
        rows = list(csv.DictReader(f.open()))
        if rows:
            prod = next((c.split("_")[0] for c in rows[0]
                         if c.startswith(("MOD", "SPL", "ECO")) and not c.startswith("MODIS_")), f.stem)
            out[prod] = rows
    return out


def col(row: dict, suffix: str) -> str | None:
    return next((k for k in row if k.endswith(suffix)), None)


def mid_month(d: str, half: int) -> tuple[int, int]:
    x = date.fromisoformat(d[:10]) + timedelta(days=half)
    return x.year, x.month - 1


def point_series(rows, value_sfx, half, ok, scale=None, per_day=None):
    """-> {point_id: {(y, m): [values]}} after quality filter `ok(row)`."""
    if not rows:
        return {}
    vc = col(rows[0], value_sfx)
    s = defaultdict(lambda: defaultdict(list))
    for row in rows:
        v = row.get(vc)
        if v in (None, "", "NaN") or not ok(row):
            continue
        v = float(v)
        if scale:
            v = scale(v)
        if v is None:
            continue
        s[row["ID"]][mid_month(row["Date"], half)].append(v)
    return s


def place_monthly(series: dict, pids: list, agg=statistics.fmean) -> dict:
    """Average per point per month first (so a point with many dates doesn't dominate), then across points."""
    by = defaultdict(list)
    for pid in pids:
        for ym, vals in series.get(pid, {}).items():
            by[ym].append(agg(vals))
    return {ym: statistics.fmean(v) for ym, v in by.items()}


def qa_bits(row, sfx):
    c = col(row, sfx)
    try:
        return int(float(row[c])) if c and row[c] not in ("", "NaN") else None
    except ValueError:
        return None


def land_features(points_by_place: dict) -> dict:
    land = read_appeears("fov_ndvi") or read_appeears("fov_land")
    smap = read_appeears("fov_smap")
    eco = read_appeears("fov_ecostress")
    nd = land.get("MOD13A3") or land.get("MOD13Q1")
    lst = land.get("MOD11A2")
    et = land.get("MOD16A2GF")
    sm = smap.get("SPL3SMP")
    ec = eco.get("ECO")

    def ndvi_scale(v):
        v = v * 0.0001 if abs(v) > 1.5 else v
        return v if -0.2 <= v <= 1 else None

    def lst_scale(v):
        k = v * 0.02 if v > 1000 else v
        return k - 273.15 if 250 < k < 350 else None

    def et_scale(v):
        v = v * 0.1 if v > 3276.0 / 0.1 * 0.01 and v > 400 else v   # AppEEARS usually returns scaled values
        return None if v >= 3276.0 or v < 0 else v

    S = {}
    if nd and col(nd[0], "_1_km_monthly_NDVI"):                    # MOD13A3: monthly composites, dated the 1st
        S["ndvi"] = point_series(nd, "_1_km_monthly_NDVI", 0,
                                 lambda r_: (qa_bits(r_, "_1_km_monthly_pixel_reliability") or 0) in (0, 1), ndvi_scale)
    elif nd:
        S["ndvi"] = point_series(nd, "_250m_16_days_NDVI", 8,
                                 lambda r_: (qa_bits(r_, "_250m_16_days_pixel_reliability") or 0) in (0, 1), ndvi_scale)
    if lst:
        S["lst"] = point_series(lst, "LST_Day_1km", 4, lambda r_: ((qa_bits(r_, "QC_Day") or 0) & 3) <= 1, lst_scale)
    if et:
        S["et"] = point_series(et, "_ET_500m", 4, lambda r_: True, et_scale)
        S["pet"] = point_series(et, "_PET_500m", 4, lambda r_: True, et_scale)
    if sm:
        S["sm"] = point_series(sm, "AM_soil_moisture", 0,
                               lambda r_: ((qa_bits(r_, "AM_retrieval_qual_flag") or 0) & 1) == 0,
                               lambda v: v if 0 < v < 0.7 else None)
    if ec:
        S["eco"] = point_series(ec, "_LST", 0, lambda r_: (qa_bits(r_, "_cloud") or 0) == 0,
                                lambda v: v - 273.15 if 250 < v < 350 else None)

    # SMAP from fetch_smap.py (cloud OPeNDAP): data/raw/smap/<region>.csv, one 9 km cell per place
    for f in sorted((RAW / "smap").glob("*.csv")) if (RAW / "smap").exists() else []:
        sm_s = S.setdefault("sm", {})
        for row in csv.DictReader(f.open()):
            v, flag = float(row["sm"]), int(row["flag"])
            if not (0 < v < 0.7) or flag & 1:                    # bit 0 set = not recommended quality
                continue
            d = date.fromisoformat(row["date"])
            sm_s.setdefault(f"{f.stem}__{row['place']}__c", defaultdict(list))[(d.year, d.month - 1)].append(v)
    out = {}
    for key, pts in points_by_place.items():
        farm, centre = pts["farm"], pts["centre"]
        f = {}
        if "ndvi" in S:
            f["ndvi"] = climatology(place_monthly(S["ndvi"], farm), None, 2)
        if "lst" in S:
            f["lst_day_c"] = climatology(place_monthly(S["lst"], farm), 0.8, 1)
        for k, src in (("et", "et_mm"), ("pet", "pet_mm")):
            if k in S:
                # 8-day totals -> mm/day -> mm in that month
                daily = {pid: {ym: [v / 8 for v in vals] for ym, vals in d.items()} for pid, d in S[k].items()}
                pm = place_monthly(daily, farm)
                f[src] = climatology({ym: v * calendar.monthrange(ym[0], ym[1] + 1)[1] for ym, v in pm.items()}, DRY_PCTL, 0)
        if "sm" in S:
            f["soil_moisture"] = climatology(place_monthly(S["sm"], centre), DRY_PCTL, 3)
            f["soil_moisture"]["n_days"] = sum(len(v) for pid in centre for v in S["sm"].get(pid, {}).values())
        if "eco" in S:
            n = sum(len(v) for pid in centre for v in S["eco"].get(pid, {}).values())
            f["ecostress"] = {"clear_obs": n, "years": [2019, 2025]}
        # drop layers with no data at this place (e.g. a source not yet downloaded for its region)
        out[key] = {k: v for k, v in f.items() if not (isinstance(v, dict) and "mean" in v and all(x is None for x in v["mean"]))}
    return out


# ---------- GPM IMERG ----------
def imerg_features(region: dict) -> dict:
    f = RAW / "imerg" / f"{region['id']}.csv"
    if not f.exists():
        return {}
    rows = list(csv.DictReader(f.open()))
    out = {}
    for p in region["places"]:
        by = defaultdict(list)
        for row in rows:
            la, lo = float(row["lat"]), float(row["lon"])
            if abs(la - p["lat"]) < 0.15 and abs(lo - p["lon"]) < 0.15 and km(la, lo, p["lat"], p["lon"]) <= RADIUS_KM + 5.6:
                by[(int(row["year"]), int(row["month"]) - 1)].append(float(row["mm"]))
        if by:
            ym_mean = {ym: statistics.fmean(v) for ym, v in by.items()}
            c = climatology(ym_mean, DRY_PCTL, 0)
            c["cells"] = max(len(v) for v in by.values())
            # the three years with the least rain in the four driest months (same rule as the NASA POWER climate)
            driest4 = sorted(range(12), key=lambda m: c["mean"][m])[:4]
            years = sorted({y for y, _ in ym_mean})
            c["dry_years"] = sorted(sorted(years, key=lambda y: sum(ym_mean.get((y, m), 0) for m in driest4))[:3])
            out[p["id"]] = c
    return out


# ---------- SoilGrids ----------
DEPTHS = [("0-5cm", 5), ("5-15cm", 10), ("15-30cm", 15)]
SCALE = {"clay": 0.1, "sand": 0.1, "soc": 0.1, "phh2o": 0.1}   # -> %, %, g/kg, pH


def texture(clay, sand):
    if clay >= 40:
        return "clay"
    if sand >= 70:
        return "sandy"
    if clay >= 27:
        return "clay_loam"
    if sand >= 50:
        return "sandy_loam"
    return "loam"


def soil_features(region: dict) -> dict:
    d = RAW / "soilgrids" / region["id"]
    if not d.exists():
        return {}
    groups = set(region.get("farm_landcover", FARM_DEFAULT))
    cache, out = {}, {}
    arrays = {}
    for prop in SCALE:
        layers = []
        for depth, w in DEPTHS:
            f = d / f"{prop}_{depth}.tif"
            if not f.exists():
                break
            with rasterio.open(f) as src:
                layers.append((src.read(1).astype(float), w, src.transform))
        if len(layers) == len(DEPTHS):
            arrays[prop] = layers
    if not arrays:
        return {}
    for p in region["places"]:
        vals = defaultdict(list)
        first = next(iter(arrays.values()))
        a0, _, tr = first[0]
        dlat, dlon = RADIUS_KM / 111.32, RADIUS_KM / (111.32 * math.cos(math.radians(p["lat"])))
        r0, c0 = ~tr * (p["lon"] - dlon, p["lat"] + dlat)
        r1, c1 = ~tr * (p["lon"] + dlon, p["lat"] - dlat)
        cols, rows_ = range(max(0, int(r0)), min(a0.shape[1], int(r1) + 1)), range(max(0, int(c0)), min(a0.shape[0], int(c1) + 1))
        npx = 0
        for i in rows_:
            for j in cols:
                lo, la = tr * (j + 0.5, i + 0.5)
                if km(la, lo, p["lat"], p["lon"]) > RADIUS_KM:
                    continue
                if GROUP.get(landcover(la, lo, cache), "other") not in groups:
                    continue
                ok = True
                px = {}
                for prop, layers in arrays.items():
                    vs = [(a[i, j], w) for a, w, _ in layers]
                    if any(v <= 0 for v, _ in vs):
                        ok = False
                        break
                    px[prop] = sum(v * w for v, w in vs) / sum(w for _, w in vs) * SCALE[prop]
                if ok:
                    npx += 1
                    for k, v in px.items():
                        vals[k].append(v)
        if npx:
            m = {k: statistics.median(v) for k, v in vals.items()}
            out[p["id"]] = {"clay_pct": r(m.get("clay"), 0), "sand_pct": r(m.get("sand"), 0), "soc_g_kg": r(m.get("soc"), 1),
                            "ph": r(m.get("phh2o"), 1), "texture": texture(m.get("clay", 0), m.get("sand", 0)),
                            "depth_cm": "0-30", "pixels": npx}
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("regions", type=Path, nargs="+")
    args = ap.parse_args()
    pts = defaultdict(lambda: {"farm": [], "centre": []})
    pf = ROOT / "data/processed/feature_points.csv"
    if pf.exists():
        for row in csv.DictReader(pf.open()):
            pts[f"{row['region']}__{row['place']}"][row["kind"]].append(row["id"])
    land = land_features(pts) if pts else {}
    OUT.mkdir(parents=True, exist_ok=True)
    for rp in args.regions:
        reg = json.loads(rp.read_text())
        rain, soil = imerg_features(reg), soil_features(reg)
        places = {}
        for p in reg["places"]:
            f = dict(land.get(f"{reg['id']}__{p['id']}", {}))
            if p["id"] in rain:
                f["rain_mm"] = rain[p["id"]]
            if p["id"] in soil:
                f["soil"] = soil[p["id"]]
            f["farm_points"] = len(pts[f"{reg['id']}__{p['id']}"]["farm"]) if pts else 0
            places[p["id"]] = f
        o = OUT / f"{reg['id']}.json"
        o.write_text(json.dumps({"region": reg["id"], "radius_km": RADIUS_KM, "places": places}, indent=1))
        have = sorted({k for f in places.values() for k in f if k != "farm_points"})
        print(f"  {reg['id']}: {len(places)} places; layers {have}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
