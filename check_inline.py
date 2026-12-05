# -*- coding: utf-8 -*-
# --- 路径解析（可移植）---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_PAPER_NAME = '信息约束动力学初探_论文_v6.0.md'
def _locate():
    for _d in (_os.getcwd(), _HERE, _os.path.dirname(_HERE), _os.path.dirname(_os.path.dirname(_HERE))):
        _p = _os.path.join(_d, _PAPER_NAME)
        if _os.path.exists(_p):
            return _p
    return _os.path.join(_os.path.dirname(_HERE), _PAPER_NAME)
_PAPER = _locate()
_BASE = _os.path.dirname(_PAPER)
# --- 路径解析结束 ---
p = _PAPER
lines = open(p, encoding="utf-8").read().split("\n")
inblock = False
bad = []
for i, l in enumerate(lines):
    if l.strip() == "$$":
        inblock = not inblock
        continue
    if inblock:
        continue
    if l.count("$") % 2 != 0:
        bad.append((i + 1, l[:90]))
print("行内 $ 不配平行数:", len(bad))
for b in bad[:10]:
    print(" ", b[0], ":", repr(b[1]))
print("总字符:", len("\n".join(lines)))
