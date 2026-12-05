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
r"""检查并修复 PowerShell 转义导致的反斜杠命令损坏（\v, \e, \a 等）。"""
import re
p = _PAPER
t = open(p, encoding='utf-8').read()

# 1) 找可疑损坏：arepsilon、egin、ther 等（转义符被吃掉后的残留）
suspicious = []
for m in re.finditer(r'(?<![a-zA-Z\\])(arepsilon|egin|eta\b|erminus|frac|partial)', t):
    s = max(0, m.start()-40)
    suspicious.append(t[s:m.end()+40].replace('\n', ' '))
print('可疑损坏处数:', len(suspicious))
for s in suspicious[:10]:
    print('  ...', s[:90])

# 2) 找控制字符（\v \a \e 被解释后的残留）
ctrl = [(i, repr(c)) for i, c in enumerate(t) if ord(c) < 32 and c not in '\n\t']
print('控制字符数:', len(ctrl))
for i, r in ctrl[:10]:
    print('  pos', i, r, '上下文:', repr(t[max(0,i-30):i+30]))

# 3) 具体看 5.16 公式区
i = t.find('可集总偏差的定义如下')
print()
print('5.16 区域原文:')
print(t[i:i+300])
