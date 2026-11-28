"""Build 04_TOOL_REGISTRY.json from the live registry + actual execution evidence (no execution here).
Status classes (rules, applied in order):
  NOT_SUPPORTED          registry status 'unsupported'
  PLACEHOLDER            registry status 'deferred' (fn=None: can only return NOT_SUPPORTED)
  EXPERIMENTAL           implemented, but listed in MANUAL with a reason (heuristic output or never run end to end)
  WRAPPER_EXISTING       implemented; the function body delegates to the legacy engine / Phase validator scripts
  FULLY_IMPLEMENTED      implemented natively in studio/ (does not mean tested: see executed_* and unit_tested)
PARTIALLY_IMPLEMENTED is assigned only through MANUAL (with reason)."""
import inspect, json, re, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
from studio.registry import tools as T
T.load_all()
PKG = Path(__file__).resolve().parents[1]
cli = json.loads((PKG / "09_WORKFLOW_LOGS/tool_invocation_stats.json").read_text())
INTERNAL = collections.Counter()
for p in ("pilot_spare_cup", "brief_the_umbrella"):
    for f in (ROOT / f"projects/{p}/studio/qc").glob("report_*.json"):
        for t in json.loads(f.read_text()).get("metrics", {}).get("tools_run", []): INTERNAL[t] += 1
    for e in json.loads((ROOT / f"projects/{p}/studio/ledger.json").read_text())["entries"]:
        INTERNAL[{"pipeline.scene": "pipeline.run", "qc:validasi_interaksi.py": "qc.grip"}.get(e["tool"], e["tool"])] += 1
tests = (ROOT / "tests/test_studio.py").read_text()
MANUAL = {
    "camera.suggest": ("EXPERIMENTAL", "heuristic shot list from beats; never used for the pilot shot list"),
    "repair.rerender_affected": ("EXPERIMENTAL", "never executed end to end; its parts (scene rebuild, cache.reuse_frames, render) were run separately"),
    "repair.suggest": ("PARTIALLY_IMPLEMENTED", "static recipe table keyed by check id; no ranking or cost estimate"),
    "camera.compare": ("FULLY_IMPLEMENTED", "rebuilds the scene per candidate (cost 1-3 min each)"),
    "qc.lip_sync": ("PARTIALLY_IMPLEMENTED", "timing/onset alignment only; perceptual lip-sync always NOT_TESTED"),
    "qc.framing": ("PARTIALLY_IMPLEMENTED", "vertical composition bands only; no horizontal/head-room-at-edge check (removed after false positives)"),
    "qc.continuity": ("PARTIALLY_IMPLEMENTED", "180-degree line between a shot's two named subjects + held-prop jumps; no eyeline/costume/lighting continuity"),
    "qc.foot_sliding": ("PARTIALLY_IMPLEMENTED", "plan-level heuristic (translation without walk cycle), not measured on rendered feet"),
}
WRAP = re.compile(r"\bL\.|_interaction_tool|_interaction_collision|_qa_tool|_qa_render|_camera_validator|_render_frames|_validator_interaction|_blender_script|qa_render|qa_kedip|cek_sebidang|validasi_kamera|make\.|legacy")
out = []
for tid, t in sorted(T.REGISTRY.items()):
    fn = getattr(t, "fn", None)
    path = line = None; src = ""
    if fn:
        try:
            path = str(Path(inspect.getsourcefile(fn)).resolve().relative_to(ROOT)); line = inspect.getsourcelines(fn)[1]
            src = inspect.getsource(fn)
        except Exception: pass
    st = t.status
    if st == "unsupported": cls, why = "NOT_SUPPORTED", "registered as unsupported"
    elif st == "deferred": cls, why = "PLACEHOLDER", "registered as deferred (no implementation)"
    elif tid in MANUAL: cls, why = MANUAL[tid]
    elif WRAP.search(src): cls, why = "WRAPPER_EXISTING", "delegates to legacy engine / Phase scripts"
    else: cls, why = "FULLY_IMPLEMENTED", "native studio implementation"
    c = cli.get(tid, {})
    meta = {k: getattr(t, k, None) for k in ("purpose", "cost", "mutates", "styles", "dependencies", "artifacts", "example", "limits")}
    out.append({"id": tid, "group": tid.split(".")[0], "registry_status": st, "review_status": cls, "review_status_reason": why,
                "implementation": f"{path}:{line}" if path else None,
                "inputs": {k: {kk: (list(vv) if isinstance(vv, tuple) else vv) for kk, vv in vars(p).items() if vv not in (None, "")}
                           for k, p in (getattr(t, "inputs", {}) or {}).items()},
                "output": "ToolResult JSON (tool_id, status, qc_status, findings, artifacts, metrics, resource_usage, ...)",
                **meta,
                "error_handling": "registry.run(): argument validation -> ERROR; exception -> ERROR with message; placeholders -> NOT_SUPPORTED",
                "unit_tested_by_name": f'"{tid}"' in tests,
                "executed_direct_cli": {k: v for k, v in c.items() if not k.startswith("qc_")},
                "executed_internal_count": INTERNAL.get(tid, 0)})
(PKG / "04_TOOLS/04_TOOL_REGISTRY.json").write_text(json.dumps(out, indent=1, default=str))
cnt = collections.Counter(r["review_status"] for r in out)
used = sum(1 for r in out if r["executed_direct_cli"] or r["executed_internal_count"])
print(dict(cnt), "| executed at least once:", used, "of", len(out))
