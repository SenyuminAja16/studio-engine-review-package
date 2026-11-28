# QC report — pilot_spare_cup — build P4-ac73423d85

Overall: **FAIL**  counts: {'MAJOR': 1, 'MINOR': 3}

| Level | Tool | Exec | QC |
|---|---|---|---|
| 1 | story.validate | OK | PASS |
| 2 | qc.collision | OK | FAIL |
| 2 | qc.grip | OK | WARN |
| 2 | qc.seating | OK | NOT_APPLICABLE |
| 2 | qc.body_intersection | OK | PASS |
| 2 | qc.contact | OK | PASS |
| 2 | qc.occlusion | OK | PASS |
| 2 | qc.framing | OK | WARN |
| 2 | qc.continuity | OK | PASS |
| 2 | qc.foot_sliding | OK | PASS |
| 2 | qc.blink | OK | PASS |
| 4 | qc.frames | OK | PASS |
| 4 | qc.flicker | OK | PASS |
| 4 | qc.black_crush | OK | WARN |
| 4 | qc.highlights | OK | PASS |
| 4 | qc.alpha_outline | OK | PASS |
| 5 | qc.provenance | OK | PASS |
| 5 | qc.audio | OK | PASS |
| 5 | qc.lip_sync | OK | NOT_TESTED |
| 5 | qc.assets | OK | PASS |

Skipped: 

## Findings by shot

### shot_001
- [MINOR] framing:komposisi_pita: komposisi_pita: WARN
### shot_002
- [MAJOR] collision:held_prop_world: kopi_sam_0: 1 frame(s) inside world geometry
- [MINOR] grip:lapisan:lapisan+lapisan_belakang: lapisan:lapisan+lapisan_belakang: WARN (3 violation(s) / 184 samples)
### shot_007
- [MINOR] black_crush:black_crush: black_crush: WARN
### shot_008
- [MINOR] framing:komposisi_pita: komposisi_pita: WARN

Automatic checks are measurements; heuristic checks are indicators; perceptual quality needs a reviewer.
BLOCKER/MAJOR should be fixed (max 2 repair attempts per defect); MINOR is acceptable.