# Plan

**Deadline: Sun 15 Nov 2026, 23:59 local time (about 22 h from 01:40 +08).** See `SUBMISSION.md`.

## Time-boxed schedule (local time)
| By | Goal |
|----|------|
| 09:00 | Team and event registration confirmed. FIRMS key obtained. Burning calendar and climate data fetched |
| 14:00 | Scoring + single-page app on static JSON: burning chart, climate strip, 4 rotation cards, priority sliders |
| 17:00 | App hosted publicly (GitHub Pages). Project page text drafted |
| 20:00 | 30-second video done (with SI watermark if any AI visuals) → **submit v1** |
| 23:00 | Polish, resubmit. Stop editing before 23:30 |

Steps 8–10 below are cut unless we're ahead of schedule.

Rule: always keep something you could submit. Finish a thin version from end to end before adding depth.

| # | Step | Output | Status |
|---|------|--------|--------|
| 1 | Region and 1–3 example fields in Nan (pick real field points in Worldview / Google Earth) | `data/regions/nan.json` | bbox done; fields TODO |
| 2 | Climate profile: NASA POWER daily (rain, heat, solar, soil wetness) 2001–present | `pipeline/fetch_power.py` | script ready |
| 3 | Burning calendar: FIRMS MODIS + VIIRS hotspots per month per year | `pipeline/fetch_firms.py` | script ready (needs MAP_KEY) |
| 4 | Crop traits table, then source each value (FAO ECOCROP, GAEZ, Thai DOA) | `data/crops.csv` | placeholders |
| 5 | Rotation strategies (baseline + 3 alternatives) | `data/rotations.yaml` | draft |
| 6 | Scoring engine: indicators × traits × farmer weights → score + reasons | `pipeline/score.py` | TODO |
| 7 | Minimal UI: map + sliders + 4 rotation cards | `app/` | TODO, **first version you could submit** |
| 8 | Satellite depth: MODIS NDVI (bare periods), SMAP soil moisture, IMERG rain extremes, SRTM slope → erosion zones | pipeline | TODO |
| 9 | AI explanations (why / evidence / benefits / gaps / risks) from computed numbers | pipeline or app | TODO |
| 10 | Extras: rainfall/temperature scenario sliders, vulnerability map layers | app | stretch |
| 11 | Demo video (30s–2min) + project page with data citations | `submission/` | start a rough cut early |

## Field indicators to compute (per field or grid cell)
- Bare/burned window: months with low NDVI plus a FIRMS hotspot peak (the gap a rotation could fill)
- Monsoon onset/withdrawal and dry-season length (POWER/IMERG)
- Heat-stress days (Tmax > 35 °C) during the crop season
- Extreme-rain days (erosion trigger) × slope (SRTM) → erosion risk
- Soil: organic carbon, texture, pH (SoilGrids)
- Root-zone soil wetness in the dry season (POWER GWETROOT / SMAP)

## Open questions
- Space Apps submission deadline and format this year. Check the hackathon page.
- Which farmer persona: smallholder maize grower (default), or a cooperative / extension officer?
