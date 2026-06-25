# Attribute Schema (Data Dictionary)

All layers are stored in **`data/training_data.gpkg`** in **EPSG:4326 (WGS 84)**.
This document is the contract for the dataset: it defines every layer, geometry type, field,
data type, and allowed values. Keeping the schema explicit is what makes the data usable as a
machine-learning training asset.

## Conventions

- `id`: stable integer primary identifier, unique within its layer, no gaps required.
- `class`: categorical label drawn from a fixed enumeration (see each layer).
- `confidence`: annotator confidence in the label, one of `high` / `medium` / `low`.
- `notes`: free text, optional; used for edge cases / ambiguity.
- Required fields must be non-null on every feature (enforced in QA).

---

## Layer: `aoi` (polygon)

Bounds the labeled area so coverage/completeness can be judged.

| Field | Type | Required | Allowed values / format | Description |
|---|---|---|---|---|
| `id` | Integer | yes | >= 1 | Identifier |
| `name` | Text | yes | free text | Human-readable AOI name |
| `area_km2` | Real | no | computed | Area, recomputed in UTM during QA |

## Layer: `buildings` (polygon)

| Field | Type | Required | Allowed values | Description |
|---|---|---|---|---|
| `id` | Integer | yes | >= 1 | Identifier |
| `class` | Text | yes | `residential`, `commercial`, `industrial`, `other` | Building use category |
| `material` | Text | no | `roof_dark`, `roof_light`, `metal`, `unknown` | Visible roof material proxy |
| `confidence` | Text | yes | `high`, `medium`, `low` | Annotator confidence |
| `notes` | Text | no | free text | Optional remarks |

## Layer: `roads` (line)

| Field | Type | Required | Allowed values | Description |
|---|---|---|---|---|
| `id` | Integer | yes | >= 1 | Identifier |
| `class` | Text | yes | `primary`, `secondary`, `residential`, `path` | Road hierarchy |
| `surface` | Text | no | `paved`, `unpaved`, `unknown` | Visible surface type |
| `confidence` | Text | yes | `high`, `medium`, `low` | Annotator confidence |

## Layer: `landcover` (polygon)

| Field | Type | Required | Allowed values | Description |
|---|---|---|---|---|
| `id` | Integer | yes | >= 1 | Identifier |
| `class` | Text | yes | `vegetation`, `water`, `bare`, `paved` | Land-cover category |
| `confidence` | Text | yes | `high`, `medium`, `low` | Annotator confidence |

---

## Enumerations (single source of truth)

These are mirrored exactly in `scripts/qa_check.py` so QA fails if a value drifts.

```text
buildings.class   = residential | commercial | industrial | other
buildings.material= roof_dark | roof_light | metal | unknown
roads.class       = primary | secondary | residential | path
roads.surface     = paved | unpaved | unknown
landcover.class   = vegetation | water | bare | paved
confidence (all)  = high | medium | low
```
