"""
Automated QA for data/training_data.gpkg.

Checks, per layer:
  - feature count
  - invalid geometries
  - nulls in required fields
  - categorical values outside the allowed enumeration
  - duplicate ids
  - CRS == EPSG:4326

Run from the QGIS Python Console. Paste the printed report into docs/qa-checklist.md.
"""

import os

from qgis.core import QgsVectorLayer

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:
    HERE = os.getcwd()
REPO = os.path.dirname(HERE)
GPKG = os.path.join(REPO, "data", "training_data.gpkg")

# Allowed values must match docs/schema.md exactly.
CONF = {"high", "medium", "low"}
ENUMS = {
    "buildings": {
        "class": {"residential", "commercial", "industrial", "other"},
        "material": {"roof_dark", "roof_light", "metal", "unknown"},
        "confidence": CONF,
    },
    "roads": {
        "class": {"primary", "secondary", "residential", "path"},
        "surface": {"paved", "unpaved", "unknown"},
        "confidence": CONF,
    },
    "landcover": {
        "class": {"vegetation", "water", "bare", "paved"},
        "confidence": CONF,
    },
    "aoi": {},
}
REQUIRED = {
    "aoi": ["id", "name"],
    "buildings": ["id", "class", "confidence"],
    "roads": ["id", "class", "confidence"],
    "landcover": ["id", "class", "confidence"],
}

OPTIONAL_FIELDS = {"material", "surface"}  # null allowed; only enum-checked if present


def is_null(v):
    return v is None or (isinstance(v, str) and v.strip() == "") or str(v) == "NULL"


def check_layer(name):
    lyr = QgsVectorLayer(f"{GPKG}|layername={name}", name, "ogr")
    if not lyr.isValid():
        print(f"[{name}] MISSING or invalid layer")
        return None

    field_names = [f.name() for f in lyr.fields()]
    invalid_geom = nulls = bad_enum = 0
    ids = []
    for feat in lyr.getFeatures():
        geom = feat.geometry()
        if geom is None or geom.isEmpty() or not geom.isGeosValid():
            invalid_geom += 1
        for req in REQUIRED.get(name, []):
            if req in field_names and is_null(feat[req]):
                nulls += 1
        for fld, allowed in ENUMS.get(name, {}).items():
            if fld not in field_names:
                continue
            val = feat[fld]
            if is_null(val):
                if fld in OPTIONAL_FIELDS:
                    continue
            elif str(val) not in allowed:
                bad_enum += 1
        if "id" in field_names and not is_null(feat["id"]):
            ids.append(feat["id"])

    dupes = len(ids) - len(set(ids))
    crs = lyr.crs().authid()
    ok = (invalid_geom == 0 and nulls == 0 and bad_enum == 0 and dupes == 0
          and crs == "EPSG:4326")
    print(f"[{name}] count={lyr.featureCount()} invalid_geom={invalid_geom} "
          f"null_required={nulls} bad_enum={bad_enum} dup_id={dupes} crs={crs} "
          f"-> {'PASS' if ok else 'FAIL'}")
    return ok


print(f"QA report for {GPKG}\n" + "-" * 60)
if not os.path.exists(GPKG):
    print("GeoPackage not found. Run scripts/generate_sample_data.py first.")
else:
    results = [check_layer(n) for n in ("aoi", "buildings", "roads", "landcover")]
    print("-" * 60)
    print("OVERALL:", "PASS" if all(r for r in results if r is not None)
          and None not in results else "FAIL (see above)")
