# Labeling Guidelines (Annotation Spec)

Consistent labels are what separate a usable training dataset from noise. Apply these rules
the same way for every feature. When a case is genuinely ambiguous, pick the closest class,
set `confidence = low`, and explain in `notes`.

## General digitizing rules

- **Trace the visible footprint**, not the shadow or overhang.
- **Snapping on**: enable `Project > Snapping Options` (tolerance ~10 px) so shared edges meet.
- **No self-intersections**; keep vertices ordered consistently.
- **One feature = one real-world object.** Do not merge two adjacent buildings into one polygon.
- Digitize at a **consistent zoom** (roughly 1:1,000–1:2,000) for comparable detail.

## buildings

- Capture the **roof outline** as seen from above; square up corners where the structure is clearly rectangular.
- `class`:
  - `residential` — houses, small apartment blocks, garages attached to homes.
  - `commercial` — shops, offices, retail, mixed-use storefronts.
  - `industrial` — warehouses, factories, large logistics/agri sheds.
  - `other` — anything not fitting the above (e.g. civic, religious) — note it.
- `material` is a **proxy from imagery only**: dark vs light roof, obvious metal sheen, else `unknown`.

## roads

- Digitize the **centerline**, not the edges.
- Connect segments at intersections (snap endpoints) so the network is routable.
- `class`:
  - `primary` — main through-roads, widest, often with markings.
  - `secondary` — connector streets feeding primary roads.
  - `residential` — local streets serving homes.
  - `path` — tracks, alleys, footpaths, unpaved trails.
- `surface`: `paved` if asphalt/concrete is visible, `unpaved` for dirt/gravel, else `unknown`.

## landcover

- Polygons should **tile the AOI without overlapping** each other.
- `class`:
  - `vegetation` — trees, grass, crops, parks.
  - `water` — rivers, ponds, pools, canals.
  - `bare` — exposed soil, sand, cleared lots.
  - `paved` — roads, parking, large impervious surfaces.
- Prefer a few clean polygons over many slivers; avoid gaps along shared borders (snap).

## confidence

- `high` — class is obvious from imagery.
- `medium` — reasonably sure; minor ambiguity.
- `low` — genuine guess; always add a `notes` explanation.
