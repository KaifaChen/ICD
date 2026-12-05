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
r"""更新 [1] 的 Zenodo 链接。"""
p = _PAPER
t = open(p, encoding='utf-8').read()
old = '[1] 信息约束的物理系统：有条件形成（v3.1 详细版）。内部文档。（Zenodo 链接待补）'
new = '[1] 信息约束的物理系统：有条件形成（v3.1 详细版）。Zenodo 存档：https://zenodo.org/records/24564363'
if old in t:
    t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
    print('已更新 [1] 的 Zenodo 链接')
else:
    print('未找到 [1] 行')
