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
r"""修复 5.16 公式的反斜杠损坏（\varepsilon 的 \v 变成 VT，\right 的 \r 被吃）。"""
import re
p = _PAPER
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) 定位损坏区：从 '块划分的可集总偏差为' 到 '\tag{5.16}' 之后的 '$$'
i = t.find('块划分的可集总偏差为')
j = t.find('\\tag{5.16}', i)
k = t.find('$$', j)
print('区域:', i, j, k)
if i > 0 and j > i and k > j:
    seg = t[i:k+2]
    print('损坏段:')
    print(repr(seg))
    correct = '''块划分的可集总偏差为

$$
\\varepsilon = \\max_{A,B}\\ \\max_{i,i'\\in A}\\left|\\sum_{j\\in B}T_{ij} - \\sum_{j\\in B}T_{i'j}\\right|.
\\tag{5.16}
$$'''
    t = t[:i] + correct + t[k+2:]
    print('已替换 5.16 公式')

# 2) 清理剩余 \x0b
t = t.replace('\x0b', '\\')
print('剩余 \\x0b:', t.count('\x0b'))

# 3) 检查其他被吃的 \right：搜 'ight|' 或 '\right' 异常
bad = [m.start() for m in re.finditer(r'(?<![a-zA-Z])ight\|', t)]
print('可疑 ight| 处:', len(bad))

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
# 显示修复后区域
i = t.find('可集总偏差的定义如下')
print(t[i:i+320])
