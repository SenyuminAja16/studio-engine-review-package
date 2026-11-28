"""Recover images that were opened (Read tool) during the session from the transcript, with timestamp + source path.
These are the actual artifacts as viewed at that time (earlier builds' contact sheets were later overwritten).
The viewer may have downscaled them. Usage: python recover_viewed_images.py <transcript.jsonl> <out_dir>"""
import json, base64, hashlib, sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
HOME = str(Path.home()); reads = {}; rows = []; last_ts = None
for line in src.open():
    d = json.loads(line); last_ts = d.get("timestamp") or last_ts
    m = d.get("message") if isinstance(d.get("message"), dict) else {}
    for c in m.get("content") or []:
        if not isinstance(c, dict): continue
        if c.get("type") == "tool_use" and c["name"] == "Read": reads[c["id"]] = c["input"]["file_path"]
        if c.get("type") == "tool_result" and c.get("tool_use_id") in reads and isinstance(c.get("content"), list):
            for x in c["content"]:
                if isinstance(x, dict) and x.get("type") == "image":
                    raw = base64.b64decode(x["source"]["data"]); ext = x["source"].get("media_type", "image/png").split("/")[-1]
                    sp = reads[c["tool_use_id"]]; ts = (last_ts or "unknown").replace(":", "")[:15]
                    name = f"{ts}_{Path(sp).stem}_{hashlib.sha256(raw).hexdigest()[:8]}.{ext}"
                    if any(r["file"] == name for r in rows): continue      # same image re-shown after a context compaction
                    (out / name).write_bytes(raw)
                    rows.append({"file": name, "viewed_at_utc": last_ts, "source_path": sp.replace(HOME, "~"),
                                 "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)})
(out / "index.json").write_text(json.dumps(rows, indent=1))
print(len(rows), "images recovered")
