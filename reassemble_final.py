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
r"""重新组装论文（全部更正后的版本）：
   - 标题、摘要、关键词
   - §0 全景逻辑树 v2.0（第2页位置）
   - 第1-2章（含四性质显式装配）
   - 第3章（结构运动学）
   - 第4章（场的动力学）
   - 第5-10章 + 附录 A/B/C + 参考文献
"""
import os
base = _BASE
def rd(f):
    p = os.path.join(base, f)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''

# ---------- 标题与摘要 ----------
title = '''# 信息约束动力学初探

**摘要**

本文从两个物理原语出发，建立一个关于粗粒化描述的动力学框架。两个原语分别是保守能量 $H$ 与环境梯度 $F$；环境温度由刻度 $T$ 给出，噪声强度由涨落耗散关系导出，即 $D=\\mu k_BT$。本文证明，在上述输入与一个关于粗粒化的结构条件之下，系统的粗粒化描述自动获得条件独立、平稳性、有限性与正熵产生四项性质。在此基础上，本文建立结构运动学，包括四个泛函的定义、四项链不等式、Hodge 分解与稳态熵产生恒等式；将局部平稳分布提升为时空中的场，构造体积型作用量，导出六个无鬼横模、场方程与质量谱；说明景观由环境梯度的恰当部分确定；并由恰当部给出爱因斯坦-希尔伯特形式、由调和部给出杨-米尔斯形式、由一条标度律给出两个能标。全文共 12 条定理、1 个假设、8 项输入、2 项开放问题。

**关键词**

信息几何；Fisher 度规；Nambu-Goto 作用量；Berry 曲率；爱因斯坦-希尔伯特；杨-米尔斯；宇宙学常数
'''

# ---------- §0 全景逻辑树 v2.0 ----------
tree = rd('全景逻辑树_Master_Logic_Tree_v2.0.md')
s = tree.find('```'); e = tree.find('```', s+3)+3
fig = tree[s:e]
cap_s = tree.find('## 图注'); cap_e = tree.find('---', cap_s)
cap = tree[cap_s:cap_e].replace('## 图注（论文正文用）', '').strip()
tree_sec = '# 0 全景逻辑树（The Master Logic Tree）\n\n' + fig + '\n\n' + cap + '\n'

# ---------- 各章 ----------
ch12 = rd('论文正文_第1-2章_v1.0.md')
# 去掉其内部标题，改为章标题
ch12 = ch12.replace('# 信息约束动力学初探\n\n', '', 1)
ch12 = ch12.replace('## 引言', '# 1 引言', 1)
ch12 = ch12.replace('## 原语与定义', '# 2 原语与定义', 1)

ch2tail = rd('正文第2章末节_四性质合成_v1.0.md')
ch2tail = ch2tail.replace('# 第 2 章末节改写：四性质的合成（显式装配）', '## 2.10 四性质的合成（显式装配）', 1)

ch3 = rd('正文_第三章_结构运动学_v1.0.md')
ch4 = rd('正文_第四章_场的动力学_v1.0.md')
ch5 = rd('正文_第五至十章及附录_v1.0.md')

out = title + '\n---\n\n' + tree_sec + '\n---\n\n'
out += ch12 + '\n\n' + ch2tail + '\n\n---\n\n'
out += ch3 + '\n\n---\n\n'
out += ch4 + '\n\n---\n\n'
out += ch5 + '\n'

fn = os.path.join(base, '信息约束动力学初探_论文_v3.0.md')
open(fn, 'w', encoding='utf-8').write(out)
print('written:', fn)
print('total chars:', len(out))
for line in out.split('\n'):
    if line.startswith('# '):
        print(' ', line)
