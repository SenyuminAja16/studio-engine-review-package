# Engine review package — index

**Subject:** the AI-operated animation studio built on the Phase 4.2 engine (`SenyuminAja16/2d-animation-engine`,
branch `studio-foundation`, baseline 55d5932; studio work committed as `df93850`: https://github.com/SenyuminAja16/2d-animation-engine/tree/df93850931f4eb616d86cf19076056da66327bf4).

**Large files:** https://github.com/SenyuminAja16/studio-engine-review-package/releases/tag/v1

**Prepared:** 2026-11-28, by the developing agent, for independent review.

- **No acceptance score is given.**
- **No rendering was done for this package.** Images come from existing artifacts. The character sheets were drawn
  with the CPU/PIL preview path and are marked as such.

| Start here | For |
|---|---|
| `review_optimized/REVIEW_BRIEF.md` | Short path |
| `00_ENGINE_COMPLETION_REPORT.md` | Full report |
| `16_OPTIMIZATION_OPPORTUNITIES.md` | Proposals |

## Conventions

| Topic | Convention |
|---|---|
| Status words | **AVAILABLE** = present and complete for what exists; **PARTIAL** = present with stated gaps; **MISSING** = does not exist; **UNTESTED** = the capability exists but there is no evidence it works; **N/A** = not applicable |
| Times | WIB = UTC+7; "Z" = UTC |
| Frames | Engine frame numbers are 1-based. MP4 frame index n = engine frame n+1. |
| Builds | P4-xxxxxxxxxx = content-addressed build id (01 §8) |
| Sanitization | Home path → `~`, username → `<user>`. No credentials, tokens, account data or conversation text. The Colab CLI log is summarized, not copied. |
| Checksums | `checksums.sha256` (every file in this package); `copy_manifest.json` (sha256 of each original and its copy, for copied project files) |
| Limits | Every JPEG and JSON file is under 800 KB |

## Availability matrix

| § | Item | Status | Location |
|---|---|---|---|
| 1 | Completion report | AVAILABLE | 00_ENGINE_COMPLETION_REPORT.md |
| 2 | Repository on GitHub | AVAILABLE: commit `df93850931f4eb616d86cf19076056da66327bf4` on branch `studio-foundation` (pushed 2026-11-28 with the user's approval). It equals the code that built the pilot, except the post-render `engine/colab/remote.py` fix (15). | https://github.com/SenyuminAja16/2d-animation-engine/tree/df93850931f4eb616d86cf19076056da66327bf4 |
| 2 | Repository structure | AVAILABLE | 02_SOURCE_INDEX/repository_tree.txt |
| 2 | Architecture diagrams (10 requested) | AVAILABLE (Mermaid) | 01_ARCHITECTURE/01_ARCHITECTURE.md §1–10 |
| 2 | File/function map | AVAILABLE | 02_SOURCE_INDEX/README.md, module_index.json |
| 2 | Coupling, duplication, tech debt | AVAILABLE | 01 §11–13 |
| 3 | Skills audit + inventory | AVAILABLE | 03_SKILLS/03_SKILLS_AUDIT.md, 03_SKILL_INVENTORY.json |
| 3 | SKILL.md, agents, CLAUDE.md copies | AVAILABLE | 03_SKILLS/skills, agents, claude_md |
| 3 | Evidence of skill use | **MISSING: no use occurred** (0 invocations) | 03 §1 |
| 3 | Skill inputs/outputs per skill | PARTIAL (not specified in the skills) | 03 §4 |
| 4 | Tool audit + registry JSON (137 tools) | AVAILABLE | 04_TOOLS |
| 4 | Invocation counts / runtime / success | PARTIAL (reconstructed from the transcript; runtime only for costed tools) | 09/tool_invocation_stats.json, 12/ledger_*.json |
| 5 | Style audit, manifests | AVAILABLE | 05_STYLES |
| 5 | Character sheets (12 presets × 8 views/expressions + cast) | AVAILABLE (generated for review, CPU) | 05_STYLES/character_sheets |
| 5 | Face-shape / body-proportion variations | **MISSING: not supported** (single head and body template) | 05 §4 |
| 5 | Environment and lighting previews | AVAILABLE | 08/environments, 08/contact_sheets_current |
| 5 | Stickman implementation | N/A (reserved, by instruction) | 05 §5 |
| 6 | Asset audit | AVAILABLE | 06_ASSETS |
| 7 | Pilot configuration, plan, timeline, camera, manifest, QC | AVAILABLE | 07_PILOT_PROJECT, 10_QC |
| 7 | Original creative brief | PARTIAL (master-prompt requirement; there was no separate brief) | 07/00_brief_from_master_prompt.txt |
| 7 | Research / sources | N/A (fiction) | — |
| 7 | Original vs revised storyboard | AVAILABLE | 07/storyboard_original_vs_final.semantic.diff, 11/edit_history_pilot.md |
| 7 | **Final pilot video** | AVAILABLE (107 MB, sha256 `ed0ef168…8cec7`) | GitHub Release asset `pilot_spare_cup.mp4`: https://github.com/SenyuminAja16/studio-engine-review-package/releases/tag/v1 |
| 7 | scene.blend (46 MB, sha256 `71796b30…91b9ad` = manifest) | AVAILABLE | Release asset `pilot_spare_cup_scene_P4-ac73423d85.blend` |
| 7 | Animatics, diagnostic clips | **MISSING: none were made** (`render.animatic`/`render.clip` never run) | — |
| 7 | Before/after comparisons | AVAILABLE | 08/repairs/before_after_*.jpg |
| 8 | Sequential contact sheets every 5 frames, labelled | AVAILABLE (9 sheets, f1–f641) | 08/sequential_contact_sheets |
| 8 | Per-shot frames, interactions, raw vs graded, camera candidates | AVAILABLE | 08 |
| 8 | Character close-ups | PARTIAL (MCU frames of shots 6–7; character sheets; no dedicated crops) | 08/per_shot_frames, 05/character_sheets |
| 9 | Workflow audit | AVAILABLE | 09_WORKFLOW_LOGS/09_PRODUCTION_WORKFLOW_AUDIT.md |
| 9 | Tool invocation logs | PARTIAL (studio CLI calls reconstructed and sanitized from the transcript; 66 entries, 5 of them from preparing this package (after 04:32Z); 9 without a timestamp; there is no registry log) | 09/studio_cli_invocations.json |
| 9 | Full session transcript | **MISSING by design** (contains private conversation and account data) | — |
| 10 | QC audit, per-build reports, reviews | AVAILABLE | 10_QC |
| 10 | Known false negative (handover) | AVAILABLE | 10 §3, 08/interactions |
| 10 | Lip-sync perceptual, aesthetics | **UNTESTED** | 10 §1 |
| 10 | Subtitle timing, audio clipping checks | **MISSING** (no such checks) | 10 §3 |
| 10 | z-fighting, camera clipping on the pilot | **UNTESTED** (never run on a project) | 10 §3 |
| 10 | Independent reviewer verdicts | **UNTESTED** (all self-reviews) | 10 §6 |
| 11 | Repair audit + edit history | AVAILABLE | 11_REPAIR |
| 12 | Performance: stage timings, ledger, render, CU, storage, tokens | AVAILABLE / PARTIAL (CU partly estimated; local CPU/RAM not measured) | 12_PERFORMANCE |
| 13 | Second brief evidence | AVAILABLE (preview level; not rendered) | 13_GENERALIZATION |
| 13 | Factual brief, unsupported-location brief | **UNTESTED** | 13 §5 |
| 14 | Unit tests (110) | AVAILABLE (all pass) | 14_TESTS |
| 14 | Benchmark-story visual regression | **UNTESTED** (not rerun, by instruction) | 14 |
| 14 | Integration tests with Blender | **MISSING** (only the pilot and brief runs) | 14 |
| 15 | Provenance: manifest, chunks, fingerprints, checksums | AVAILABLE | 15_PROVENANCE |
| 15 | Large files in GitHub Releases | AVAILABLE (MP4 + scene.blend) | https://github.com/SenyuminAja16/studio-engine-review-package/releases/tag/v1 |
| 16 | Optimization opportunities (12 categories) | AVAILABLE | 16_OPTIMIZATION_OPPORTUNITIES.md |

## Folder contents

| Folder | Contents |
|---|---|
| `00_*.md`, `16_*.md` | Reports |
| `01_ARCHITECTURE/` | Diagrams, coupling, debt |
| `02_SOURCE_INDEX/` | Tree, module index, imports, engine diff, working-tree checksums |
| `03_SKILLS/` | Audit, inventory, copies of skills, agents and CLAUDE.md |
| `04_TOOLS/` | Audit, registry JSON |
| `05_STYLES/` | Audit, style-pack copies, character sheets |
| `06_ASSETS/` | Audit, catalog and licence copies |
| `07_PILOT_PROJECT/` | Brief, configuration, build records, storyboard diffs |
| `08_VISUAL_EVIDENCE/` | 80+ JPEG/PNG with index (README) |
| `09_WORKFLOW_LOGS/` | Workflow audit, sanitized CLI log, stats |
| `10_QC/` | Audit, all QC reports and reviews, final check table |
| `11_REPAIR/` | Audit, edit history, snapshots |
| `12_PERFORMANCE/` | Audit, ledgers, pipeline runs, render log, Colab analysis, tokens |
| `13_GENERALIZATION/` | Second-brief evidence |
| `14_TESTS/` | Test outputs |
| `15_PROVENANCE/` | Manifests, chunk records, fingerprints, status |
| `review_optimized/` | Condensed brief + 6 key images |
| `_generator/` | The scripts that produced every derived file in this package (rerunnable; they read originals and never modify them) |
