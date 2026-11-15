"""Download FIRMS active-fire hotspots for a region's bounding box and build a monthly burning calendar.

Usage:
    export FIRMS_MAP_KEY=...   # free key: https://firms.modaps.eosdis.nasa.gov/api/map_key/
    python pipeline/fetch_firms.py data/regions/nan.json --start 2015-01-01 --end 2025-12-31

Outputs:
    data/raw/firms/by_year/<region>/<source>/<year>.csv  one file per year (resume cache; --refresh to redo)
    data/raw/firms/<region>_<source>.csv          every hotspot (lat, lon, date, confidence, FRP...)
    data/processed/<region>_burn_calendar.csv     hotspot counts per year x month, per source

The FIRMS area API returns at most 5 days per request, so long ranges are fetched in 5-day chunks.
Archive ("_SP" standard-processing) sources are used for history. The NRT sources only cover recent weeks.
"""
import argparse
import csv
import io
import json
import os
import time
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

import requests

API = "https://firms.modaps.eosdis.nasa.gov/api/area/csv/{key}/{source}/{area}/{days}/{start}"
DEFAULT_SOURCES = ["MODIS_SP", "VIIRS_SNPP_SP"]
CHUNK_DAYS = 5  # FIRMS area API accepts 1..5 days per request
ROOT = Path(__file__).resolve().parents[1]


def chunks(start: date, end: date):
    d = start
    while d <= end:
        n = min(CHUNK_DAYS, (end - d).days + 1)
        yield d, n
        d += timedelta(days=n)


def get_with_retry(url: str, label: str, tries: int = 5) -> requests.Response:
    """GET with backoff for dropped connections and 5xx. Errors never include `url` (it contains the MAP_KEY)."""
    for i in range(tries):
        try:
            resp = requests.get(url, timeout=120)
            if resp.status_code < 500:
                return resp
            problem = f"HTTP {resp.status_code}"
        except requests.RequestException as e:
            problem = type(e).__name__
        wait = 5 * 2 ** i
        print(f"  {label}: {problem}, retrying in {wait}s ({i + 1}/{tries})", flush=True)
        time.sleep(wait)
    raise RuntimeError(f"FIRMS request failed after {tries} tries: {label}") from None


def fetch(key: str, source: str, bbox: dict, start: date, end: date) -> list[dict]:
    area = f"{bbox['west']},{bbox['south']},{bbox['east']},{bbox['north']}"
    rows: list[dict] = []
    for d, n in chunks(start, end):
        url = API.format(key=key, source=source, area=area, days=n, start=d.isoformat())
        for attempt in range(12):
            resp = get_with_retry(url, f"{source} {d}")
            text = resp.text.strip()
            if "transaction limit" not in text.lower():
                break
            print(f"  {source} {d}: key's 10-minute transaction limit reached, waiting 2 min ({attempt + 1}/12)", flush=True)
            time.sleep(120)
        # Never include `url` in errors: it contains the MAP_KEY.
        if resp.status_code != 200 or text.lower().startswith("invalid") or "error" in text[:100].lower():
            raise RuntimeError(f"FIRMS error {resp.status_code} for {source} {d}: {text[:200]}")
        rows.extend(csv.DictReader(io.StringIO(text)))
        time.sleep(0.2)  # be polite. FIRMS limits requests per key
    return rows


def write_rows(path: Path, rows: list[dict], header: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        fields = list(rows[0].keys()) if rows else (header or ["acq_date"])
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("region", type=Path)
    ap.add_argument("--start", default="2015-01-01")
    ap.add_argument("--end", default="2025-12-31")
    ap.add_argument("--sources", nargs="+", default=DEFAULT_SOURCES)
    ap.add_argument("--refresh", action="store_true", help="re-download years already saved")
    args = ap.parse_args()

    key = os.environ.get("FIRMS_MAP_KEY")
    if not key:
        raise SystemExit("Set FIRMS_MAP_KEY (see .env.example).")

    region = json.loads(args.region.read_text())
    start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    calendar: Counter = Counter()

    for source in args.sources:
        # One file per year, so an interrupted run keeps finished years and resumes where it stopped.
        year_dir = ROOT / "data/raw/firms/by_year" / region["id"] / source
        all_rows: list[dict] = []
        for year in range(start.year, end.year + 1):
            ys, ye = max(start, date(year, 1, 1)), min(end, date(year, 12, 31))
            yf = year_dir / f"{year}.csv"
            if yf.exists() and not args.refresh:
                rows = list(csv.DictReader(yf.open()))
                print(f"{source} {year}: cached ({len(rows)})")
            else:
                rows = fetch(key, source, region["bbox"], ys, ye)
                write_rows(yf, rows)
                print(f"{source} {year}: {len(rows)} hotspots", flush=True)
            all_rows.extend(rows)
        raw = ROOT / "data/raw/firms" / f"{region['id']}_{source}.csv"
        if all_rows:
            write_rows(raw, all_rows)
        for r in all_rows:
            calendar[(source, r["acq_date"][:4], r["acq_date"][5:7])] += 1
        print(f"{source}: {len(all_rows)} hotspots -> {raw.relative_to(ROOT)}")

    out = ROOT / "data/processed" / f"{region['id']}_burn_calendar.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "year", "month", "hotspots"])
        for (s_, y, m), n in sorted(calendar.items()):
            w.writerow([s_, y, m, n])
    print(f"calendar -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
