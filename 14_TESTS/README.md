# 14 — Tests and regression evidence

| File | Content |
|---|---|
| `unittest_all_verbose.txt` | Full unittest run, 110 tests, **OK** in 22.5 s, run 2026-11-28 11:36 WIB on the working tree |
| `run_context.txt` | Run time, HEAD commit (55d5932; the working tree is uncommitted) |
| `doctor.json` | `python -m studio doctor`: environment + registry check |
| `styles_list.txt`, `tools_list.txt` | CLI listings |
| `stickman_not_supported.json` | Reserved style returns NOT_SUPPORTED |

## Test inventory

| Module | Tests | Origin |
|---|---|---|
| tests.test_phase42 | 34 | Phase 4.2 baseline |
| tests.test_phase41 | 20 | Phase 4.1 baseline |
| tests.test_phase4 | 16 | Phase 4 baseline |
| tests.test_dialogue | 11 | baseline |
| tests.test_qa_render | 6 | baseline |
| tests.test_phase42_b | 2 | baseline |
| **tests.test_studio** | **21** | **new** (registry, results, styles/capabilities, compile, validate, determinism) |

## Regression evidence and its limits

- **Baseline unit tests all pass** after the engine changes: 89 tests that existed at 55d5932.
- **Not run for this package:**
  - the Phase benchmark stories (`stories/*`), by instruction ("do not rerender previous benchmark stories");
  - the legacy CLI `python make.py stories/<x>` end to end.

  Engine changes that could affect those stories:

  | Change | Possible effect on the benchmark stories |
  |---|---|
  | Rim light only on inked edges | Every character |
  | Rain fade near the camera | Rain scenes |
  | Bob hair | None used it |
  | Prop seed made deterministic | Prop scatter differs from earlier builds |
  | Build id no longer includes git commit | — |
  | `remote.py` exec handling | — |

  Visual regression on the old stories is therefore **NOT_TESTED**. Their build ids will change, because the
  source hash changed.
- **No studio test runs Blender.** Scene-level behaviour is covered only by the pilot and the brief.
- **No test covers** `camera.compare`, `cache.reuse_frames`, `render.*` or repair tools (they need Blender/Colab).
  Only 5 tools are unit-tested by name (04_TOOL_REGISTRY.json `unit_tested_by_name`).
