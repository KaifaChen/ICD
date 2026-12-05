# -*- coding: utf-8 -*-
r"""把更新处的推导内容详细补入：
   A) §9.2.1 两层核的符号论证（谱分解）；
   B) §4.8.2 环状生成元复本征值的显式推导；
   C) §5.6.5 慢模维数的计数推导；
   D) §9.3 平均场闭合的方程与临界耦合。
"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# ---------- A) §9.2.1 符号论证 ----------
old_a = '两个层次的差别在于"EH 的 $c_0$ 用哪个核"，语料对此**未定**：单通道投影（S5b）给 AdS，全核（Stage2_C2）给 $\\Lambda$ 可正；两者应是同一对象的不同投影，但投影关系未建立。因此本文不主张宇宙学常数的符号已被确定。'
new_a = '''两个层次的差别在于"EH 的 $c_0$ 用哪个核"，语料对此**未定**：单通道投影（S5b）给 AdS，全核（Stage2_C2）给 $\\Lambda$ 可正；两者应是同一对象的不同投影，但投影关系未建立。因此本文不主张宇宙学常数的符号已被确定。

**符号的推导。** 设 $G$ 为对称不定核，谱分解 $G=\\sum_i\\lambda_i e_i e_i^{\\mathsf{T}}$（$e_i$ 正交归一）。若 $G$ 可逆，则 $G^{-1}=\\sum_i\\lambda_i^{-1}e_i e_i^{\\mathsf{T}}$，于是

$$
c_0 = L^{\\mathsf{T}}G^{-1}L = \\sum_i \\frac{\\lvert e_i\\cdot L\\rvert^2}{\\lambda_i}.
\\tag{9.1}
$$

$\\lambda_i>0$ 的项为正，$\\lambda_i<0$ 的项为负。号差 $(2+,2-)$ 意味着存在两个负本征值；只要源 $L$ 在负本征方向上有投影，$c_0$ 的符号就由正负两类项竞争决定，可以取负。语料的数值（随机源约 42–46% 给 $c_0<0$）正是这一竞争的结果。若 $G$ 退化为单通道（$Q\\succ0$，全部 $\\lambda_i>0$），则 $c_0=A^2/Q>0$ 恒成立。这就是"单通道锁 AdS、全核可正"的推导。'''
if old_a in t:
    t = t.replace(old_a, new_a, 1); print('  [OK] A §9.2.1')
else:
    print('  [MISS] A')

# ---------- B) §4.8.2 环状生成元本征值 ----------
old_b = '限定：对一般的非可逆生成元，本征值可以全为实（此时慢子空间不自动复化）。本定理的成立范围是**环状构造族**——这也是本文实际研究的对象（环状生成元是旋转型的，非零环路亲和直接给复本征值，例如 3-环的生成元本征值为三次单位根的倍数）。'
new_b = '''限定：对一般的非可逆生成元，本征值可以全为实（此时慢子空间不自动复化）。本定理的成立范围是**环状构造族**——这也是本文实际研究的对象。

**环状生成元本征值的显式推导。** 以三态单向环为例：设 $W_{01}=W_{12}=W_{20}=w$，其余为零，则生成元

$$
Q = w\\begin{pmatrix}-1 & 1 & 0\\\\ 0 & -1 & 1\\\\ 1 & 0 & -1\\end{pmatrix}.
\\tag{4.6a}
$$

其特征多项式为 $\\det(\\lambda I-Q)=(\\lambda+w)^3-w^3$，故 $\\lambda+w=w\\,\\omega^k$（$\\omega=e^{2\\pi\\mathrm{i}/3}$），即

$$
\\lambda_0=0,\\qquad \\lambda_\\pm = w\\left(-1+\\omega^{\\pm1}\\right)=w\\left(-\\tfrac32\\pm\\tfrac{\\sqrt3}{2}\\mathrm{i}\\right).
\\tag{4.6b}
$$

非零本征值成复共轭对，虚部非零——这正是"环路亲和不为零 ⇒ 复本征值"的最简单实例。一般的 $m$ 环（单向）给 $\\lambda_k=-w(1-\\omega^k)$，$\\omega=e^{2\\pi\\mathrm{i}/m}$；$k\\ne0$ 时虚部非零（$m\\ge3$）。这解释了为何 $m\\ge5$ 的环对任意 $\\varepsilon>0$ 都出复本征值，而 $m=3$ 在小驱动时还能保持全实（驱动与能量调制竞争，见数值表）。'''
if old_b in t:
    t = t.replace(old_b, new_b, 1); print('  [OK] B §4.8.2')
else:
    print('  [MISS] B')

# ---------- C) §5.6.5 慢模维数 ----------
old_c = '| ② | 慢模维数 | 慢模 4 维，而 3 块只有 2 个非常数维——任何三块投影只保留 $50\\%$ 的慢模 |'
new_c = '| ② | 慢模维数 | 慢模 4 维，而 3 块只有 2 个非常数维——任何三块投影只保留 $50\\%$ 的慢模。推导：容器的慢模数为 4（$n_{\\rm causal}=5=4+1$）；一个三块划分的商链有 3 个状态，减去一个归一化自由度，只剩 $3-1=2$ 个独立方向；因此任何三块投影至多保留慢模空间中的 2 个方向，即 $2/4=50\\%$。 |'
if old_c in t:
    t = t.replace(old_c, new_c, 1); print('  [OK] C §5.6.5')
else:
    print('  [MISS] C')

# ---------- D) §9.3 平均场闭合方程 ----------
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
    t = t.replace(old_d, new_d, 1); print('  [OK] D §9.3')
else:
    print('  [MISS] D')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
