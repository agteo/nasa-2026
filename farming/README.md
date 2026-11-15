# Field of View

Crop-rotation decision support for Southeast Asian farmers, built on NASA Earth observations.
NASA Space Apps 2026 — challenge "Field Shift: Adapting Farms with NASA Data".

Satellites show when fields sit bare or burned and where they are most vulnerable.
Field of View compares a farm's current rotation with no-burn alternatives, scored against the farmer's
own priorities, and explains why each option was suggested, what supports it, and what still needs local checking.

## Layout
- `BRIEF.md` — challenge summary · `docs/PLAN.md` — build order · `docs/DATA_SOURCES.md` — datasets
- `data/regions/` — region configs · `data/crops.csv` — crop traits · `data/rotations.yaml` — strategies
- `pipeline/` — fetch and compute scripts · `app/` — web UI (TODO)

## Quick start
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python pipeline/fetch_power.py data/regions/nan.json
    FIRMS_MAP_KEY=... python pipeline/fetch_firms.py data/regions/nan.json
