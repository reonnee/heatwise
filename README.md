# Heatwise
Urban Tree Canopy Estimation and Scenario-Based Greenery Planning for Heat Mitigation in Quezon City Using Machine Learning.

## Local setup (Windows / PowerShell)
1. Run `09_heatwise_data_export.ipynb` in Google Colab against the verified project Drive root. Download `heatwise_web_data.zip`.
2. Extract that ZIP into this repository root, so `data/metadata.json` and `data/cells/` exist. Do not create an extra nested `data/data` directory.
3. Open this folder in VS Code. In its terminal run:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe app.py
   ```
4. Open http://127.0.0.1:5000 and check http://127.0.0.1:5000/api/health. Internet access is needed for the Leaflet and Chart.js CDN files and OpenStreetMap tiles.
5. Run ` .\.venv\Scripts\python.exe -m unittest discover -s tests` for basic backend smoke tests.

## Git collaboration
`data/` (except its placeholder), virtual environments, caches, and ZIPs are ignored. Share the derived data archive separately with authorized teammates. Review source dataset redistribution terms before making generated data public. Do not commit original imagery, model binaries, credentials or Colab Drive files. Each teammate clones the repository and independently extracts the same verified data archive. A source-only GitHub repo will not run with the real data until the archive is installed.

```powershell
git init -b main
git add .
git status
git commit -m "Initialize Heatwise Flask application"
git remote add origin https://github.com/YOUR-USERNAME/heatwise.git
git push -u origin main
```
Create an empty GitHub repository first (no README or .gitignore). Replace the URL with the actual remote; authenticate using Git Credential Manager or GitHub CLI as appropriate. For collaboration, invite teammates in repository settings; use branches and pull requests.

## Interpretation
Historical 2020 analysis, not current conditions. Map footprints are derived from eligible 100 m cell assignments, not administrative boundary polygons; partial city cells are drawn as full squares. The overview shows barangay summaries, while the simulator shows cell-level cooling. All scenarios are precomputed, on 5% utilization increments. Conditional-cap is the default. No retraining is performed at runtime. The app makes no claim of causal or guaranteed cooling. Population benefit is an aggregate person-degree proxy, not a count of protected individuals.
