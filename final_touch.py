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
r"""最后修补：定理 3.2 加前提（连通图）；检查并记录定理陈述位置（部分在推导之后）。"""
import re
p = _PAPER
t = open(p, encoding='utf-8').read()

# 定理 3.2 前提
old = '定理 3.2。边亲和 $f_{ij} = \\ln(W_{ij}/W_{ji})$ 唯一分解为'
new = '定理 3.2。对连通图，边亲和 $f_{ij} = \\ln(W_{ij}/W_{ji})$ 唯一分解为'
if old in t:
    t = t.replace(old, new)
    print('定理 3.2 已加前提')
else:
    i = t.find('定理 3.2')
    print('定位定理 3.2:', repr(t[i:i+120]))

open(p, 'w', encoding='utf-8').write(t)

# 记录定理陈述与推导的相对位置
lines = t.split('\n')
for num in ['4.5', '4.6', '6.1']:
    for i, l in enumerate(lines):
        if f'定理 {num}' in l:
            # 检查前面 30 行是否已有推导
            before = '\n'.join(lines[max(0,i-30):i])
            after = '\n'.join(lines[i:i+20])
            print(f'定理 {num}: 前 30 行含公式 {"$$" in before}, 后 20 行含公式 {"$$" in after}')
            break
