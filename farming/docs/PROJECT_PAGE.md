# Space Apps project page: text to paste

Team page → **Project** tab → **Edit**. Fill in each field below, then tick both boxes and click **Submit for Judging**.
Deadline: **Sun 15 Nov 2026, 11:59 PM Pacific** (Local Event: Mountain View, CA), which is Mon 16 Nov, 3:59 PM in UTC+8.
You can edit and resubmit until then. Only the last submission counts.

---

## Project Name
Field of View

## High-Level Project Summary
Every dry season, farmers across Southeast Asia clear fields with fire. That causes cross-border haze, peat fires and soil loss. Field of View is a crop-planning tool for farmers in Thailand, Indonesia and Malaysia, built on NASA satellite data. A farmer and an agriculture officer use it together on one phone, in English, Thai, Bahasa Indonesia or Bahasa Melayu.

The farmer picks a district, answers a few plain questions and chooses up to three goals. The tool then shows:
- their farm's year as seen from space: rain from NASA POWER, and fire on farmland nearby from NASA FIRMS
- one practical no-burn change to try next season, compared with what they do now
- what could go wrong, and what to ask their agriculture officer

It answers the challenge by turning long-term NASA Earth observations into crop-rotation choices that protect soil and avoid burning. It's built around farmers' own priorities and leaves the final call to farmers and local experts.

## Link to Project Demo
<!-- REQUIRED: a 30-second-or-shorter video, or 7 slides or fewer, hosted publicly (YouTube unlisted, Google Drive "anyone with link"). -->
TODO: paste the demo link

## Link to Final Project
<!-- Your Vercel production URL. Test it in a private window: it must open without any login. -->
TODO: https://<your-project>.vercel.app

## Detailed Project Description
**What it does**
- **Landing page:** an interactive map of six farming areas over NASA GIBS satellite imagery from each area's worst burning day, with every NASA FIRMS fire detection from 2015 to 2025.
- **Farmer tool** (`/plan.html`), in four short steps:
  1. **Place:** choose a district. A small map shows where satellites saw fire on farmland nearby.
  2. **Farm:** three or four neutral questions, such as what happens to crop waste, slope, standing water, irrigation and cattle. The tool never asks "do you burn?", because burning is illegal or restricted in all three countries.
  3. **Goals:** pick up to three, e.g. no smoke, less fertiliser to buy, protect the soil or peat, safe to try, money soon, animal feed.
  4. **Plan:**
     - "Your year now": rain, farm fires seen from space, and what's in the field each month
     - one change to try, compared with current practice as Better, Same or Worse for each goal
     - when to start, what you need, the work involved, what could go wrong, and what to ask the officer
     - a shareable link (for LINE or WhatsApp) and a one-page printout with a box for the officer's notes

**Six areas, chosen with satellite data:**

| Area | Farming system | Why it was chosen |
|---|---|---|
| Nakhon Sawan, Thailand | Irrigated rice, straw burned | #1 of 77 Thai provinces for fire on cropland, 2023–24 |
| MADA rice area, Kedah, Malaysia | Double-crop rice, straw burned | Malaysia's main rice-straw burning area |
| Pulang Pisau, Central Kalimantan, Indonesia | Rice on peat | #1 of 519 Indonesian districts for farm-linked fire |
| Ogan Komering Ilir, South Sumatra, Indonesia | *Sonor* swamp rice | #2, and the most fire on cropland |
| Kubu Raya, West Kalimantan, Indonesia | Peat horticulture near Pontianak | Burns every year, even in normal years |
| Sumbawa, Dompu and Bima, Indonesia | Hillside maize and cattle | The most every-year burning on cropland |

Each area offers its current practice plus three no-burn alternatives. Examples:
- mung bean or maize after rice
- straw baling, or a decomposer instead of burning
- no-burn land preparation with lime or compost
- rice with fish or ducks
- maize stalks kept as dry-season cattle feed
- peat restoration
- tree crops on steep slopes

Safety caveats are built in, e.g.:
- no draining deep peat
- rewetting is a village decision
- tree crops only where farmers have land rights
- off-season crops only where water allows

**How it works**
1. **Download.** Python scripts download NASA FIRMS active fires (VIIRS 375 m and MODIS, 2015–2025) and NASA POWER daily climate (2001–2025) for each area.
2. **Filter.** ESA WorldCover land cover separates fire on farmland from forest and plantation fire.
3. **Measure.** The scripts compute:
   - burning months
   - in how many of 11 years fire was seen near each district, and when it was last seen
   - dry months, and the driest-20% years (El Niño)
   - heavy-rain days
4. **Score.** Transparent rules score each option on six goals. A key check is whether a new crop fits the wet window after harvest, in a normal year *and* a dry year. The farmer's answers change the result.
5. **Explain.** Every score carries a reason code, shown as a plain sentence in the farmer's language.
6. **Serve.** The output is a static website, with no server and no API key at runtime. The farmer page loads about 180 KB of pre-computed data and needs no map service, so it works on low-end phones with weak signal.

**Benefits**
- Puts 25 years of satellite records behind each farmer's own decision.
- Is honest about risk and uncertainty.
- Speaks the farmer's language.
- Targets the burning season, which is the gap a different crop can fill.

**What we hope to achieve**
A tool that agriculture offices can review, correct and run with farmers. Next steps:
- agronomist and native-speaker review
- field-level slope and soil data
- more districts

**Tools**
- Languages: Python, HTML/CSS/JavaScript
- Map library (landing page and data page only): Leaflet
- Python packages: pandas, rasterio, PyYAML
- Hosting and code: Vercel, GitHub

## Use of Super Intelligence (SI)
Yes. We used Claude (Anthropic) to help write the code and draft the content. A separate AI model reviewed the design and content.

AI-drafted content includes:
- the crop options and their text
- placeholder crop-trait values
- district coordinates
- the Thai, Bahasa Indonesia and Bahasa Melayu translations

Disclosures and limits:
- AI-drafted content is labelled in the code, the data files and the app. The app shows a "draft translation" label and an AI-use note in its footer.
- All data comes directly from NASA, ESA and geoBoundaries and is not AI-generated.
- No AI-generated images or video are used, and no NASA logos or insignia.

## NASA Data
- **NASA FIRMS active fire data:** VIIRS S-NPP (375 m) and MODIS (1 km) standard processing, 2015–2025. Used for each area's burning calendar, for the "fire seen near you" facts per district (farm land only), and to screen all Indonesian districts and Thai provinces.
- **NASA POWER daily agroclimatology, 2001–2025:** rainfall, temperature and root-zone soil wetness. Used for dry months, dry-year (El Niño) analysis and heavy-rain days, and to check whether new crops fit the wet season.
- **NASA GIBS / Worldview:** MODIS Terra true-colour imagery and reference layers (coastlines, place labels), shown on the landing-page map for each area's worst burning day.

## Space Agency Partner Data and Other References
- **ESA WorldCover 2021** (10 m land cover), from ESA, a 2026 Space Apps partner agency. CC BY 4.0. Used to separate fire on farmland from forest and plantation fire.
- **geoBoundaries:** administrative boundaries (Runfola et al.), CC BY 4.0. Used for Indonesian districts and Thai provinces.
- **OpenStreetMap** map tiles (ODbL), on the data page.
- **Leaflet** (BSD-2-Clause).
- **Fonts:** IBM Plex Sans, IBM Plex Sans Thai Looped, Sarabun (SIL Open Font License), via Google Fonts.
- **Python libraries:** requests, pandas, numpy, rasterio, PyYAML, Pillow.
- **Background sources** for the burning context, listed in the project README:
  - Bangkok Post, Nation Thailand and The Star reporting on maize burning and the burn-free corn import rules
  - Kedah open-burning rules and MADA's straw programmes
- **AI assistance:** Claude (Anthropic), as described above.
- **Code:** <GitHub repo URL. It must be public if you link it.>
