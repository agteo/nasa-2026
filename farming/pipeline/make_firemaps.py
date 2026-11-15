"""Bake a farm-fire heatmap into each district's satellite background for the farmer page's small map.

Usage:
    python pipeline/make_firemaps.py data/regions/nakhon_sawan.json data/regions/kedah.json ...

For each place: the Sentinel-2 cloudless view from fetch_basemaps.py (same box the page draws) plus a heatmap of
NASA FIRMS VIIRS S-NPP 375 m detections 2015-2025 on farm-type ESA WorldCover land (same filters as the farmer page's
fire facts: vegetation fires, nominal/high confidence, `farm_landcover` groups). Each detection is spread with a
Gaussian (sigma ~ 450 m, about the VIIRS pixel) and the result is expressed as detections per km2 per year.
One fixed logarithmic colour scale is used for every district (about 0.3 to 16 per km2 per year), so the same colour means the same amount of fire
everywhere. Writes app/basemaps/<region>_<place>.jpg and prints the scale for the page legend.
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_basemaps as B  # noqa: E402
from screen_indonesia import GROUP, landcover  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FARM_DEFAULT = ["cropland", "shrub_grass"]
SIGMA_KM = 0.3
SCALE_MAX = 16.0      # detections per km2 per year at full colour (fixed for all districts; shown in the legend)
SCALE_D0 = 0.5        # log scale: v = log(1 + d/D0) / log(1 + MAX/D0); peaks range ~1 (Kedah) to ~20 (peat)
# sequential fire ramp: pale yellow -> orange -> deep red (lightness falls monotonically)
RAMP = [(0.0, (255, 237, 160)), (0.35, (253, 174, 76)), (0.65, (240, 101, 37)), (1.0, (165, 22, 22))]


def ramp(v):
    v = np.clip(v, 0, 1)
    out = np.zeros(v.shape + (3,))
    for (a, ca), (b, cb) in zip(RAMP, RAMP[1:]):
        m = (v >= a) & (v <= b)
        t = ((v - a) / (b - a))[m][:, None]
        out[m] = np.array(ca) * (1 - t) + np.array(cb) * t
    return out


def blur(a, sigma_px):
    r = int(3 * sigma_px) + 1
    x = np.arange(-r, r + 1)
    k = np.exp(-x ** 2 / (2 * sigma_px ** 2))
    k /= k.sum()
    a = np.apply_along_axis(lambda row: np.convolve(row, k, mode="same"), 1, a)
    return np.apply_along_axis(lambda col: np.convolve(col, k, mode="same"), 0, a)


def load_points(region):
    f = ROOT / "data/raw/firms" / f"{region['id']}_VIIRS_SNPP_SP.csv"
    groups = set(region.get("farm_landcover", FARM_DEFAULT))
    cache, pts, years = {}, [], set()
    for r in csv.DictReader(f.open()):
        if r.get("type") not in (None, "", "0") or r.get("confidence") == "l":
            continue
        lat, lon = float(r["latitude"]), float(r["longitude"])
        years.add(r["acq_date"][:4])
        if GROUP.get(landcover(lat, lon, cache), "other") in groups:
            pts.append((lat, lon))
    return np.array(pts), len(years)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("regions", type=Path, nargs="+")
    args = ap.parse_args()
    out_dir = ROOT / "app/basemaps"
    peaks = []
    for rp in args.regions:
        reg = json.loads(rp.read_text())
        pts, n_years = load_points(reg)
        for p in reg["places"]:
            base = B.render(p["lat"], p["lon"])
            W, H = base.size
            k = math.cos(math.radians(p["lat"]))
            n_, s_ = p["lat"] + B.HALF_LAT, p["lat"] - B.HALF_LAT
            w_, e_ = p["lon"] - B.HALF_LON_EQ / k, p["lon"] + B.HALF_LON_EQ / k
            km_px = (e_ - w_) * 111.32 * k / W                       # km per pixel (x); y is the same by construction
            grid = np.zeros((H, W))
            if len(pts):
                m = (pts[:, 0] > s_) & (pts[:, 0] < n_) & (pts[:, 1] > w_) & (pts[:, 1] < e_)
                for la, lo in pts[m]:
                    grid[min(H - 1, int((n_ - la) / (n_ - s_) * H)), min(W - 1, int((lo - w_) / (e_ - w_) * W))] += 1
            dens = blur(grid, SIGMA_KM / km_px) / (km_px ** 2) / n_years   # detections per km2 per year
            peaks.append(dens.max())
            v = np.clip(np.log1p(dens / SCALE_D0) / np.log1p(SCALE_MAX / SCALE_D0), 0, 1)
            alpha = np.clip((v - 0.18) / 0.3, 0, 1) * 0.9            # below ~0.3/km2/yr: transparent, so hotspots stand out
            img = np.asarray(base, dtype=float) * 0.82                 # darken the photo slightly so colours read
            col = ramp(v)
            img = img * (1 - alpha[..., None]) + col * alpha[..., None]
            out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
            f = out_dir / f"{reg['id']}_{p['id']}.jpg"
            out.save(f, quality=70, optimize=True, progressive=True)
            print(f"{f.relative_to(ROOT)} peak {dens.max():.1f}/km2/yr  {f.stat().st_size // 1024} KB", flush=True)
    print(f"scale max {SCALE_MAX}/km2/yr; district peaks: median {np.median(peaks):.1f}, max {max(peaks):.1f}")


if __name__ == "__main__":
    main()
