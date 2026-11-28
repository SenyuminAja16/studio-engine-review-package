"""Extract a sanitized log of studio CLI invocations from the Claude Code session transcript.
Only `python -m studio ...` commands and the first lines of their results are kept; home paths -> ~ ;
no conversation text, credentials or tokens. Usage: python extract_session_log.py <transcript.jsonl> <out_dir>"""
import json, re, sys, collections
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
HOME = str(Path.home())
from sanitize import san
calls, results = {}, {}
seen_msg = set(); usage = collections.Counter(); tool_use = collections.Counter(); first = last = None
for line in src.open():
    try: d = json.loads(line)
    except Exception: continue
    ts = d.get("timestamp"); first = first or ts; last = ts or last
    m = d.get("message") if isinstance(d.get("message"), dict) else {}
    if d.get("type") == "assistant" and m.get("id") not in seen_msg:     # one API response may span several entries
        seen_msg.add(m.get("id"))
        for k, v in (m.get("usage") or {}).items():
            if isinstance(v, int): usage[k] += v
    for c in m.get("content") or []:
        if not isinstance(c, dict): continue
        if c.get("type") == "tool_use":
            tool_use[c["name"]] += 1
            if c["name"] == "Bash" and "-m studio" in c["input"].get("command", ""):
                calls[c["id"]] = (ts, c["input"]["command"])
        elif c.get("type") == "tool_result" and c.get("tool_use_id") in calls:
            body = c.get("content")
            if isinstance(body, list): body = "\n".join(x.get("text", "") for x in body if isinstance(x, dict))
            results[c["tool_use_id"]] = (str(body or ""), bool(c.get("is_error")), ts)
HDR = re.compile(r"\[(OK|ERROR|NOT_SUPPORTED|BLOCKED_BUDGET|SKIPPED)/([A-Z_]+)\]\s+([a-z_]+\.[a-z_]+)")
rows, per_tool = [], collections.defaultdict(lambda: collections.Counter())
for cid, (ts, cmd) in calls.items():
    body, err, rts = results.get(cid, ("<no result captured>", True, None))
    ts = ts or rts                     # assistant entries rebuilt after compaction can lack a timestamp; use the result's
    heads = HDR.findall(body)
    if "denied" in body[:300].lower(): heads = [("DENIED_BY_HARNESS", "-", "?")]
    for ex, qc, tid in heads:
        per_tool[tid][ex] += 1; per_tool[tid]["qc_" + qc] += 1
    for m in re.finditer(r"-m studio (?!\.)(\w+)(?: (\w[\w.]*))?", cmd):
        pass
    rows.append({"timestamp": ts, "command": san(cmd)[:1500],
                 "result_headers": [f"[{a}/{b}] {c}" for a, b, c in heads],
                 "result_excerpt": san(body)[:600], "harness_error": err})
rows.sort(key=lambda r: r["timestamp"] or "")
(out / "studio_cli_invocations.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
stats = {t: dict(c) for t, c in sorted(per_tool.items())}
(out / "tool_invocation_stats.json").write_text(json.dumps(stats, indent=1))
(out / "session_summary.json").write_text(json.dumps({
    "transcript": "Claude Code session 389c857e (single session incl. two context compactions)",
    "first_event_utc": first, "last_event_utc": last, "agent_tool_calls_by_type": dict(tool_use),
    "token_usage_sum": dict(usage), "studio_cli_bash_calls": len(rows),
    "note": "token usage = sum of per-response usage fields, de-duplicated by message id; includes the review-package work (split by phase in 12_PERFORMANCE/agent_token_usage_by_phase.txt)"}, indent=1))
print(len(rows), "studio CLI calls;", len(stats), "distinct tools with parsed results")
