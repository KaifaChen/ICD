# -*- coding: utf-8 -*-
r"""检查并修复 PowerShell 合并导致的公式定界符损坏。


现象：PowerShell 双引号 here-string 中的 $$ 与 $变量 被展开，导致：
  1) 显示公式块丢失 $$ 定界符；
  2) 行内 $...$ 公式可能被破坏。
本脚本只诊断，不修改。
"""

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
p = _PAPER
lines = open(p, encoding='utf-8').read().split('\n')

# 1) 统计 $$ 定界符
dd = sum(1 for l in lines if l.strip() == '$$')
print('独立 $$ 行数 =', dd, '（应为偶数）')

# 2) 找孤立公式行：不在 $$ 块内、含 LaTeX 命令、不是行内公式
inblock = False
orphans = []
for i, l in enumerate(lines):
    s = l.strip()
    if s == '$$':
        inblock = not inblock
        continue
    if inblock:
        continue
    if ('\\frac' in s or '\\partial' in s or '\\tag' in s or '\\sum' in s or '\\int' in s or '\\eta_' in s or '\\sqrt' in s or '\\mathcal' in s or '\\mathrm' in s) and '$' not in s:
        orphans.append(i)
print('孤立公式行数 =', len(orphans))
for i in orphans[:40]:
    print(' ', i+1, ':', repr(lines[i][:90]))
