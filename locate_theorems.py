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
r"""定位三处定理陈述的上下文（前后各 400 字），用于移位。"""
p = _PAPER
t = open(p, encoding='utf-8').read()
for key in ['定理 4.5（非阿贝尔曲率）', '定理 4.6（复结构）', '定理 6.1（Fisher 等于 Hess）']:
    i = t.find(key)
    print('='*70)
    print('KEY:', key, '位置', i)
    if i >= 0:
        print('--- 前 600 字 ---')
        print(t[max(0, i-600):i])
        print('--- 后 200 字 ---')
        print(t[i:i+200])
    print()
