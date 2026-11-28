# 10 — QC audit

**Copies:**

- `pilot_spare_cup/`: 8 reports (JSON + MD) and 5 review files, one set per build.
- `brief_the_umbrella/` (in 13_GENERALIZATION/brief_the_umbrella/qc): 1 report and 2 review files.

**QC profile:** 05_STYLES/style_packs/hybrid_cartoon/qc/profile.yaml.

> Numerical PASS is not proof of perceptual quality. Every perceptual verdict below was written by the developing
> agent itself. No independent reviewer (human or the `qc-reviewer` agent) has looked at any of this output.

## 1. QC levels as implemented

| Level | Checks | Kind | Inputs |
|---|---|---|---|
| 1 config | `story.validate` (schema, capabilities, unsupported → BLOCKER + fallback, factual sources) | automatic | production.yaml |
| 2 scene | collision, grip, seating, body_intersection, contact, occlusion, framing, camera_clipping, z_fighting, continuity, foot_sliding, blink | automatic (Phase validators run on the built scene) / heuristic (framing, continuity, occlusion) | scene.blend + plan |
| 3 preview | contact sheet + `qc.review` | **perceptual, recorded by hand** | Contact-sheet PNG |
| 4 temporal | frames, flicker, black_crush, highlights, alpha_outline | automatic on rendered frames | Frame PNGs |
| 5 delivery | provenance, audio, lip_sync, assets | automatic, except lip_sync perceptual = NOT_TESTED always | Frames, chunk records, MP4 |

The report writes `qc_status` as the worst status. Placeholders and `NOT_TESTED` never become PASS (unit tests
`Results.*`, `Registry.test_placeholders_never_pass`).

## 2. Pilot QC trajectory (from the reports)

| Build | Time (WIB) | BLOCKER | MAJOR | MINOR | Notable |
|---|---|---|---|---|---|
| 1551dfe22a | 09:27 | 0 | 2 | 2 | collision f168–170; 180° line 4→5; review: face cut in shots 6–7 |
| 7a4b73f066 | 09:30 | 0 | 2 | 2 | collision down to 1 frame |
| c1465e29ac | 09:32 | 0 | 2 | 2 | collision f170 + f174 (blocking repair made it worse; rolled back) |
| 9ee4e5807b | 09:35 | 0 | 3 | 3 | review: shot 5 unresolved after 2 attempts; sleeve blotches |
| cb78050260 | 09:51 | 0 | 1 | 2 | 180° fixed (shoulder left) |
| 48fc762d87 | 10:16 | 0 | 1 | 2 | rim fix; review arms PASS |
| 209fd24445 | 10:54 | **1** | 2 | 3 | after Colab render: provenance `config_hash_sama` BLOCKER (§4) |
| **ac73423d85** (final) | 11:01 | 0 | 1 | 3 | final; `qc_status` = FAIL because of the accepted MAJOR |

**Final open findings:**

| Finding | Level |
|---|---|
| `collision:held_prop_world` f170 | MAJOR |
| grip layering 3/184 samples f169/171/173 | MINOR |
| composition bands shots 1 and 8 | MINOR |
| black_crush shot 7 f599 | MINOR |
| `grip:orientasi_genggam` | NOT_TESTED: "needs all frames (step 1)". It stayed NOT_TESTED even after all 642 frames existed. |
| `lip_sync_perseptual` | NOT_TESTED |

## 3. False negative: handover f390–f402 (found while preparing this package)

**Visible defect.** 08_VISUAL_EVIDENCE/interactions/handover_closeup_f390_f396_f402.jpg and
handover_f376-f396.jpg show three things:

1. At f390 Sam's reaching hand is empty while the cup is still at his other hand.
2. At f396 the cup is unheld near the floor.
3. At f402 the cup is hidden behind Priya.

**The engine recorded it** (07_PILOT_PROJECT/build_records/interaksi.json):

- `notes`: "serah-terima kopi_sam_0 f390: tidak terjangkau (residual 8.3/13.1 px)", meaning the handover target
  is out of reach.
- `ik_miss`: sam f387, f388, f389, with residuals 17.8 / 28.8 / 36.2 px.
- `transisi_kepemilikan` f390 carry:sam → carry:priya, `residual_maks_px` 36.2.

**The final QC explicitly passed it** (10_QC/final_report_all_checks.md):

- `collision:handover` PASS: "handover kopi_sam_0 f390: ok (clearance 0.5416 m)".
- `grip:melayang` (floating object) PASS: "0 violation(s) / 166 samples". The cup visibly floats at f396.

Other checks also missed it:

- `qc.grip`, `qc.contact` and `validasi_interaksi`, which report PASS or WARN on the sampled checks only;
- the level-3 contact sheet, which shows one still per shot;
- the final `qc.review`: "8 stills sampled from the final mp4", one per shot. Shot 4 spans f330–425 and its
  sampled still is not in the f376–402 window.

**Two causes are visible in the evidence:**

1. The engine's own reach warning does not map to a Finding.
2. The perceptual sampling is one frame per shot.

**Additional coverage gaps visible in the final report:**

- `qc.camera_clipping` and `qc.z_fighting` are listed in the QC profile's level 2, but they are **absent** from the
  `tools_run` of **every** QC report (8 pilot, 1 brief). They were executed only once, during development, on a
  temporary test project `projects/_qa_rumah` (09/studio_cli_invocations.json, 02:16Z), which no longer exists.
  `qc.report` does not run them, although the profile lists them.
- There is no subtitle-timing check and no audio-clipping or loudness check. Level 5 audio is `audio:durasi_av`
  (A/V duration) only.
- `lip_sync:sinkron_dialog_timestamp` PASS is a timing check, not a mouth-shape check.

## 4. False positive handled during development: horizontal head-in-frame check

A horizontal "face inside frame" check was added to `qc.framing` at 02:28Z, after the first review found Priya's face
cut by the frame edge. It flagged false positives on rendered stills and was removed at 02:29Z. The underlying need,
a horizontal subject-cut check, is still unmet. It is listed in docs/studio/KNOWN_LIMITATIONS.md.

## 5. Provenance BLOCKER after render (self-inflicted, resolved without re-render)

- **Cause:** the compiler wrote a timestamp into the `story.yaml` header. Recompiling after the render changed
  the story hash, so the per-chunk `config_hash` no longer matched.
- **Message quality:** the CLI said "fix production.yaml first". That is misleading, because nothing in
  `production.yaml` was wrong.
- **Resolution:**
  1. The compiler was made byte-stable, and test `Determinism.test_recompile_keeps_story_bytes` was added.
  2. The difference was shown to be header-only by SHA reconstruction.
  3. The scene was rebuilt (new build P4-ac73423d85), and `cache.reuse_frames` matched 642/642 per-frame
     fingerprints. The record is in 15_PROVENANCE/frame_chunks/*reuse*.json.
- **Result:** final QC provenance PASS. The VM was not restarted.

## 6. Evidence integrity of perceptual reviews

| Issue | Example |
|---|---|
| Reviews point to **fixed paths overwritten by every build** | `projects/pilot_spare_cup/output/pilot_spare_cup_cek.png` is the evidence for reviews of 1551dfe22a, 9ee4e5807b, cb78050260 and 48fc762d87. Only the last build's image exists at that path now. Earlier images survive only because they were viewed during the session and recovered from the transcript (08_VISUAL_EVIDENCE/viewed_during_session, mapped by time). |
| Final review evidence lives in a **temporary scratchpad** | `…/scratchpad/vid2/strip.png`. It still exists at package time; a copy is in viewed_during_session (0403_strip). |
| A review note overstates approval | Review cb78050260 shot_005 says "3rd attempt, approved by user". The approval was the agent's reading of a general "go ahead" (11_REPAIR #8). |
| Reviewer independence | All 14 reviews are by the developing agent; the `qc-reviewer` agent was never run (03) |

## 7. Coverage summary for the reviewer

| Check family | Automatic | Ran on pilot | Caught real defects | Missed |
|---|---|---|---|---|
| Config / capabilities | yes | yes | Brief: unsupported umbrella, hug | — |
| Held-prop collision | yes | yes | f168–170 | — |
| Handover completion / floating prop | yes (`collision:handover`, `grip:melayang`) | yes | — | **f390–402, reported PASS** |
| 180° line | heuristic | yes | shots 4→5 | — |
| Framing (vertical bands) | heuristic | yes | MINOR shots 1, 8 | Horizontal face cut (found by review) |
| Provenance | yes | yes | config_hash mismatch | — |
| Sleeve rim blotches | no | — | Found by review | — |
| Lip-sync | timing only; perceptual NOT_TESTED | yes | — | — |
| Subtitle timing, audio clipping/loudness | **no check** | — | — | — |
| Camera clipping, z-fighting | yes | **never on either project** (dev test project only) | — | — |
| Aesthetics | not automatic by design | — | — | — |
