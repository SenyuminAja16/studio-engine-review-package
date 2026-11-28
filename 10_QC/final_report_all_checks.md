# Final pilot QC report: every finding (build P4-ac73423d85)

Generated from `10_QC/pilot_spare_cup/report_P4-ac73423d85.json`. `kind`: automatic / heuristic / perceptual.

| check | status | severity | kind | shots | frames | message |
|---|---|---|---|---|---|---|
| action_partial | PASS | INFO | automatic |  |  | actions[0] pick: partial support -- from a table anchor '<prop>.meja' or [x,y,z]; must be within arm reach (warning otherwise) |
| action_partial | PASS | INFO | automatic |  |  | actions[4] give: partial support -- handover between two characters; close handovers can overlap sprites (known limitation) |
| action_partial | PASS | INFO | automatic |  |  | actions[5] drink: partial support -- cup/glass to mouth; default object glass |
| factual_sources | NOT_APPLICABLE | INFO | automatic |  |  | fiction: no source record required |
| voice_locale | PASS | INFO | automatic |  |  | voices ['en-US-AndrewNeural', 'en-US-BrianNeural', 'en-US-EmmaNeural'] vs project locale en-US |
| duration_estimate | PASS | INFO | heuristic |  |  | ~24s from 55 words (target 20-60s); measured after TTS |
| engine_plan | PASS | INFO | automatic |  |  | engine plan OK: 8 shots, 642 frames |
| collision:held_prop_world | FAIL | MAJOR | automatic | 002 | 170 | kopi_sam_0: 1 frame(s) inside world geometry |
| collision:handover | PASS | INFO | automatic | 004 | 390 | handover kopi_sam_0 f390: ok (clearance 0.5416 m) |
| grip:lapisan:lapisan+lapisan_belakang | WARN | MINOR | automatic | 002 | 169,171,173 | lapisan:lapisan+lapisan_belakang: WARN (3 violation(s) / 184 samples) |
| grip:melayang:melayang | PASS | INFO | heuristic |  |  | melayang:melayang: PASS (0 violation(s) / 166 samples) |
| grip:genggam:genggam_meleset+telapak_genggam_tersembunyi | PASS | INFO | heuristic |  |  | genggam:genggam_meleset+telapak_genggam_tersembunyi: PASS (0 violation(s) / 166 samples) |
| grip:lapisan:lengan_tersembunyi_saat_memegang | PASS | INFO | heuristic |  |  | lapisan:lengan_tersembunyi_saat_memegang: PASS (0 violation(s) / 184 samples) |
| grip:sutil:sutil_di_luar_wajan | NOT_APPLICABLE | INFO | automatic |  |  | sutil:sutil_di_luar_wajan: NOT_APPLICABLE -- tidak ada sampel yang relevan di rentang frame ini |
| grip:orientasi_genggam:kopi_sam_0 | NOT_TESTED | INFO | automatic |  |  | orientasi_genggam:kopi_sam_0: NOT_TESTED -- butuh semua frame (langkah 1) |
| seating:dudukan:pantat_tidak_di_dudukan+dingklik_memotong_tokoh | NOT_APPLICABLE | INFO | automatic |  |  | dudukan:pantat_tidak_di_dudukan+dingklik_memotong_tokoh: NOT_APPLICABLE -- tidak ada sampel yang relevan di rentang frame ini |
| body_intersection:tembus:tembus_tubuh | PASS | INFO | automatic |  |  | tembus:tembus_tubuh: PASS (0 violation(s) / 2 samples) |
| contact:pandang:pandang_ke_kamera_saat_masak | NOT_APPLICABLE | INFO | heuristic |  |  | pandang:pandang_ke_kamera_saat_masak: NOT_APPLICABLE -- tidak ada sampel yang relevan di rentang frame ini |
| contact:rencana_mulut:dialog_tanpa_gerak_mulut | PASS | INFO | automatic |  |  | rencana_mulut:dialog_tanpa_gerak_mulut: PASS (0 violation(s) / 3 samples) |
| occlusion:wajah:wajah_terhalang | PASS | INFO | heuristic |  |  | wajah:wajah_terhalang: PASS (0 violation(s) / 46 samples) |
| occlusion:efek_wajah:efek_menutupi_wajah | PASS | INFO | heuristic |  |  | efek_wajah:efek_menutupi_wajah: PASS (0 violation(s) / 64 samples) |
| occlusion:wajah_subjek | PASS | INFO | automatic |  |  | face-shot subject facing/visibility: PASS |
| framing:komposisi_pita | WARN | MINOR | heuristic | 001,008 |  | komposisi_pita: WARN |
| framing:wajah_subjek | PASS | INFO | heuristic |  |  | wajah_subjek: PASS |
| framing:aksi_dalam_shot | PASS | INFO | heuristic |  |  | aksi_dalam_shot: PASS |
| framing:suapan_dalam_shot | NOT_APPLICABLE | INFO | heuristic |  |  | suapan_dalam_shot: NOT_APPLICABLE |
| continuity | PASS | INFO | heuristic |  |  | no line crossings or large prop jumps detected |
| foot_sliding | PASS | INFO | heuristic |  |  | sam: ok |
| foot_sliding | PASS | INFO | heuristic |  |  | priya: ok |
| blink:rencana_mulut:dialog_tanpa_gerak_mulut | PASS | INFO | automatic |  |  | rencana_mulut:dialog_tanpa_gerak_mulut: PASS (0 violation(s) / 3 samples) |
| blink:kedip:emosi_tanpa_kedip | PASS | INFO | automatic |  |  | kedip:emosi_tanpa_kedip: PASS (0 violation(s) / 2 samples) |
| frames:frame_lengkap | PASS | INFO | automatic |  |  | frame_lengkap: PASS |
| frames:frame_kembar | PASS | INFO | automatic |  |  | frame_kembar: PASS |
| flicker | PASS | INFO | heuristic |  |  | temporal flicker (video): PASS (max 0.37) |
| black_crush:black_crush | WARN | MINOR | automatic | 007 | 599 | black_crush: WARN |
| highlights:highlight_clipping | PASS | INFO | automatic | 007 | 594 | highlight_clipping: PASS |
| alpha_outline:artefak_alpha_outline | PASS | INFO | heuristic |  |  | artefak_alpha_outline: PASS |
| provenance:inputs_current | PASS | INFO | automatic |  |  | current inputs (story, timeline, plan, engine source, assets) still hash to the rendered build |
| provenance:frame_lengkap | PASS | INFO | automatic |  |  | frame_lengkap: PASS |
| provenance:metadata_potongan | PASS | INFO | automatic |  |  | metadata_potongan: PASS |
| provenance:checksum_keluaran | PASS | INFO | automatic |  |  | checksum_keluaran: PASS |
| provenance:build_id_sama | PASS | INFO | automatic |  |  | build_id_sama: PASS |
| provenance:checksum_adegan_sama | PASS | INFO | automatic |  |  | checksum_adegan_sama: PASS |
| provenance:source_hash_sama | PASS | INFO | automatic |  |  | source_hash_sama: PASS |
| provenance:setelan_render_seragam | PASS | INFO | automatic |  |  | setelan_render_seragam: PASS |
| provenance:config_hash_sama | PASS | INFO | automatic |  |  | config_hash_sama: PASS |
| provenance:identitas_potongan_lengkap | PASS | INFO | automatic |  |  | identitas_potongan_lengkap: PASS |
| audio:durasi_av | PASS | INFO | automatic |  |  | durasi_av: PASS |
| lip_sync:sinkron_dialog_timestamp | PASS | INFO | automatic |  |  | sinkron_dialog_timestamp: PASS |
| lip_sync:lip_sync_perseptual | NOT_TESTED | INFO | perceptual |  |  | lip_sync_perseptual: NOT_TESTED -- kecocokan bentuk mulut dengan bunyi memerlukan penilaian manusia; tidak disimpulkan dari uji timestamp |
| assets:font | PASS | INFO | automatic |  |  | subtitle font Poppins (OFL) |
| assets | PASS | INFO | automatic |  |  | 11 external assets with license records; procedural assets are project-original |

tools_run: story.validate, qc.collision, qc.grip, qc.seating, qc.body_intersection, qc.contact, qc.occlusion, qc.framing, qc.continuity, qc.foot_sliding, qc.blink, qc.frames, qc.flicker, qc.black_crush, qc.highlights, qc.alpha_outline, qc.provenance, qc.audio, qc.lip_sync, qc.assets