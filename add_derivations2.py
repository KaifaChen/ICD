# -*- coding: utf-8 -*-
r"""补 B（环状生成元本征值推导）与 D（平均场闭合方程），并修 \\\\lambda 双反斜杠。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 先修双反斜杠
bad = '$\\\\lambda_*=1/2$'
if bad in t:
    t = t.replace(bad, '$\\lambda_*=1/2$')
    print('  [OK] 修 \\\\lambda 双反斜杠')

# B：替换旧段
old_b = '设驱动强度小于一，即 $A < 1$，系统处于非平衡态。生成元为非对称矩阵，其特征值成对出现复共轭，因此慢本征向量为复向量。慢子空间为复子空间，复结构出现。'
new_b = '''设驱动强度小于一，即 $A < 1$，系统处于非平衡态。生成元为非对称矩阵。

**环状生成元本征值的显式推导。** 以三态单向环为例：设 $W_{01}=W_{12}=W_{20}=w$，其余为零，则生成元

$$
Q = w\\begin{pmatrix}-1 & 1 & 0\\\\ 0 & -1 & 1\\\\ 1 & 0 & -1\\end{pmatrix}.
\\tag{4.6a}
$$

其特征多项式为 $\\det(\\lambda I-Q)=(\\lambda+w)^3-w^3$，故 $\\lambda+w=w\\,\\omega^k$（$\\omega=e^{2\\pi\\mathrm{i}/3}$），即

$$
\\lambda_0=0,\\qquad \\lambda_\\pm = w\\left(-\\tfrac32\\pm\\tfrac{\\sqrt3}{2}\\mathrm{i}\\right).
\\tag{4.6b}
$$

非零本征值成复共轭对，虚部非零——这是"环路亲和不为零 ⇒ 复本征值"的最简单实例。一般的 $m$ 环（单向）给 $\\lambda_k=-w(1-\\omega^k)$，$\\omega=e^{2\\pi\\mathrm{i}/m}$；$k\\ne0$ 时虚部非零（$m\\ge3$）。这解释了为何 $m\\ge5$ 的环对任意 $\\varepsilon>0$ 都出复本征值，而 $m=3$ 在小驱动时还能保持全实（驱动与能量调制竞争，见数值表）。

因此慢本征向量为复向量，慢子空间为复子空间，复结构出现。'''
if old_b in t:
    t = t.replace(old_b, new_b, 1); print('  [OK] B')
else:
    print('  [MISS] B')

# D：替换旧段（含方程）
old_d = '第一，非线性场方程：线性化层面已给出二阶变分、质量谱与常势波方程；语料的平均场闭合（速率依赖场、场由速率定）也写出过——存在一个自洽不动点，但有一个临界耦合 $\\lambda_*=1/2$，超过它场失控，因此需要饱和机制。'
new_d = '''第一，非线性场方程：线性化层面已给出二阶变分、质量谱与常势波方程。语料的平均场闭合（速率依赖场、场由速率定）写出如下。最小闭合为

$$
T_{ij}(f) = T^0_{ij}\\,e^{\\lambda f_{ij}}\\Big/\\sum_k T^0_{ik}e^{\\lambda f_{ik}},\\qquad
f_{ij}=\\ln\\frac{w_{ij}}{w_{ji}},\\quad w=\\pi(T)T,
\\tag{9.2}
$$

其中 $\\lambda$ 为耦合。由于 $f$ 由 $T$ 定、$T$ 又由 $f$ 定，得到不动点方程 $f=\\mathcal F_\\lambda(f)$。三态环的对称解给出闭式：设正向边 $f=\\varphi$、反向边 $f=-\\varphi$，则

$$
T_f\\propto 0.6\\,e^{\\lambda\\varphi},\\qquad T_b\\propto 0.4\\,e^{-\\lambda\\varphi},
\\tag{9.3}
$$

代入 $\\varphi=\\ln(T_f/T_b)$ 得自洽方程

$$
\\varphi = \\ln\\frac{0.6}{0.4}+2\\lambda\\varphi
\\quad\\Longrightarrow\\quad
\\varphi(1-2\\lambda)=\\ln\\frac32.
\\tag{9.4}
$$

由此读出临界耦合 $\\lambda_*=1/2$：$\\lambda<\\lambda_*$ 时有唯一有限解 $\\varphi=\\ln(3/2)/(1-2\\lambda)$；$\\lambda\\to\\lambda_*^-$ 时 $\\varphi\\to\\infty$，即场失控。$\\lambda>\\lambda_*$ 时不存在有限不动点。因此在平均场层面，闭合是自洽的，但需要饱和机制把耦合限制在 $\\lambda_*$ 以下。'''
if old_d in t:
    t = t.replace(old_d, new_d, 1); print('  [OK] D')
else:
    print('  [MISS] D')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
