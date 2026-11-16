# Field of View

**See your farm's year from space, and one change to try instead of burning.** Field of View helps smallholder farmers in Thailand, Indonesia and Malaysia plan crops without burning. It uses NASA satellite fire and climate data.

Built by team **Field of View** for the [NASA Space Apps Challenge 2026](https://www.spaceappschallenge.org/2026/), challenge [**Field Shift: Adapting Farms with NASA Data**](https://www.spaceappschallenge.org/2026/challenges/adapting-farms-with-nasa-data/).

---

## The problem
Every dry season, farmers across Southeast Asia clear fields with fire. They burn rice straw on the Thai central plains and in Malaysian paddies, maize stalks on Indonesian hillsides, and dried peat swamp in Indonesia. Fire is quick and cheap, but it causes serious harm:
- haze and PM2.5 that cross borders
- peat fires that smoulder underground for weeks
- lost soil fertility
- bare slopes that wash away in the first heavy rains

Farmers rarely get advice that starts from their own field, their own year and their own priorities.

## What the tool does
The tool is designed for a farmer and an agriculture officer or village leader to use together on one phone, in about three minutes.

1. **Where is your farm?** Choose an area and the nearest district, or use the phone's location.
2. **About your farm.** Three or four plain questions, such as what happens to stalks after harvest, how steep the field is, whether water stands on it, and whether the farmer keeps cattle. The tool never asks "do you burn?", because burning is illegal or restricted in all three countries.
3. **What matters most?** Pick up to three goals, e.g. no smoke, less fertiliser to buy, protecting the soil or peat, safe to try, money soon, or animal feed.
4. **Your plan.**
   - **Your year now:** one picture with three rows across the 12 months. It shows rain from NASA POWER, fire seen from space near the farmer's district from NASA FIRMS, and what is in the field. Plain sentences go with it, e.g. *"Fire on farmland or scrub was seen within 10 km of Chum Saeng in March in 11 of the last 11 years."* Dot sizes show how much fire each month gets, not just whether any was seen. Only fire on non-forest land is counted, and the page says what the satellite cannot see, including that it cannot tell rice-straw fire from sugarcane fire.
   - **One change to try next season:** a "now" vs "with this change" year strip. Each of the farmer's goals is marked Better, Same or Worse, with the reason. Then it covers when to start, what you need, how much work it takes, what could go wrong, and what to ask your agriculture officer.
   - **Other ideas**, plus options marked *"probably not for your field"* with the reason. Examples: groundnut on paddy that stays wet, or pineapple on deep peat.
   - **Share** a link that reopens the same plan, e.g. through LINE or WhatsApp, or **print** a one-page plan with a box for the officer's notes.

The interface is available in **English, ไทย, Bahasa Indonesia and Bahasa Melayu**. The pages are:
- **Landing page for judges:** `app/index.html`, with a satellite map of all six areas over NASA GIBS imagery on each area's worst burning day
- **Farmer app:** `app/plan.html`. A first-time visitor sees a finished sample plan (a rice farmer in Chum Saeng, Nakhon Sawan) and then makes their own. Each district's fire map is a heatmap of NASA VIIRS farm-fire detections (smoothed ~300 m, one fixed log colour scale for every district) on a small Sentinel-2 satellite image.
- **The haze, seen from space:** `app/haze.html`, a short public page in four languages on when, where and why the fires behind the haze burn, using the same NASA data, with examples of what farmers do instead
- **Data page for officers and judges:** `app/explore.html`, with fire and climate charts and a fire map

## Regions

| Region | Farming system | How it burns | Why it's included |
|---|---|---|---|
| 🇹🇭 **Nakhon Sawan**, central Thailand | Irrigated lowland rice (two crops a year) | Straw and stubble burned after each harvest | **#1** of 77 Thai provinces for fire on cropland in 2023–24 (our screen) |
| 🇲🇾 **MADA rice area**, Kedah & Perlis | Two irrigated rice crops a year | Straw burned between seasons (fire peaks Feb–Mar) | Malaysia's main rice area; straw burning near towns |
| 🇮🇩 **Pulang Pisau**, Central Kalimantan | Rice and food crops on peat | Land cleared with fire; huge peat fires in drought years | **#1** of 519 Indonesian districts for non-forest fire (mostly burnt scrub on peat, little on mapped cropland) |
| 🇮🇩 **Ogan Komering Ilir (OKI)**, South Sumatra | Swamp rice (*sonor* / *padi lebak*) | Dry swamp burned to plant rice in drought years | **#2**, and the most fire on cropland of any district |
| 🇮🇩 **Kubu Raya**, West Kalimantan (Borneo) | Vegetables, maize and pineapple on peat next to Pontianak | Fire for clearing and ash fertiliser, every dry season | Burns even in normal years, close to a city |
| 🇮🇩 **Sumbawa, Dompu & Bima**, West Nusa Tenggara | Rain-fed maize on dry hillsides, with cattle | Stalks and slopes burned Aug–Oct | The most every-year burning on cropland in Indonesia |

Each region offers its current practice plus three alternatives. Examples:
- mung bean or maize after rice
- straw baling or decomposer instead of burning
- no-burn land preparation with lime or compost
- rice with fish or ducks
- maize stalks kept as dry-season cattle feed
- hedgerows and tree crops on steep slopes
- peat-restoration programmes

### How the regions were chosen
**Thailand:** the same screen was run on all 77 provinces for 2023–24 (`--iso THA --adm ADM1`, results in `data/processed/screen_tha_adm1.csv`). Nakhon Sawan had the most fire on cropland (4,102 detections, 70% of its fire). It replaced our first pick, Nan, where 70–90% of burning-season fire falls on tree cover and cropland fire has fallen from 482 detections in 2015 to 76 in 2025 (`pipeline/check_burning.py`).

**Indonesia:**
`pipeline/screen_indonesia.py` ranks all 519 Indonesian districts (491 had detections) by non-forest fire:
1. It takes NASA FIRMS VIIRS fire detections for 2019 and 2023 (drought years) and 2022 (a normal year).
2. It labels each detection with its ESA WorldCover 2021 land-cover class.
3. It counts fires on cropland and on shrub or grassland as non-forest fire. On peat this is mostly burnt scrub, so it marks land clearing as much as crop residue. Forest and plantation fires are left out on purpose: plantations are company decisions, not smallholder rotation choices.

The results are in `data/processed/screen_idn_districts.csv`. The screen found two patterns:
- **drought-year peat burning:** Central Kalimantan, South Sumatra, Jambi
- **every-year farm burning:** Nusa Tenggara maize, peat near Pontianak, West Java rice straw

## Data

| Source | What we use it for | Access |
|---|---|---|
| **NASA FIRMS**: VIIRS S-NPP 375 m active fire, standard processing, 2015–2025 (MODIS 1 km was also downloaded for Kedah and Pulang Pisau as a cross-check, but nothing in the app uses it) | Burning calendar, burning months, "fire seen near here" by district, Indonesia screen | Free MAP_KEY |
| **NASA POWER**: daily agro-climate, 2001–2025 | Rainfall, dry months, dry-year months (the driest fifth of years), heavy-rain days, heat days, root-zone soil wetness | Open |
| **NASA GPM IMERG** V07 Final monthly, 0.1°, 2001–2024 | Rain for each district (8 km around it): dry months, dry years, and the "will a new crop get enough water" check | Earthdata token (cloud OPeNDAP) |
| **NASA SMAP** L3 enhanced surface soil moisture (SPL3SMP_E), 9 km, every third day 2015–2025 | Topsoil wetness by month and in a dry year; lowers the safety score when a new crop is sown into very dry topsoil. Recommended-quality readings exist for only 6 of 42 districts (Nakhon Sawan's rice plain and Pendang in Kedah); over peat, coasts and dense vegetation SMAP flags its retrievals as uncertain and we leave them out | Earthdata token (cloud OPeNDAP) |
| **NASA MODIS** monthly NDVI (MOD13A3 v061), 1 km, 2015–2024, via NASA AppEEARS | Field greenness by month at 8–16 farm points per district: a "green fields" row in the farmer's year and when fields are least green (shown only where greenness swings by 0.1 or more over the year; peat areas stay green and nearly flat) | Earthdata login (AppEEARS) |
| **SoilGrids 2.0** (ISRIC), 250 m, 0–30 cm | Clay, sand, organic carbon, pH: acid-soil and heavy-clay warnings | Open (CC BY 4.0) |
| **ESA WorldCover 2021** (10 m, read at ~270 m) | Land cover for each fire: separates farm fire from forest and plantation fire. Also the farm-land mask for every satellite feature below | Open (CC BY 4.0) |
| **geoBoundaries** ADM2 (Indonesia), ADM1 (Thailand) | Boundaries for the screens | Open (CC BY 4.0) |
| OpenStreetMap tiles, NASA GIBS imagery | Base maps: GIBS on the landing page, OpenStreetMap on the data page | Open |

### One analysis grid for every dataset
The datasets come at very different resolutions, so `pipeline/build_features.py` brings them all to one unit before any scoring: **farm land within 8 km of each district, by calendar month**.

| Dataset | Native | How it gets to district × month |
|---|---|---|
| FIRMS VIIRS | 375 m points, ~twice daily | Detections on farm-type land within 10 km, counted by month |
| GPM IMERG | 0.1° grid, monthly | Mean of the cells within ~8 km |
| POWER | one point per area (~0.5°), daily | Daily values counted or summed by month |
| SMAP L3 | 9 km, daily (every third day used) | The cell at the district centre; recommended-quality days averaged by month |
| MODIS NDVI (MOD13A3) | 1 km, monthly | 8–16 farm points per district, averaged; good-quality pixels only (reliability 0–1) |
| SoilGrids | 250 m, static | Median of farm pixels within 8 km, depth-weighted 0–30 cm |
| ESA WorldCover | 10 m | The farm-land mask: sample points and soil pixels are kept only on cropland, shrub/grass (and herbaceous wetland in peat regions) |

Each month then gets an average-year value and a dry-year value (20th percentile across years; 80th for temperature). Farm sample points are chosen on a 2 km lattice within 8 km of the district centre (`fetch_appeears.py points`, `data/processed/feature_points.csv`).

**What the features change** (`build_explorer_data.py: place_checks`; thresholds are draft rules of thumb and are shown with their numbers):
- Each district's own GPM rain sets its dry months, dry years and wet window, so the "safe to try" score is computed per district instead of per region.
- SMAP: if topsoil is below 15% water in a dry year in the month a new annual crop is sown, the rainfed safety score drops by one, with that reason.
- SoilGrids: a warning for beans on soil below pH 5.0, and for upland crops after rice on soil with 45%+ clay (skipped on organic soils).
- SMAP adds a topsoil-wetness row to "Your year now" where its data passes quality checks; SMAP and soil add plain facts. The data page shows every feature per district.
- MODIS monthly NDVI adds a "green fields" row to "Your year now" and a fact about the least-green months (where the yearly swing is 0.1 or more). It does not change any score. Its AppEEARS request finished the day after submission, so it was added after judging began.
- Not used in the end: MODIS 8-day land surface temperature and evapotranspiration, 16-day 250 m NDVI and ECOSTRESS. The AppEEARS requests for them were too slow to finish before the deadline. The code paths remain in `build_features.py`.

## How it works

```
data/regions/<id>.json      area: bounding box, districts, crop calendar, questions, goals
data/rotations/<id>.yaml    current practice + alternatives: field calendar, crops, text in English + local language
data/crops.csv              crop traits (season length, water need, roots, nitrogen fixing, ground cover…)
        │
pipeline/fetch_power.py     → data/raw/power/…      (NASA POWER daily climate)
pipeline/fetch_firms.py     → data/raw/firms/…      (NASA FIRMS, cached per year)
pipeline/fetch_basemaps.py  → app/basemaps/*.jpg    (Sentinel-2 cloudless image behind each district's fire map)
pipeline/make_firemaps.py   → app/basemaps/*.jpg    (bakes the VIIRS farm-fire heatmap into those images)
pipeline/fetch_imerg.py     → data/raw/imerg/…      (NASA GPM IMERG monthly rain, cloud OPeNDAP)
pipeline/fetch_appeears.py  → data/raw/appeears/…   (MODIS monthly NDVI at farm points)
pipeline/fetch_smap.py      → data/raw/smap/…       (NASA SMAP soil moisture, cloud OPeNDAP)
pipeline/fetch_soilgrids.py → data/raw/soilgrids/…  (SoilGrids topsoil maps)
        │
pipeline/build_features.py  → data/processed/features/<id>.json   (all of the above on the district × month grid)
        │
pipeline/build_explorer_data.py
        → app/data.js           slim data for the farmer app
        → app/data_explore.js   full data for the data page (fire grid, all charts)
        │
app/index.html                  landing page: satellite map (NASA GIBS + FIRMS), data sources, region screen
app/plan.html + app/i18n.js     farmer app (static, no server)
app/explore.html                data page
```

**Scoring is transparent and rule-based.** The tool scores each option from 0 to 5 on six goals:
- no burning
- soil fertility (nitrogen)
- soil cover in the dry season
- low risk of crop failure
- quick income
- animal feed

The risk score compares how long each new crop needs with the wet window after harvest. It checks both an average year and a dry year (the driest 20% of years), so drought risk isn't averaged away. (These dry years are picked from rainfall alone, not from an El Niño index.)

The pipeline doesn't produce sentences. It outputs a reason code with numbers for each score, and the app turns these into sentences in the reader's language.

The farmer's answers change the result:
- Irrigation lengthens the growing window.
- Owning cattle raises the weight on animal feed.
- A field where water often stands rules out dryland crops.
- Deep peat rules out options that need drainage.

The recommended change is the best fit for the farmer's goals. If the current practice already scores better, the tool says so and offers the easiest no-burn step instead.

## Run it locally

```bash
cd farming
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Preview the app (the data is already built and committed)
cd app && python3 -m http.server 8765    # then open http://127.0.0.1:8765
```

### Refresh or rebuild the data
```bash
cp .env.example .env          # add FIRMS_MAP_KEY (free: https://firms.modaps.eosdis.nasa.gov/api/map_key/)
set -a; source .env; set +a

# Climate (no key needed)
python pipeline/fetch_power.py data/regions/nakhon_sawan.json --start 2001-01-01 --end 2025-12-31

# Fires: 5 days per request, cached one file per year, resumes if interrupted.
# The key allows 5,000 requests per 10 minutes; the script waits when the limit is reached.
python pipeline/fetch_firms.py data/regions/nakhon_sawan.json --start 2015-01-01 --end 2025-12-31 --sources VIIRS_SNPP_SP

# Satellite features (needs EARTHDATA_TOKEN for GPM, EARTHDATA_USERNAME/PASSWORD for AppEEARS, in .env)
R="data/regions/nakhon_sawan.json data/regions/kedah.json data/regions/pulang_pisau.json data/regions/kubu_raya.json data/regions/oki.json data/regions/sumbawa.json"
python pipeline/fetch_imerg.py $R
python pipeline/fetch_soilgrids.py $R
python pipeline/fetch_smap.py $R
python pipeline/fetch_appeears.py points $R && python pipeline/fetch_appeears.py submit && python pipeline/fetch_appeears.py wait

# Build the app data for all regions (features + scores), from cached files
pipeline/build_all.sh

# Optional: re-run the screens (Indonesia districts; Thailand provinces), or check one region year by year
python pipeline/screen_indonesia.py --years 2019 2022 2023
python pipeline/screen_indonesia.py --iso THA --adm ADM1 --years 2023 2024
python pipeline/check_burning.py data/regions/kedah.json
```

### Translations
All user-facing text is in English, Thai, Bahasa Indonesia and Bahasa Melayu. Every non-English string is a draft AI translation and needs native-speaker review.

| Text | File |
|---|---|
| Farmer-tool interface | `app/i18n.js` (`I18N`) |
| Region forms: area, questions, answers, goal labels | `app/i18n.js` (`I18N_REGION`) |
| Option text | `data/rotations/<id>.yaml` (English + local language) plus `data/rotations/i18n/<id>.yaml` (the other two) |
| Landing page | `app/landing_i18n.js` |

Run `python pipeline/check_translations.py` after any text change. It lists every missing string or list item across all of the above.

### Add a region
1. Copy a file in `data/regions/` and set the bounding box, districts, crop calendar, questions (with their effects) and goals.
2. Write `data/rotations/<id>.yaml`: the current practice plus at least three alternatives, in English and the local language.
3. Add the region's area, system and question text to `I18N_REGION` in `app/i18n.js` in all four languages, plus any new crop names. Add `data/rotations/i18n/<id>.yaml` for the two remaining languages, then run `pipeline/check_translations.py`.
4. Fetch POWER and FIRMS data for the region, then rebuild.

The app code doesn't change.

## Deploy
The site in `app/` is static: no build step, no server, no API key.
- **Vercel:** Root Directory `farming/app`, Application Preset **Other**, no environment variables.
- **Any static host works:** GitHub Pages, Netlify, or a USB stick (open `plan.html` directly; the landing page needs internet for satellite imagery).

## How proven is each option here?
`data/rotations/evidence.yaml` records, for every alternative, how proven it is in its own area, with source links. It comes from a quick literature and news check on 15 Nov 2026, not a field survey. The farmer page shows it as one plain line under each option, and the data page shows the note and sources. When two options otherwise tie, the better-proven one is listed first.

| Level | Meaning | Options |
|---|---|---|
| practice | Farmers here already do it | jelutung on peat (Pulang Pisau), purun (OKI), relay mung bean before the maize harvest (NTB) |
| programme | A government or local programme here supports it | maize after rice and straw decomposers (Thailand), MADA straw bundling (Kedah), smoke-free swamp rice (OKI) |
| trials | Tried here or nearby, not yet common | mung bean after rice (Nakhon Sawan), no-burn rice + groundnut (Pulang Pisau), no-burn vegetables and pineapple + Liberica (Kubu Raya), rice with fish (OKI), maize stalks for cattle and cashew + gliricidia (NTB) |
| untested | No record found here | straw decomposer and groundnut between rice seasons (Kedah), pineapple agroforestry (Pulang Pisau), jelutung (Kubu Raya) |

## Limitations and what needs review
This is a hackathon prototype. Before real use:
- **Challenge fit:** several options manage crop waste (baling, decomposers, no-burn land preparation) rather than change the crop rotation.
- **Satellite features are coarse:** GPM rain is 0.1° (~11 km) and SMAP 9 km, so one value covers many fields; SMAP is a 0–5 cm reading and struggles under dense crops and standing water. SoilGrids is a modelled map, weakest on peat, and is no substitute for a soil test. The thresholds that turn features into warnings are rules of thumb.
- **Sugarcane:** in Nakhon Sawan the satellite cannot tell rice-straw fire from sugarcane fire, and much of the December–March burning may be cane. The tool is limited to rice-plain districts and says so.
- **Peat:** the wet-window check does little on peat, where it rains most months; waterlogging and peat depth are the real limits, handled by questions.
- **Agronomy:** values in `data/crops.csv` are placeholders. The rotation options, calendars and "what you need" lists are AI-drafted and need checking by local extension services, e.g. Thai Department of Agriculture and Land Development Department, Dinas Pertanian and penyuluh in each Indonesian regency, and MADA.
- **Translations:** all Thai, Indonesian and Malay text is a draft, and the app shows a "draft translation" banner. The most important strings to review are the questions, the risk lines and the disclaimer.
- **Coordinates:** district centres were entered by hand and are accurate to about ±5 km.
- **Calendar vs data:**
  - In Pulang Pisau and OKI, satellite fire peaks in Sep–Oct, about a month later than the assumed burning months. Those calendars should shift.
  - In Kedah, the data shows no August straw-burning peak.
- **Climate:** rain is per district (GPM); daily heat and heavy-rain days still come from one NASA POWER point (~0.5°) per region.
- **Fire detections:** the satellite passes about twice a day. It misses small or brief fires and can't tell whose fire it is. WorldCover is from 2021, after the 2019 fires.
- **Not built yet:** "save as picture" for sharing, a dated satellite photo of a burning day, read-aloud, and field-level slope from SRTM.

## AI use
Following the Space Apps rules on super intelligence (SI): the code, crop options, crop trait placeholders, option text and all translations were drafted with AI assistance (Claude, by Anthropic). A separate AI model reviewed the app's design and content. Every AI-drafted file is marked as such, and the app says this in its footer. The data comes directly from NASA, ESA, ISRIC and geoBoundaries and is not AI-generated.

## Credits and licences
- NASA FIRMS, POWER, GIBS, GPM IMERG (GES DISC) and SMAP (NSIDC): NASA open data. We use no NASA logos or insignia.
- SoilGrids 2.0 © ISRIC – World Soil Information, CC BY 4.0.
- ESA WorldCover 2021 © ESA WorldCover project, CC BY 4.0.
- geoBoundaries (Runfola et al.), CC BY 4.0.
- Farmer-page map backgrounds: Sentinel-2 cloudless 2016 by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016), CC BY 4.0, https://s2maps.eu
- Map tiles © OpenStreetMap contributors (ODbL). Leaflet (BSD-2-Clause) is used on the landing and data pages, not the farmer page.
- Fonts: IBM Plex Sans, IBM Plex Sans Thai Looped, Sarabun (SIL Open Font License), via Google Fonts.
