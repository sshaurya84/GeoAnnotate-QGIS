# QA Checklist & Results

Run before delivering the dataset. Tick each item and paste the script output below.
The automated portions are produced by `scripts/qa_check.py` (run from the QGIS Python Console).

## Geometry

- [ ] No invalid geometries (`Processing > Check validity` returns 0 invalid).
- [ ] No self-intersections (Topology Checker rule: *must not have invalid geometries*).
- [ ] `buildings` do not overlap each other (Topology rule: *must not overlap*).
- [ ] `landcover` polygons do not overlap each other.
- [ ] `roads` connect at intersections (endpoints snapped; *must not have dangles* where applicable).
- [ ] All features fall **inside the AOI** polygon.

## Attributes

- [x] No null values in required fields (`id`, `class`, `confidence`). *(automated)*
- [x] Every `class` value is within the allowed enumeration in [schema.md](schema.md). *(automated)*
- [x] Every `confidence` value is one of `high` / `medium` / `low`. *(automated)*
- [x] `id` is unique within each layer. *(automated)*
- [ ] Low-confidence features have a populated `notes` field. *(re-check after manual labeling)*

## CRS & counts

- [x] All layers report **EPSG:4326**. *(automated)*
- [ ] Area/length recomputed in local UTM looks sane (no zero-area polygons, no zero-length lines).
- [x] Feature counts recorded below.

## Recorded results

Output of `scripts/qa_check.py` for the bootstrap dataset (`data/training_data.gpkg`).
Re-run and replace after you finish manual digitizing.

```text
QA report for data/training_data.gpkg
------------------------------------------------------------
[aoi]       count=1 invalid_geom=0 null_required=0 bad_enum=0 dup_id=0 crs=EPSG:4326 -> PASS
[buildings] count=3 invalid_geom=0 null_required=0 bad_enum=0 dup_id=0 crs=EPSG:4326 -> PASS
[roads]     count=2 invalid_geom=0 null_required=0 bad_enum=0 dup_id=0 crs=EPSG:4326 -> PASS
[landcover] count=2 invalid_geom=0 null_required=0 bad_enum=0 dup_id=0 crs=EPSG:4326 -> PASS
------------------------------------------------------------
OVERALL: PASS
```

| Layer | Feature count | Invalid geom | Null required | Bad enum |
|---|---|---|---|---|
| aoi | 1 | 0 | 0 | 0 |
| buildings | 3 | 0 | 0 | 0 |
| roads | 2 | 0 | 0 | 0 |
| landcover | 2 | 0 | 0 | 0 |
