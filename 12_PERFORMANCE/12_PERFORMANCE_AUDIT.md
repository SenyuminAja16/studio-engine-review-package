# 12 — Performance and resource audit

**Measured data files in this folder:**

| File | Contents |
|---|---|
| `ledger_*.json` | Costed tool entries: tool, cost class, seconds, time |
| `pipeline_runs_*.json` | Per-stage seconds for every pipeline run |
| `stage_timing_summary.txt` | Aggregated from the above, plus disk usage |
| `throughput.json` | `cache/throughput.json`: measured s/frame used by `render.estimate` |
| `render_pilot_console.log` | The Colab render run, sanitized |
| `colab_exec_hang_analysis.json` | Derived counts from the local colab-cli log. The raw log is not included because it contains request headers with proxy tokens. |
| `agent_token_usage_by_phase.txt` | Agent tokens, de-duplicated by response id |

**Not measured** (reported as unavailable, not estimated):

- Local CPU and RAM usage per stage.
- GPU memory.
- Per-frame render time per shot.
- Electricity.
- Currency cost of agent tokens.
- Colab compute units per job. They were read by hand twice; see §3.

## 1. Pilot (642 frames, 1080×1920, 30 fps, 21.4 s)

| Stage | Where | Runs | Total | Mean | Note |
|---|---|---|---|---|---|
| render (video frames) | Colab L4 | 1 | **27.1 min** | — | 642 frames, ledger 1627.1 s, including VM start, upload and chunk polling |
| qc (full, after render) | local | 2 | 8.3 min | 250 s | Dominated by Phase validators on all frames |
| scene build | local Blender | 9 | 5.9 min | 39 s | Each repair round rebuilds the whole scene |
| characters | local PIL | 5 | 3.6 min | 43 s | Sprite sheets; max 88 s (cache keyed by chars.VERSION + spec) |
| contact sheet | local Blender | 6 | 2.0 min | 20 s | 8 stills at 50%, 16 spp |
| video assemble | local ffmpeg | 2 | 2.0 min | 60 s | Grade + x264 CRF 18 preset slow |
| voice (edge-tts) | network | 5 | 0.2 min | 2 s | |
| validate / plan / audio / subtitles | local | 29 | < 0.2 min | — | |

**Ledger costed tools, pilot:**

| Tool | Count | Time | Note |
|---|---|---|---|
| `cache.fingerprint` | 8 | ~3.2 min | Runs inside every scene build |
| `qc:validasi_interaksi.py` | 8 | — | |
| `render.still` | 2 | ~0.6 min | |

**Brief:**

| Stage | Runs | Time | Note |
|---|---|---|---|
| scene | 3 | 6.1 min | Mean 123 s: `city_street` builds 3× slower than the apartment |
| `camera.compare` | 1 | 1.9 min | 3 candidates |
| contact | 3 | 1.2 min | |

**Throughput:**

| Measurement | Value |
|---|---|
| Colab L4 | 2.3 s/frame at the end of the run; 5.1 s/frame after the first chunk (VM warm-up and the exec timeout) |
| `cache/throughput.json` (stored for estimates) | `colab_last` 2.53 s/frame |
| Local still, 50% 16 spp | 3.8 s |
| Local still, 100% 32 spp | 9.76 s |

## 2. Estimate vs actual (render)

| Estimate | Value |
|---|---|
| Budget-check estimate before render | ~60 min (conservative ~5 s/frame) |
| Agent's informal estimate, if G4 was available | ~9 min + ~6 min VM setup |
| Actual | G4 unavailable → L4, **27.1 min** |

The conservative budget estimate held (27 < 60). The informal estimate was optimistic for L4.

## 3. Remote compute

| Item | Value | Status |
|---|---|---|
| L4 rate | 2.33 CU/h (from `colab usage` at 03:30Z) | measured |
| Balance | 80.31 CU at 03:30Z → 79.53 CU at 03:49Z after the VM stop: **0.78 CU** over the measured window | measured |
| VM time before the first reading (~03:21Z–03:30Z) | about 0.35 CU at the rate | **estimated** |
| Total pilot render | about 1.1 CU (rate × about 28 min of VM time) | **estimated** |
| Orphan VMs | 0 active assignments after `render.cancel` | measured |
| Remote budget | 60 min granted, 27.1 min used, `max_full_renders` 1 of 1 used | ledger |

## 4. Storage

| Path | Size |
|---|---|
| projects/pilot_spare_cup | 1.6 GB |
| … of which build/frames_penuh (642 RGBA PNG, 1080×1920) | 1.4 GB |
| … scene.blend | 46 MB |
| … output (MP4 107 MB + contact sheet + stills) | 114 MB |
| projects/brief_the_umbrella (no video frames) | 125 MB |

**Delivery bitrate:** the MP4 is about 40 Mbit/s (H.264 High, CRF 18, preset slow, film grain), 107 MB for
21.4 s. That is roughly 4–8× typical short-form delivery bitrates. No delivery-size encode exists.

## 5. Colab exec reliability (analysis of `~/.config/colab-cli/colab.log`, 2026-10-17 → 2026-11-28)

| Kernel connections | Count | No stop within 200 s | Interpretation |
|---|---|---|---|
| Websocket handshake ≤ 10 s | 2,680 | 204 | Mostly legitimately long commands; not a hang count |
| Handshake > 10 s (19–37 s) | 60 | **52** | Matches the hang |

**Root cause** (code reading of `jupyter_kernel_client`): `start_channels` waits for at most
`REQUEST_TIMEOUT` = 10 s, then sends anyway, and the reply never arrives.

**Mitigation** (after the render; not yet exercised in a render):

- `REQUEST_TIMEOUT=60` passed to the CLI;
- an idempotent background-job start (`engine/colab/remote.py`);
- tested locally with a fake CLI.

In the pilot render the first chunk hit the 240 s poll timeout, and the run recovered by fetching results.

## 6. Agent (LLM) resource use

De-duplicated by response id:

| Phase | API responses | Output tokens | Cache-read input tokens | Cache-creation tokens |
|---|---|---|---|---|
| Development + pilot + brief + Q&A (01:37Z–04:32Z) | 355 | 384,583 | 77.4 M | 0.90 M |
| Review package preparation (from 04:32Z, partial) | 116 | 120,296 | 26.3 M | 0.44 M |

Agent tool calls for the whole session are 717 Bash, 75 Write, 39 Read, 10 Edit and 7 other calls
(09/session_summary.json).

## 7. Observed inefficiencies (data only; see 16 for opportunities)

1. A whole-scene rebuild (~40 s apartment, ~2 min street) plus an 8-shot contact sheet runs for single-shot edits.
2. `cache.fingerprint` runs inside every scene build (8 runs, ~3.2 min), whether or not any frames exist to reuse.
3. Full QC after render took 4 min per run, about 15% of the render time.
4. Frames are kept as 1.4 GB of RGBA PNG per 21 s.
5. The `characters` stage is called in every full pipeline run (5×); it is cached but still ~43 s mean.
6. Colab overhead: 17 MB scene upload, VM start, and the first chunk at 5.1 s/frame.

## 8. Items requested by the review prompt

| Item | Value | Status |
|---|---|---|
| Total development time | One session, 01:37Z–04:32Z (2 h 55 min): studio implementation, pilot, brief and user Q&A. Studio code started 01:44Z; pilot created 02:21Z. Development continued during production (09 §3). | measured (transcript) |
| Pilot production time | 09:21:55–11:03:58 WIB (1 h 42 min), interleaved with the brief and with code fixes | measured |
| Planning (validate + voice + characters + plan) | voice 0.2 min, characters 3.6 min, plan < 0.1 min over all runs | measured |
| Asset preparation | 0: no assets were imported or created for the pilot beyond the new sets/props written as code | — |
| Scene building | 5.9 min (9 builds) | measured |
| Preview rendering | Contact sheets 2.0 min (6) + stills 0.6 min (2) | measured |
| Final rendering | 27.1 min remote | measured |
| QC execution | 8.3 min in pipeline runs, plus level-1/2 runs outside the pipeline (not timed) | partial |
| Repair time | 09:29–10:16 WIB wall-clock, interleaved with the brief | partial |
| Audio + video assembly | Audio < 0.1 min; video 2.0 min (2 assemblies) | measured |
| GPU usage | Remote: 27.1 min L4. Local GPU (Eevee stills/builds): ledger `gpu_local` 2.62 min. | measured |
| Rendered video frames | 642, once | measured |
| Discarded frames | 0 | measured |
| Re-rendered frames | 0. 642 re-registered by fingerprint reuse. | measured |
| Cache hit/miss | Frame reuse: 642/642 hits in 1 reuse run. Scene cache: "scene up to date — skipped" in the render run. Character cache: hits not recorded. | partial |
| Peak storage | 1.6 GB pilot project; 125 MB brief | measured (end state, not peak) |
| Failed or interrupted jobs | First chunk poll timeout (recovered); G4 unavailable (fell back to L4); 2 `plan` errors (compiler gaps); 1 `camera.compare` error (camera name); 1 `render.cancel` error (argument); 1 harness-denied call | measured |
| AI token usage | §6 | measured |

## 9. Instrumentation recommendations (for missing measurements)

1. Log every registry call (tool, args hash, seconds, status, build) to `studio/log.jsonl`.
2. Record `colab usage` before and after each remote job into the ledger (CU, rate, GPU type).
3. Record per-chunk GPU type and s/frame in the chunk provenance.
4. Time the QC levels and the validator subprocesses separately in the report metrics.
5. Record character-cache hits and misses in the `characters` stage.
6. Sample peak disk use per stage (`du` of build/ before and after).
