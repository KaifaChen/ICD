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
r"""检查正文是否引用各参考文献。"""
import re
p = _PAPER
t = open(p, encoding='utf-8').read()
# 找正文中 [n] 形式的引用（排除参考文献节本身）
i_ref = t.find('## 参考文献')
body = t[:i_ref] if i_ref > 0 else t
for n in range(1, 11):
    pats = [f'[{n}]', f'文献 [{n}]', f'参考 [{n}]']
    hits = sum(body.count(x) for x in pats)
    print(f'[{n}] 正文引用次数: {hits}')
print()
print('参考文献节:')
if i_ref > 0:
    print(t[i_ref:i_ref+800])
