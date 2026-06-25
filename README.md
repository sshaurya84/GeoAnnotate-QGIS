# QGIS AI Training-Data Sample

A small, reproducible **geospatial annotation** dataset built in QGIS. It demonstrates: digitizing features
from satellite imagery, designing a clean attribute schema, performing topology/QA checks,
handling coordinate reference systems correctly, and documenting everything so the data is
usable as an AI/ML training asset.

## What this project delivers

| Deliverable | Location | Description |
|---|---|---|
| QGIS project | `project.qgz` | Styled map with basemap + labeled layers |
| Source dataset | `data/training_data.gpkg` | GeoPackage with `aoi`, `buildings`, `roads`, `landcover` layers |
| Exports | `exports/*.geojson` | Portable, ML-friendly copies of each layer |
| Attribute dictionary | `docs/schema.md` | Every field, type, and allowed value |
| Labeling guidelines | `docs/labeling-guidelines.md` | How each class is decided (annotation spec) |
| QA checklist | `docs/qa-checklist.md` | Validation steps + recorded results |
| Scripts | `scripts/` | PyQGIS scripts to bootstrap data and run automated QA |

## Coordinate reference system

- Storage / exports: **EPSG:4326 (WGS 84)** — the common interchange CRS for ML datasets.
- Measurement QA (area/length): a local **UTM** zone is used so metric checks are accurate.

## Data sources & attribution

- Basemap imagery: **Esri World Imagery** (XYZ tile service) used for on-screen digitizing.
  Attribution: *Source: Esri, Maxar, Earthstar Geographics, and the GIS User Community.*
  For a fully openly-licensed alternative, use **OpenAerialMap** imagery.
- All vector features in this dataset were digitized by hand for this sample.

## How to open

1. Install **QGIS LTR** (see [docs/install.md](docs/install.md)).
2. Open `project.qgz` in QGIS.
3. The basemap is an XYZ layer (needs internet); vector layers load from `data/training_data.gpkg`.

## How to reproduce

See [docs/workflow.md](docs/workflow.md) for the full step-by-step build, and `scripts/` for the
PyQGIS automation (bootstrap sample data + automated QA). Run scripts from the QGIS
**Python Console** (`Plugins > Python Console`).

## Repository layout

```text
qgis/
  README.md
  project.qgz                 # created in QGIS
  data/
    training_data.gpkg        # source GeoPackage (created in QGIS / via script)
  exports/
    buildings.geojson
    roads.geojson
    landcover.geojson
    aoi.geojson
  docs/
    install.md
    workflow.md
    schema.md
    labeling-guidelines.md
    qa-checklist.md
  scripts/
    generate_sample_data.py     # PyQGIS: bootstrap example GeoPackage
    qa_check.py                 # PyQGIS: validity / null / enum checks
    export_geojson.py           # PyQGIS: export all layers to GeoJSON
    create_project.py           # PyQGIS: build styled project.qgz
    run_pipeline_standalone.py  # headless: generate -> QA -> export
    run_project_standalone.py   # headless: build project.qgz
```

## Quick start (already bootstrapped)

This repo ships with a working bootstrap dataset so the deliverables exist immediately.
It was generated headlessly with the installed QGIS LTR Python:

```powershell
& "C:\Program Files\QGIS 3.44.11\bin\python-qgis-ltr.bat" scripts\run_pipeline_standalone.py
& "C:\Program Files\QGIS 3.44.11\bin\python-qgis-ltr.bat" scripts\run_project_standalone.py
```

Then open `project.qgz` in QGIS and refine the features over your real Area of Interest
following [docs/workflow.md](docs/workflow.md) and [docs/labeling-guidelines.md](docs/labeling-guidelines.md).
# GeoAnnotate-QGIS
