"""Skill inventory from .claude/skills/*/SKILL.md + evidence of use from the session transcript."""
import json, re, sys, os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
from studio.registry import skills as S, tools as T
T.load_all()
PKG = Path(__file__).resolve().parents[1]
transcript = Path(sys.argv[1])
skill_calls, agent_calls, skill_reads = [], [], []
for line in transcript.open():
    d = json.loads(line); m = d.get("message") if isinstance(d.get("message"), dict) else {}
    for c in m.get("content") or []:
        if isinstance(c, dict) and c.get("type") == "tool_use":
            if c["name"] == "Skill": skill_calls.append(c["input"])
            if c["name"] == "Agent": agent_calls.append(c["input"].get("subagent_type"))
            if c["name"] == "Read" and "/.claude/skills/" in c["input"].get("file_path", ""): skill_reads.append(c["input"]["file_path"])
rows = []
for f in sorted((ROOT / ".claude/skills").glob("*/SKILL.md")):
    txt = f.read_text(); fm = re.search(r"^---\n(.*?)\n---", txt, re.S)
    meta = dict(re.findall(r"^(\w[\w-]*):\s*(.+)$", fm.group(1), re.M)) if fm else {}
    refs = sorted(set(re.findall(r"`?([a-z]+\.[a-z_]+)`?", txt)) & set(T.REGISTRY))
    covers = re.search(r"Covers:\s*(.+)", txt)
    sid = f.parent.name
    rows.append({"skill_id": sid, "path": str(f.relative_to(ROOT)), "description": meta.get("description", "").strip('"'),
                 "covers": covers.group(1).strip() if covers else None, "lines": txt.count("\n"), "words": len(txt.split()),
                 "related_tools": refs, "applicable_styles": ["hybrid_cartoon"] if "hybrid_cartoon" in txt else ["*"],
                 "created_mtime": __import__("datetime").datetime.fromtimestamp(f.stat().st_mtime).isoformat(timespec="minutes"),
                 "invoked_via_Skill_tool_in_session": sum(1 for s in skill_calls if s.get("skill") == sid),
                 "read_as_file_in_session": sum(1 for p in skill_reads if f"/skills/{sid}/" in p)})
agents = [{"agent": a.stem, "path": str(a.relative_to(ROOT)), "words": len(a.read_text().split()),
           "invoked_in_session": agent_calls.count(a.stem)} for a in sorted((ROOT / ".claude/agents").glob("*.md"))]
inv = {"skills": rows, "agents": agents,
       "evidence_note": "Skill/Agent usage counted from tool_use records in the session transcript. The skills and agents were "
                        "written during development; the pilot was operated directly through the studio CLI by the developing agent.",
       "skill_tool_calls_total": len(skill_calls), "agent_tool_calls_total": len(agent_calls)}
(PKG / "03_SKILLS/03_SKILL_INVENTORY.json").write_text(json.dumps(inv, indent=1))
print(len(rows), "skills;", "Skill calls:", len(skill_calls), "| Agent calls:", len(agent_calls), "| skill file reads:", len(skill_reads))
for r in rows: print(f"  {r['skill_id']:26s} {r['words']:5d} words  tools={len(r['related_tools']):2d}  mtime={r['created_mtime']}")
