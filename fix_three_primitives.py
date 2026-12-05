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
r"""修正所有"三个原语"为"两个原语（H、F）与一个刻度 T）"""
import os
base = _BASE
files = ['信息约束动力学初探_完整正文_v2.0.md', '信息约束动力学初探_论文_v3.0.md',
         '正文_第五至十章及附录_v1.0.md', '正文第2章末节_四性质合成_v1.0.md',
         '论文正文_第1-2章_v1.0.md']
pairs = [
    ('本文从三个原语出发。', '本文从两个原语与一个刻度出发。'),
    ('由三个原语与一个结构条件推出的定理', '由两个原语、一个刻度与一个结构条件推出的定理'),
    ('其条件包括三个原语、有限因子条件', '其条件包括两个原语、一个刻度、有限因子条件'),
    ('三个原语由系统的物理给定', '两个原语与一个刻度由系统的物理给定'),
    ('由三个原语与有限因子条件', '由两个原语、一个刻度与有限因子条件'),
]
for fn in files:
    p = os.path.join(base, fn)
    if not os.path.exists(p):
        print('MISSING', fn); continue
    t = open(p, encoding='utf-8').read()
    o = t
    for a, b in pairs:
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)
    print(('changed' if t != o else 'unchanged'), fn, '| remaining 三个原语:', t.count('三个原语'))
print('DONE')
