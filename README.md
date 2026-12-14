# Heatwise
Urban Tree Canopy Estimation and Scenario-Based Greenery Planning for Heat Mitigation in Quezon City Using Machine Learning.

## Local setup (Windows / PowerShell)
1. Open this folder in VS Code. In its terminal run:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe app.py
   ```
2. Open http://127.0.0.1:5000 and check http://127.0.0.1:5000/api/health. Internet access is needed for the Leaflet and Chart.js CDN files and OpenStreetMap tiles.
3. Run ` .\.venv\Scripts\python.exe -m unittest discover -s tests` for basic backend smoke tests.

## Git collaboration
`data/` (except its placeholder), virtual environments, caches, and ZIPs are ignored. Share the derived data archive separately with authorized teammates. Review source dataset redistribution terms before making generated data public. Do not commit original imagery, model binaries, credentials or Colab Drive files. Each teammate clones the repository and independently extracts the same verified data archive. A source-only GitHub repo will not run with the real data until the archive is installed.

## Interpretation
Historical 2020 analysis, not current conditions. Map footprints are derived from eligible 100 m cell assignments, not administrative boundary polygons; partial city cells are drawn as full squares. The overview shows barangay summaries, while the simulator shows cell-level cooling. All scenarios are precomputed, on 5% utilization increments. Conditional-cap is the default. No retraining is performed at runtime. The app makes no claim of causal or guaranteed cooling. Population benefit is an aggregate person-degree proxy, not a count of protected individuals.
