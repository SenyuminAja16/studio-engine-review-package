# 00 — Engine completion report

Prepared 2026-11-28 by the developing agent (Claude Code, Opus 5.5) for an independent reviewer.
**No acceptance score is assigned here.** Statements are labelled:

| Label | Meaning |
|---|---|
| WORKING | Executed during this work, with evidence linked |
| IMPLEMENTED-UNEXERCISED | Code exists but was never run in production |
| PARTIAL | Works with a stated gap |
| DEFERRED | Placeholder only |
| UNSUPPORTED | Refused by design |
| NOT_TESTED | No evidence either way |

## 1. Executive summary

- **What was built:** a layered "studio" on top of the Phase 4.2 Blender/Eevee engine. It has:
  - a unified tool registry: 137 tools, 103 with code, 47 actually executed;
  - a production schema in English (`production.yaml`) that compiles to the engine's story format;
  - style packs: `hybrid_cartoon` active, `stickman` reserved;
  - 14 skills and 2 agents;
  - a 5-level QC aggregator with perceptual review records, bounded repair tools, budgets and a ledger;
  - per-frame scene fingerprints for proven frame reuse;
  - two modern international sets, 11 modern props and 12 character presets.
- **Pilot:** "The Spare Cup" is a 21.4 s, 8-shot English short in `modern_apartment`.
  - Planned and previewed locally, then repaired: 10 snapshot-backed edits (one was a rollback) and 1 engine fix
    (rim light) (11_REPAIR).
  - Rendered once on Colab L4: 642 frames, 27.1 min. 0.78 compute units measured over the observed window; about
    1.1 CU estimated in total (12 §3).
  - Assembled to `pilot_spare_cup.mp4` (build P4-ac73423d85). Final QC: 0 BLOCKER, 1 MAJOR (accepted), 3 MINOR,
    lip-sync perceptual NOT_TESTED.
- **Defect the final QC missed:** a visible defect found while preparing this package. At f390–f402 the cup floats
  unheld during the handover (08_VISUAL_EVIDENCE/interactions/handover_closeup_f390_f396_f402.jpg). The final QC
  reported both the handover check and the floating-object check as PASS (10_QC §3).
- **Second brief:** "The Umbrella" (`city_street`, night, rain). Compiled, unsupported requests blocked with
  fallbacks, previewed locally. Not rendered (not required).
- **Skills and agents were never used to operate production.** There were 0 Skill-tool invocations and 0 Agent
  invocations in the session. The pilot was operated directly through the studio CLI by the agent that was building
  the system (03_SKILLS/03_SKILLS_AUDIT.md). This is the largest gap between design and evidence.

## 2. Repository state

| Item | Value |
|---|---|
| Repository | `SenyuminAja16/2d-animation-engine` (local root: the project directory) |
| Baseline commit | `55d59325a756efea57ef89d69d726d0176d9ba20` ("Phase 4.2 final source") on `main` |
| Work branch | `studio-foundation`, commit `df93850931f4eb616d86cf19076056da66327bf4` (https://github.com/SenyuminAja16/2d-animation-engine/tree/df93850931f4eb616d86cf19076056da66327bf4), pushed with the user's approval after this package was written. Per-file sha256 at package time: 02_SOURCE_INDEX/working_tree_manifest.json. |
| Engine diff vs baseline | 02_SOURCE_INDEX/engine_changes_vs_baseline_55d5932.diff (10 modified engine files, +315/−23 lines, plus 3 new set files) |
| New code | `studio/` (~4.75k lines Python), `styles/`, `.claude/skills`, `.claude/agents`, `assets/catalog/`, `docs/studio/`, `tests/test_studio.py`, `projects/` |

## 3. Actual architecture (summary; diagrams in 01_ARCHITECTURE)

| Layer | Contents |
|---|---|
| A — AI interface | `CLAUDE.md`, 14 skills, 2 agents |
| B — Orchestration | `studio/cli.py`, `studio/tools/pipeline.py` |
| C — Shared core | `studio/core/*`, plus tools in `studio/tools/*`, registered in `studio/registry/tools.py` |
| D — Style packs | `styles/<id>/` (manifest, capabilities, presets, lighting, cameras, qc profile) |
| E — Backend | `studio/backends/legacy.py` → `make.py` + `engine/`, plus two Blender-side helpers |
| F — Workspaces | `projects/<id>/` |

There is a single rendering backend. "Style" is a data and capability layer over one renderer (see §6).

## 4. Implemented capabilities (with status)

| Capability | Status | Evidence |
|---|---|---|
| Legacy pipeline preserved (`make.py`, Indonesian story schema) | WORKING via backend; `make.py` CLI not run directly this session | 14_TESTS (89 legacy tests pass); legacy.py calls the same functions |
| Independent project workspaces | WORKING | 2 projects created with `project.create` |
| Style registry + selection; reserved style refusal | WORKING | `styles list`; stickman → NOT_SUPPORTED (14_TESTS/stickman_not_supported.json) |
| English production schema → engine compile | WORKING | 2 productions compiled. 5 compiler mapping gaps, 1 palette gap and 1 tool-input gap were found and fixed during use (09 §3). |
| Unsupported action detection + fallbacks | WORKING | brief: umbrella/hug → BLOCKER with fallback (13_GENERALIZATION) |
| Factual content needs sources (validate FAILs unsourced claims) | WORKING in unit test only | tests/test_studio.py; no factual production made |
| TTS (edge-tts, en-US), word timing, subtitles | WORKING | Both projects; commercial terms NOT granted (docs/studio/VOICE.md) |
| Local preview: scene build + contact sheet | WORKING | 9 pilot + 3 brief scene builds; 6 + 3 contact sheets |
| Remote final render (Colab), budget-gated, VM stop | WORKING | 1 render; ledger; `render.cancel`; 0 active assignments after |
| QC aggregation, 5 levels, per-shot findings, JSON + MD | WORKING | 10_QC (8 pilot reports, 1 brief) |
| Perceptual review records (`qc.review`) | WORKING (14 records) | 10_QC/*/review_*.json |
| Targeted repairs with snapshots + rollback, 2-attempt ledger | WORKING, PARTIAL: camera tools and the direct edit API bypass the counter; the ledger shows 1 attempt for a defect that had 3 (11) | 11_REPAIR |
| Fingerprint frame reuse (proven-identical frames) | WORKING (642/642 reused once) | 15_PROVENANCE/frame_chunks/*reuse*.json |
| Camera candidate comparison | WORKING (1 use) | 08/camera_comparison |
| Shot/range re-render, clip render, animatic, resume | IMPLEMENTED-UNEXERCISED | 04_TOOLS |
| `repair.rerender_affected` end to end | IMPLEMENTED-UNEXERCISED | 04_TOOLS |
| Asset import (Poly Haven) via studio tools | IMPLEMENTED-UNEXERCISED (legacy importer used in Phase 4) | 06_ASSETS |
| Skills / agents operating production | NOT_TESTED (never invoked) | 03_SKILLS |
| Lip-sync perceptual, aesthetics | NOT_TESTED by design | 10_QC |
| Stickman, Cycles, crowds, physics, phoneme visemes, AI 3D generation, publishing | UNSUPPORTED / DEFERRED | 04_TOOLS placeholders |

## 5. Differences between the master prompt and the implementation

| Master-prompt item | Actual |
|---|---|
| Target folder structure (`animation-studio/`, `pyproject.toml`, `core/`, `backends/`, `styles/`, `assets/`, …) | Implemented inside the existing repository: `studio/` package + `engine/` unchanged in place. No `pyproject.toml`. The engine was not moved, to avoid a rewrite. |
| 13 logical agent roles | 2 agent files (qc-reviewer, researcher). The other roles are skills. None invoked. |
| "Claude can discover and use production skills" | Discovery works (skills are listed in the session and `skills list`). **Use** is not evidenced. |
| Full tool catalog | All catalog ids registered. 34 are placeholders or unsupported, and only 47 of 137 were executed. |
| Rendering backends (multiple) | One backend (Blender Eevee via legacy). Cycles registered as unsupported. |
| Asset pipeline: extract → search → reuse → adapt → generate/import → validate → register → lock | search and register exist. No automatic extraction of required assets from a story. No per-episode asset version lock beyond the build id. |
| Shot/frame-range render | Backend supports frame lists. The tools exist but were unexercised. |
| Low-res animatics for motion | `render.animatic` exists, unexercised. Motion was judged only on the final video. |
| QC reviewer evaluates visual evidence independently | Reviews were done by the same agent. No independent agent review was run. |
| Track remote compute usage | Wall-minutes in the ledger. Compute units were read manually (`colab usage`), not recorded automatically. |
| Deliverable docs (23) | All 17 delivered in docs/studio (generated registries + hand-written). |

## 6. Major technical decisions

1. **Wrap, don't fork.** The engine stays the single source of rendering truth. `production.yaml` compiles to the
   existing `story.yaml`. This reused about 14k lines of tested code. The cost is the remaining Indonesian internal
   vocabulary and a translation layer (`studio/core/compile.py`).
2. **One registry and one result type.** Every operation returns `ToolResult` JSON. Placeholders can only return
   NOT_SUPPORTED, and tests enforce this.
3. **Style = data + capability catalog**, checked against the engine by tests. This is cheap and honest, but it is
   not a real multi-renderer abstraction (see 05).
4. **Proven frame reuse by fingerprint** instead of build labels. This needed two determinism fixes: a stable prop
   seed, and enum-set ordering in fingerprints.
5. **Budgets default to zero remote GPU.** Rendering requires an explicit user grant, and the ledger is enforced
   before a VM starts.
6. **Engine fixes only when generic and verified with stills.** Behaviour-changing fixes to existing engine code
   in this work:
   - deterministic prop seed (development);
   - build id without git commit (development);
   - double sRGB conversion in the new props (development);
   - rim light only on inked edges (pilot);
   - rain fades near the camera (brief);
   - bob hair side part (brief);
   - Colab exec timeout plus idempotent start (after the render).

   The other engine edits register the new modern sets, props, seats, palette names and ambience.
   Full diff: 02_SOURCE_INDEX/engine_changes_vs_baseline_55d5932.diff.

## 7. Reused vs new modules

- **Reused unchanged:** `make.py`, plan/actions/schedule/performance/camera solver, rig and interaction, captions,
  grade, provenance, the Colab bridge (until its fix), all Phase validators (`scripts/dev/*`) and the QA rules.
- **Reused and modified:** `engine/{audio,bl_utils,chars,locations,manifest,palette,seats}.py`,
  `engine/sets/{atmosfer,kit}.py`, `engine/colab/remote.py`.
- **New:**
  - `engine/sets/{modern_apartment,city_street,modern_props}.py`;
  - all of `studio/`;
  - `styles/`, skills, agents, the asset catalog and `tests/test_studio.py`.

Details: 02_SOURCE_INDEX/module_index.json.

## 8. Remaining limitations (short list; full list docs/studio/KNOWN_LIMITATIONS.md)

- Characters are 2D cards with a single body template. Faces in the 3/4 and profile previews are blank (preview
  path; see 05).
- Arm presentation keys interpolate across cuts, so a camera edit invalidates the tail of the previous shot.
- Composition only corrects vertical framing bands. There is no horizontal face-cut check.
- Handover reach can fail silently: the f390 case, a QC false negative.
- One renderer. A stickman style would need a new renderer or adapter, not only a style pack.
- Tool edits rewrite `production.yaml` and drop comments.
- edge-tts commercial use is not cleared.

## 9. Known production problems observed

| Problem | Status |
|---|---|
| `colab exec` hang on slow websocket handshakes (52 of 60 slow handshakes in the CLI log hung) | Mitigated after the render |
| One-time provenance BLOCKER caused by my own `story.yaml` header change | Proven content-identical and resolved with fingerprint reuse; no re-render |
| QC report overwrite when fewer levels are run | Documented |
| Edits via `camera.compose`/`camera.compare`/`ProductionEdit` are not counted toward the repair-attempt budget | Pilot shot 5: 3 attempts, ledger 1. The 3rd attempt rested on the agent's reading of a general "go ahead". Brief: 3 edits, ledger 0. |
| Perceptual review evidence is overwritten per build or kept in the scratchpad | 10 §6 |
| Skills written after the pilot was planned and previewed; never invoked | 03 §1 |
| MP4 delivery is about 40 Mbit/s (CRF 18 + grain): 107 MB for 21 s | Not addressed |

## 10. Pilot results

- **Final:** `projects/pilot_spare_cup/output/pilot_spare_cup.mp4`
  - sha256 `ed0ef168…8cec7`; H.264 1080×1920, 30 fps, 21.4 s, AAC.
  - Build P4-ac73423d85. Frames rendered on Colab L4 under build P4-209fd24445 and re-recorded under
    P4-ac73423d85 by proven fingerprint reuse.
- **Final QC** (10_QC/pilot_spare_cup/report_P4-ac73423d85.md):
  - 0 BLOCKER.
  - MAJOR: held-prop collision on 1 frame (f170). Visually hidden; accepted.
  - MINOR: composition bands in shots 1 and 8; grip layering 3/184 samples; black crush in shot 7.
  - lip_sync NOT_TESTED.
- **Not caught by QC:** the floating cup at the f390–f402 handover (see §1).
- Video and scene.blend: GitHub Release https://github.com/SenyuminAja16/studio-engine-review-package/releases/tag/v1
- Generalization: the second brief needed 1 compiler fix and 2 engine changes, all generic. Whether that meets
  "without requiring story-specific changes to core source code" is discussed in 13 §3.
- Optimization proposals (not implemented): 16_OPTIMIZATION_OPPORTUNITIES.md.
