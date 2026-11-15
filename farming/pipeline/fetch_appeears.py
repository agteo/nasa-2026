"""Sample NASA land products at farm points around each place, through NASA AppEEARS (needs an Earthdata login).

Usage:
    python pipeline/fetch_appeears.py points  data/regions/*.json     # write data/processed/feature_points.csv (no login)
    python pipeline/fetch_appeears.py submit                          # submit the three point tasks
    python pipeline/fetch_appeears.py wait                            # poll until done, then download the CSVs

Harmonisation, step 1 (space): every product is sampled at the SAME points, so 250 m NDVI, 500 m ET, 1 km LST,
9 km SMAP and 70 m ECOSTRESS all describe the same farmland. Points are chosen on farm-type ESA WorldCover land
(the same `farm_landcover` groups as the fire filter) within 8 km of each place, on a ~2 km lattice.
Step 2 (time) is in build_features.py: 8-day, 16-day and daily values -> calendar months -> 2015-2025 climatology
and a dry-year (driest fifth) value.

Login: EARTHDATA_USERNAME / EARTHDATA_PASSWORD from .env (or ~/.netrc, machine urs.earthdata.nasa.gov); AppEEARS
does not accept EDL user tokens. They are sent only to the AppEEARS login endpoint and never printed.
Task ids are kept in data/raw/appeears/tasks.json so `wait` can resume.
"""
import argparse
import csv
import json
import math
import netrc
import re
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from screen_indonesia import GROUP, landcover  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
API = "https://appeears.earthdatacloud.nasa.gov/api"
RAW = ROOT / "data/raw/appeears"
POINTS = ROOT / "data/processed/feature_points.csv"
FARM_DEFAULT = ["cropland", "shrub_grass"]
RADIUS_KM = 8
STEP_KM = 2
PER_PLACE = 16
START, END = "01-01-2015", "12-31-2025"

TASKS = {
    # name: (which points, date range, layers)
    # Monthly 1 km NDVI. (The 16-day 250 m NDVI, 8-day LST and ET, SMAP and ECOSTRESS requests were too slow to finish
    # in AppEEARS before the deadline; SMAP now comes from fetch_smap.py via cloud OPeNDAP.)
    "fov_ndvi": ("farm", ("01-01-2015", "12-31-2024"), [
        ("MOD13A3.061", "_1_km_monthly_NDVI"), ("MOD13A3.061", "_1_km_monthly_pixel_reliability"),
    ]),
}


def make_points(region_files: list[Path]) -> None:
    cache, rows = {}, []
    for rp in region_files:
        reg = json.loads(rp.read_text())
        groups = set(reg.get("farm_landcover", FARM_DEFAULT))
        for p in reg["places"]:
            k = math.cos(math.radians(p["lat"]))
            cand = []
            n = int(RADIUS_KM // STEP_KM)
            for i in range(-n, n + 1):
                for j in range(-n, n + 1):
                    dy, dx = i * STEP_KM, j * STEP_KM
                    if dx * dx + dy * dy > RADIUS_KM ** 2:
                        continue
                    la, lo = p["lat"] + dy / 111.32, p["lon"] + dx / (111.32 * k)
                    if GROUP.get(landcover(la, lo, cache), "other") in groups:
                        cand.append((dx * dx + dy * dy, la, lo))
            cand.sort()
            # spread the picks over the whole disc, not just the centre
            pick = [cand[round(i * (len(cand) - 1) / (PER_PLACE - 1))] for i in range(PER_PLACE)] if len(cand) > PER_PLACE else cand
            pick = sorted(set(pick))
            base = f"{reg['id']}__{p['id']}"
            rows.append({"id": f"{base}__c", "region": reg["id"], "place": p["id"], "kind": "centre", "lat": p["lat"], "lon": p["lon"]})
            for q, (_, la, lo) in enumerate(pick):
                rows.append({"id": f"{base}__{q:02d}", "region": reg["id"], "place": p["id"], "kind": "farm",
                             "lat": round(la, 5), "lon": round(lo, 5)})
            print(f"  {base}: {len(pick)} farm points (of {len(cand)} farm lattice cells)", flush=True)
    POINTS.parent.mkdir(parents=True, exist_ok=True)
    with POINTS.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {POINTS.relative_to(ROOT)}: {sum(r['kind'] == 'farm' for r in rows)} farm points, "
          f"{sum(r['kind'] == 'centre' for r in rows)} centres")


def credentials() -> tuple[str, str] | None:
    """EARTHDATA_USERNAME / EARTHDATA_PASSWORD from .env, else ~/.netrc. AppEEARS does not take EDL user tokens."""
    envf = ROOT / ".env"
    if envf.exists():
        env = dict(re.findall(r"^([A-Z_]+)=(.*)$", envf.read_text(), re.M))
        clean = lambda v: re.sub(r"\s+#.*$", "", v or "").strip().strip('"').strip("'")
        u, p = clean(env.get("EARTHDATA_USERNAME")), clean(env.get("EARTHDATA_PASSWORD"))
        if u and p:
            return u, p
    try:
        auth = netrc.netrc().authenticators("urs.earthdata.nasa.gov")
        return (auth[0], auth[2]) if auth else None
    except (FileNotFoundError, netrc.NetrcParseError):
        return None


def token() -> str:
    auth = credentials()
    if not auth:
        sys.exit("No Earthdata login: set EARTHDATA_USERNAME and EARTHDATA_PASSWORD in .env (or ~/.netrc).")
    for attempt in range(30):                     # DNS / network blips: keep trying for ~30 minutes
        try:
            r = requests.post(f"{API}/login", auth=auth, timeout=60)
            break
        except requests.RequestException as e:
            print(f"  login: {type(e).__name__}, retrying in 60 s", flush=True)
            time.sleep(60)
    else:
        sys.exit("AppEEARS unreachable.")
    if r.status_code != 200:
        sys.exit(f"AppEEARS login failed: HTTP {r.status_code}")          # never echo the response or credentials
    return r.json()["token"]


def submit() -> None:
    pts = list(csv.DictReader(POINTS.open()))
    tok = token()
    RAW.mkdir(parents=True, exist_ok=True)
    tf = RAW / "tasks.json"
    tasks = json.loads(tf.read_text()) if tf.exists() else {}
    for name, (kind, (s, e), layers) in TASKS.items():
        if name in tasks:
            print(f"  {name}: already submitted ({tasks[name]})")
            continue
        coords = [{"id": p["id"], "category": p["region"], "latitude": float(p["lat"]), "longitude": float(p["lon"])}
                  for p in pts if p["kind"] == kind]
        body = {"task_type": "point", "task_name": name,
                "params": {"dates": [{"startDate": s, "endDate": e}],
                           "layers": [{"product": pr, "layer": la} for pr, la in layers],
                           "coordinates": coords}}
        r = requests.post(f"{API}/task", json=body, headers={"Authorization": f"Bearer {tok}"}, timeout=120)
        if r.status_code not in (200, 202):
            print(f"  {name}: submit failed HTTP {r.status_code}: {r.text[:300]}")
            continue
        tasks[name] = r.json()["task_id"]
        tf.write_text(json.dumps(tasks, indent=1))
        print(f"  {name}: submitted, {len(coords)} points, task {tasks[name]}", flush=True)


def wait() -> None:
    tasks = json.loads((RAW / "tasks.json").read_text())
    tok = token()
    h = {"Authorization": f"Bearer {tok}"}
    pending = {n: t for n, t in tasks.items() if not (RAW / n / ".done").exists()}
    while pending:
        for name, tid in list(pending.items()):
            try:
                st = requests.get(f"{API}/task/{tid}", headers=h, timeout=60).json()
            except (requests.RequestException, ValueError) as e:      # network blips: try again next round
                print(f"  {name}: status check failed ({type(e).__name__}), retrying", flush=True)
                continue
            status = st.get("status")
            if status == "done":
              try:
                d = RAW / name
                d.mkdir(parents=True, exist_ok=True)
                files = requests.get(f"{API}/bundle/{tid}", headers=h, timeout=60).json()["files"]
                for f in files:
                    if not f["file_name"].endswith(".csv"):
                        continue
                    out = d / Path(f["file_name"]).name
                    with requests.get(f"{API}/bundle/{tid}/{f['file_id']}", headers=h, stream=True, timeout=600) as r:
                        r.raise_for_status()
                        with out.open("wb") as fh:
                            for chunk in r.iter_content(1 << 20):
                                fh.write(chunk)
                    print(f"  {name}: {out.name} {out.stat().st_size // 1024} KB", flush=True)
                (d / ".done").write_text(tid)
                del pending[name]
              except requests.RequestException as e:
                print(f"  {name}: download failed ({type(e).__name__}), retrying next round", flush=True)
            elif status in ("error", "expired", "deleted"):
                print(f"  {name}: {status}: {json.dumps(st)[:300]}", flush=True)
                del pending[name]
            else:
                pct = (st.get("progress") or {}).get("summary") if isinstance(st.get("progress"), dict) else st.get("progress")
                print(f"  {name}: {status} {pct if pct is not None else ''}", flush=True)
        if pending:
            time.sleep(120)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["points", "submit", "wait"])
    ap.add_argument("regions", type=Path, nargs="*")
    a = ap.parse_args()
    {"points": lambda: make_points(a.regions), "submit": submit, "wait": wait}[a.cmd]()


if __name__ == "__main__":
    sys.exit(main())
