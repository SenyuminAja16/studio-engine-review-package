# 08 — Visual evidence

**Rules:**

- Every image was extracted from **existing** artifacts: the final MP4, current build stills, the contact sheets,
  or images viewed during the session and recovered from the transcript. **No frames were rendered for this
  package.**
- JPEG, each under 800 KB (largest about 442 KB).
- Labels: engine frame number, timecode (frame−1)/30 s, shot id and build id.
- Frame mapping: MP4 frame index *n* (0-based) = engine frame *n+1*.
- Index with source paths and sha256: `index.json`, which also records the final video's sha256 and build id.
- Generators: `_generator/build_visual_evidence.py` and `_generator/recover_viewed_images.py`.

## Folders

| Folder | What | Source | Build |
|---|---|---|---|
| `sequential_contact_sheets/` | Every 5th frame of the final video (f1, f6, … f641), 16 per sheet, 9 sheets; `frames_index.json` | Final MP4 (ffmpeg select) | P4-ac73423d85 |
| `per_shot_frames/` | First, mid and last frame of each of the 8 shots, full 1080×1920 | Final MP4 | P4-ac73423d85 |
| `raw_vs_graded/` | Raw Eevee frame (PNG from `build/frames_penuh`) next to the graded video frame, 1 per shot | Rendered frames + MP4 | P4-209fd24445 render = P4-ac73423d85 frames |
| `interactions/` | Pick f156–180, handover f376–396, **handover close-up f390/f396/f402 (floating cup; QC false negative, 10 §3)**, drink f485–523, accepted collision f168–172 | Final MP4 | P4-ac73423d85 |
| `contact_sheets_current/` | Latest contact sheet per project: pilot P4-48fc762d87 (the final build had none: header-only change), brief P4-b398d0ee63 | `output/*_cek.png` | as named |
| `camera_comparison/` | `camera.compare` candidates for brief shot 2 | camera.compare output | brief |
| `environments/` | Graded preview stills of both sets | `build/cek/graded_NN.png` | pilot P4-48fc762d87, brief P4-b398d0ee63 |
| `repairs/` | Rim-light A/B diagnosis (base / no rim / no shadow / high samples / compare), arm crops before and after, f170 raw still | Local diagnostic stills made during the repair (not for this package) | pilot, 03:01Z–03:10Z |
| `viewed_during_session/` | 19 images the agent actually looked at while working, recovered from the transcript, named `<UTC time>_<name>_<sha8>`; `index.json` | Transcript (base64 images) | See the mapping below |

## Mapping of `viewed_during_session/` to builds

The images were mapped by time against the pipeline runs. Builds after 0254 are confirmed by the review records.

| File prefix (UTC) | Content | Build |
|---|---|---|
| 0154, 0155 | Character look tests (dev) | pre-pilot |
| 0227 | Pilot contact sheet, first preview | P4-1551dfe22a |
| 0228 | `verify3` still (framing check) | P4-1551dfe22a |
| 0230 | Pilot contact sheet after repair round 1 | P4-7a4b73f066 |
| 0232 | Pilot contact sheet, round 2 (sam moved, later rolled back) | P4-c1465e29ac |
| 0234 | `arms`, `f170crop` | P4-9ee4e5807b |
| 0254 | Pilot contact sheet (shoulder left, sun off) / brief first contact sheet (huge rain) / `sleeve_after` | P4-cb78050260 / P4-8a2b832adc |
| 0301, 0302 | `arms_raw`, rim compare | Diagnosis |
| 0310 | `after` (rim fix) / pilot + brief contact sheets | P4-48fc762d87 / P4-40e2a1d454 |
| 0314 | Camera compare, brief shot 2 | brief |
| 0316 | Brief contact sheet | P4-b398d0ee63 |
| 0403 | Strip of the 8 final-video stills used for the final `qc.review` | P4-ac73423d85 |

These are the only surviving copies of the earlier contact sheets. The project overwrites
`output/<id>_cek.png` on every build (10 §6).
