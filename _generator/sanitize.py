"""Shared sanitizer: scratchpad paths -> <scratchpad>, home -> ~, username -> <user>. Also usable as a final pass:
python sanitize.py <package_dir> rewrites text files outside _generator/ (only those not listed in copy_manifest.json,
whose copies are produced already-sanitized by copy_project_evidence.py)."""
import re, sys, json
from pathlib import Path
HOME = str(Path.home()); USER = Path.home().name
SCRATCH = re.compile(r"/tmp/claude-\d+/[^\s\"']*?/scratchpad")
def san(s: str) -> str:
    s = SCRATCH.sub("<scratchpad>", s)
    s = re.sub(r"/tmp/claude-\d+/[^\s\"']*", "<scratchpad>", s)
    return s.replace(HOME, "~").replace(USER, "<user>")
if __name__ == "__main__":
    pkg = Path(sys.argv[1]); copied = set()
    cm = pkg / "copy_manifest.json"
    if cm.exists(): copied = {r["dest"] for r in json.loads(cm.read_text())}
    n = 0
    for f in pkg.rglob("*"):
        rel = str(f.relative_to(pkg))
        if not f.is_file() or rel.startswith("_generator") or rel in copied or f.suffix not in (".json", ".md", ".txt", ".log", ".diff", ".yaml", ".ass"): continue
        t = f.read_text(errors="replace"); u = san(t)
        if u != t: f.write_text(u); n += 1; print("sanitized", rel)
    print(n, "files")
