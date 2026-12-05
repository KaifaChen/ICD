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
r"""四问核对：对每条定理检查陈述、前提、推导、验证。"""
import re
p = _PAPER
t = open(p, encoding='utf-8').read()
lines = t.split('\n')

defs = []
for i, l in enumerate(lines):
    m = re.search(r'定理\s*([0-9]+\.[0-9]+)\s*[（。]', l)
    if m:
        defs.append((m.group(1), i))

keys = ['设', '若', '在', '给定', '条件']
print('%-8s %-6s %-6s %-6s %s' % ('定理', '前提', '推导', '验证', '陈述'))
for num, i in defs:
    stmt = ' '.join(lines[i:i+2])[:100]
    follow = '\n'.join(lines[i:i+25])
    has_premise = any(k in stmt for k in keys)
    has_proof = ('证明' in follow) or ('推导' in follow) or ('$$' in follow) or ('\\tag' in follow)
    has_verify = ('验证' in follow) or ('数值' in follow) or ('检验' in follow) or ('附录' in follow)
    print('%-8s %-6s %-6s %-6s %s' % (
        num,
        'YES' if has_premise else 'NO',
        'YES' if has_proof else 'NO',
        'YES' if has_verify else 'NO',
        stmt.replace('\n', ' ')[:58]))
