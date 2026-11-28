# 09 — Production workflow audit

**Sources:**

- `studio_cli_invocations.json`: every Bash call containing `-m studio` in the session transcript. It is
  sanitized (home → `~`, username → `<user>`), with the result headers and a 600-character result excerpt.
  66 entries; the 5 after 04:32Z are from preparing this package. 9 entries have no timestamp, because their
  transcript entries were rebuilt after context compaction.
- `tool_invocation_stats.json`: per-tool status counts parsed from result headers.
- `session_summary.json`: tool-call counts and token sums for the whole session.
- 12_PERFORMANCE/pipeline_runs_*.json: stage timings recorded by the studio itself.
- Raw transcript: **not included**. It contains the full conversation, private account data and images. The
  extractors in `_generator/` show exactly what was taken from it.

All times are WIB (UTC+7) unless marked Z.

## 1. Who operated the production

The developing agent (Claude Code, Opus 5.5) operated the production. It is the same session that wrote the studio,
working from its own context:

- no skills were invoked (03_SKILLS);
- no subagents were invoked;
- the user gave 9 short messages (approvals and questions), listed in §5.

This was **not** a test of "a user gives a brief to a fresh Claude session".

## 2. Actual pilot sequence vs the master prompt pipeline (§18 of the master prompt)

| # | Master-prompt step | What actually happened (pilot) | Time |
|---|---|---|---|
| 1 | Receive creative brief | No separate creative brief. The master prompt's Priority D defines the requirement (07/00_brief_from_master_prompt.txt). The agent invented "The Spare Cup". | — |
| 2 | Resolve style + capabilities | `hybrid_cartoon`; capabilities read by the agent from its own files | — |
| 3 | Research | Not needed (fiction) | — |
| 4 | Original script | Written directly into `production.yaml` (6 narration lines) | 09:21:55 `project.create`; 09:22:28 production.yaml written |
| 5 | Voice + timing | `pipeline` voice stage (edge-tts, word boundaries) | 09:22:47 |
| 6 | Storyboard + shot objectives | Written directly as `shots:` in `production.yaml` (8 shots). There was no separate storyboard artifact or shot-objective text. | — |
| 7 | Cast, environment, assets | Presets + `modern_apartment`; no asset search was needed | — |
| 8 | Compile plan | `studio plan`. **Failed once** (compiler gap: `facing: camera`), fixed in the studio, rerun OK at 09:24:35 | 09:22:47 → 09:24:35 |
| 9–10 | Build + preflight | `studio preview` → scene + contact sheet | 09:25:29 |
| 11–12 | Preview + inspect | Contact sheet viewed by the agent. `qc --levels 1,2`, then `qc.review`. | 09:27 |
| 13 | Bounded repairs | 3 rounds + 1 engine fix (11_REPAIR) | 09:29 → 10:16 |
| 14 | Final render | User approval 03:20Z → budget set → `studio render` on Colab L4 | 10:22 → 10:49 |
| 15 | Assemble | `video` stage | 10:50 |
| 16 | Delivery QC | `qc` stage: **BLOCKER** (self-inflicted provenance mismatch), then fixed by compiler change + scene rebuild + `cache.reuse_frames` | 10:54 → 11:01 |
| 17 | Export artifacts | MP4 in `projects/pilot_spare_cup/output/`; no `video.export` call | 10:56 |
| — | Final perceptual review | 8 stills from the MP4 → `qc.review` final_video PASS | 11:03:58 |

Wall-clock from `project.create` to final review was about 1 h 42 min. That includes:

- studio code fixes made during production (§3);
- a 27-minute remote render;
- about 15 minutes of rim-light diagnosis and verification (03:01Z–03:16Z);
- the brief, which was interleaved from 09:35.

## 3. Studio or engine code changed *during* production (each was needed to continue)

| Time (Z) | File | Change | Trigger |
|---|---|---|---|
| 02:22 | engine/palette.py, studio/core/compile.py | Added English colour names (sage, terracotta, navy, rose, dusty_rose); mapped `line.id` and `setting.options` | First `story.validate` FAIL on the pilot |
| 02:24 | studio/core/compile.py | Translate `facing: camera` | First `plan` ERROR |
| 02:25 | studio/registry/skills.py, studio/cli.py | Skill tool-id parsing (file extensions were matched as tool ids) | `doctor` |
| 02:28 / 02:29 | studio/tools/qc.py | Horizontal head-in-frame check added, then removed (false positives) | Review of the first preview |
| 02:37 | studio/core/compile.py | Translate `shoulder: left/right` | Brief `plan` ERROR |
| 02:42 | studio/tools/pipeline.py | Report the build id the run produced, not the starting one | Mismatched ids in output |
| 02:50 | studio/tools/camera.py | `camera.compose` gains a `shoulder` input | Needed for the 3rd shot-5 attempt |
| 03:03 | engine/bl_utils.py, engine/sets/atmosfer.py, engine/chars.py | Rim light only on inked edges; rain fades near camera; bob hair side part (VERSION 21) | Sleeve blotches (pilot); brief review |
| 03:20 | studio/core/compile.py | Byte-stable `story.yaml` (no timestamp) | Provenance BLOCKER |
| after render | engine/colab/remote.py | Exec timeout + idempotent background start | `colab exec` hang analysis (user question) |

**Summary:**

- 5 compiler mapping gaps (`line.id`, `setting.options`, `facing`, `shoulder`, header timestamp), 1 palette
  vocabulary gap and 1 tool input gap were found only by producing.
- The second brief alone triggered 1 compiler gap (`shoulder`) and 2 engine changes.
- See 13_GENERALIZATION for what this means for "no story-specific changes".

## 4. Operations done outside registered tools

| Operation | How | Why it matters |
|---|---|---|
| Authoring `production.yaml` (both projects) | Bash heredoc | Expected; there is no authoring tool |
| Sun option on/off (pilot) | Python `ProductionEdit` directly | Snapshotted, but not a registered tool and not counted as a repair |
| Rim-light A/B diagnosis | Ad-hoc Blender scripts + still renders (local, full resolution) | Not reproducible from the registry; images in 08/repairs |
| f170 crop, sleeve crops, strips | PIL one-liners | Evidence images only |
| Colab usage (compute units) | `colab usage`, read by hand | Not recorded in the ledger |
| Final-video stills | ffmpeg into the scratchpad | Review evidence in a temporary location (10 §6) |

## 5. User interaction (all user messages after the master prompt, verbatim)

| Time (Z) | Message | Effect |
|---|---|---|
| 02:44 | "jelaskan pakai b indo" | Report in Indonesian |
| 02:50 | "gass anggarannya set nanti saja" | Agent continued the local work; it took this as permission for the 3rd shot-5 attempt and the sun change |
| 03:00 | "gass kerjakan semua" | Engine rim fix, brief fixes |
| 03:19 | "cuman 20 frame" ("only 20 frames") | The user read the agent's "about 20" as frames. The agent clarified that it meant GPU minutes and corrected its own advice: a budget of 20 would be BLOCKED_BUDGET, because the conservative estimate for 642 frames is about 60 min. |
| 03:20 | "oke coba render penuh di colab" | Explicit approval of the full render; budget set to 60 min |
| 03:30 | "L4 sejam berapa?" | Cost question |
| 03:31 | "sampai mana sekarang" | Progress |
| 03:33 | "perintah colab exec kadang macet …" | Led to the remote.py fix |
| later | The review-package request | This package |

## 6. Failures and their handling

| Failure | Handling |
|---|---|
| `camera.compare` with `two_shot`: unknown camera name | Rerun with `full` |
| `render.cancel --project`: unknown argument (the tool takes only `session`) | Docs corrected |
| `render.estimate` call denied by the harness auto-mode classifier | The budget refusal was shown by reading the code instead |
| Colab chunk 1–120 timed out at 240 s on the first poll | Results fetched; render continued. 12_PERFORMANCE/render_pilot_console.log. |
| G4 GPU unavailable | Fell back to L4 automatically |

## 7. Decision-making, item by item (as requested by the review prompt)

| Question | What actually happened |
|---|---|
| How the brief was interpreted | Priority D of the master prompt: a 20–30 s original English short, modern international environment, supported actions, not a stress test. The agent chose a two-character, one-prop story in the new `modern_apartment` set. |
| How skills were selected | None were. Skills did not exist when the pilot was planned and were never invoked afterwards (03). |
| How tools were discovered | The agent had written the registry itself. It used `tools list` / `describe` during development (09/studio_cli_invocations.json, 02:15–02:17Z), not via skills. |
| How the storyboard was created | Written by the agent as the `shots:` list of `production.yaml`: 8 shots with cue anchors (`n2:spare`, `n5:nerves`, …). There was no intermediate storyboard document. |
| How assets were selected | Presets `urban_creative` (Sam) and `young_professional` (Priya); location `modern_apartment` layout `living_kitchen`. There was no asset search; the cup is an engine holdable object. |
| How cameras were selected | By hand in `production.yaml` (establishing / medium / full / OTS / MCU / ending). Then repaired (11). `camera.suggest` was not used. |
| How animation and interaction were decided | Actions (`pick` from the island, `give`, `drink`, `talk`, moods) chosen from the capability list. The pick anchor was moved by repair. |
| How lighting was selected | `time: morning`, `weather: clear`, the set's default window sun. One sun-off experiment was reverted (11 #9–10). Automatic grade (`grade_auto.json`). |
| How previews were evaluated | The agent looked at contact sheets and stills itself (08/viewed_during_session) and recorded `qc.review` verdicts. |
| How QC findings triggered repairs | The agent read `qc.report` and `repair.suggest` output and chose a tool per finding (11 §1). It was not automatic. |
| How the final production was approved | The user approved the Colab render ("oke coba render penuh di colab"). The agent recorded the final `qc.review` PASS on 8 stills. The user has not reviewed the final video in this session. |
| Automated operations | Pipeline stages, QC levels, fingerprint reuse, grading, assembly |
| Manual decisions by Claude | Story, cast, shot list, every repair choice, accepting the f170 MAJOR, all perceptual verdicts |
| User interventions | §5 |
| Direct source modifications | §3 |
| Configuration changes | 11_REPAIR/edit_history_pilot.md, 13_GENERALIZATION/edit_history_brief.md, `project.yaml` budget 0 → 60 |
| Failed attempts | §6; repairs #2, #5, #6, #9 (11) |
| Repeated operations | 9 scene builds and 6 contact sheets (pilot); 5 `characters` stage runs |

## 8. Dependencies on previous session context

| Dependency | Detail |
|---|---|
| Persistent memory files | `~/.claude/projects/…/memory/*.md`, loaded automatically by Claude Code. They contain the Colab policy, Phase status and repository notes from earlier sessions. The agent read the Colab memory file again before the render (09/studio_cli_invocations.json, the `render.estimate` step). |
| Implicit knowledge of the Phase 4.2 engine | Carried in the memory files and the repository docs. The studio itself does not encode it. |
| Same-session context | The pilot was produced in the same context window that built the studio; there were two context compactions. A fresh session would have only CLAUDE.md, the skills, the docs and the memory files. **Whether that is enough is untested** (03 §5). |
