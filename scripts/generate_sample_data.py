"""
Bootstrap the training-data GeoPackage with the correct schema and a few example
features, so you can immediately start refining instead of building layers by hand.

Run from the QGIS Python Console:
    Plugins > Python Console > (open script) > Run

It creates <repo>/data/training_data.gpkg with four layers in EPSG:4326:
    aoi (polygon), buildings (polygon), roads (line), landcover (polygon)

Existing layers in the GeoPackage are overwritten.
"""

import os

from qgis.core import (
    QgsCoordinateReferenceSystem,
    QgsFeature,
    QgsField,
    QgsFields,
    QgsGeometry,
    QgsPointXY,
    QgsVectorFileWriter,
    QgsVectorLayer,
    QgsProject,
)
from qgis.PyQt.QtCore import QVariant

# --- Resolve the repo root relative to this script (fallback to CWD) ---
try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:
    HERE = os.getcwd()
REPO = os.path.dirname(HERE)
DATA_DIR = os.path.join(REPO, "data")
os.makedirs(DATA_DIR, exist_ok=True)
GPKG = os.path.join(DATA_DIR, "training_data.gpkg")

CRS = QgsCoordinateReferenceSystem("EPSG:4326")

# A tiny example AOI near (lon=-122.42, lat=37.77). Move/redraw to your real AOI.
CX, CY = -122.4200, 37.7700
D = 0.0030  # ~330 m half-width


def fields(spec):
    f = QgsFields()
    for name, typ in spec:
        f.append(QgsField(name, typ))
    return f


def rect(cx, cy, dx, dy):
    return QgsGeometry.fromPolygonXY([[
        QgsPointXY(cx - dx, cy - dy),
        QgsPointXY(cx + dx, cy - dy),
        QgsPointXY(cx + dx, cy + dy),
        QgsPointXY(cx - dx, cy + dy),
        QgsPointXY(cx - dx, cy - dy),
    ]])


def write_layer(name, wkb, field_spec, features):
    """features: list of (geometry, [attr values matching field_spec order])."""
    flds = fields(field_spec)
    opts = QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName = "GPKG"
    opts.layerName = name
    # First layer creates the file; subsequent layers are appended.
    opts.actionOnExistingFile = (
        QgsVectorFileWriter.CreateOrOverwriteFile
        if not os.path.exists(GPKG)
        else QgsVectorFileWriter.CreateOrOverwriteLayer
    )
    writer = QgsVectorFileWriter.create(
        GPKG, flds, wkb, CRS, QgsProject.instance().transformContext(), opts
    )
    if writer.hasError() != QgsVectorFileWriter.NoError:
        raise RuntimeError(f"{name}: {writer.errorMessage()}")
    for geom, attrs in features:
        feat = QgsFeature(flds)
        feat.setGeometry(geom)
        feat.setAttributes(attrs)
        writer.addFeature(feat)
    del writer  # flush
    print(f"  wrote layer '{name}' ({len(features)} features)")


from qgis.core import QgsWkbTypes

print(f"Creating GeoPackage: {GPKG}")
if os.path.exists(GPKG):
    os.remove(GPKG)

# aoi
write_layer(
    "aoi",
    QgsWkbTypes.Polygon,
    [("id", QVariant.Int), ("name", QVariant.String), ("area_km2", QVariant.Double)],
    [(rect(CX, CY, D, D), [1, "Sample AOI", None])],
)

# buildings
write_layer(
    "buildings",
    QgsWkbTypes.Polygon,
    [("id", QVariant.Int), ("class", QVariant.String),
     ("material", QVariant.String), ("confidence", QVariant.String),
     ("notes", QVariant.String)],
    [
        (rect(CX - 0.0012, CY + 0.0010, 0.00035, 0.00030),
         [1, "residential", "roof_dark", "high", None]),
        (rect(CX + 0.0009, CY + 0.0008, 0.00050, 0.00040),
         [2, "commercial", "roof_light", "medium", None]),
        (rect(CX + 0.0014, CY - 0.0011, 0.00070, 0.00055),
         [3, "industrial", "metal", "high", None]),
    ],
)

# roads (lines)
def line(pts):
    return QgsGeometry.fromPolylineXY([QgsPointXY(x, y) for x, y in pts])

write_layer(
    "roads",
    QgsWkbTypes.LineString,
    [("id", QVariant.Int), ("class", QVariant.String),
     ("surface", QVariant.String), ("confidence", QVariant.String)],
    [
        (line([(CX - D, CY), (CX + D, CY)]), [1, "primary", "paved", "high"]),
        (line([(CX, CY - D), (CX, CY + D)]), [2, "residential", "paved", "high"]),
    ],
)

# landcover
write_layer(
    "landcover",
    QgsWkbTypes.Polygon,
    [("id", QVariant.Int), ("class", QVariant.String), ("confidence", QVariant.String)],
    [
        (rect(CX - 0.0015, CY - 0.0015, 0.0010, 0.0010), [1, "vegetation", "high"]),
        (rect(CX + 0.0015, CY + 0.0015, 0.0010, 0.0010), [2, "paved", "medium"]),
    ],
)

# Load the layers into the current project for editing.
for name in ("aoi", "landcover", "roads", "buildings"):
    lyr = QgsVectorLayer(f"{GPKG}|layername={name}", name, "ogr")
    if lyr.isValid():
        QgsProject.instance().addMapLayer(lyr)

print("Done. Refine these features over your real AOI, then run scripts/qa_check.py.")
