# -*- coding: utf-8 -*-
r"""清理 §6.5.2 的重复与未闭合括号。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

i = t.find('### 6.5.2 非阿贝尔曲率')
j = t.find('### 6.5.3')
if i < 0 or j < i:
    print('未找到'); raise SystemExit

new = '''### 6.5.2 非阿贝尔曲率

调和部给出杨-米尔斯形式的链条有两段。

第一段是标量：$X=\\oint f_h$，将在下节给出。

第二段是联络。语料给出边亲和与 $su(5)$ 之间的 canonical 张量化。边空间为 $\\Lambda^2=\\mathrm{span}\\,e_i\\wedge e_j$，$S_5$ 在顶点与五维纤维上是同一群，于是映射

$$
f \\mapsto \\mathrm{i}f\\in su(5)
\\tag{6.13a}
$$

存在（$\\mathrm{i}\\Lambda^2$ 反厄米无迹）。由这一映射，边亲和成为规范联络的候选，其曲率由 $F=\\mathrm{d}A-\\mathrm{i}[A,A]$ 给出（给定复化）。

第三段是 Berry 曲率的对应。§4.8.1 已给出：给定复化后，五维复空间上的量子几何张量为

$$
Q_{\\mu\\nu} = g_{\\mu\\nu} - \\frac{\\mathrm{i}}{2}F_{\\mu\\nu},
\\tag{6.14}
$$

其虚部给出曲率

$$
F^{ab}_{\\mu\\nu} = -2\\,\\mathrm{Im}\\,Q^{ab}_{\\mu\\nu}.
\\tag{6.15}
$$

在简并子空间上，$F$ 含 Wess-Zumino 项，因此是非阿贝尔的。WZ 恒等式 $F^{\\mathrm{WZ}}=\\mathrm{i}(Q-Q^\\dagger)=\\mathrm{d}A-\\mathrm{i}[A,A]$ 的残差为 $10^{-11}$（附录 I.1）。

需要标注三点。第一，$f\\mapsto\\mathrm{i}f$ 只 $O(5)$-等变，把 $U(5)$ 破到 $SO(5)$；完整的 $su(5)$ 需要复化（输入）。第二，Berry 曲率与 canonical 映射是两个对象；本文不主张它们逐点相等，只主张它们在简并子空间极限下互相吻合（$F=-2\\,\\mathrm{Im}\\,Q$ 的残差 $6.2\\times10^{-12}$）。第三，在经典侧对象没有连续非阿贝尔冗余，因此非阿贝尔结构需要复化。

'''
t = t[:i] + new + t[j:]
open(p, 'w', encoding='utf-8').write(t)
print('§6.5.2 已重写; 总字符:', len(t))
