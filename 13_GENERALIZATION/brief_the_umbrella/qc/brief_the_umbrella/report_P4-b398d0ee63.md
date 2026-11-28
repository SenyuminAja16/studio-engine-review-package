# QC report — brief_the_umbrella — build P4-b398d0ee63

Overall: **FAIL**  counts: {'MINOR': 2, 'MAJOR': 1}

| Level | Tool | Exec | QC |
|---|---|---|---|
| 1 | story.validate | OK | PASS |
| 2 | qc.collision | OK | NOT_APPLICABLE |
| 2 | qc.grip | OK | NOT_APPLICABLE |
| 2 | qc.seating | OK | NOT_APPLICABLE |
| 2 | qc.body_intersection | OK | PASS |
| 2 | qc.contact | OK | PASS |
| 2 | qc.occlusion | OK | WARN |
| 2 | qc.framing | OK | FAIL |
| 2 | qc.continuity | OK | PASS |
| 2 | qc.foot_sliding | OK | PASS |
| 2 | qc.blink | OK | PASS |

Skipped: 

## Findings by shot

### shot_002
- [MAJOR] framing:komposisi_pita: komposisi_pita: FAIL
### shot_003
- [MINOR] occlusion:wajah:wajah_terhalang: wajah:wajah_terhalang: WARN (1 violation(s) / 25 samples)
### shot_006
- [MAJOR] framing:komposisi_pita: komposisi_pita: FAIL

Automatic checks are measurements; heuristic checks are indicators; perceptual quality needs a reviewer.
BLOCKER/MAJOR should be fixed (max 2 repair attempts per defect); MINOR is acceptable.