# Field of View — Space Apps 2026 "Field Shift"

Team **Field of View** is building a crop-rotation decision-support tool for the NASA Space Apps 2026
challenge "Field Shift: Adapting Farms with NASA Data". The challenge ask and its dataset list are in `BRIEF.md`.

## Focus
- **Users: farmers.** The main product (`app/plan.html`; `app/index.html` is the judges' landing page) is a mobile-first tool a smallholder farmer can use:
  pick field → answer 4 plain questions → pick up to 3 goals → compare options, each with a 12-month field plan,
  why it could work, what to watch out for, and what to check. Analyst charts live in `app/explore.html` (for judges and extension officers).
  Write farmer-facing text in plain words, with no dataset jargon.
- **Regions** (`data/regions/*.json` + `data/rotations/<id>.yaml`). Indonesian picks are backed by a district-level
  fire check (`pipeline/screen_indonesia.py` → `data/processed/screen_idn_districts.csv`: VIIRS 2019/2022/2023 × ESA WorldCover):
  - 🇹🇭 Nakhon Sawan: irrigated rice on the central plains, straw burned after harvest. #1 of 77 Thai provinces for cropland fire in 2023–24 (`screen_indonesia.py --iso THA --adm ADM1`). It replaced Nan, where 70–90% of fire is on tree cover; Nan's files are kept but not built.
  - 🇲🇾 MADA, Kedah: double-crop rice, straw burned (fire peaks Feb–Mar); burning legal only under the Open Burning Order conditions (1–5pm)
  - 🇮🇩 Pulang Pisau, C. Kalimantan: #1 of 519 districts for non-forest fire (mostly burnt scrub on peat); rice/food crops on peat; drought years
  - 🇮🇩 OKI, S. Sumatra: #2; most cropland fire; sonor swamp-rice burning in drought years
  - 🇮🇩 Kubu Raya, W. Kalimantan: burns every year; peat horticulture next to Pontianak
  - 🇮🇩 Sumbawa/Dompu/Bima, NTB: biggest every-year cropland burning; dryland maize + cattle
- **Must have (from the brief):** >= 3 rotation strategies including the existing one. Each has why it was suggested,
  evidence, benefits, information gaps, and risks needing local review. Farmer priorities are inputs.
  Supports, never replaces, farmer judgment.

## Farmer page (app/plan.html) — design rules (from the Fable design review)
- Likely user: an extension officer / village head sitting with a farmer on one low-end phone. Plain words, 18px text, no charts beyond the year strip.
- Flow: place (district list, optional GPS) → 3–4 neutral questions (never "do you burn?") → up to 3 goals →
  "Your year now" → "One change to try" (compared Better/Same/Worse with current practice) → other ideas.
- Text: interface strings in `app/i18n.js` (en/th/id/ms, AI drafts flagged); region text (questions, places, options) is
  English + the region's language only. The pipeline emits reason *codes* that the page turns into sentences.
- No map or external JS on the farmer page; fonts degrade to system fonts. `translate="no"` stops browser auto-translation.

## Architecture (keep it simple)
1. `pipeline/` — Python scripts fetch and pre-compute data for a region into `data/processed/`.
   The demo runs from cached files, never from live APIs.
2. Scoring is deterministic code: rotation × crop traits × field indicators × farmer weights → scores + reasons.
3. The "SI" (AI) layer writes the explanation for each rotation, *using only the computed numbers* passed to it.
   It never invents evidence.
4. `app/` — the web UI: map, priority sliders, rotation comparison cards.

## Data substitutions for Southeast Asia
The US-only sources in the brief are replaced as follows; see `docs/DATA_SOURCES.md`.
SSURGO → SoilGrids. Cropland Data Layer → ESA WorldCover + NDVI phenology + FIRMS. PRISM → NASA POWER / ERA5.
OpenET → ECOSTRESS / MODIS ET. NASS → FAOSTAT / Thai OAE stats.

## Conventions
- Python 3, `pip install -r requirements.txt`. Secrets go in `.env` (see `.env.example`). Never commit `.env`.
- `data/raw/` holds downloads. `data/processed/` holds derived files. Both are git-ignored except small configs.
- Crop trait values in `data/crops.csv` are first-pass placeholders until a source is filled in.
  Never present them as authoritative.
- Cite every dataset used, by name, in the app and on the project page.

## Farm-fire filter
The farmer page's facts and small map count only FIRMS VIIRS fires on farm-type ESA WorldCover land: cropland and shrub/grass, plus herbaceous wetland in the peat regions (set by `farm_landcover` in the region JSON). Forest and plantation fire is left out. The landing page map shows all fires.

## Satellite features (one grid)
`pipeline/build_features.py` harmonises GPM IMERG (0.1°), SMAP L3 (9 km, `fetch_smap.py`), MODIS monthly NDVI (1 km, via AppEEARS
point samples at farm points from `data/processed/feature_points.csv`; not in the build until that request finishes) and SoilGrids (250 m) to **farm land within 8 km of each
district × calendar month** (average year + dry-year 20th percentile). `build_explorer_data.py: place_checks` turns them into
per-district fit scores (GPM rain window, SMAP dry topsoil) and warnings (acid soil, heavy clay), with the
thresholds at the top of that file. Rebuild everything from cache with `pipeline/build_all.sh`.
Logins: `EARTHDATA_TOKEN` (GES DISC cloud OPeNDAP) and `EARTHDATA_USERNAME`/`EARTHDATA_PASSWORD` (AppEEARS only) in `.env`; never print them.
