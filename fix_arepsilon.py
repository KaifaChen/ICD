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
r"""修复 \arepsilon -> \varepsilon 及其他转义残留。"""
p = _PAPER
t = open(p, encoding='utf-8').read()
n_before = t.count('\\arepsilon')
t = t.replace('\\arepsilon', '\\varepsilon')
open(p, 'w', encoding='utf-8').write(t)
print('替换 \\arepsilon -> \\varepsilon:', n_before, '处')
import re
# 全局再查一遍常见损坏
for pat in [r'\\arepsilon', r'\\ight', r'\\egin', r'\\heta', r'\\erminus', r'\\rac']:
    print(pat, '残留:', len(re.findall(pat, t)))
i = t.find('穷举容器的所有三块划分')
print(t[i:i+180])
