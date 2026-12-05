# -*- coding: utf-8 -*-
import json, datetime

p = r"C:\Users\yahzs\Downloads\dsh-session-session-b15435ff-46eb-4a35-a263-809c47b92074\session.v4.jsonl"
out = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\session_transcript.txt"
MAX = 3000
lines = []
with open(p, "r", encoding="utf-8") as f:
    for line in f:
        try:
            o = json.loads(line)
        except Exception:
            continue
        t = o.get("type")
        if t not in ("user/message", "assistant/message", "compaction/summary", "system/message"):
            continue
        ts = o.get("time", 0) / 1000.0
        when = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
        seq = o.get("seq")
        d = o.get("data", {})
        if t == "user/message":
            content = d.get("content", [])
            texts = [c.get("text", "") for c in content if c.get("type") == "text"]
            txt = "\n".join(texts)
            if txt.strip():
                lines.append(f"\n===== [{when}] USER seq={seq} =====\n{txt[:MAX]}")
        elif t == "assistant/message":
            msg = d.get("message", {})
            content = msg.get("content", [])
            parts = []
            for c in content:
                if c.get("type") == "text" and c.get("text", "").strip():
                    parts.append(c["text"])
                elif c.get("type") == "tool-call":
                    nm = c.get("name", "")
                    args = c.get("arguments", "")
                    parts.append(f"[tool-call {nm}] {args[:300]}")
            txt = "\n".join(parts)
            if txt.strip():
                lines.append(f"\n===== [{when}] ASSISTANT seq={seq} =====\n{txt[:MAX]}")
        elif t == "compaction/summary":
            txt = d.get("summary", "") if isinstance(d, dict) else str(d)
            if txt:
                lines.append(f"\n===== [{when}] COMPACTION-SUMMARY =====\n{txt[:MAX]}")
        elif t == "system/message":
            txt = str(d)[:MAX]
            lines.append(f"\n===== [{when}] SYSTEM =====\n{txt}")
with open(out, "w", encoding="utf-8") as g:
    g.write("".join(lines))
print("wrote", out, "chars", sum(len(x) for x in lines), "blocks", len(lines))
