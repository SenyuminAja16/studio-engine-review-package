# QC report — pilot_spare_cup — build P4-1551dfe22a

Overall: **FAIL**  counts: {'MAJOR': 2, 'MINOR': 2}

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
| 2 | qc.continuity | OK | WARN |
| 2 | qc.foot_sliding | OK | PASS |
| 2 | qc.blink | OK | PASS |

Skipped: 

## Findings by shot

### shot_001
- [MINOR] framing:komposisi_pita: komposisi_pita: WARN
### shot_002
- [MAJOR] collision:held_prop_world: kopi_sam_0: 3 frame(s) inside world geometry
- [MINOR] grip:lapisan:lapisan+lapisan_belakang: lapisan:lapisan+lapisan_belakang: WARN (2 violation(s) / 184 samples)
### shot_004
- [MAJOR] continuity:180_line: shot 4 -> 5: camera crosses the priya-sam line (screen direction flips)
### shot_005
- [MINOR] framing:komposisi_pita: komposisi_pita: WARN
- [MAJOR] continuity:180_line: shot 4 -> 5: camera crosses the priya-sam line (screen direction flips)
### shot_008
- [MINOR] framing:komposisi_pita: komposisi_pita: WARN

Automatic checks are measurements; heuristic checks are indicators; perceptual quality needs a reviewer.
BLOCKER/MAJOR should be fixed (max 2 repair attempts per defect); MINOR is acceptable.