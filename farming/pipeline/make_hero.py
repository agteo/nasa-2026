"""Render the farmer page's top image: real Sentinel-2 imagery of Chum Saeng's rice plain with the NASA VIIRS fire
detections from one burning season (Jan-Mar 2020) marked on it.

Usage:
    python pipeline/make_hero.py

Imagery: Sentinel-2 cloudless 2016 by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016), CC BY 4.0.
Fires: NASA FIRMS VIIRS S-NPP 375 m, standard processing (data/raw/firms/nakhon_sawan_VIIRS_SNPP_SP.csv).
Writes app/hero-1200.jpg and app/hero-640.jpg (the page picks one with srcset).
"""
import csv
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_basemaps as B  # noqa: E402  (same EOX tiles and cache)

ROOT = Path(__file__).resolve().parents[1]
LAT, LON = 15.905, 100.33          # Chum Saeng rice plain, Nan river on the left
Z = 13
W, H = 1200, 440
FIRES = ROOT / "data/raw/firms/nakhon_sawan_VIIRS_SNPP_SP.csv"
SEASON = ("2020-01-01", "2020-03-31")


def main() -> None:
    cx, cy = B.merc(LAT, LON, Z)
    px0, py0 = cx * 256 - W / 2, cy * 256 - H / 2            # top-left in global pixel space at zoom Z
    tx0, ty0, tx1, ty1 = int(px0 // 256), int(py0 // 256), int((px0 + W) // 256), int((py0 + H) // 256)
    mosaic = Image.new("RGB", ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            mosaic.paste(B.tile(Z, tx, ty), ((tx - tx0) * 256, (ty - ty0) * 256))
    ox, oy = px0 - tx0 * 256, py0 - ty0 * 256
    img = mosaic.crop((round(ox), round(oy), round(ox) + W, round(oy) + H))

    # Fires: draw at 3x and downsample for smooth edges
    S = 3
    over = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    n = 0
    for row in csv.DictReader(FIRES.open()):
        if not (SEASON[0] <= row["acq_date"] <= SEASON[1]):
            continue
        x, y = B.merc(float(row["latitude"]), float(row["longitude"]), Z)
        x, y = (x * 256 - px0) * S, (y * 256 - py0) * S
        if 0 <= x < W * S and 0 <= y < H * S:
            r = 4.6 * S
            d.ellipse((x - r - 1.6 * S, y - r - 1.6 * S, x + r + 1.6 * S, y + r + 1.6 * S), fill=(255, 255, 255, 140))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 96, 40, 235))
            n += 1
    over = over.resize((W, H), Image.LANCZOS)
    img = Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")
    out = ROOT / "app"
    img.save(out / "hero-1200.jpg", quality=70, optimize=True, progressive=True)
    img.resize((640, round(640 * H / W)), Image.LANCZOS).save(out / "hero-640.jpg", quality=72, optimize=True, progressive=True)
    km = W * 156543.03 * math.cos(math.radians(LAT)) / 2 ** Z / 1000
    print(f"{n} fire detections drawn; view ~{km:.0f} km wide; "
          f"{(out / 'hero-1200.jpg').stat().st_size // 1024} KB / {(out / 'hero-640.jpg').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
