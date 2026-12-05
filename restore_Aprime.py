# -*- coding: utf-8 -*-
r"""恢复 A′ 为命题 5.1：详细平衡精确证明 + 三类驱动数值验证。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

old = '''定义 5.1（景观的取法）。本文把 Hodge 分解 $f=\\mathrm{d}\\varphi+f_h$ 中的恰当部分 $\\varphi$ 取作景观。这不是一个需要证明的定理，而是一个定义——本文规定"景观"指的就是这个量。它的合理性由 §5.2.4 的三类驱动数值检验支持。'''

new = '''命题 5.1（景观 = 驱动的恰当部分）。设 $\\pi W=0$，边亲和 $f_{ij}=\\ln(W_{ij}/W_{ji})$，Hodge 分解 $f=\\mathrm{d}\\varphi+f_h$。则：

第一，在细致平衡情形（$f_h=0$），$\\varphi=\\ln\\pi+\\mathrm{const}$，即 $-\\ln\\pi=-\\varphi+\\mathrm{const}$（精确）。

第二，在非平衡情形（$f_h\\ne0$），景观的结构部分仍为 $\\varphi$；$-\\ln\\pi$ 与 $\\varphi$ 相差一个由 $f_h$ 引起的偏移。

证明（第一项）。细致平衡时 $\\pi_iW_{ij}=\\pi_jW_{ji}$，故

$$
f_{ij}=\\ln\\frac{W_{ij}}{W_{ji}}=\\ln\\frac{\\pi_j}{\\pi_i}=(\\ln\\pi)_j-(\\ln\\pi)_i,
\\tag{5.1a}
$$

即 $f=\\mathrm{d}(\\ln\\pi)$。由 Hodge 分解的唯一性（定理 3.2），恰当部分为 $\\varphi=\\ln\\pi+\\mathrm{const}$。证毕。

第二项的地位是命题（不是定理）：非平衡情形没有一般证明，由 §5.2.4 的三类驱动数值验证支持（纯循环给平景观；纯梯度给 $-\\ln\\pi=\\varphi$ 精确；混合驱动下 exact 部分与纯梯度相同，环流只使 $\\pi$ 偏移）。

推论（景观的自由度）。$\\varphi$ 有 $V-1$ 个独立值（$V$ 个顶点减一个常数），因此景观的自由度是 $V-1$。'''

if old in t:
    t = t.replace(old, new, 1)
    print('  定义 5.1 → 命题 5.1 已恢复')
else:
    print('  [MISS] 定义 5.1 锚点')

# §10.2 表的"定义 5.1"说明改回命题
t = t.replace('定理 5.1（景观即恰当部分）改称定义 5.1', '定理 5.1（景观即恰当部分）改称命题 5.1（详细平衡精确、非平衡结构对应）')
t = t.replace('二者不再计入核心定理', '二者不再计入核心定理，但命题 5.1 有证明与数值验证')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
