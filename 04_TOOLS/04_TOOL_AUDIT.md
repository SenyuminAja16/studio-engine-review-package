# 04 — Tool audit

Machine-readable: `04_TOOL_REGISTRY.json`. It has one record per registered tool:

- inputs, output, purpose, cost, mutates, styles, artifacts, example, limits, error handling
- implementation file and line
- `review_status`
- `unit_tested_by_name`
- `executed_direct_cli`
- `executed_internal_count`

Generator: `_generator/build_tool_registry.py`. Its classification rules are in its docstring.

**Registered ≠ implemented ≠ tested ≠ executed.** The four columns below are separate.

## 1. Counts

| review_status | n | Meaning |
|---|---|---|
| FULLY_IMPLEMENTED | 65 | New studio code with no stated gap |
| WRAPPER_EXISTING | 31 | Thin wrapper over a Phase validator, `make.py` stage or engine function |
| PARTIALLY_IMPLEMENTED | 5 | `repair.suggest`, `qc.lip_sync` (perceptual part NOT_TESTED), `qc.framing` (vertical bands only), `qc.continuity` (180° line only), `qc.foot_sliding` |
| EXPERIMENTAL | 2 | `camera.suggest`, `repair.rerender_affected` |
| PLACEHOLDER (deferred) | 19 | No code; returns NOT_SUPPORTED |
| NOT_SUPPORTED (by design) | 15 | No code; returns NOT_SUPPORTED + reason |
| **Total registered** | **137** | |

| Evidence | n |
|---|---|
| Executed at least once in production (direct CLI or internally from `pipeline`/`qc.report`) | **47** |
| Implemented (103) but **never executed** | **56** |
| Named in a unit test | 5 |
| Placeholders proven to return NOT_SUPPORTED | all 34, by `test_placeholders_never_pass` |

**Execution evidence sources:**

- `09_WORKFLOW_LOGS/tool_invocation_stats.json`: result headers parsed from the transcript.
- `tools_run` in the QC reports.
- The ledger.

**Caveat on internal runs:** the registry itself keeps no invocation log. Internal runs (for example `story.compile`
inside every `pipeline.run`) are counted only when a report or ledger names them. `story.compile` ran on every
plan/preview through `compile_project`, but not through the registry, so it shows as unexecuted.

## 2. By group

| Group | Total | Implemented | Executed | Notes |
|---|---|---|---|---|
| qc | 26 | 24 | 23 | Best covered, because `qc.report` runs nearly all of them |
| camera | 17 | 14 | 3 | `compose`, `compare`, `inspect` ran; 11 simple setters never ran |
| render | 11 | 9 | 5 | `contact_sheet`, `still`, `estimate`, `final`, `cancel` ran; `shot`, `clip`, `animatic`, `resume` never ran |
| repair | 8 | 8 | 5 | `suggest`, `interaction`, `camera`, `blocking`, `rollback` ran |
| character | 9 | 6 | 0 | Presets were used through `production.yaml` cast entries, not through tools |
| lighting | 7 | 5 | 0 | Lighting was changed by editing `production.yaml` setting options |
| scene | 5 | 5 | 0 | |
| environment | 5 | 2 | 0 | |
| asset | 6 | 4 | 1 | `asset.search` |
| audio, subtitle, timeline, grade | 9 | 8 | 0 | Their functions ran inside `pipeline` stages, not as tools |
| others | 34 | 18 | 10 | |

**Pattern:** the pilot was driven by:

1. editing `production.yaml` (by the agent with heredoc scripts, or through `repair.*` / `camera.compose`);
2. running the coarse `pipeline` / `qc` commands.

The fine-grained setter tools (`camera.dolly`, `lighting.set_time`, `scene.move`, `character.set_expression` …)
were not needed. Their value to a production agent is unproven.

## 3. Redundant or overlapping tools

| Tools | Observation (from code) |
|---|---|
| `camera.set_lens`, `set_focus`, `dolly`, `track`, `crane`, `pan_tilt`, `reframe` | Each is a one-line call to `_edit_shot(project, shot, {field: value})`. `camera.compose` already sets the same fields. 7 tools, 1 behaviour. |
| `qc.config` vs `story.validate` | `qc.config` calls `story.validate` and renames the result (catalog.py:74) |
| `camera.check_occlusion` / `camera.check_continuity` vs `qc.occlusion` / `qc.continuity` | Documented wrappers of the qc tools |
| `project.inspect` vs `project.status` | Both read project metadata; status adds artifacts and budget |
| `scene.move` vs `repair.blocking` | Both move a cast member. Only `repair.blocking` counts a repair attempt (see 11). |
| `render.shot` / `render.clip` / `render.final` | All call `legacy.render_frames` with different frame lists |
| `lighting.set_time` / `set_weather` / `apply_preset` | Field setters on `setting` |

## 4. Low-value or unproven tools (for the reviewer's judgement)

| Tool(s) | Why |
|---|---|
| The 7 camera setters and 4 `scene.*` setters | Never used; overlap with `compose` and plain YAML editing |
| `camera.suggest` (EXPERIMENTAL) | Never run on a real project |
| `qc.config` | Pure alias |
| 34 placeholders | Many are useful as honest refusals, but they inflate the count. 19 are "deferred" with no plan. |

### Tools whose reported status does not reflect actual behaviour

| Tool | Gap |
|---|---|
| `qc.z_fighting`, `qc.camera_clipping` | Listed in the QC profile's level 2, but `qc.report` never runs them. They ran once on a dev test project only. |
| `collision:handover` check (in `qc.collision`), `grip:melayang` (in `qc.grip`) | Both PASS on a visibly failed handover (10 §3) |
| `story.compile` | Registered, but it runs only through `compile_project`, outside the registry, so it shows as "never executed" |
| `qc.lip_sync` | The PASS covers timestamp sync only |

### Tools needing heavy manual preparation

None observed among the executed tools. Every one runs from a project id plus a few flags.

**Most used** (09/tool_invocation_stats.json):

- `qc.review`: 14 records.
- `pipeline.run`: via `plan`, `preview` and `render`.
- `story.validate`, `project.status`.
- `camera.compose`, `camera.compare`.

## 5. Missing high-value tools (observed needs during the pilot)

| Need | Evidence |
|---|---|
| **Interaction verification against rendered frames:** a held prop is attached to a hand, and a handover completes | f390–f402 floating cup not caught (10_QC). `interaksi.json` recorded "tidak terjangkau", but no tool surfaced it. |
| **Horizontal face-cut / subject-in-frame check** | First preview: Priya's face cut by the frame edge (review 1551dfe22a). A check was added and then removed for false positives (09). |
| **Build-scoped evidence snapshot:** copy the contact sheet and stills into `studio/evidence/<build>/` | Review records point to overwritten paths (10) |
| **Registry invocation log** (`studio/log.jsonl`) | Tool usage had to be reconstructed from the transcript for this package |
| **Compute-unit capture from `colab usage`** | Only wall-minutes are recorded (12) |
| **Background-foreground clutter check** for street cameras | Brief shots 2 and 6: empty road foreground (13) |
| **Low-res motion preview locally** | `render.animatic` exists but was never run. Motion defects were only seen in the final video. |
| **Unified edit gate** that counts every mutating edit of a shot toward the repair budget | `camera.compose`/`compare` bypass (11) |
