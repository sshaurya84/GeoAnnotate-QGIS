"""
Build a styled QGIS project (project.qgz) referencing the GeoPackage layers plus
the Esri World Imagery XYZ basemap, with categorized styling per `class`.

Run inside the QGIS Python Console, or headless via run_project_standalone wrapper.
"""

import os
import random

from qgis.core import (
    QgsCategorizedSymbolRenderer,
    QgsCoordinateReferenceSystem,
    QgsProject,
    QgsRasterLayer,
    QgsRendererCategory,
    QgsSymbol,
    QgsVectorLayer,
    QgsWkbTypes,
)
from qgis.PyQt.QtGui import QColor

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:
    HERE = os.getcwd()
REPO = os.path.dirname(HERE)
GPKG = os.path.join(REPO, "data", "training_data.gpkg")
PROJECT_PATH = os.path.join(REPO, "project.qgz")

CLASS_COLORS = {
    # buildings
    "residential": "#e41a1c", "commercial": "#ff7f00",
    "industrial": "#984ea3", "other": "#999999",
    # roads
    "primary": "#000000", "secondary": "#525252",
    "path": "#bdbdbd",
    # landcover
    "vegetation": "#4daf4a", "water": "#377eb8",
    "bare": "#d9b38c", "paved": "#969696",
}


def categorized(layer, field):
    categories = []
    values = sorted({str(f[field]) for f in layer.getFeatures() if f[field] is not None})
    for val in values:
        sym = QgsSymbol.defaultSymbol(layer.geometryType())
        color = QColor(CLASS_COLORS.get(val, "#%06x" % random.randint(0, 0xFFFFFF)))
        sym.setColor(color)
        if layer.geometryType() == QgsWkbTypes.PolygonGeometry:
            sym.setOpacity(0.6)
        if layer.geometryType() == QgsWkbTypes.LineGeometry:
            sym.setWidth(0.8 if val != "primary" else 1.4)
        categories.append(QgsRendererCategory(val, sym, val))
    layer.setRenderer(QgsCategorizedSymbolRenderer(field, categories))


def main():
    project = QgsProject.instance()
    project.clear()
    project.setCrs(QgsCoordinateReferenceSystem("EPSG:4326"))

    # Basemap (XYZ). Needs internet to render; stored as a layer reference.
    url = ("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/"
           "MapServer/tile/%7Bz%7D/%7By%7D/%7Bx%7D")
    xyz_uri = f"type=xyz&url={url}&zmax=19&zmin=0"
    basemap = QgsRasterLayer(xyz_uri, "Esri World Imagery", "wms")
    if basemap.isValid():
        project.addMapLayer(basemap)
    else:
        print("WARNING: basemap layer invalid (offline?) - added vectors only")

    # Vector layers (order: aoi bottom-ish, then landcover, roads, buildings on top)
    for name, field in (("aoi", None), ("landcover", "class"),
                        ("roads", "class"), ("buildings", "class")):
        lyr = QgsVectorLayer(f"{GPKG}|layername={name}", name, "ogr")
        if not lyr.isValid():
            print(f"WARNING: layer '{name}' invalid, skipping")
            continue
        if field:
            categorized(lyr, field)
        project.addMapLayer(lyr)

    ok = project.write(PROJECT_PATH)
    print(f"{'Saved' if ok else 'FAILED to save'} project: {PROJECT_PATH}")


if __name__ == "__main__":
    main()
