"""Pre-render a small satellite background image for each district's fire map (farmer page).

Usage:
    python pipeline/fetch_basemaps.py data/regions/nakhon_sawan.json data/regions/kedah.json ...

For each place it fetches Sentinel-2 cloudless 2016 tiles (EOX, CC BY 4.0) covering the same view the farmer page
draws (±0.16° latitude, ±0.23°/cos(lat) longitude around the place), stitches them, crops to that box and saves a
small JPEG to app/basemaps/<region>_<place>.jpg. The farmer page then needs no live map service.

Attribution (required): "Sentinel-2 cloudless 2016 by EOX IT Services GmbH (contains modified Copernicus Sentinel
data 2016), CC BY 4.0" — https://s2maps.eu
Cached tiles go to data/raw/basemap_tiles/ so re-runs do not re-download.
"""
import argparse
import io
import json
import math
import sys
import time
from pathlib import Path

import requests
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
TILE_URL = "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg"
Z = 11
HALF_LAT = 0.16          # must match fireMap() in app/plan.html
HALF_LON_EQ = 0.23       # divided by cos(lat), as in fireMap()
OUT_W = 640
CACHE = ROOT / "data/raw/basemap_tiles"


def merc(lat, lon, z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def tile(z, x, y):
    f = CACHE / f"{z}_{x}_{y}.jpg"
    if f.exists():
        return Image.open(f).convert("RGB")
    f.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(TILE_URL.format(z=z, x=x, y=y), timeout=60, headers={"User-Agent": "FieldOfView-hackathon/1.0"})
    r.raise_for_status()
    f.write_bytes(r.content)
    time.sleep(0.1)
    return Image.open(io.BytesIO(r.content)).convert("RGB")


def render(lat, lon):
    k = math.cos(math.radians(lat))
    n_, s_ = lat + HALF_LAT, lat - HALF_LAT
    w_, e_ = lon - HALF_LON_EQ / k, lon + HALF_LON_EQ / k
    x0, y0 = merc(n_, w_, Z)
    x1, y1 = merc(s_, e_, Z)
    tx0, ty0, tx1, ty1 = int(x0), int(y0), int(x1), int(y1)
    mosaic = Image.new("RGB", ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            mosaic.paste(tile(Z, tx, ty), ((tx - tx0) * 256, (ty - ty0) * 256))
    crop = mosaic.crop((int((x0 - tx0) * 256), int((y0 - ty0) * 256), int((x1 - tx0) * 256), int((y1 - ty0) * 256)))
    # the page draws in equirectangular (lat linear); over ±0.16° Mercator is near-linear, so a plain resize is enough
    out_h = round(OUT_W * (2 * HALF_LAT) / ((e_ - w_) * k))
    return crop.resize((OUT_W, out_h), Image.LANCZOS)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("regions", type=Path, nargs="+")
    args = ap.parse_args()
    out_dir = ROOT / "app/basemaps"
    out_dir.mkdir(parents=True, exist_ok=True)
    total = 0
    for rp in args.regions:
        reg = json.loads(rp.read_text())
        for p in reg["places"]:
            img = render(p["lat"], p["lon"])
            f = out_dir / f"{reg['id']}_{p['id']}.jpg"
            img.save(f, quality=62, optimize=True, progressive=True)
            total += f.stat().st_size
            print(f"{f.relative_to(ROOT)}  {img.size[0]}x{img.size[1]}  {f.stat().st_size // 1024} KB", flush=True)
    print(f"total {total // 1024} KB")


if __name__ == "__main__":
    sys.exit(main())
