# Data sources for Southeast Asia

Auth: **none** = open API. **Earthdata** = free NASA Earthdata Login (urs.earthdata.nasa.gov),
used via the `earthaccess` Python package. **FIRMS key** = free MAP_KEY from firms.modaps.eosdis.nasa.gov/api/map_key.

| Need | Dataset | Res. | Auth | Use in tool | Priority |
|------|---------|------|------|-------------|----------|
| Daily climate at a point | NASA POWER (AG community) | ~0.5° | none | rain, Tmax/Tmin, solar, RH, soil wetness → season length, heat days | P1 |
| Burning | FIRMS active fire: MODIS (2000–), VIIRS SNPP/NOAA-20 (2012–) | 1 km / 375 m | FIRMS key | burning calendar, burned/bare window | P1 |
| Terrain | SRTM / NASADEM | 30 m | Earthdata | slope → erosion risk zones | P1 |
| Soil | ISRIC SoilGrids 2.0 (non-NASA) | 250 m | none (REST/WCS) | organic carbon, texture, pH | P1 |
| Vegetation phenology | MODIS MOD13Q1 NDVI/EVI (16-day) | 250 m | Earthdata | crop calendar, bare periods, stress | P2 |
| Rain extremes | GPM IMERG daily | 0.1° | Earthdata | extreme-rain days, monsoon timing | P2 |
| Soil moisture | SMAP L3/L4 | 9–36 km | Earthdata | dry-season moisture anomaly | P2 |
| ET / heat | ECOSTRESS LST & ET; MODIS MOD16 ET | 70 m / 500 m | Earthdata | crop water demand, heat hotspots | P3 |
| Land cover | ESA WorldCover 10 m (2020/21) | 10 m | none | mask cropland vs forest | P2 |
| Field imagery | Sentinel-2, Landsat 8/9 | 10–30 m | Copernicus / Earthdata | field-level NDVI, bare-soil maps | P3 |
| Groundwater trend | GRACE/GRACE-FO | ~300 km | Earthdata | regional context only | P3 |
| Crop suitability | FAO GAEZ v4 | ~9 km | none | sanity-check proposed crops | P2 |
| Reanalysis | ERA5 (Copernicus CDS) | ~31 km | CDS key | gap-filling, long series | P3 |
| Prices / stats | FAOSTAT; Thailand Office of Agricultural Economics | country/province | none | market suitability | P3 |

Notes
- Point-scale data like POWER is fine for climate. Use gridded sources (SRTM, SoilGrids, NDVI) for the *where*.
- Harmonise onto one analysis grid, e.g. 250 m to match MODIS. Aggregate the finer layers to it and
  attach the coarser layers to it. State this in the app as a source of uncertainty.
- Satellite vs ground: there is no CoCoRaHS-style gauge network here. Note the Thai Meteorological Department
  stations as possible validation and list this as an information gap.
