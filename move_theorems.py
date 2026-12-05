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
r"""把定理 4.5、4.6、6.1 的陈述移到对应小节开头（先陈述后证明）。"""
p = _PAPER
t = open(p, encoding='utf-8').read()
n0 = len(t)

moves = [
    # (定理陈述全文, 删除后插入点, 插入后的陈述)
    ('\n\n定理 4.5（非阿贝尔曲率）。给定复化，矩阵量子几何张量的虚部给出非阿贝尔曲率，即 (4.25)。\n',
     '### 4.8.1 非阿贝尔曲率\n',
     '\n定理 4.5（非阿贝尔曲率）。给定复化，矩阵量子几何张量的虚部给出非阿贝尔曲率，即 (4.25)。\n'),
    ('\n\n定理 4.6（复结构）。设驱动强度小于一，即 $A < 1$，则慢子空间为复子空间。\n',
     '### 4.8.2 复结构\n',
     '\n定理 4.6（复结构）。设驱动强度小于一，即 $A < 1$，则慢子空间为复子空间。\n'),
    ('\n\n定理 6.1（Fisher 等于 Hess）。对指数族分布，Fisher 信息矩阵等于自由能的 Hessian，即 (6.3)。 [3]\n',
     '### 6.2.1 自由能的 Hessian\n',
     '\n定理 6.1（Fisher 等于 Hess）。对指数族分布，Fisher 信息矩阵等于自由能的 Hessian，即 (6.3)。\n'),
]
for stmt, anchor, new in moves:
    if stmt in t:
        t = t.replace(stmt, '\n', 1)   # 删除原位置
        print('已移除:', stmt.strip()[:24])
    else:
        print('未找到陈述:', stmt.strip()[:24])
    if anchor in t:
        t = t.replace(anchor, anchor + new, 1)
        print('已插入到:', anchor.strip())
    else:
        print('未找到锚点:', anchor.strip())

open(p, 'w', encoding='utf-8').write(t)
print('字符:', n0, '->', len(t))

# 验证顺序：定理陈述是否在其推导之前
import re
for num, sec in [('4.5', '### 4.8.1'), ('4.6', '### 4.8.2'), ('6.1', '### 6.2.1')]:
    i_sec = t.find(sec)
    i_thm = t.find('定理 ' + num)
    print(f'定理 {num}: 小节位置 {i_sec} < 定理位置 {i_thm}:', i_sec < i_thm)
