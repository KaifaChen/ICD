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
r"""清理附录标题中的"（详细重写）"行。"""
p = _PAPER
t = open(p, encoding='utf-8').read()
for x in ['F', 'G', 'H', 'E', 'D']:
    t = t.replace(f'# 附录 {x}（详细重写）\n\n', '')
    t = t.replace(f'# 附录 {x}（详细重写）\n', '')
open(p, 'w', encoding='utf-8').write(t)
import re
print('剩余（详细重写）:', t.count('（详细重写）'))
print([l for l in t.split('\n') if l.startswith('# 附录')])
