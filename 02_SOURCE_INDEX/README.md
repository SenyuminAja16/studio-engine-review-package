# 02 — Source index

**The source is not copied into this package.** Read it at https://github.com/SenyuminAja16/2d-animation-engine/tree/df93850931f4eb616d86cf19076056da66327bf4 (branch `studio-foundation`, commit `df93850`).

| File | Content |
|---|---|
| `repository_tree.txt` | Tracked + untracked files (excluding stories/, output/, project build dirs) |
| `module_index.json` | Every Python module: path, lines, top-level defs, origin (baseline unchanged / baseline modified / new) |
| `import_edges.json` | Cross-package imports (AST), used for 01 §2 |
| `engine_changes_vs_baseline_55d5932.diff` | Full diff of `engine/` + `make.py` against the baseline commit |
| `engine_changes_vs_baseline_55d5932.diff.newfiles.txt` | New engine files (modern sets, modern props) |
| `working_tree_manifest.json` | sha256 of every new or modified file in the working tree |

## Size by origin (lines of Python)

| Part | Files | Lines | Origin |
|---|---|---|---|
| engine/ | 39 | 10,678 | baseline (10 modified, +315/−23) |
| engine/sets new | 3 | 508 | new |
| make.py | 1 | 448 | baseline, unchanged |
| scripts/ (Phase validators, tools) | 27 | 2,881 | baseline |
| studio/ | 33 | ~4,750 | new (tools 2,735; core 821; backends 482; registry 381; cli 198; gendocs 130) |
| tests | 9 | 1,184 | 8 baseline + `test_studio.py` (224) new |

## Capability → file map (main entry points)

| Capability | File |
|---|---|
| CLI | studio/cli.py |
| Tool registry, `ToolResult` | studio/registry/tools.py, studio/core/result.py |
| Pipeline stages | studio/tools/pipeline.py → studio/backends/legacy.py → make.py |
| English schema → engine story | studio/core/compile.py |
| Projects, budget, ledger, snapshots | studio/core/project.py, budget.py, edit.py |
| Styles, skills, assets registries | studio/registry/styles.py, skills.py, assets.py |
| QC aggregation | studio/tools/qc.py (wraps scripts/dev validators + engine/qa_rules.py) |
| Repairs | studio/tools/repair.py |
| Camera tools, compare | studio/tools/camera.py |
| Fingerprints / reuse | studio/backends/bl_fingerprint.py, studio/tools/cache.py, engine/provenance.py |
| Render orchestration, Colab | studio/tools/render.py, engine/colab/remote.py |
| Character drawing | engine/chars.py, engine/palette.py |
| Rig, interaction | engine/rig2d.py, engine/bl_rig.py, engine/bl_interact.py, engine/grip.py |
| Planning, actions, camera solve | engine/plan.py, engine/actions.py, engine/schedule.py, engine/bl_camsolve.py |
| Sets | engine/locations.py, engine/sets/*.py |
| Build id | engine/manifest.py |
