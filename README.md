# NASA Space Apps Challenge 2026

Projects built for the [2026 NASA Space Apps Challenge](https://www.spaceappschallenge.org/2026/), a global hackathon on 14–15 November 2026 where teams use NASA's open data to tackle challenges on Earth and in space.

Each project lives in its own folder.

| Folder | Project | Challenge |
|---|---|---|
| [`farming/`](farming/) | **Field of View**: a crop planner for farmers in Thailand, Indonesia and Malaysia. It uses NASA satellite fire and climate data to show when fields burn and sit bare, and suggests no-burn crop rotations to try. | [Field Shift: Adapting Farms with NASA Data](https://www.spaceappschallenge.org/2026/challenges/adapting-farms-with-nasa-data/) |

Team: **Field of View**

## Field of View at a glance
- **Landing page** (`farming/app/index.html`): an interactive map of the six areas over NASA satellite imagery, with every fire detection; explains the space data used.
- **Farmer app** (`farming/app/plan.html`): choose a district, answer a few questions about the farm, pick what matters most. See the farm's year (rain, fires seen from space, what's in the field) and one change to try next season. Available in English, Thai, Bahasa Indonesia and Bahasa Melayu.
- **Data page** (`farming/app/explore.html`): fire and climate charts and a fire map, for agriculture officers and judges.
- **Regions:** Nakhon Sawan (Thailand), MADA rice area in Kedah (Malaysia), and Pulang Pisau, Ogan Komering Ilir, Kubu Raya and Sumbawa/Dompu/Bima (Indonesia). The Thai and Indonesian areas were picked by screening every province or district for satellite fire detections on farmland.
- **NASA data:** FIRMS active fires (VIIRS), GPM IMERG rain, SMAP soil moisture, MODIS NDVI field greenness and POWER daily weather, all harmonised to one district × month grid. Also uses SoilGrids soil, ESA WorldCover land cover, geoBoundaries district boundaries and Sentinel-2 cloudless map backgrounds (EOX, CC BY 4.0).

The site is static HTML and JavaScript, so it needs no server or API key. Python scripts in `farming/pipeline/` download the data and build it into `farming/app/data.js`. See [`farming/README.md`](farming/README.md) to rebuild it.

## Status and AI use
This is a hackathon prototype. Crop facts, option text, district coordinates and the Thai, Indonesian and Malay translations were drafted with AI assistance (Claude). None of them have been reviewed yet by agronomists or native speakers. The app suggests ideas only; it does not replace farmers' own judgement or local agricultural advice.
