# Build Workflow (step-by-step)

This is the reproducible procedure used to create the dataset. Total time ~1–2 hours.

## 1. New project + CRS
1. `Project > New`.
2. Bottom-right CRS button -> set project CRS to **EPSG:4326 (WGS 84)**.
3. `Project > Save As...` -> `project.qgz` in the repo root.

## 2. Add the satellite basemap
- Add the **Esri World Imagery** XYZ layer (see [install.md](install.md)).

## 3. Pick the Area of Interest (AOI)
- Pan/zoom to a familiar ~0.5–1 km^2 area (your neighborhood works well).
- This is the area you will fully label.

## 4. Create the GeoPackage + layers
You can do this two ways:

**A) Automated (fastest):** open `Plugins > Python Console`, then run
`scripts/generate_sample_data.py`. It creates `data/training_data.gpkg` with all four layers
(correct fields + CRS) and a few example features to refine.

**B) Manual:** `Layer > Create Layer > New GeoPackage Layer`, database
`data/training_data.gpkg`, and create each layer (`aoi`, `buildings`, `roads`, `landcover`)
with the geometry type and fields from [schema.md](schema.md).

## 5. Draw the AOI
- Select the `aoi` layer -> `Toggle Editing` (pencil) -> `Add Polygon Feature` -> draw the
  boundary -> fill `id`, `name` -> `Save Layer Edits`.

## 6. Digitize and label features
- For each of `buildings`, `roads`, `landcover`: toggle editing, add features, fill attributes
  per [labeling-guidelines.md](labeling-guidelines.md).
- Aim for **30–50 features total** within the AOI.
- Enable snapping (`Project > Snapping Options`) for clean shared edges and connected roads.
- Use the **attribute form** to pick `class`/`confidence` from the allowed values.

## 7. Style the layers (readability)
- `buildings` categorized by `class`; `roads` categorized by `class` with line widths;
  `landcover` categorized by `class` with semi-transparent fills. Save the project.

## 8. QA
- Run automated checks: Python Console -> `scripts/qa_check.py`.
- Run interactive checks: `Vector > Topology Checker` and
  `Processing Toolbox > Check validity`.
- Record outcomes in [qa-checklist.md](qa-checklist.md).

## 9. Export deliverables
- Run `scripts/export_geojson.py` (writes `exports/*.geojson`), or
  `Right-click layer > Export > Save Features As... > GeoJSON` for each layer.
- Save `project.qgz`.
