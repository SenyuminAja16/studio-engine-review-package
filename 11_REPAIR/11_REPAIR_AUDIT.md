# 11 — Repair audit

**Sources:**

- `edit_history_pilot.md`: every snapshot-backed edit of `production.yaml`, with its diff.
- `snapshots/`: raw pre-edit copies.
- 12_PERFORMANCE/ledger_pilot_spare_cup.json (`repairs` counter).
- 10_QC reports and reviews.
- 08_VISUAL_EVIDENCE/repairs and viewed_during_session.

The pilot's `production.yaml` was authored once at 02:22:28 UTC. Every later change went through a snapshotting
edit. The 10 snapshots therefore give a complete history of the storyboard.

## 1. Every pilot repair

Times are WIB (UTC+7); builds are in brackets.

| # | Time | Defect (finding / review) | Mechanism | Change | Counted in ledger? | Outcome |
|---|---|---|---|---|---|---|
| 1 | 09:29:22 | `collision:held_prop_world` MAJOR, cup inside island at f168–170 [1551dfe22a] | `repair.interaction` | pick anchor `island.meja1` → `island.meja2` | yes (`action0:collision…` = 1) | Reduced from 3 frames to 1 (f170) [7a4b73f066] |
| 2 | 09:29:23 | `continuity:180_line` MAJOR, shots 4→5 | `repair.camera` | shot 5 angle 15 → −15 | yes (`shot_005:continuity:180_line` = 1) | Not fixed |
| 3 | 09:29:25 | Review FAIL MAJOR: Priya's face cut by the left edge, shot 6 | `repair.camera` | shot 6 distance ×1.25 | yes (= 1) | Fixed; review PASS [9ee4e5807b] |
| 4 | 09:29:26 | Same, shot 7 | `repair.camera` | shot 7 distance ×1.25 | yes (= 1) | Fixed |
| 5 | 09:31:09 | 180° line, 2nd attempt | `camera.compose` | shot 5 → `over_shoulder`, subject sam toward priya | **no** | Not fixed. Review recorded "UNRESOLVED after 2 attempts" [9ee4e5807b]. |
| 6 | 09:31:20 | Collision f170, 2nd attempt | `repair.blocking` | sam y 1.55 → 1.65 | yes (`sam:collision…` = 1) | Worse: 2 frames (f170, f174) [c1465e29ac] |
| 7 | 09:32:50 | Rollback of #6 | `repair.rollback` | sam y back to 1.55 | n/a | f170 MAJOR stays. Accepted later as visually hidden (still f0170 in 08/repairs). |
| 8 | 09:50:40 | 180° line, **3rd attempt**. The agent had offered this fix as optional (02:43Z). It treated the user's reply "gass anggarannya set nanti saja" ("go ahead, set the budget later", 02:50:24Z) as permission and said so in its next message (02:50:33Z). There was no explicit approval of a 3rd attempt. | `camera.compose` (new `shoulder` input, added to the tool at that moment) | shot 5 `shoulder: left` | **no** | Fixed; `qc.continuity` PASS [cb78050260] |
| 9 | 09:50:40 | Review WARN MINOR: sleeve blotches, thought to be window sun | Direct `ProductionEdit` from Python (not a registered tool) | `sun_through_window: false` | no | **Wrong hypothesis.** Blotches persisted. |
| 10 | 09:55:18 | Revert #9 | Direct `ProductionEdit` | remove `sun_through_window` | no | — |
| E1 | 10:03 | Same blotches: diagnosed with A/B stills (base / no-rim / no-shadow / 128 spp) | **Engine change** `engine/bl_utils.py` `_rim_nodes` (rim only on inked edges) | — | no (engine) | Fixed; review PASS [48fc762d87]. Evidence in 08/repairs/rimdiag_* |

The brief adds 3 edits (13_GENERALIZATION/edit_history_brief.md) and 2 engine changes (rain fade near the camera;
bob hair). **None of the brief's edits is counted**: its ledger `repairs` is `{}`.

## 2. Did the bounded-repair policy hold?

| Rule (CLAUDE.md / master prompt) | Evidence | Assessment input |
|---|---|---|
| At most 2 attempts per defect, then report | 180° defect: attempts #2 and #5 → reported "UNRESOLVED after 2 attempts" in review 9ee4e5807b. A 3rd attempt (#8) followed, on the agent's reading of a general "go ahead" (see #8). | The policy was followed, but only because the agent tracked it. The ledger shows `shot_005:continuity:180_line = 1`. |
| Attempt counter is authoritative | `repair.*` tools count. `camera.compose`, `camera.compare` and direct `ProductionEdit` do not. | Bypass exists (#5, #8, #9, #10 and all brief edits) |
| Smallest scoped change | All edits touch 1 field of 1 shot or 1 cast member. Engine changes were made generic (no story conditions). | Holds |
| Rollback available | #7 used `repair.rollback` successfully | Works |
| Repairs re-validated with preview, not a full render | Every round used local scene + contact sheet (6 contact sheets, 2 stills). No video frames were rendered for any repair. | Holds |

## 3. Repairs that were not targeted at a QC finding

- **#9/#10 (sun):** a perceptual guess that turned out wrong. It cost one scene rebuild plus a contact sheet,
  about 1 min CPU.
- The engine rim fix was found by A/B diagnosis at full-resolution stills. That diagnosis was not a registered tool
  (ad-hoc Blender scripting); its images are in 08/repairs.

## 4. Unrepaired at delivery

| Issue | Status |
|---|---|
| f170 collision (MAJOR, 1 frame) | Accepted by the agent as visually hidden. It was reported to the user as "accepted" (02:43Z, 02:55Z); the user then approved the render (03:20Z). No explicit per-finding acceptance by the user exists. The QC profile says MAJOR is "fix before delivery or document as accepted with the user's consent". |
| Grip layering 3/184 samples (MINOR) | Accepted |
| Composition bands shots 1 and 8 (MINOR) | Accepted |
| Black crush shot 7 f599 (MINOR) | Accepted |
| **Handover f390–f402: cup floats unheld** | **Not detected, so not repaired** (10_QC §3). Found while preparing this package. Not fixed, per the review instructions. |

## 5. Repair invalidation scope

Each round rebuilt the whole scene (about 40 s) and the 8-shot contact sheet (about 20 s). Only one shot changed
per edit in most rounds, but there is no per-shot scene build.

`repair.rerender_affected` (EXPERIMENTAL) and `render.shot` exist but were never needed: there were no rendered
frames to invalidate before the single final render. The fingerprint mechanism decides frame reuse after
the fact (15_PROVENANCE). It was exercised once, with 642/642 frames reused after a header-only story change.
