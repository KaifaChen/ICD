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
import os
base = _BASE
def rd(f):
    p = os.path.join(base, f)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''

parts = []
parts.append('# 信息约束动力学初探\n')
parts.append(rd('论文正文_第1-2章_v1.0.md'))
parts.append('\n\n')
parts.append(rd('正文第2章末节_四性质合成_v1.0.md'))
parts.append('\n\n')
parts.append(rd('正文_第三章_结构运动学_v1.0.md'))
parts.append('\n\n')
parts.append(rd('正文_第四章_场的动力学_v1.0.md'))
parts.append('\n\n')
parts.append(rd('正文_第五至十章及附录_v1.0.md'))

out = ''.join(parts)
fn = os.path.join(base, '信息约束动力学初探_完整正文_v2.0.md')
open(fn, 'w', encoding='utf-8').write(out)
print('written:', fn)
print('total chars:', len(out))
# 章标题
for line in out.split('\n'):
    if line.startswith('# '):
        print(' ', line)
