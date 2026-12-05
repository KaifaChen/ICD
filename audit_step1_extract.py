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
r"""第一步：机械提取论文中全部可核对对象。"""
import re, json, os
p = _PAPER
t = open(p, encoding='utf-8').read()
lines = t.split('\n')

# 1) 带编号公式
tags = []
for i, l in enumerate(lines):
    m = re.search(r'\\tag\{([^}]+)\}', l)
    if m:
        # 向上找公式内容
        content = l.replace(m.group(0), '').strip()
        if not content:
            for j in range(i-1, max(0, i-4), -1):
                if lines[j].strip() and not lines[j].strip().startswith('$$'):
                    content = lines[j].strip(); break
        tags.append((m.group(1), content[:70]))
print('编号公式数:', len(tags))
for tag, c in tags:
    print(f'  ({tag})  {c}')

# 2) 定理陈述
theorems = []
for i, l in enumerate(lines):
    m = re.match(r'^(定理|定义|推论|假设)\s*([0-9A-Za-z.]+)', l.strip())
    if m:
        theorems.append((m.group(1), m.group(2), l.strip()[:80]))
print()
print('定理/定义/推论/假设数:', len(theorems))
for kind, num, txt in theorems:
    print(f'  {kind} {num}: {txt[:70]}')

# 3) 数值声称
claims = []
patterns = [
    r'零反例', r'未发现反例', r'机器精度', r'残差[^。]{0,30}', r'偏差[^。]{0,30}',
    r'量级[^。]{0,20}', r'6/6', r'6 个', r'13000', r'1400', r'10\^\{?-\d+',
]
for i, l in enumerate(lines):
    for pat in patterns:
        if re.search(pat, l):
            claims.append((i+1, l.strip()[:100]))
            break
print()
print('数值声称行数:', len(claims))
for ln, txt in claims[:40]:
    print(f'  L{ln}: {txt}')
