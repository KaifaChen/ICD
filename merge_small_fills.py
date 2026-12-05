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
r"""修正附录标题层级，并给 3.9（六件套表）、5.6.5（可集总偏差公式）、5.4.4（因果态数公式）补内容。"""
import os
base = _BASE
p = os.path.join(base, '信息约束动力学初探_论文_v6.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) 附录标题层级
t = t.replace('# 附录 A 证明细节（补写）', '## 附录 A 证明细节')
t = t.replace('# 附录 B 数值方法（补写）', '## 附录 B 数值方法')

# 2) 3.9 六件套：加表格
anchor = '六项中，第一至第三项与第五至第六项由前几章给出，第四项的信息预算是输入。因此六件套中五项是定理或推论，一项是输入。'
add = '''
六件套可以列成下表。

| 编号 | 条件 | 内容 | 来源 |
| :---: | :--- | :--- | :---: |
| 一 | 驱动 | 驱动强度小于一 | 第二章 |
| 二 | 条件独立 | 给定结构后历史不提供额外信息 | 第二章定理 |
| 三 | 平稳性 | 过程处于非平衡稳态 | 第二章定理 |
| 四 | 约束 | 熵产生不超过信息预算 | 信息预算为输入 |
| 五 | 亚稳态 | 能量景观有多个局部极小 | 第二、四章 |
| 六 | 慢模 | 井内快、井间慢 | 第二章 |

表中五项是定理或推论，一项是输入。'''
i = t.find(anchor)
if i >= 0:
    j = i + len(anchor)
    t = t[:j] + add + t[j:]
    print('3.9 表格已加')
else:
    print('3.9 锚点未找到')

# 3) 5.6.5 两台机器：加可集总偏差公式
anchor2 = '检验的结果是：不存在这样的划分。对十二态容器的所有划分作检验，最小偏差约为零点一二，远离零。'
add2 = '''
可集总偏差的定义如下。设容器到三块的划分为 $\{B_1,B_2,B_3\}$。块划分的可集总偏差为

$$
\varepsilon = \max_{A,B}\ \max_{i,i'\\in A}\left|\sum_{j\\in B}T_{ij} - \sum_{j\\in B}T_{i'j}\right|.
\\tag{5.16}
$$

穷举容器的所有三块划分，计算每个划分的偏差，取最小值。结果为 $\varepsilon_{\\min} \\approx 0.12$。由于可集总要求偏差为零，$\varepsilon_{\\min}$ 远离零说明不存在可集总的三块划分。'''
i2 = t.find(anchor2)
if i2 >= 0:
    j2 = i2 + len(anchor2)
    t = t[:j2] + add2 + t[j2:]
    print('5.6.5 公式已加')
else:
    print('5.6.5 锚点未找到')

# 4) 5.4.4 因果态数：加公式
anchor3 = '因此，容器的因果态数为五。'
add3 = '''

因果态数与井数的关系可以写成

$$
n_{\\mathrm{causal}} = n_{\\mathrm{wells}} = 5.
\\tag{5.4a}
$$

这一等式成立的条件是井划分精确可集总。若可集总只近似成立，则因果态数可能大于井数，其数目等于慢模数加一。'''
i3 = t.find(anchor3)
if i3 >= 0:
    j3 = i3 + len(anchor3)
    t = t[:j3] + add3 + t[j3:]
    print('5.4.4 公式已加')
else:
    print('5.4.4 锚点未找到')

open(p, 'w', encoding='utf-8').write(t)
print('chars:', n0, '->', len(t))
