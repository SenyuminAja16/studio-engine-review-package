# 13 — Generalization evidence

**Contents of this folder:**

| Item | What it is |
|---|---|
| `brief_the_umbrella/config/production.unsupported_request.yaml` | The brief as first written, with deliberately unsupported requests |
| `brief_the_umbrella/config/production.yaml` | Current version |
| `story.yaml` | Compiled output |
| `project.yaml` | Project settings |
| `brief_the_umbrella/build_records/` | Plan, camera, grade and validation records |
| `brief_the_umbrella/qc/` | 1 report + 2 review files |
| `brief_the_umbrella/snapshots/` | 3 pre-edit snapshots |
| `edit_history_brief.md` | Diff of each snapshot-backed edit |

Visual evidence:

- 08_VISUAL_EVIDENCE/environments: graded stills of the current build.
- 08/camera_comparison: shot 2 candidates.
- 08/viewed_during_session: contact sheets of builds 8a2b832adc (0254), 40e2a1d454 (0310) and b398d0ee63 (0316).

## 1. The second brief

| Item | Value |
|---|---|
| Story | "The Umbrella", 6 narration lines, 19.3 s, en-US |
| Characters | maya (`office_blazer`, bob hair), leo |
| Setting | `city_street`, night, rain |
| Rendered? | **Not rendered** (not required by the master prompt) |
| Final build | P4-b398d0ee63 (scene + 6-shot contact sheet, local) |

## 2. What it demonstrates

| Claim | Evidence | Result |
|---|---|---|
| A new project is created independently | `project create brief_the_umbrella` at 02:35Z | Yes |
| Unsupported actions are detected and not silently substituted | First validate: **2 BLOCKERs**, `umbrella` and `hug`, each with a fallback text (09/studio_cli_invocations.json, 02:35:32Z) | Yes |
| Fallback applied | By the agent by hand with `sed` (02:35:45Z): umbrella → `wave` + shelter by the bus stop; hug → both `smile`. The same edit also moved 3 cast positions; compare `production.unsupported_request.yaml` with snapshot 100358. | Fallback is a manual step; there is no tool that applies a suggested fallback |
| A different location, time, weather and cast compiles and previews | 3 scene builds + contact sheets | Yes |
| Workflow not hard-coded to the pilot | Same CLI, same tools, different `production.yaml` | Yes |

## 3. "No story-specific changes to core source": what actually happened

**Changes made to get this brief working:**

| Change | File | Generic? | Triggered by |
|---|---|---|---|
| Translate `shoulder: left/right` | studio/core/compile.py | Yes: a schema option the compiler did not map. Raw error: "could not convert string to float: 'left'". | Brief `plan` ERROR |
| Rain streaks fade within 1.2–2.8 m of the camera | engine/sets/atmosfer.py | Yes: applies to every rain scene. The Phase 4 regional rain scenes would change if rebuilt; none were rebuilt. | Brief review: huge streaks near the camera |
| Bob hair side part (`chars.VERSION` 21) | engine/chars.py | Yes: changes every bob character; no existing story used bob | Brief review: "reads like a helmet" |

**Project-level adjustments** (not code): `sky_light` 1.4, `rain_density` 0.7, and shot 2 `distance` 1.3, then
`camera: full`.

No code branch mentions this story, but the brief **did** require one compiler fix and two engine changes.

- **Strict reading** of the acceptance criterion: not met. The second episode was not produced with zero core
  changes.
- **Practical reading:** all three are reusable fixes to capability gaps. They were found by the first use of a
  new set (`city_street`) and a new hair style (bob).

The reviewer should decide which reading applies.

## 4. Remaining defects (current build P4-b398d0ee63)

| Finding | Severity | Status |
|---|---|---|
| `framing:komposisi_pita` shots 2 and 6: lower half is empty road; the camera stands in the street | FAIL MAJOR | **Open.** The repair budget for shot 2 is used, though not recorded in the ledger (11 §1). Limitation recorded in KNOWN_LIMITATIONS.md (street camera foreground). |
| `occlusion:wajah_terhalang` shot 3, f275 | WARN MINOR | Open |
| Review: rain fixed, brighter, shot 2 whole but foreground empty | WARN MINOR | — |

The second brief's `story.validate` after the fallback reports **NOT_TESTED** (0 blockers, only INFO findings), not
PASS. This is consistent with the "never PASS without a positive check" rule, but it makes the level-1 status of a
valid production look unfinished.

## 5. What is not demonstrated

| Not demonstrated | Note |
|---|---|
| A factual or educational brief | Source-gating is tested only in unit tests |
| A brief using an unsupported **location** | `office`, `train_station` … would be BLOCKED by validation, according to the capability table and unit tests; not exercised in a project. The master prompt's example "modern train station" would hit this. |
| A brief run by a fresh session from the skills | 03 |
| Rendering the second brief | Not required |
| Other aspect ratios, languages or durations > 30 s | Both projects are 9:16, en-US, about 20 s |
