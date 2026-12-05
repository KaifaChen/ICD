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
r"""核对定理编号的最终状态，并建立 12 核心定理清单。"""
import re
p = _PAPER
t = open(p, encoding='utf-8').read()
# 匹配所有"定理 X.Y"定义（允许后面跟（标题））
pat = r'定理\s*([0-9]+\.[0-9]+)\s*[（。]'
defs = re.findall(pat, t)
uniq = sorted(set(defs), key=lambda x: [int(y) for y in x.split('.')])
print('全部定理定义:', uniq, '（共', len(uniq), '条）')
print()
print('12 核心定理应为: 2.5, 3.1, 3.3, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 5.1, 6.1, 6.2')
core = ['2.5','3.1','3.3','4.1','4.2','4.3','4.4','4.5','4.6','5.1','6.1','6.2']
missing = [x for x in core if x not in uniq]
print('核心定理缺失:', missing if missing else '无')
extra = [x for x in uniq if x not in core]
print('非核心（基础定理）:', extra)
