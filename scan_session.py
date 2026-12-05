# -*- coding: utf-8 -*-
import json, collections, sys
p = r"C:\Users\yahzs\Downloads\dsh-session-session-b15435ff-46eb-4a35-a263-809c47b92074\session.v4.jsonl"
cnt = collections.Counter()
first = {}
n = 0
with open(p, "r", encoding="utf-8") as f:
    for line in f:
        n += 1
        try:
            o = json.loads(line)
        except Exception:
            cnt["<bad>"] += 1
            continue
        t = o.get("type", "?")
        cnt[t] += 1
        if t not in first:
            first[t] = line[:1500]
print("lines:", n)
for t, c in cnt.most_common():
    print(f"{c:8d}  {t}")
print("\n=== examples of message-like types ===")
for t in ["user/message", "assistant/message", "user", "assistant", "message", "tool/call", "tool/result", "tool", "prompt"]:
    if t in first:
        print(f"\n--- {t} ---\n{first[t]}")
