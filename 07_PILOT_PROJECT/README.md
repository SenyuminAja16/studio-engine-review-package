# 07 — Pilot project: "The Spare Cup"

| Item | Value |
|---|---|
| Project | `projects/pilot_spare_cup` (style `hybrid_cartoon`, en-US, 9:16 1080×1920, 30 fps) |
| Brief | No separate creative brief existed. The requirement is the master prompt's Priority D, quoted verbatim in `00_brief_from_master_prompt.txt`. The story was invented by the agent. |
| Story | Sam makes two cups of coffee every morning, one spare. Priya, nervous on her first day and unable to find her keys, is handed the spare cup. 6 narration/dialogue lines, 2 characters, 21.4 s. |
| Final video | `projects/pilot_spare_cup/output/pilot_spare_cup.mp4` (107 MB, sha256 `ed0ef168…8cec7`). Download: https://github.com/SenyuminAja16/studio-engine-review-package/releases/tag/v1 (with `scene.blend`). |

**Files:**

- `config/project.yaml`: budget; the 60 remote minutes were granted by the user on 2026-11-28.
- `config/production.yaml`: the human/agent-authored source of truth.
- `config/story.yaml`: compiled.
- `build_records/`:
  - `plan.json`: shots, frames, schedule.
  - `kamera.json`: camera solver output.
  - `interaksi.json`: hand/prop interaction log, including the f390 reach failure.
  - `grade_auto.json`.
  - `manifest.json`.
  - `audio_timeline.json`: word timing.
  - `captions.ass`.
  - Validator outputs.
- `storyboard_original_vs_final.semantic.diff`: the shot list as first authored (snapshot taken before the first
  repair) vs final. The raw `.diff` also shows the YAML reformatting done by the edit tools.
- Edit-by-edit history: 11_REPAIR/edit_history_pilot.md.

## Shot list (final, `plan.json`)

| Shot | Frames | Camera | Subject | Starts at cue |
|---|---|---|---|---|
| 1 | 1–151 | establishing | sam | n1 |
| 2 | 152–224 | medium | sam | n2:spare (picks up the cup) |
| 3 | 225–329 | full | priya | n3 |
| 4 | 330–425 | over-shoulder | priya → sam | n4 (handover at f390) |
| 5 | 426–508 | over-shoulder, shoulder left | sam → priya | n5 (drink f485–523 spans shots 5–6) |
| 6 | 509–557 | medium close-up ×1.25 | priya | n5:nerves |
| 7 | 558–606 | medium close-up ×1.25 | priya | n6 |
| 8 | 607–642 | ending | sam | n6:tomorrow |

## Build lineage

1551dfe22a → 7a4b73f066 → c1465e29ac → 9ee4e5807b → cb78050260 → 48fc762d87 → **209fd24445 (rendered on Colab)** →
**ac73423d85 (final; frames reused by fingerprint)**

Reports per build: 10_QC/pilot_spare_cup/. Repairs between builds: 11_REPAIR.
