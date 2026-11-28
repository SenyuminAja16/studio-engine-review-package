# 15 — Provenance

| File | Content |
|---|---|
| `manifest.json` | Build manifest of the final pilot build P4-ac73423d85: input hashes (source, story, timeline, characters, assets, plan, tools), Blender version, scene.blend sha256, outputs |
| `frame_chunks/*_colab_77116.json` | 6 chunk records written by the Colab render (frames 1–642) under build **P4-209fd24445**: settings, per-frame output sha256, events |
| `frame_chunks/0001-0642_*_reuse_89771.json` | Reuse record re-registering all 642 frames under **P4-ac73423d85** after per-frame fingerprint equality (`lokasi: reuse:colab:utama`, `sumber_build_id`) |
| `provenance_1_642.json` | Provenance check of frames 1–642 against the current build |
| `fingerprints/P4-*.json` | Per-frame scene fingerprints of all 8 pilot builds (compare any two to see which frames a change affected) |
| `video_checksum.json` | MP4 checksums: the first assembly (P4-209fd24445, sha `2d0287…`) and the final one (P4-ac73423d85, sha `ed0ef1…`). Same byte size. The first file was overwritten by the second assembly, so the two cannot be compared byte by byte. |
| `project_status_at_package_time.json` | `project.status` now: `scene_current: false` (see below) |
| `../checksums.sha256` | sha256 of every file in this package |

**Final video:** `projects/pilot_spare_cup/output/pilot_spare_cup.mp4`, also a release asset at https://github.com/SenyuminAja16/studio-engine-review-package/releases/tag/v1

| Property | Value |
|---|---|
| sha256 | `ed0ef1688d4884c9660b30c6f75cb424171af4c27e348df62b96de688dd8cec7` |
| size | 106,981,359 bytes |
| MP4 tag | `comment=build_id=P4-ac73423d85 frames=P4-ac73423d85` |

**Points the reviewer should know:**

1. **`git_commit` in the manifest is 55d5932, but the code that produced the build is the uncommitted working
   tree.** The `source_hash` (33ed4af9…) identifies the code. The git commit is recorded for information only and
   is not part of the build id, by design (test `Determinism.test_build_id_ignores_git_commit`). The code is now
   committed as `df93850931f4eb616d86cf19076056da66327bf4`. That commit equals the build's source except `engine/colab/remote.py`, which was changed
   after delivery (point 2). Use 02_SOURCE_INDEX/working_tree_manifest.json to compare per file.
2. **The pilot is now "stale".** `engine/colab/remote.py` was changed after delivery (the exec-hang fix). That file
   is in SOURCE_GLOBS, so the current source hash differs and `project.status` reports "inputs changed since the
   last scene build". The pixels are unaffected (transport code), but the build id says otherwise (01 §8).
3. **Frame reuse is proven per frame, not assumed.** The reuse record lists each frame's output sha256 and refers
   to the source build. The fingerprint files show that the scene state at each frame was identical between
   P4-209fd24445 and P4-ac73423d85, whose only input difference was the `story.yaml` header line (10 §5).
4. **What is not recorded:**
   - the Colab compute units per chunk;
   - the GPU model per chunk, which is only in the console log ("Hardware: L4");
   - the exact `colab` CLI version (0.7.4, seen in a log line).
