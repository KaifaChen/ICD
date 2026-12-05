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
r"""读取 4.8 与 6.2.1 节，为定理陈述移位做准备。"""
p = _PAPER
t = open(p, encoding='utf-8').read()
for anchor in ['## 4.8 非阿贝尔曲率与复结构', '## 6.2 度规的来源']:
    i = t.find(anchor)
    j = t.find('## ', i+5)
    if j < 0:
        j = i+1500
    print('='*60)
    print(t[i:min(j, i+2200)])
    print()
