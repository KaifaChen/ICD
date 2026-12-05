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
r"""修复偏差 2：定理 3.6 -> 定理 3.2；并统计定理编号现状。"""
import re
p = _PAPER
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 偏差 2：交叉引用
old = '这一分解的唯一性由第三章定理 3.6 给出。'
new = '这一分解的唯一性由第三章定理 3.2 给出。'
if old in t:
    t = t.replace(old, new)
    print('偏差 2 已修复：定理 3.6 -> 定理 3.2')

# 偏差 5：确认 2.3 是否真的缺失（推论 2.3 应存在）
print('推论 2.3 存在:', '推论 2.3' in t)

open(p, 'w', encoding='utf-8').write(t)
print('字符:', n0, '->', len(t))

# 统计正文定理定义（"定理 X.Y。"形式）
defs = re.findall(r'定理\s*([0-9]+\.[0-9]+)[。]', t)
print('按"定理 X.Y。"格式定义的定理:', sorted(set(defs)))
# 标题中的定理
headers = re.findall(r'###[^\n]*定理\s*([0-9]+\.[0-9]+)', t)
print('标题中的定理:', sorted(set(headers)))
