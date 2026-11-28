# Review brief (condensed entry point)

Source: https://github.com/SenyuminAja16/2d-animation-engine/tree/df93850931f4eb616d86cf19076056da66327bf4

This is a short path through the package for a reviewer with limited context. Every statement links to its full
evidence. No acceptance score is given.

## What exists

- A studio layer (`studio/`, ~4.75k lines) wrapping the unchanged-in-principle Phase 4.2 Blender engine.
  The engine has ~14k lines; 10 files were modified, +315/−23 lines.
- 137 registered tools:
  - 103 have code;
  - **47 were ever executed**;
  - 5 are unit-tested by name.
- 14 skills and 2 agents: **never invoked** (0 Skill/Agent calls), and written *after* the pilot was planned and
  previewed. → 03_SKILLS/03_SKILLS_AUDIT.md
- One working style (`hybrid_cartoon`). `stickman` is reserved and refused. A style is a capability catalog over one
  renderer, not a pluggable backend. → 05_STYLES/05_STYLE_AUDIT.md

## The pilot ("The Spare Cup", 21.4 s, 8 shots, 9:16)

| Item | Value |
|---|---|
| Wall-clock | ~1 h 42 min from project creation to final review, including in-flight studio fixes |
| Local | 9 scene builds, 6 contact sheets |
| Remote | 1 Colab L4 render: 27 min, ~1.1 CU |
| Final QC | 0 BLOCKER; 1 MAJOR accepted (1-frame cup collision, hidden); 3 MINOR; lip-sync NOT_TESTED |
| Final video | `pilot_spare_cup.mp4` (107 MB; sha256 `ed0ef168…`): https://github.com/SenyuminAja16/studio-engine-review-package/releases/tag/v1 |

**Visible defect not caught by QC:** the cup floats unheld during the handover at f390–f402.
`key_images/02_handover_false_negative_f390-f402.jpg`. The engine logged "unreachable", yet the final QC reported the handover check and the floating-object check as PASS.
→ 10_QC/10_QC_AUDIT.md §3

## Key images (copies; originals in 08/05)

| File | Shows |
|---|---|
| `01_final_video_f0321-f0396_every5.jpg` | Every 5th frame across the shot 3 → 4 cut and the handover lead-in |
| `02_handover_false_negative_f390-f402.jpg` | The floating cup |
| `03_repair_before_after_face_cut.jpg` | First preview vs repair round 1 (contact sheets) |
| `04_brief_city_street_before_after.jpg` | Second brief: rain, bob hair and lighting fixes across 3 builds |
| `05_character_presets_1-6.jpg` | Preset sheet. Note the blank 3/4 and profile faces in the preview drawer. |
| `06_final_mcu_shot6_f0533.jpg` | Full-resolution final frame, medium close-up |

## Ten facts most likely to matter

1. Skills and agents are untested as an operating interface (03).
2. 56 implemented tools never ran. 7 camera tools are one-line setters duplicating `camera.compose` (04).
3. The repair-attempt ledger under-counts. Shot 5 had 3 attempts, the ledger shows 1; the brief's 3 edits show 0.
   The 3rd attempt rested on the agent's reading of a general "go ahead" (11).
4. Perceptual review evidence is overwritten per build. All 14 reviews are self-reviews (10 §6).
5. The second brief needed 1 compiler fix + 2 engine changes (generic) (13 §3).
6. Provenance and frame reuse work: 642/642 frames re-registered by per-frame fingerprints after a header-only
   story change, with no re-render (15).
7. The build id hashes Colab transport code, so the delivered pilot now reads "stale" (15).
8. Budget gating worked. Remote GPU was 0 by default; 60 min was granted by the user and 27.1 used; the VM was
   stopped (12).
9. Colab `exec` hang root cause was found (52 of 60 slow websocket handshakes hung). The fix is untested in a render
   (12 §5).
10. Baseline tests pass (110/110). Visual regression on the old benchmark stories is NOT_TESTED, by instruction (14).

## Where to go next

- `00_INDEX.md`: the availability matrix.
- `00_ENGINE_COMPLETION_REPORT.md`: the full completion report.
- `16_OPTIMIZATION_OPPORTUNITIES.md`: proposals with evidence, cost and risk.
