"""
Export every layer in data/training_data.gpkg to exports/<layer>.geojson (EPSG:4326).

Run from the QGIS Python Console after labeling + QA.
"""

import os

from qgis.core import (
    QgsCoordinateReferenceSystem,
    QgsCoordinateTransformContext,
    QgsVectorFileWriter,
    QgsVectorLayer,
)

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:
    HERE = os.getcwd()
REPO = os.path.dirname(HERE)
GPKG = os.path.join(REPO, "data", "training_data.gpkg")
OUT = os.path.join(REPO, "exports")
os.makedirs(OUT, exist_ok=True)

CRS = QgsCoordinateReferenceSystem("EPSG:4326")
LAYERS = ("aoi", "buildings", "roads", "landcover")

print(f"Exporting from {GPKG}")
for name in LAYERS:
    lyr = QgsVectorLayer(f"{GPKG}|layername={name}", name, "ogr")
    if not lyr.isValid():
        print(f"  skip '{name}' (not found)")
        continue
    dest = os.path.join(OUT, f"{name}.geojson")
    opts = QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName = "GeoJSON"
    opts.fileEncoding = "UTF-8"
    err, msg = QgsVectorFileWriter.writeAsVectorFormatV2(
        lyr, dest, QgsCoordinateTransformContext(), opts
    )[:2]
    if err == QgsVectorFileWriter.NoError:
        print(f"  wrote {dest} ({lyr.featureCount()} features)")
    else:
        print(f"  ERROR exporting '{name}': {msg}")

print("Done.")
