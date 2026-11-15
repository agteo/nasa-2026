# Field Shift: Adapting Farms with NASA Data — brief (summarised)

Source: https://www.spaceappschallenge.org/2026/challenges/adapting-farms-with-nasa-data/
Difficulty: Intermediate / Advanced. Subjects: Arts & Multimedia, Earth Science, Software.
Read 2026-11-15. This is a paraphrase; check the source page for the exact wording.

## Ask
A decision-support tool (app, model, interactive map…) that combines NASA Earth observations
with local soil, crop traits and farmer priorities so farmers can explore crop-rotation strategies
that improve soil health and resilience. It supports, not replaces, farmer/agronomist judgment.

## Explicit "you may" items (treat as the judging checklist)
- Compare >= 3 rotation strategies, including the existing one.
- For each: why suggested, supporting evidence, benefits, information gaps, risks needing local review.
- Highlight bare-field periods, seasons when current crops are vulnerable, chances to break pest
  cycles, cut water demand, improve infiltration, or add income.
- Farmer priorities as inputs: water use, forage value, N-fixing, erosion reduction, organic matter, market fit.
  Constraints: water availability, equipment, market preferences.
- Explain terms (ET, soil-moisture anomaly, NDVI, frost risk, water balance); satellite vs ground data.
- "SI" (AI) / statistical pattern finding; state uncertainty; harmonise resolutions onto a common grid.
- Maps: long-term trends, field-level vulnerability zones (erosion, water stress, frost); timelines,
  dataset overlays, scenario sliders (rainfall / temperature).
- Plain-language for low-tech users.

## Data (from the Resources tab)
NASA: SMAP (soil moisture), GPM/IMERG (rain), Landsat + MODIS/VIIRS (NDVI), NASA POWER (agro-climate),
SRTM (slope/erosion), ECOSTRESS (LST, ET), GRACE/GRACE-FO (groundwater), GEDI (biomass), NLDAS/GLDAS.
US ground truth: Cropland Data Layer/CropScape (crop history → existing rotation), SSURGO/STATSGO2 +
Web Soil Survey (soils), PRISM (climate normals, frost dates), OpenET (field ET, western US), NAIP,
NLCD, NWIS (groundwater/streams), CoCoRaHS (rain gauges), NASS QuickStats (yields), AMS Market News (prices),
Ag Data Commons, LANDFIRE. Global: FAO GAEZ (crop suitability), Sentinel-2, ERA5.
