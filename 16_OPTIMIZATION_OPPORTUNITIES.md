# 16 — Preliminary optimization opportunities (not implemented)

These are proposals only, each tied to evidence in this package.

**Column meanings:**

| Column | Values |
|---|---|
| Complexity | S (< ½ day), M (1–2 days), L (> 2 days) |
| Savings | Expected recurring saving per episode, rough, from the pilot's measurements |
| Risk | Regression risk |
| When | **Before** = recommended before repeated production; **Defer** = can wait |

The agent did not rank these against each other; that is the reviewer's call.

## 1. Viewer-facing visual quality

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 1.1 | Make a failed handover visible: either block it in planning (reach check → BLOCKER) or keep the cup attached to the giver until the receiver's hand arrives | f390–402 floating cup (08/interactions/handover_closeup…); `interaksi.json` "tidak terjangkau" | Removes the most visible defect class in prop stories | M | Avoids a re-render of the affected shot (~3–5 min L4 per shot) | Medium (interaction code) | **Before** |
| 1.2 | Street-camera foreground: camera height and composition rule for exterior sets | Brief shots 2 and 6 FAIL MAJOR (13 §4) | Usable exterior shots | S–M | 1–2 repair rounds per exterior episode | Low | Before, if exterior sets are used |
| 1.3 | Delivery encode profile (e.g. CRF 20–23, platform bitrate) separate from the master | 40 Mbit/s, 107 MB for 21 s (12 §4) | Upload-ready files | S | Minutes per upload; storage | Low | Defer |

## 2. Storytelling quality

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 2.1 | Separate storyboard artifact (beats + shot objectives) before `production.yaml` | Shot list written straight into YAML; there are no shot objectives to check the preview against (09 §2) | Reviews can judge "does the shot do its job" | S | Fewer exploratory repairs | Low | Defer |
| 2.2 | A perceptual review at motion level (low-res animatic of key beats) before the final render | Motion defects were only seen in the final video; `render.animatic` never run | Catch staging and timing issues before GPU spend | S (tool exists) | Avoids a post-render repair | Low | **Before** |

## 3. Skill effectiveness

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 3.1 | **Test the skills**: a fresh session gets a brief and only the skills, and its tool calls are recorded | 0 Skill/Agent invocations; skills were written after the pilot was planned (03 §1) | Learn whether the AI interface works at all | S (no rendering) | — | None | **Before** |
| 3.2 | Rewrite skills from the observed pilot sequence and pitfalls (camera names, `render.cancel` signature, provenance after recompiles, fallbacks) | 09 §6; skills mention placeholder tools (03 §3) | Fewer failed calls per episode | S | Agent tokens and turns | Low | Before (after 3.1) |
| 3.3 | Merge overlapping skills (art-direction+lighting, character-design+animation) and remove placeholder references | 03 §3 | Smaller context to load | S | Tokens | Low | Defer |

## 4. Tool effectiveness

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 4.1 | Collapse the 7 camera setters into `camera.compose`; drop the aliases | 04 §3 | Smaller catalog for the agent | S | Tokens per tool listing | Low | Defer |
| 4.2 | Tool to apply a validator's suggested fallback | Brief fallback applied by `sed` (13 §2) | Unsupported → supported without hand edits | S | — | Low | Defer |
| 4.3 | Registry invocation log (`studio/log.jsonl`) | Usage had to be reconstructed from the transcript (04 §1) | Auditable tool use | S | Review effort | None | **Before** |

## 5. AI context and token efficiency

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 5.1 | Compact CLI output by default (summary + finding counts), full JSON on request | Large outputs piped through `head`/`grep` in most calls (09/studio_cli_invocations.json) | Fewer tokens per step | S | A share of about 385k output tokens per dev+episode session (12 §6) | Low | Defer |
| 5.2 | One QC "diff since last build" view | Every report repeats about 30 PASS findings (10 §2) | Agent reads only what changed | S | Tokens per repair round | Low | Defer |

## 6. Architecture simplicity

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 6.1 | A narrow backend interface (plan, build_scene, render_frames, stills, fingerprint) instead of direct engine imports | 10 import sites (01 §2) | Engine changes stop breaking studio tools; prerequisite for a 2nd style | M–L | — | Medium | Defer, unless a 2nd style is planned |
| 6.2 | Exclude transport code (`engine/colab/*`) from the build id | Pilot marked stale by a non-visual fix (15 point 2) | Fewer false invalidations | S | Avoids needless rebuild/reuse cycles | Low (provenance semantics) | **Before** |

## 7. Asset reuse

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 7.1 | Add dimensions, tags and preview thumbnails to the 58 auto-catalog entries; remove duplicate environment entries | 06 §1–2 | Agents can find props by meaning | S–M | — | None | Defer |
| 7.2 | Derive a per-episode asset list + lock from `production.yaml` | 06 §4 (no extraction or lock) | Reproducibility; licence report per episode | S | — | Low | Defer |

## 8. Production speed

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 8.1 | Contact sheet of only the changed shots after a single-shot repair | 6 full 8-shot sheets during repairs (12 §1) | Faster repair loop | S | ~15 s per round | Low | Defer |
| 8.2 | Skip `cache.fingerprint` when no rendered frames exist yet | 8 runs, ~3.2 min, before any frames existed (12 §7) | Faster previews | S | ~25 s per preview | Low | Defer |

## 9. Rendering efficiency

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 9.1 | Verify the Colab exec fix in a real run; record CU per job from `colab usage` | Fix untested in a render; CU read by hand (12 §3, §5) | Reliable remote renders; real cost data | S | Avoids hung chunks (first chunk ran at 5.1 s/frame) | Low | **Before** |
| 9.2 | Store frames as lossless WebP/EXR-half or delete them after successful assembly + checksum | 1.4 GB PNG per 21 s (12 §4) | Disk | S | ~1.3 GB per episode | Low (reuse needs frames) | Defer |
| 9.3 | Per-shot render for repairs after the final render (`render.shot` + fingerprints) | Never exercised (04 §2) | Fix one shot without a full render | S (exists; needs a test run) | Whole-episode re-render avoided | Low | Before (exercise once) |

## 10. QC effectiveness

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 10.1 | Map engine interaction warnings (`ik_miss`, unreachable handover, ownership jumps) to Findings | 10 §3 false negative | Catches the pilot's worst defect | S | One post-render repair cycle | Low | **Before** |
| 10.2 | Store review evidence per build (`studio/evidence/<build>/`) | Overwritten contact-sheet paths; scratchpad evidence (10 §6) | Verifiable reviews | S | — | None | **Before** |
| 10.3 | Sample perceptual review around interaction and cut windows, not just one still per shot | Final review missed f376–402 (10 §3) | Better use of review time | S | — | None | Before |
| 10.4 | Run `qc-reviewer` independently on contact sheets and final stills | All 14 reviews are self-reviews (10 §6) | Independent judgement | S | — | None | Before |
| 10.6 | Make `qc.report` run every check its style profile lists, or report the omitted ones as NOT_TESTED | z_fighting and camera_clipping never ran on a project (10 §3) | Profile matches reality | S | — | Low | **Before** |
| 10.5 | Horizontal subject-cut check without the false positives of the removed version | 10 §4 | Automates a defect found by hand | M | 1 repair round | Low | Defer |

## 11. Repair efficiency

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 11.1 | One edit gate: every mutating edit of a shot or cast member counts toward its defect's attempt budget, with the defect key stated | Ledger says 1 attempt where there were 3 (11 §1–2) | The 2-attempt policy becomes enforceable | S | Bounded loops | Low | **Before** |
| 11.2 | Record diagnosis experiments (A/B stills) as a tool with outputs per build | Rim diagnosis was ad hoc (11 §3) | Reproducible engine-fix evidence | S | — | None | Defer |

## 12. Cross-story repeatability

| # | Proposal | Evidence | Benefit | Cx | Savings | Risk | When |
|---|---|---|---|---|---|---|---|
| 12.1 | A compile-coverage test: every capability option has a compiler mapping (generated from capabilities.yaml) | 5 mapping gaps found only by producing (09 §3) | New briefs stop failing at `plan` | S | 1–2 dev interruptions per new brief | Low | **Before** |
| 12.2 | Run the master prompt's two example briefs at preview level only (airplane windows = factual; train station = unsupported location) | Neither factual content nor an unsupported location was exercised in a project (13 §5) | Evidence of repeatability on harder briefs | S–M (local CPU only) | — | None | Before |
| 12.3 | Visual regression stills for the benchmark stories after engine changes (stills only, local) | Regression NOT_TESTED (14) | Confidence that the rim/rain/seed changes did not hurt old content | S | — | None | Defer (needs the user's permission per CLAUDE.md) |
