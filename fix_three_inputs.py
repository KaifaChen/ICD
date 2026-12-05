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
r"""修正"三个输入"为"两个原语与一个刻度"。"""
import os
base = _BASE
pairs = [
    ('## 2.1 三个输入', '## 2.1 两个原语与一个刻度'),
    ('它不由三个输入决定', '它不由两个原语与一个刻度决定'),
    ('有限性依赖于三个输入与有限因子条件', '有限性依赖于两个原语、一个刻度与有限因子条件'),
    ('\\text{三个输入} \\Longrightarrow', '\\text{两个原语与一个刻度} \\Longrightarrow'),
    ('其条件包括三个输入、有限因子条件', '其条件包括两个原语、一个刻度、有限因子条件'),
]
for fn in ['信息约束动力学初探_论文_v6.0.md', '正文_第二章_叙述体_v3.0.md']:
    p = os.path.join(base, fn)
    if not os.path.exists(p):
        print('MISSING', fn); continue
    t = open(p, encoding='utf-8').read()
    o = t
    for a, b in pairs:
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)
    print(('changed' if t != o else 'unchanged'), fn, '| 剩余三个输入:', t.count('三个输入'))
print('DONE')
