# 06 — Asset audit

Copies:

- `assets.yaml`: the curated catalog.
- `external/aset.json`: the external asset manifest.
- `external/LISENSI_ASET.md`: the licence record.

Binary asset files (35 MB of Poly Haven textures and models) are not copied. They are in the repository under
`assets/external/polyhaven/`.

## 1. The catalog as the studio sees it (`asset.search`, merged by `studio/registry/assets.py`)

| Source | Entries | Metadata quality |
|---|---|---|
| Curated (`assets/catalog/assets.yaml`): 2 modern environments, the modern prop family, the character preset set, the Poppins font | 5 | Tags, licence, version, styles |
| External manifest (`assets/external/aset.json`): Poly Haven CC0, downloaded 2026-11-25 in Phase 4 | 11 (5 textures, 6 models) | Author, licence, source URL, dimensions, files, purpose, download date; availability is checked on disk |
| Auto-derived from `capabilities.yaml` (props, holdable objects, locations) | 58 | **Minimal**: id, category, engine kind; no tags, dimensions or preview |
| **Total** | **74** | |

| Licence | Entries |
|---|---|
| project-original (procedural code) | 62 |
| CC0 1.0 | 11 |
| OFL-1.1 (font) | 1 |

There are no assets with unknown licences.

## 2. Asset types

| Type | Count | Implementation |
|---|---|---|
| Environments | 7 supported locations, but 9 catalog entries: `modern_apartment` and `city_street` appear twice (curated `env.*` + auto `environment.*`), a **duplicate** | Procedural Python set builders `engine/sets/*.py` |
| World props | 37 | Procedural meshes in `kit.build_prop` / `modern_props.py` (11 modern props are new) |
| Holdable objects | 14 | Engine `HOLDABLE` table + grip metadata (`engine/grip.py`) |
| Characters | 12 presets | Procedural PIL drawing (`engine/chars.py`); sprite sheets cached per `chars.VERSION` |
| External models/textures | 11 | Poly Haven CC0 (used by the regional Indonesian sets in Phase 4) |
| Fonts | 1 | Poppins Bold (subtitles) |
| Audio | Music moods + ambience + SFX | Inherited from Phase 4 (`docs/studio/VOICE.md`); edge-tts voices are generated per project |

## 3. Use in the two productions

| Production | Location | Props declared in `production.yaml` | External assets used | Reused or created |
|---|---|---|---|---|
| Pilot | `modern_apartment` (living_kitchen) | none (set-dressing comes from the set builder) | none found (`grep` of modern set builders: no external references) | New this work: `modern_apartment`, 11 modern props, 12 presets |
| Brief | `city_street` | none | none | New this work: `city_street` |

The pilot and brief reuse no assets from the Phase 4 Indonesian content. That content remains available.

`assets/external/aset.json` is hashed into every build id (`asset_manifest_hash` in `build/manifest.json`), even when
a scene uses no external asset. Any change to that file invalidates every project's build.

## 4. Gaps against the master-prompt asset pipeline

| Master-prompt step | Status |
|---|---|
| Extract required assets from the story | **Missing.** Not automated; `story.validate` checks only that named props and locations exist. |
| Search the registry | Implemented (`asset.search`); executed once |
| Reuse / adapt existing | By hand (choosing a preset or set) |
| Generate or import if permitted | `asset.import` implemented, **never executed** in studio. `asset.generate` NOT_SUPPORTED. |
| Validate dimensions, orientation, material, licence | Licence and dimensions recorded for external assets. No validation tool was run. `qc.assets` checks licence records. |
| Register | `asset.register` implemented, **never executed** |
| Lock versions per episode | Only implicitly, through hashes in the build id. There is no per-episode lock file. |

**Discoverability limit:** the 58 auto-derived entries carry no dimensions, previews or tags. An agent searching
"kitchen counter" finds `kitchen_island` only by name match.

## 5. Anchors, collision metadata, primitives

| Item | Where | Note |
|---|---|---|
| Semantic anchors | `<prop>.meja1/2…` table-top anchors (kit anchors, `bl_camsolve` uses `kit_anchors`) | The pilot's pick repair moved `island.meja1` → `island.meja2` (11 #1) |
| Seats | `engine/seats.py` `SEATS` | Tested against capabilities (`test_seat_and_table_props`) |
| Holdable grip metadata | `engine/grip.py` `_BASE` per object class: grip style, grip point, contact, hand preference | Overridable per external asset via the `grip` key in `aset.json` (grip.py docstring) |
| Collision | Phase validators compute held-prop/world and body intersections from the built scene. There are no per-asset collision proxies. | — |
| Animation primitives | 25 actions + 19 compositions (`capabilities.yaml`; engine `plan.DO`, `actions.py`) | — |
| Versioning | Per-asset `version` only in the 5 curated entries. Characters are versioned by `chars.VERSION` (now 21). The build id hashes `aset.json`. | — |

## 6. Can new assets be added without modifying core engine source?

| Asset kind | Answer |
|---|---|
| External licensed model (glTF) | **Yes.** Download it into `assets/external/polyhaven/<id>` (Phase 4 script `scripts/aset_eksternal.py`), add an `aset.json` record (+ optional `grip`), and place it with prop type `external_asset` (engine kind `aset`). No code change; shown in Phase 4, not in this work. |
| Procedural prop or set | **No.** It needs Python in `engine/sets/` (e.g. this work added `modern_props.py`, `modern_apartment.py`, `city_street.py`) and a capabilities entry. |
| Character look options (new hair style, garment) | **No.** They need drawing code in `engine/chars.py` and a VERSION bump (e.g. the bob change). |
| Character preset (combination of existing options) | **Yes.** YAML only (`characters/presets.yaml`). |
| Lighting preset | **Yes.** YAML only, if it combines existing time/weather/fill options. |
