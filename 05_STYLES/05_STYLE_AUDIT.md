# 05 — Style audit

Copies of the style packs are in `style_packs/`. Character sheets are in `character_sheets/`. They were generated
for this review with the engine's own CPU/PIL character drawer (the same function `character.preview` uses), with
no Blender and no GPU. Their `index.json` says so.

## 1. Registered styles

| Style | Status | Selectable | Evidence |
|---|---|---|---|
| `hybrid_cartoon` 1.0.0 | active | yes | Both projects use it |
| `stickman` 0.0.0 | reserved | no → NOT_SUPPORTED, no fallback | 14_TESTS/stickman_not_supported.json; `tests/test_studio.py::Styles.test_stickman_reserved` (project dir not created) |

## 2. What a "style pack" is in this implementation

| File | Role | Consumed by |
|---|---|---|
| `style.yaml` | Identity, status, backend, pointers to engine modules (documentation only) | `studio/registry/styles.py` (status, files) |
| `capabilities.yaml` | 25 actions, 19 compositions, 17 cameras, 10 moves, 14 holdable objects, 37 props, 13 locations (7 supported), character vocabulary, lighting, audio | `story.validate`, `studio/core/compile.py`, tests |
| `characters/presets.yaml` | 12 international presets | Compiler (`cast.<name>.preset`) |
| `lighting/presets.yaml` | 8 lighting presets → engine time/weather/fill | Compiler, `lighting.*` tools |
| `cameras/coverage.yaml` | Coverage preferences | `camera.suggest` (experimental, never run) |
| `qc/profile.yaml` | Which QC checks run per level; delivery gate; never-automatic list | `qc.report` |
| `ART_DIRECTION.md` (313 words) | Human-readable look rules | Skills/agent only |

**The pack does not contain or select a renderer, rig, shader or character drawer.** `style.yaml` names
`engine/chars.py`, `engine/rig2d.py`, `engine/bl_rig.py` and others as plain strings. There is exactly one
rendering path. "Multi-style" is therefore an interface plus one implementation, and the second style would need
new engine-side code (§5).

## 3. Capability honesty checks (automated)

`tests/test_studio.py::Styles` asserts:

- every capability prop maps to a `kit.build_prop` branch or `modern_props.KINDS`;
- every supported location has `engine/sets/<name>.py` and a `locations.py` entry;
- every action maps to `plan.DO`;
- seat props have seat anchors;
- presets compile to valid engine palettes.

All pass (14_TESTS). Unsupported locations (`office`, `cafe_interior`, `train_station`, `hospital`, `school`,
`supermarket`) and unsupported actions (for example `hug`, `umbrella` as a held action) return BLOCKER with a
fallback text. Demonstrated in the brief: 13_GENERALIZATION.

## 4. Character evidence (character_sheets/)

- `presets_1.jpg`, `presets_2.jpg`: 12 presets × 8 drawings (front neutral, smile, talk, surprised, sad, 3/4,
  profile, back).
- `production_cast.jpg`: the 4 cast members actually used (sam, priya — pilot; maya, leo — brief).

Observations from these sheets (reviewer to judge):

| Observation | Detail |
|---|---|
| One body template for all adults; only height scales | `limits` in capabilities.yaml says so |
| **3/4 and profile views have no facial features** in the preview drawer | No eyes or mouth; a flat head with hair. Whether 3/4 or profile heads in rendered frames show features was **not verified** for this package. The pilot's sampled frames (08/per_shot_frames) show front and back views. |
| Skin range | 11 tones. Hair: 8 styles, 10 colours. 6 tops. Hijab, beard, glasses, age "old" are present. |
| Hijab back view | A plain lavender disc |
| Curly hair in back view | Drawn as the generic hair-strand back |

## 5. Stickman extension path (not implemented, by instruction)

Contract: `styles/stickman/README.md`. A future implementation needs:

1. A character renderer producing per-character assets from its own look vocabulary.
2. A rig adapter consuming `build/plan.json` (characters, rig_acts, events, walks) with the same semantic actions.
3. A Blender build hook equivalent to `engine/bl_rig.py` for its rig type.
4. Its own `capabilities.yaml` and QC profile (pose readability).

What it could reuse:

- cue timeline, TTS/audio/subtitles;
- camera presets + solver;
- environments;
- render orchestration, provenance, QC levels 1/4/5, registry, projects.

**Blocking coupling, for the reviewer to weigh:**

- `engine/blender_build.py`, `plan.py`, `schedule.py`, `bl_interact.py` and `grip.py` reference the cartoon rig
  (`bl_rig`) directly; there is no rig-adapter interface in the engine today.
- Character sprite generation (`engine/chars.py`) is wired into the `characters` pipeline stage.
- The compiler (`studio/core/compile.py`) emits the engine's cartoon-specific `tokoh.*.look` keys.

Adding a second style therefore starts with an engine refactor to introduce a rig/character interface. That is
outside this review's scope.

## 6. International art direction (what exists)

| Area | What exists |
|---|---|
| Locations | Modern: `modern_apartment` (layouts living_kitchen/living/kitchen/empty), `city_street` (English signage). The 5 regional Indonesian sets remain available. |
| Props | 11 modern props added (`engine/sets/modern_props.py`) |
| Presets | 12 international presets (named by role, not by country). English TTS voices (en-US). |
| Not done | Other locales or languages beyond en-US; `video.localize` is a placeholder |
