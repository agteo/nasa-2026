"""Fetch NASA POWER daily agro-climate data for each point in a region and save one CSV per point.

Usage:
    python pipeline/fetch_power.py data/regions/nan.json --start 2001-01-01 --end 2025-12-31

No API key is needed. Output: data/raw/power/<region>_<point>.csv
"""
import argparse
import csv
import json
from pathlib import Path

import requests

API = "https://power.larc.nasa.gov/api/temporal/daily/point"
PARAMS = [
    "T2M_MAX",            # max air temp at 2 m (°C)
    "T2M_MIN",            # min air temp at 2 m (°C)
    "PRECTOTCORR",        # precipitation, bias-corrected (mm/day)
    "RH2M",               # relative humidity at 2 m (%)
    "ALLSKY_SFC_SW_DWN",  # solar radiation (MJ/m²/day)
    "GWETROOT",           # root-zone soil wetness (0–1)
]
FILL = -999.0
ROOT = Path(__file__).resolve().parents[1]


def fetch_point(lat: float, lon: float, start: str, end: str) -> dict:
    resp = requests.get(
        API,
        params={
            "parameters": ",".join(PARAMS),
            "community": "AG",
            "latitude": lat,
            "longitude": lon,
            "start": start.replace("-", ""),
            "end": end.replace("-", ""),
            "format": "JSON",
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["properties"]["parameter"]


def write_csv(series: dict, path: Path) -> int:
    dates = sorted(next(iter(series.values())).keys())
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", *PARAMS])
        for d in dates:
            row = [f"{d[:4]}-{d[4:6]}-{d[6:]}"]
            for p in PARAMS:
                v = series.get(p, {}).get(d)
                row.append("" if v is None or v == FILL else v)
            w.writerow(row)
    return len(dates)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("region", type=Path)
    ap.add_argument("--start", default="2001-01-01")
    ap.add_argument("--end", default="2025-12-31")
    args = ap.parse_args()

    region = json.loads(args.region.read_text())
    for pt in region["points"]:
        series = fetch_point(pt["lat"], pt["lon"], args.start, args.end)
        out = ROOT / "data/raw/power" / f"{region['id']}_{pt['id']}.csv"
        n = write_csv(series, out)
        print(f"{pt['id']}: {n} days -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
