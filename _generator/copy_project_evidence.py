"""Copy project configuration, build records, QC, snapshots, ledgers and logs into the package (originals untouched).
Text files: home path -> ~ (sanitized). Records sha256 of the original and of the copy."""
import hashlib, json, shutil, sys, re, datetime as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from sanitize import san
ROOT = Path(__file__).resolve().parents[3]; PKG = Path(__file__).resolve().parents[1]
SCR = Path(sys.argv[1]); HOME = str(Path.home())
TEXT = {".json", ".yaml", ".yml", ".md", ".txt", ".ass", ".log", ".py"}
rows = []
sha = lambda b: hashlib.sha256(b).hexdigest()
def cp(src, dst, note=""):
    src, dst = Path(src), PKG / dst
    if not src.exists():
        rows.append({"dest": str(dst.relative_to(PKG)), "source": san(str(src)), "status": "MISSING", "note": note}); return
    dst.parent.mkdir(parents=True, exist_ok=True); raw = src.read_bytes()
    out = san(raw.decode(errors="replace")).encode() if src.suffix in TEXT else raw
    assert len(out) < 800_000 or src.suffix not in (".json",), f"split needed: {src}"
    dst.write_bytes(out)
    rows.append({"dest": str(dst.relative_to(PKG)), "source": san(str(src)), "sha256_original": sha(raw),
                 "sha256_copy": sha(out), "sanitized": out != raw, "bytes": len(out), "note": note})
safe = lambda s: re.sub(r"[:]", "_", s)
for proj, base in (("pilot_spare_cup", "07_PILOT_PROJECT"), ("brief_the_umbrella", "13_GENERALIZATION/brief_the_umbrella")):
    P = ROOT / "projects" / proj
    for f in ("project.yaml", "production.yaml", "production.unsupported_request.yaml", "story.yaml"):
        if (P / f).exists(): cp(P / f, f"{base}/config/{f}")
    for f in ("plan.json", "kamera.json", "interaksi.json", "grade_auto.json", "manifest.json", "captions.ass", "audio/timeline.json",
              "studio_validasi.json", "validasi_kamera.json", "studio_qa_render.json", "studio_flicker.json"):
        if (P / "build" / f).exists(): cp(P / "build" / f, f"{base}/build_records/{f.replace('/', '_')}")
    for f in sorted((P / "studio/qc").glob("*")): cp(f, f"{'10_QC' if proj.startswith('pilot') else base + '/qc'}/{proj}/{f.name}")
    for d in sorted((P / "studio/snapshots").glob("*")):
        for f in sorted(d.glob("*")): cp(f, f"{'11_REPAIR' if proj.startswith('pilot') else base}/snapshots/{safe(d.name)}/{f.name}",
                                         "pre-edit snapshot taken by the edit tool (state BEFORE the named change)")
    cp(P / "studio/ledger.json", f"12_PERFORMANCE/ledger_{proj}.json"); cp(P / "studio/pipeline.json", f"12_PERFORMANCE/pipeline_runs_{proj}.json")
P = ROOT / "projects/pilot_spare_cup"
for f in ("manifest.json", "provenance_1_642.json", "video_checksum.json"): cp(P / "build" / f, f"15_PROVENANCE/{f}")
for f in sorted((P / "build/frames_penuh/chunks").glob("*.json")): cp(f, f"15_PROVENANCE/frame_chunks/{f.name}")
for f in sorted((P / "build/fingerprints").glob("*.json")): cp(f, f"15_PROVENANCE/fingerprints/{f.name}")
cp(SCR / "render_pilot.log", "12_PERFORMANCE/render_pilot_console.log", "console output of `python -m studio render pilot_spare_cup` (first, BLOCKER-stopped run)")
cp(ROOT / "cache/throughput.json", "12_PERFORMANCE/throughput.json", "measured s/frame per backend used by render.estimate")
for f in ("CLAUDE.md",): cp(ROOT / f, f"03_SKILLS/claude_md/{f}")
for f in sorted((ROOT / ".claude/skills").glob("*/SKILL.md")): cp(f, f"03_SKILLS/skills/{f.parent.name}/SKILL.md")
for f in sorted((ROOT / ".claude/agents").glob("*.md")): cp(f, f"03_SKILLS/agents/{f.name}")
for f in sorted((ROOT / "styles").rglob("*")):
    if f.is_file(): cp(f, f"05_STYLES/style_packs/{f.relative_to(ROOT / 'styles')}")
cp(ROOT / "assets/catalog/assets.yaml", "06_ASSETS/assets.yaml")
for f in ("LISENSI_ASET.md", "aset.json"): cp(ROOT / "assets/external" / f, f"06_ASSETS/external/{f}")
# colab exec hang analysis (derived numbers only; the raw colab.log contains request headers and is NOT copied)
L = Path.home() / ".config/colab-cli/colab.log"; ts = lambda l: D.datetime.strptime(l[:23], "%Y-%m-%d %H:%M:%S,%f")
conn = []; cur = None
for line in L.open(errors="replace"):
    if not line[:4].isdigit(): continue
    if "Connecting kernel client to" in line: cur = {"start": ts(line), "conn": None, "end": None}; conn.append(cur)
    elif cur:
        if "Websocket connected" in line and not cur["conn"]: cur["conn"] = ts(line)
        elif "Stopping the kernel client" in line and not cur["end"]: cur["end"] = ts(line)
def agg(sel):
    rs = [r for r in conn if r["conn"] and sel((r["conn"] - r["start"]).total_seconds())]
    hung = [r for r in rs if r["end"] is None or (r["end"] - r["start"]).total_seconds() > 200]
    return {"connections": len(rs), "no_stop_within_200s": len(hung)}
(PKG / "12_PERFORMANCE/colab_exec_hang_analysis.json").write_text(json.dumps({
    "source": "~/.config/colab-cli/colab.log (not included: contains request headers); derived counts only",
    "log_span": [str(conn[0]["start"]), str(conn[-1]["start"])], "total_kernel_connections": len(conn),
    "handshake_le_10s": agg(lambda s: s <= 10), "handshake_gt_10s": agg(lambda s: s > 10),
    "caveat": "'no_stop_within_200s' in the fast group also counts legitimately long commands (VM setup, old foreground renders); it is not a hang count",
    "slow_handshakes": [{"start": str(r["start"]), "handshake_s": round((r["conn"] - r["start"]).total_seconds(), 1),
                         "hung": r["end"] is None or (r["end"] - r["start"]).total_seconds() > 200}
                        for r in conn if r["conn"] and (r["conn"] - r["start"]).total_seconds() > 10]}, indent=1))
(PKG / "copy_manifest.json").write_text(json.dumps(rows, indent=1))
print(len(rows), "files;", sum(1 for r in rows if r.get("status") == "MISSING"), "missing")
for r in rows:
    if r.get("status") == "MISSING": print("  MISSING", r["dest"])
