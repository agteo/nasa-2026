"""Turn raw NASA data for one or more regions into indicators + rotation scores for the app.

Usage:
    python pipeline/build_explorer_data.py data/regions/nan.json data/regions/pulang_pisau.json data/regions/kedah.json

Reads per region: data/raw/power/<region>_<point>.csv, data/raw/firms/<region>_*.csv, the region's rotations file
Reads shared:     data/crops.csv
Writes:           app/data.js  (window.FOV_DATA = {...}) so the app works when opened as a local file.

Scoring is rule-based and transparent. Each score carries reason codes + numbers (`reasons`), which the farmer page
turns into sentences in the viewer's language, plus an English sentence (`why`) for the analyst page.
"""
import argparse
import csv
import sys
import json
import math
from collections import defaultdict
from datetime import date
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from screen_indonesia import GROUP, landcover  # noqa: E402  ESA WorldCover class at a point (cached tiles)

ROOT = Path(__file__).resolve().parents[1]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DRY_MM = 50            # a month with < 50 mm rain is treated as dry (agronomic rule of thumb)
HEAT_C = 35            # Tmax above this counts as a heat-stress day
EXTREME_MM = 50        # daily rain above this counts as a very heavy (erosive) rain day
GRID = 0.02            # degrees, hotspot density grid for the analyst map (~2 km)
PLACE_KM = 10          # radius around a place for "fire seen near here"
BAD_YEAR_PCTL = 0.2    # "dry year" = the driest 20% of years for each month
LEVEL = {"low": 1, "medium": 3, "high": 5}
# Satellite checks per place (draft rules of thumb, shown to the user with their numbers; see build_features.py)
SM_DRY = 0.15          # SMAP surface soil moisture (m3/m3) below this in a dry year = topsoil too dry to sow without water
LST_HOT = 40           # MODIS daytime land surface temperature (deg C) at or above this in a hot year = heat stress risk
PH_ACID = 5.0          # SoilGrids topsoil pH below this: legumes need lime / inoculant
CLAY_HEAVY = 45        # SoilGrids topsoil clay % at or above this: upland crops after rice need drainage
SOC_PEAT = 120         # SoilGrids organic carbon g/kg at or above this: organic (peat) soil, texture rules skipped
CROP_CODES = ("legume", "crop", "relay")

CRITERIA = ["no_burn", "soil_n", "cover", "low_risk", "quick_income", "forage"]
CRITERIA_EN = {"no_burn": "Cleaner air (no burning)", "soil_n": "Soil fertility (nitrogen)",
               "cover": "Soil covered in the dry season", "low_risk": "Low risk of crop failure",
               "quick_income": "Quick income", "forage": "Livestock feed"}


# ---------- climate (NASA POWER) ----------
def climate(region: dict) -> dict | None:
    pt = region["points"][0]
    f = ROOT / "data/raw/power" / f"{region['id']}_{pt['id']}.csv"
    if not f.exists():
        return None
    rows = list(csv.DictReader(open(f)))
    days_per_year = defaultdict(int)
    for r in rows:
        days_per_year[r["date"][:4]] += 1
    years = sorted(y for y, n in days_per_year.items() if n >= 360)      # complete years only
    rain_by_ym, wet, heat, extreme = defaultdict(float), defaultdict(list), defaultdict(int), defaultdict(int)
    for r in rows:
        y, m = r["date"][:4], int(r["date"][5:7]) - 1
        if y not in years:
            continue
        if r["PRECTOTCORR"]:
            p = float(r["PRECTOTCORR"])
            rain_by_ym[(y, m)] += p
            if p > EXTREME_MM:
                extreme[m] += 1
        if r["GWETROOT"]:
            wet[m].append(float(r["GWETROOT"]))
        if r["T2M_MAX"] and float(r["T2M_MAX"]) > HEAT_C:
            heat[m] += 1
    n = len(years)
    rain = [round(sum(rain_by_ym[(y, m)] for y in years) / n, 1) for m in range(12)]
    # dry-year view: for each month, the rain that the driest 20% of years got
    rain_bad = []
    for m in range(12):
        vals = sorted(rain_by_ym[(y, m)] for y in years)
        rain_bad.append(round(vals[max(0, math.ceil(BAD_YEAR_PCTL * n) - 1)], 1))
    driest4 = sorted(range(12), key=lambda m: rain[m])[:4]
    by_year_dry = {y: sum(rain_by_ym[(y, m)] for m in driest4) for y in years}
    bad_years = sorted(years, key=lambda y: by_year_dry[y])[:3]
    return {
        "point": pt,
        "years": [years[0], years[-1]],
        "rain_mm": rain,
        "rain_mm_dry_year": rain_bad,
        "root_wetness": [round(sum(wet[m]) / len(wet[m]), 3) if wet[m] else None for m in range(12)],
        "heat_days": [round(heat[m] / n, 1) for m in range(12)],
        "extreme_rain_days": [round(extreme[m] / n, 2) for m in range(12)],
        "dry_months": [m for m in range(12) if rain[m] < DRY_MM],
        "dry_months_dry_year": [m for m in range(12) if rain_bad[m] < DRY_MM],
        "bad_years": sorted(bad_years),
    }


# ---------- fire (FIRMS) ----------
def km(la1, lo1, la2, lo2):
    dy = (la1 - la2) * 111.0
    dx = (lo1 - lo2) * 111.0 * math.cos(math.radians((la1 + la2) / 2))
    return math.hypot(dx, dy)


COARSE = 0.05


def coarse_grid(cells: dict) -> list:
    """Aggregate the ~2 km grid to ~5 km for the farmer page's small fire map."""
    out = defaultdict(int)
    for (la, lo), c in cells.items():
        out[(round(math.floor(la / COARSE) * COARSE + COARSE / 2, 3), round(math.floor(lo / COARSE) * COARSE + COARSE / 2, 3))] += c
    return [[la, lo, c] for (la, lo), c in out.items()]


FARM_DEFAULT = ["cropland", "shrub_grass"]   # land-cover groups counted as farm-linked fire (region can override)


def fires(region: dict) -> tuple[dict, list]:
    out, points = {}, {}
    farm_groups = set(region.get("farm_landcover", FARM_DEFAULT))
    wc_cache: dict = {}
    for source in ("VIIRS_SNPP_SP", "MODIS_SP"):
        f = ROOT / "data/raw/firms" / f"{region['id']}_{source}.csv"
        if not f.exists():
            continue
        by_ym, cells, pts, by_day = defaultdict(int), defaultdict(int), [], defaultdict(int)
        farm_ym, farm_cells = defaultdict(int), defaultdict(int)
        for r in csv.DictReader(open(f)):
            if r.get("type") not in (None, "", "0"):            # presumed vegetation fires only
                continue
            if source.startswith("VIIRS") and r.get("confidence") == "l":
                continue
            d = r["acq_date"]
            y, m = d[:4], int(d[5:7]) - 1
            by_ym[(y, m)] += 1
            by_day[d] += 1
            lat, lon = float(r["latitude"]), float(r["longitude"])
            cell = (round(lat // GRID * GRID + GRID / 2, 3), round(lon // GRID * GRID + GRID / 2, 3))
            cells[cell] += 1
            if source.startswith("VIIRS"):                     # land cover only for the sensor the farmer page uses
                farm = GROUP.get(landcover(lat, lon, wc_cache), "other") in farm_groups
                if farm:
                    farm_ym[(y, m)] += 1
                    farm_cells[cell] += 1
                    pts.append((lat, lon, d))
        years = sorted({y for y, _ in by_ym})
        if not years:
            continue
        n = len(years)
        out[source] = {
            "years": years,
            "monthly_avg": [round(sum(by_ym[(y, m)] for y in years) / n, 1) for m in range(12)],
            "yearly_total": [sum(by_ym[(y, m)] for m in range(12)) for y in years],
            "grid": [[la, lo, c] for (la, lo), c in cells.items()],
            "grid_deg": GRID,
            "coarse": coarse_grid(cells),
            "coarse_deg": COARSE,
            "peak_day": max(by_day, key=by_day.get),
            "peak_day_count": max(by_day.values()),
            "total": sum(by_ym.values()),
            # farm-linked fire only (land cover in farm_groups) — used for the farmer page's facts and small map
            "farm_groups": sorted(farm_groups),
            "farm_total": sum(farm_ym.values()),
            "farm_monthly_avg": [round(sum(farm_ym[(y, m)] for y in years) / n, 1) for m in range(12)],
            "farm_coarse": coarse_grid(farm_cells),
        }
        points[source] = (pts, years)
    # Per-place "fire seen near here": in how many years was fire seen in each month, and when last.
    src = "VIIRS_SNPP_SP" if "VIIRS_SNPP_SP" in points else ("MODIS_SP" if "MODIS_SP" in points else None)
    places = []
    for p in region.get("places", []):
        entry = {**p, "fire": None}
        if src:
            pts, years = points[src]
            seen, count = defaultdict(set), defaultdict(int)
            last = None
            for la, lo, d in pts:
                if abs(la - p["lat"]) > 0.1 or abs(lo - p["lon"]) > 0.1 or km(la, lo, p["lat"], p["lon"]) > PLACE_KM:
                    continue
                seen[int(d[5:7]) - 1].add(d[:4])
                count[int(d[5:7]) - 1] += 1
                last = d if last is None or d > last else last
            entry["fire"] = {"source": src, "km": PLACE_KM, "years": [years[0], years[-1]], "n_years": len(years),
                             "month_years": [len(seen[m]) for m in range(12)],
                             # average detections per year in each month: shows how much, not just whether (presence saturates in dense cropland)
                             "month_avg": [round(count[m] / len(years), 1) for m in range(12)], "last_seen": last}
        places.append(entry)
    return out, places


# ---------- rotation scoring ----------
def season_min_days(crop: dict) -> int | None:
    s = crop["season_days"]
    return None if s == "perennial" else int(s.split("-")[0])


def window_after_harvest(cal: dict, dry_months: list) -> int:
    """Days from the main-crop harvest to the start of the first dry month after it."""
    harvest = date(2001, cal["harvest_month"], cal["harvest_day"])
    order = list(range(harvest.month, 12)) + list(range(0, harvest.month))
    first_dry = next((m for m in order if m in dry_months), None)
    if first_dry is None:
        return 365
    y = 2001 if first_dry >= harvest.month else 2002
    return max(0, (date(y, first_dry + 1, 1) - harvest).days)


def fit(added: list, window: int, window_dry: int, relay: int) -> tuple[int, list, str]:
    """Risk that an added crop fails for lack of water. Returns score, reason codes, English sentence."""
    if not added:
        return 5, [{"code": "nothing_new"}], "Nothing new to fail."
    w, wd = window + relay, window_dry + relay
    sc, reasons, en = [], [], []
    for c in added:
        need = season_min_days(c)
        if need is None or need > 365 or c["root_depth"] == "deep":
            sc.append(3)
            reasons.append({"code": "long_season", "crop": c["crop_id"]})
            en.append(f"{c['name']}: long-season or deep-rooted, so getting it established is the risky part")
        elif need <= wd:
            sc.append(5)
            reasons.append({"code": "fits", "crop": c["crop_id"], "need": need, "window": w})
            en.append(f"{c['name']}: needs ~{need} days and fits the ~{w}-day wet window even in a dry year")
        elif need <= w:
            sc.append(3)
            reasons.append({"code": "fits_normal_not_dry", "crop": c["crop_id"], "need": need, "window": w, "window_dry": wd})
            en.append(f"{c['name']}: needs ~{need} days; fits a normal year (~{w} days) but not a dry year (~{wd} days)")
        else:
            sc.append(1)
            reasons.append({"code": "too_long", "crop": c["crop_id"], "need": need, "window": w})
            en.append(f"{c['name']}: needs ~{need} days, longer than the ~{w}-day wet window")
    return min(sc), reasons, "; ".join(en) + "."


def score_rotations(region: dict, clim: dict, fire: dict, crops: dict, rotations: list) -> tuple[list, dict]:
    cal = region["crop_calendar"]
    window = window_after_harvest(cal, clim["dry_months"])
    window_dry = window_after_harvest(cal, clim["dry_months_dry_year"])
    src = fire.get("VIIRS_SNPP_SP") or fire.get("MODIS_SP")
    mavg = (src.get("farm_monthly_avg") if src and src.get("farm_total") else src["monthly_avg"]) if src else None
    peak_m = max(range(12), key=lambda m: mavg[m]) if src else None
    burn_months = [m for m in range(12) if mavg[m] >= 0.3 * mavg[peak_m]] if src else []
    context = {
        "rainfed_window_days": window, "rainfed_window_days_dry_year": window_dry,
        "fire_peak_month": peak_m, "burn_months": burn_months, "main_crop": cal["main_crop"],
        "bad_years": clim["bad_years"],
    }

    out = []
    for rot in rotations:
        added = [crops[c] for c in rot["added"]]
        relay = rot.get("relay_days", 0)
        s, reasons, why = {}, {}, {}
        burn = rot["residue"] == "burn"

        s["no_burn"] = 0 if burn else 5
        reasons["no_burn"] = [{"code": "burns", "peak_month": peak_m} if burn else {"code": "no_fire", "residue": rot["residue"]}]
        why["no_burn"] = (f"Burning is part of this practice; fire detections peak in {MONTHS[peak_m]}." if burn and src
                          else "Burning is part of this practice." if burn else "No burning.")

        legumes = [c["crop_id"] for c in added if c["n_fixing"] == "yes"]
        s["soil_n"] = 4 if len(legumes) == 1 else 5 if legumes else (2 if rot["residue"] == "mulch" else 1)
        reasons["soil_n"] = ([{"code": "legume", "crops": legumes}] if legumes else
                             [{"code": "straw_returned"}] if rot["residue"] == "mulch" else [{"code": "no_legume"}])
        why["soil_n"] = f"Nitrogen-fixing: {', '.join(legumes)}." if legumes else "No legume."

        cover = max((LEVEL[c["ground_cover"]] for c in added), default=0)
        if added and cover >= 2:
            best = max(added, key=lambda c: LEVEL[c["ground_cover"]])
            reasons["cover"] = [{"code": "crop_cover", "crop": best["crop_id"]}]
        elif rot["residue"] == "mulch":
            cover = max(cover, 2)
            reasons["cover"] = [{"code": "mulch_cover"}]
        else:
            reasons["cover"] = [{"code": "bare", "months": clim["dry_months"]}]
        s["cover"] = cover
        why["cover"] = reasons["cover"][0]["code"].replace("_", " ")

        s["low_risk"], reasons["low_risk"], why["low_risk"] = fit(added, window, window_dry, relay)
        irr = next((e["days"] for q in region["questions"] for o in q["options"] for e in o["effects"] if e["type"] == "window_bonus"), 60)
        s["low_risk_irrigated"], reasons["low_risk_irrigated"], _ = fit(added, window + irr, window_dry + irr, relay)

        if rot.get("extra_income"):
            s["quick_income"], reasons["quick_income"] = 5, [{"code": "extra_income"}]
        elif rot.get("replaces_crop"):                       # swaps out an existing second crop: income is uncertain
            s["quick_income"], reasons["quick_income"] = 3, [{"code": "replaces_crop"}]
        elif any(season_min_days(c) is None for c in added):
            s["quick_income"], reasons["quick_income"] = 1, [{"code": "years_to_income"}]
        elif any(season_min_days(c) > 365 for c in added):
            s["quick_income"], reasons["quick_income"] = 2, [{"code": "over_a_year"}]
        elif not added:
            s["quick_income"], reasons["quick_income"] = 4, [{"code": "same_income"}]
        else:
            s["quick_income"], reasons["quick_income"] = 4, [{"code": "second_crop"}]
        why["quick_income"] = reasons["quick_income"][0]["code"].replace("_", " ")

        forage = rot.get("forage") or any("forage" in c["residue_use"] for c in added)
        s["forage"] = 4 if forage else 1
        reasons["forage"] = [{"code": "forage" if forage else "little_forage"}]
        why["forage"] = "Produces animal feed." if forage else "Little animal feed."

        en = lambda k: rot.get(k, {}).get("en") if isinstance(rot.get(k), dict) else rot.get(k)
        out.append({
            "id": rot["id"], "baseline": rot.get("baseline", False), "residue": rot["residue"],
            "calendar": rot["calendar"], "added": rot["added"], "effort": rot.get("effort", 2), "relay_days": rot.get("relay_days", 0),
            "long_term": rot.get("long_term", False),
            "text": {k: rot[k] for k in ("title", "idea", "start", "need", "labour", "risks", "ask", "why_people", "caveat") if k in rot},
            "scores": s, "reasons": reasons, "why": why,
            # analyst page (English)
            "name": en("title"), "hypothesis": rot.get("hypothesis", ""), "benefits": rot.get("benefits", []),
            "risks": en("risks") or [], "gaps": rot.get("gaps", []),
        })
    return out, context


def crop_months(cal: list) -> tuple[list, int | None]:
    """Months an added annual crop is in the field, and the month it is sown (first crop month after a non-crop month)."""
    ms = [m for m in range(12) if cal[m] in CROP_CODES]
    start = next((m for m in ms if cal[(m - 1) % 12] not in CROP_CODES), ms[0] if ms else None)
    return ms, start


def place_checks(region: dict, rots: list, crops: dict, places: list) -> None:
    """Harmonised satellite features -> per-place rain, risk-of-failure scores and warnings (edits `places` in place).

    Rain: GPM IMERG (0.1°, 8 km around the place) replaces the one NASA POWER point per region for the wet-window
    check, so each district is scored on its own rain. Soil moisture (SMAP), surface heat (MODIS LST) and soil
    (SoilGrids) add reasons and warnings. Every rule and number is passed to the page so it can be shown.
    """
    f = ROOT / "data/processed/features" / f"{region['id']}.json"
    if not f.exists():
        return
    feats = json.loads(f.read_text())["places"]
    cal = region["crop_calendar"]
    irr = next((e["days"] for q in region["questions"] for o in q["options"] for e in o["effects"] if e["type"] == "window_bonus"), 60)
    for p in places:
        ft = feats.get(p["id"]) or {}
        sat = {}
        rain = ft.get("rain_mm")
        if rain:
            sat["rain"] = {"mm": rain["mean"], "dry": rain["pctl"], "years": rain["years"], "dry_years": rain["dry_years"]}
        if ft.get("ndvi"):
            sat["ndvi"] = {"mean": ft["ndvi"]["mean"], "years": ft["ndvi"]["years"]}
        if ft.get("soil_moisture"):
            sat["sm"] = {"mean": ft["soil_moisture"]["mean"], "dry": ft["soil_moisture"]["pctl"], "years": ft["soil_moisture"]["years"]}
        if ft.get("lst_day_c"):
            sat["lst"] = {"mean": ft["lst_day_c"]["mean"], "hot": ft["lst_day_c"]["pctl"]}
        if ft.get("et_mm"):
            sat["et"] = ft["et_mm"]["mean"]
        if ft.get("pet_mm"):
            sat["pet"] = ft["pet_mm"]["mean"]
        if ft.get("soil"):
            sat["soil"] = ft["soil"]
        if ft.get("ecostress"):
            sat["ecostress_obs"] = ft["ecostress"]["clear_obs"]
        if not sat:
            continue
        p["sat"] = sat
        dry = [m for m in range(12) if rain and rain["mean"][m] < DRY_MM] if rain else None
        dry_y = [m for m in range(12) if rain and rain["pctl"][m] < DRY_MM] if rain else None
        if rain:
            p["clim"] = {"dry_months": dry, "dry_months_dry_year": dry_y, "bad_years": [str(y) for y in rain["dry_years"]]}
            w, wd = window_after_harvest(cal, dry), window_after_harvest(cal, dry_y)
            p["window"] = [w, wd]
        soil = sat.get("soil") or {}
        fit_out, warns = {}, {}
        for rot in rots:
            added = [crops[c] for c in rot["added"]]
            ws = []
            ms, start = crop_months(rot["calendar"])
            annual = [c for c in added if season_min_days(c) is not None and season_min_days(c) <= 365]
            if rain and added:
                s1, r1, _ = fit(added, w, wd, rot.get("relay_days", 0))
                s2, r2, _ = fit(added, w + irr, wd + irr, rot.get("relay_days", 0))
                fit_out[rot["id"]] = {"low_risk": s1, "reasons": r1, "low_risk_irrigated": s2, "reasons_irrigated": r2}
            # topsoil too dry at sowing in a dry year (rainfed only; irrigation can wet the seedbed)
            if annual and start is not None and sat.get("sm") and sat["sm"]["dry"][start] is not None \
                    and sat["sm"]["dry"][start] < SM_DRY:
                fo = fit_out.setdefault(rot["id"], {"low_risk": rot["scores"]["low_risk"], "reasons": list(rot["reasons"]["low_risk"]),
                                                    "low_risk_irrigated": rot["scores"]["low_risk_irrigated"],
                                                    "reasons_irrigated": list(rot["reasons"]["low_risk_irrigated"])})
                fo["low_risk"] = max(1, fo["low_risk"] - 1)
                fo["reasons"] = fo["reasons"] + [{"code": "soil_dry_sat", "crop": annual[0]["crop_id"], "month": start,
                                                  "sm": round(sat["sm"]["dry"][start], 2)}]
            if annual and ms and sat.get("lst"):
                hot = [m for m in ms if sat["lst"]["hot"][m] is not None and sat["lst"]["hot"][m] >= LST_HOT]
                if hot:
                    ws.append({"code": "hot_ground", "months": hot, "c": round(max(sat["lst"]["hot"][m] for m in hot))})
            if soil and soil.get("ph") is not None and soil["ph"] < PH_ACID and any(c["n_fixing"] == "yes" for c in added):
                ws.append({"code": "acid_legume", "ph": soil["ph"]})
            if soil and (soil.get("soc_g_kg") or 0) < SOC_PEAT and (soil.get("clay_pct") or 0) >= CLAY_HEAVY and \
                    any(c["crop_id"] not in ("rice", "purun", "sago") and c in annual for c in added) and cal["main_crop"] == "rice":
                ws.append({"code": "heavy_clay", "clay": soil["clay_pct"]})
            if ws:
                warns[rot["id"]] = ws
        if fit_out:
            p["fit"] = fit_out
        if warns:
            p["warns"] = warns


def build_region(path: Path, crops: dict) -> dict | None:
    region = json.loads(path.read_text())
    clim = climate(region)
    if clim is None:
        print(f"  skip {region['id']}: no POWER data yet")
        return None
    fire, places = fires(region)
    rotations = yaml.safe_load(open(ROOT / region["rotations_file"]))
    extra = ROOT / "data/rotations/i18n" / f"{region['id']}.yaml"       # additional languages for the option text
    if extra.exists():
        more = yaml.safe_load(open(extra)) or {}
        for rot in rotations:
            for field, langs in (more.get(rot["id"]) or {}).items():
                rot[field] = {**(rot.get(field) or {}), **langs}
    rots, context = score_rotations(region, clim, fire, crops, rotations)
    evf = ROOT / "data/rotations/evidence.yaml"                         # how proven each option is in its area
    ev = yaml.safe_load(open(evf)) if evf.exists() else {}
    for r in rots:
        if r["id"] in ev:
            r["evidence"] = ev[r["id"]]
    place_checks(region, rots, crops, places)
    print(f"  {region['id']}: fire sources {list(fire)}; context {context}")
    for r in rots:
        print(f"    {r['id']}: {r['scores']}")
    return {"region": region, "climate": clim, "fire": fire, "places": places, "context": context, "rotations": rots}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("regions", type=Path, nargs="+")
    args = ap.parse_args()
    crops = {r["crop_id"]: r for r in csv.DictReader(open(ROOT / "data/crops.csv"))}
    regions = {}
    for p in args.regions:
        r = build_region(p, crops)
        if r:
            regions[r["region"]["id"]] = r
    data = {"months": MONTHS, "criteria": [{"id": c, "label": CRITERIA_EN[c]} for c in CRITERIA],
            "crops": crops, "regions": regions, "default_region": next(iter(regions)),
            "thresholds": {"dry_mm": DRY_MM, "heat_c": HEAT_C, "extreme_mm": EXTREME_MM, "place_km": PLACE_KM, "soc_peat": SOC_PEAT, "sm_dry": SM_DRY, "lst_hot": LST_HOT, "ph_acid": PH_ACID, "clay_heavy": CLAY_HEAVY},
            "built": date.today().isoformat()}
    scr = ROOT / "data/processed/screen_idn_districts.csv"
    if scr.exists():
        rows = list(csv.DictReader(open(scr)))[:12]
        data["idn_screen"] = [{"district": r["district"], "farm_linked": int(r["farm_linked_all_years"]),
                               "cropland": int(r["cropland_all_years"]), "total": int(r["total_all_years"]),
                               "y2019": int(r["2019_total"]), "y2022": int(r["2022_total"]), "y2023": int(r["2023_total"])} for r in rows]
    # Analyst/landing pages get everything; the farmer page gets a slim copy (coarse fire grid only, no crop table).
    full = ROOT / "app/data_explore.js"
    full.write_text("window.FOV_DATA = " + json.dumps(data, separators=(",", ":"), ensure_ascii=False) + ";\n")
    slim = json.loads(json.dumps(data))
    slim.pop("crops", None)
    slim.pop("idn_screen", None)
    for r in slim["regions"].values():
        keep = "VIIRS_SNPP_SP" if "VIIRS_SNPP_SP" in r["fire"] else next(iter(r["fire"]), None)
        r["fire"] = {k: {"years": v["years"], "coarse": v.get("farm_coarse", v["coarse"]), "coarse_deg": v["coarse_deg"],
                         "total": v.get("farm_total", v["total"]), "farm_groups": v.get("farm_groups")} for k, v in r["fire"].items() if k == keep}
        for k in ("root_wetness", "heat_days"):
            r["climate"].pop(k, None)
        for rot in r["rotations"]:
            for k in ("why", "hypothesis", "benefits", "gaps", "name"):
                rot.pop(k, None)
    out = ROOT / "app/data.js"
    out.write_text("window.FOV_DATA = " + json.dumps(slim, separators=(",", ":"), ensure_ascii=False) + ";\n")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB) and {full.relative_to(ROOT)} ({full.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
