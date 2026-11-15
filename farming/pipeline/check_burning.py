"""Is farm burning still happening? Year-by-year fire detections for a region, split by ESA WorldCover land cover.

Usage:
    python pipeline/check_burning.py data/regions/nan.json [--months 2 3 4]

Uses the cached FIRMS VIIRS file for the region (data/raw/firms/<id>_VIIRS_SNPP_SP.csv) and ESA WorldCover 2021
(read at ~270 m, cached in data/raw/screen/wc/). Prints, for each year: detections in the burning months, how many
fall on cropland, and the share on tree cover (forest/plantation). Caveat: WorldCover is a single 2021 snapshot.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from screen_indonesia import GROUP, landcover  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("region", type=Path)
    ap.add_argument("--months", type=int, nargs="*", help="burning months (1-12); default: from app data")
    args = ap.parse_args()
    region = json.loads(args.region.read_text())
    months = args.months
    if not months:
        d = json.loads((ROOT / "app/data_explore.js").read_text()[len("window.FOV_DATA = "):-2])
        months = [m + 1 for m in d["regions"][region["id"]]["context"]["burn_months"]]
    cache, by_year, last = {}, defaultdict(lambda: defaultdict(int)), {}
    for r in csv.DictReader(open(ROOT / "data/raw/firms" / f"{region['id']}_VIIRS_SNPP_SP.csv")):
        if r.get("type") not in (None, "", "0") or r.get("confidence") == "l":
            continue
        y, m = int(r["acq_date"][:4]), int(r["acq_date"][5:7])
        g = GROUP.get(landcover(float(r["latitude"]), float(r["longitude"]), cache), "other")
        by_year[y]["all_year"] += 1
        if m in months:
            by_year[y]["season"] += 1
            by_year[y][g] += 1
            last[y] = max(last.get(y, ""), r["acq_date"])
    print(f"{region['name']} — burning months {months}")
    print(f"{'year':>4} {'season':>7} {'cropland':>9} {'crop %':>7} {'shrub/grass':>12} {'tree %':>7} {'whole yr':>9}  last in season")
    for y in sorted(by_year):
        b = by_year[y]; s = b["season"] or 1
        print(f"{y:>4} {b['season']:>7} {b['cropland']:>9} {100*b['cropland']/s:>6.0f}% {b['shrub_grass']:>12} {100*b['tree']/s:>6.0f}% {b['all_year']:>9}  {last.get(y,'–')}")


if __name__ == "__main__":
    main()
