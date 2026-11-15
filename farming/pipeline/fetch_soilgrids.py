"""Download SoilGrids 2.0 topsoil maps (250 m) for each region's bounding box.

Usage:
    python pipeline/fetch_soilgrids.py data/regions/nakhon_sawan.json data/regions/kedah.json ...

For each region it reads clay, sand, soil organic carbon and pH (water) at 0-5, 5-15 and 15-30 cm from ISRIC's
cloud-optimised GeoTIFFs (files.isric.org, Homolosine), warps the region box to EPSG:4326 at 0.0025° (~250 m) and saves
small GeoTIFFs to data/raw/soilgrids/<region>/<property>_<depth>.tif. (The ISRIC WCS gives the same maps but was
returning HTTP 503 most of the time.)
build_features.py then averages them over farm-type land around each place.

SoilGrids 2.0 © ISRIC — World Soil Information, CC BY 4.0. https://soilgrids.org
Units as served: clay/sand g/kg, soc dg/kg, phh2o pH×10.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import rasterio
from rasterio.enums import Resampling
from rasterio.transform import from_bounds
from rasterio.vrt import WarpedVRT

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/soilgrids"
PROPS = ["clay", "sand", "soc", "phh2o"]
DEPTHS = ["0-5cm", "5-15cm", "15-30cm"]
COG = "/vsicurl/https://files.isric.org/soilgrids/latest/data/{prop}/{prop}_{depth}_mean.vrt"
RES = 0.0025
PAD = 0.1   # degrees around the region box, so windows near the edge are covered


def get(prop: str, depth: str, box: tuple, f: Path) -> None:
    w, s, e, n = box
    W, H = round((e - w) / RES), round((n - s) / RES)
    tr = from_bounds(w, s, e, n, W, H)
    for attempt in range(4):
        try:
            with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MULTIRANGE="YES"):
                with rasterio.open(COG.format(prop=prop, depth=depth)) as src, \
                        WarpedVRT(src, crs="EPSG:4326", transform=tr, width=W, height=H, resampling=Resampling.bilinear) as v:
                    a = v.read(1)
            with rasterio.open(f, "w", driver="GTiff", width=W, height=H, count=1, dtype=a.dtype, crs="EPSG:4326",
                               transform=tr, compress="deflate") as out:
                out.write(a, 1)
            return
        except rasterio.errors.RasterioIOError as ex:
            print(f"    {type(ex).__name__}, retrying", flush=True)
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"SoilGrids read failed: {f.name}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("regions", type=Path, nargs="+")
    args = ap.parse_args()
    for rp in args.regions:
        reg = json.loads(rp.read_text())
        b = reg["bbox"]
        lats = [p["lat"] for p in reg["places"]]
        lons = [p["lon"] for p in reg["places"]]
        w, e = min(b["west"], *lons) - PAD, max(b["east"], *lons) + PAD
        s, n = min(b["south"], *lats) - PAD, max(b["north"], *lats) + PAD
        d = OUT / reg["id"]
        d.mkdir(parents=True, exist_ok=True)
        for prop in PROPS:
            for depth in DEPTHS:
                f = d / f"{prop}_{depth}.tif"
                if f.exists():
                    continue
                get(prop, depth, (w, s, e, n), f)
                print(f"  {reg['id']}: {f.name} {f.stat().st_size // 1024} KB", flush=True)


if __name__ == "__main__":
    sys.exit(main())
