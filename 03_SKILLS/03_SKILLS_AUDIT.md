# 03 — Skills and agents audit

Copies:

- `skills/<id>/SKILL.md` (14)
- `agents/*.md` (2)
- `claude_md/CLAUDE.md`

Machine-readable inventory: `03_SKILL_INVENTORY.json` (words, lines, referenced tools, file mtime, usage counts).

## 1. Usage evidence: none

The only session that built and operated the studio is 389c857e. Its transcript was scanned for:

| Evidence | Count |
|---|---|
| `Skill` tool invocations | **0** |
| `Agent` / subagent invocations (qc-reviewer, researcher, any other) | **0** |
| `Read` of any `.claude/skills/*/SKILL.md` or `.claude/agents/*.md` | **0** |

Method: `_generator/build_skill_inventory.py`, counting `tool_use` records.

**Timeline** (UTC; source: 09_WORKFLOW_LOGS/studio_cli_invocations.json and transcript timestamps):

| Time | Event |
|---|---|
| 02:21:55 | Pilot project created and `production.yaml` written |
| 02:24:26 | First `studio plan pilot_spare_cup` |
| 02:25:28 | First `studio preview pilot_spare_cup` |
| **02:27:06** | Skills and agents written (one Bash call writing all 14 + 2) |
| 02:30:20 | `CLAUDE.md` written |

So the pilot's pre-production (script, cast, storyboard, first plan and first preview) was done **before any skill
existed**. All later steps (QC, repairs, render, delivery) were run by the same agent that wrote the skills,
from its working context. It did not consult them.

**What this means for the reviewer:**

- Whether a fresh Claude session can discover and follow these skills to produce an episode is **NOT_TESTED**.
- Whether `qc-reviewer` gives an independent judgment is **NOT_TESTED**. All 14 `qc.review` records were written
  by the developing agent itself (10_QC).
- The pilot proves that the *CLI and tools* work. It does not prove that the *skills* work.

## 2. Inventory

| Skill | Words | Tools referenced | Notes |
|---|---|---|---|
| studio-production | 411 | 13 | Entry point named in CLAUDE.md. Orchestrates; overlaps with render-optimization and quality-control. |
| research-and-script | 251 | 4 | Script craft + factual sources (`sources.yaml`); depends on the `researcher` agent |
| direction-and-storyboard | 209 | 8 | Beats, cues, shot list |
| environment-design | 186 | 14 | Sets, props, external assets |
| art-direction | 177 | 6 | Style choice, palettes; small |
| render-optimization | 174 | 11 | Estimates, Colab policy, reuse |
| character-animation | 168 | 8 | Supported actions, compositions, fallbacks |
| physical-interaction | 155 | 10 | Pick/put/give limits |
| cinematography | 152 | 18 | 11 of the 18 referenced camera tools were never executed |
| quality-control | 146 | 25 | QC levels, honesty rules |
| character-design | 131 | 9 | Presets, preview |
| post-production | 131 | 8 | TTS licence note, assembly |
| targeted-repair | 131 | 8 | 2-attempt rule, rollback |
| lighting-design | 112 | 12 | Presets, grade |

| Agent | Words | Tools | Purpose |
|---|---|---|---|
| qc-reviewer | 116 | Read, Bash | Independent perceptual review; may record `qc.review` |
| researcher | 87 | Read, Write, WebSearch, WebFetch | Sources for factual content |

`CLAUDE.md` is 397 words: layers, commands, rules and pointers.

Skills are short: 112–411 words, about 2,300 words in total. Each one mostly points to tools and docs and does not
carry procedures itself.

## 3. Structural observations

1. **Skills advertise tools that are placeholders or were never run.** Every tool id named in a skill exists in the
   registry (this is checked by `tests/test_studio.py::test_skills_reference_real_tools`). Some of them are
   placeholders or unsupported, for example:
   - `character.create_from_image`
   - `video.localize`
   - `project.publish`
   - `environment.create`

   A model following a skill can therefore pick a tool that returns NOT_SUPPORTED. That outcome is honest but
   wastes steps. 04_TOOL_REGISTRY.json gives the status of each one.
2. **Overlap.** Ten tools are referenced by three or more skills:
   - `story.validate`, `style.inspect`, `qc.review`
   - `qc.framing`, `qc.continuity`, `qc.collision`
   - `qc.black_crush`, `qc.highlights`, `qc.lip_sync`
   - `scene.move`

   The `quality-control` skill references 25 tools, nearly the whole QC group.
3. **Candidate merges** (for the reviewer's evaluation):
   - art-direction + lighting-design: both cover look, grade and highlights; 112 + 177 words.
   - character-design + character-animation: they share `face_target`, `set_expression` and `presets`.
   - render-optimization's policy text is repeated in studio-production and in CLAUDE.md.
4. **No skill describes a measured workflow.** The pilot's actual sequence is documented in
   docs/studio/PILOT_REPORT.md and 09. That sequence was plan → preview → qc 1,2 → review → repair → preview … →
   estimate → render → reuse → final review, with its real pitfalls:
   - camera-name errors;
   - the `render.cancel` signature;
   - the provenance BLOCKER after a header change;
   - the Colab exec hang.

   It is not fed back into the skills. The only fix made to a skill-adjacent file was the `render.cancel` usage
   correction in CLAUDE.md.
5. **Agents.** The master prompt lists 13 logical roles. Two agent files exist; the rest are skills. The
   master prompt asked for a single orchestrating session by default, and that is what happened. It also asked for
   an independent QC reviewer, which was implemented as a file but never invoked.

## 4. Per-skill fields asked for but not present in the files

| Field | Status |
|---|---|
| Purpose / activation | Frontmatter `description` (03_SKILL_INVENTORY.json `description`, `covers`) |
| Applicable styles | Recorded in the inventory; all are `hybrid_cartoon`. No style-specific skill sets exist beyond that. |
| Expected inputs and outputs | **Not specified** in the skill files. Skills point to tools, whose inputs are in 04_TOOL_REGISTRY.json. |
| Usage evidence | None (§1) |
| Known limitations | Skills refer to docs/studio/KNOWN_LIMITATIONS.md rather than listing their own |

**Contradictions found:**

- CLAUDE.md documented `render.cancel --project`, but the tool takes only `session`. This was corrected during the
  pilot.
- No other contradiction was found by reading. This was not checked systematically.
- Repetition: budget/Colab policy appears in CLAUDE.md, studio-production and render-optimization.

## 5. What would test the skills (not done; it needs no rendering)

- A fresh Claude session given only a brief (for example the master prompt's two example briefs). Then observe
  whether it calls `Skill(studio-production)`, which tools it chooses, and where it gets stuck.
- Run `qc-reviewer` as a subagent on the existing contact sheets and final-video stills (08_VISUAL_EVIDENCE),
  and compare its verdicts with the developing agent's `qc.review` records. Include the f390 handover, which the
  developing agent missed.
