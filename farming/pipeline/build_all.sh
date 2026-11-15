#!/bin/sh
# Rebuild the app data for the six regions from cached downloads (no network needed).
#   1. build_features.py      harmonise GPM / SMAP / MODIS / SoilGrids to district x month
#   2. build_explorer_data.py score options and write app/data.js + app/data_explore.js
set -e
cd "$(dirname "$0")/.."
REGIONS="data/regions/nakhon_sawan.json data/regions/kedah.json data/regions/pulang_pisau.json data/regions/kubu_raya.json data/regions/oki.json data/regions/sumbawa.json"
PY=${PY:-.venv/bin/python}
$PY -I pipeline/build_features.py $REGIONS
$PY -I pipeline/build_explorer_data.py $REGIONS
