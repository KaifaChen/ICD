# -*- coding: utf-8 -*-
r"""文献对比：新增 §9.5 与扩展参考文献。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# ---------- 1) 在 §9.4 之前插入 §9.5 文献对比 ----------
i = t.find('## 9.4 不可声称事项')
if i < 0:
    print('未找到 §9.4'); raise SystemExit

lit = '''## 9.4 与已有工作的关系

本节说明本文与已有工作的关系。凡本文用到的标准数学或物理工具，均在此列出出处；本文的贡献在于把它们组织成一条从信息约束到动力学结构的链条，以及在此链条上给出的具体结果。

### 9.4.1 信息几何

Fisher 度规、指数族、自由能的 Hessian 与 Fisher 矩阵的关系，是信息几何的标准内容，见 Amari 的系统论述 [4,5]。本文用到的部分（$\mathrm{Hess}\,F=-g$、$g$ 的正定性）都是标准结果。

本文与信息几何的差别有三点。第一，本文的度规不是从概率分布族任意取的，而是由景观（驱动的恰当部分）诱导的指数族给出，因此度规与动力学（主方程）绑定。第二，本文在度规之外还有四个逐边泛函与四项链（定理 3.1），这些是信息几何中没有的对象。第三，本文把 Fisher 度规放到"目标空间" $\eta=\delta-2nn^{\mathsf T}$ 下拉回，得到洛伦兹号差（定理 4.1）；标准信息几何只讨论正定号差。

### 9.4.2 非平衡统计与随机热力学

稳态熵产生恒等式（定理 3.3）与逐边熵产生公式是马尔可夫链的标准结果：Schnakenberg 的网络理论给出了 $\Delta\mathcal S=\sum J_e f_e$ 的形式 [6]，随机热力学的系统表述见 Seifert 的综述 [7]；涨落定理见 Jarzynski [8] 与 Crooks [9]；Tomé 与 de Oliveira 给出了把主方程与热力学量对应的系统方法 [10]。

本文与它们的差别有两点。第一，本文把边亲和 $f$ 作 Hodge 分解（定理 3.2），把熵产生写成"净流 × 回路亲和"的谱形式，并把耗散全部归到调和部分；这一分解在 Schnakenberg 的形式中没有强调。第二，本文的景观是恰当部分的积分（命题 5.1），它把"景观"与"环流"分开，而这个区分是本文两支分叉（恰当部→EH、调和部→YM）的前提。

### 9.4.3 图上的 Hodge 理论

图上的 Hodge 分解、Hodge Laplacian 与调和形式是组合 Hodge 理论的标准内容，见 Jiang、Lim 等的工作 [11] 与 Lim 的综述 [12]。本文用到的 Hodge 分解（边空间、回路空间、调和空间的正交分解）是标准结果。

本文与它们的差别在于用途：标准 Hodge 理论用于图上的排序、聚类与数据插值；本文用它把边亲和分成"梯度部分"与"回路部分"，并证明稳态熵产生等于回路部分上的谱和（定理 3.3），进而把两部分对应到两种场论形式（第六章）。

### 9.4.4 信息与引力

把引力与信息/热力学联系起来的工作很多：Jacobson 从热力学恒等式导出爱因斯坦方程 [13]；Padmanabhan 提出引力的热力学诠释 [14]；Verlinde 提出引力的熵力解释 [15]；Bekenstein 给出熵界 [16]；Swingle 提出纠缠重整化与全息的对应 [17]。

本文与它们的关系是：**同向但不同路**。上述工作多从热力学恒等式或纠缠熵出发导出（或解释）爱因斯坦方程；本文的路线是：景观→指数族→Fisher 度规→洛伦兹号差→Lovelock 唯一性→EH 形式。本文的 EH 是"形式"的导出（在给定 Lovelock 四条件与度规识别的前提下），不是动力学方程的导出；这一点与 Jacobson 的路线不同，本文不主张从热力学推出爱因斯坦方程本身。

### 9.4.5 计算力学与因果态

因果态、$\varepsilon$-机与 Myhill–Nerode 的最小确定性展示，是计算力学的标准内容，见 Crutchfield [18] 与 Shalizi、Crutchfield [19]。本文在味结构一节（§5.6.2）使用了这一框架：给定亚稳分解后，慢过程由 C-J3 自动机描述，其三个因果态对应三个世代（条件 P1）。

本文的差别在于对象：计算力学的标准应用是符号动力学与模式发现；本文把它用于一个由景观（气候）定义的亚稳过程，并把"因果态数"与"世代数"对应起来。

### 9.4.6 其他工具

Berry 曲率与量子几何张量见 Berry [20]、Provost–Vallée [3] 与 Wilczek–Zee（非阿贝尔情形）[21]。Landauer 原理见 Landauer [22] 与 Bennett [23]。Swampland 距离猜想见 Ooguri 与 Vafa [24]；本文的标度律与 SDC($\\alpha=1$) 同构（§7.1a）。Lovelock 定理见 [2]。

**⇒ 本文的定位是：把上述标准工具组织成一条从信息约束到动力学结构的链条，并在此链条上给出具体结果（四项链、稳态谱恒等式、景观命题、复结构定理、两支的链、两能标）。凡工具本身均为已有结果，本文不声称发现它们。**

'''

t = t[:i] + lit + '## 9.5 不可声称事项' + t[i+len('## 9.4 不可声称事项'):]
print('  [OK] §9.4 文献对比已插入')

# ---------- 2) 扩展参考文献 ----------
old_refs = '''[3] Provost, J. P., Vallée, G. Riemannian structure on manifolds of quantum states. Communications in Mathematical Physics 76(3), 289–301 (1980). DOI: 10.1007/BF02193559.'''
new_refs = '''[3] Provost, J. P., Vallée, G. Riemannian structure on manifolds of quantum states. Communications in Mathematical Physics 76(3), 289–301 (1980). DOI: 10.1007/BF02193559.

[4] Amari, S. Information Geometry and Its Applications. Springer (2016). DOI: 10.1007/978-4-431-55978-8.

[5] Amari, S., Nagaoka, H. Methods of Information Geometry. American Mathematical Society (2000).

[6] Schnakenberg, J. Network theory of microscopic and macroscopic behavior of master equation systems. Reviews of Modern Physics 48(4), 571–585 (1976). DOI: 10.1103/RevModPhys.48.571.

[7] Seifert, U. Stochastic thermodynamics, fluctuation theorems and molecular machines. Reports on Progress in Physics 75(12), 126001 (2012). DOI: 10.1088/0034-4885/75/12/126001.

[8] Jarzynski, C. Nonequilibrium equality for free energy differences. Physical Review Letters 78(14), 2690–2693 (1997). DOI: 10.1103/PhysRevLett.78.2690.

[9] Crooks, G. E. Entropy production fluctuation theorem and the nonequilibrium work relation for free energy differences. Physical Review E 60(3), 2721–2726 (1999). DOI: 10.1103/PhysRevE.60.2721.

[10] Tomé, T., de Oliveira, M. J. Stochastic approach to equilibrium and nonequilibrium thermodynamics. Physical Review E 91(4), 042140 (2015). DOI: 10.1103/PhysRevE.91.042140.

[11] Jiang, X., Lim, L.-H., Yao, Y., Ye, Y. Statistical ranking and combinatorial Hodge theory. Mathematical Programming 127(1), 203–244 (2011). DOI: 10.1007/s10107-010-0421-3.

[12] Lim, L.-H. Hodge Laplacians on graphs. SIAM Review 62(3), 685–715 (2020). DOI: 10.1137/18M1201225.

[13] Jacobson, T. Thermodynamics of spacetime: the Einstein equation of state. Physical Review Letters 75(7), 1260–1263 (1995). DOI: 10.1103/PhysRevLett.75.1260.

[14] Padmanabhan, T. Thermodynamical aspects of gravity: new insights. Reports on Progress in Physics 73(4), 046901 (2010). DOI: 10.1088/0034-4885/73/4/046901.

[15] Verlinde, E. On the origin of gravity and the laws of Newton. Journal of High Energy Physics 2011(4), 029 (2011). DOI: 10.1007/JHEP04(2011)029.

[16] Bekenstein, J. D. Black holes and entropy. Physical Review D 7(8), 2333–2346 (1973). DOI: 10.1103/PhysRevD.7.2333.

[17] Swingle, B. Entanglement renormalization and holography. Physical Review D 86(6), 065007 (2012). DOI: 10.1103/PhysRevD.86.065007.

[18] Crutchfield, J. P. Between order and chaos. Nature Physics 8(1), 17–24 (2012). DOI: 10.1038/nphys2190.

[19] Shalizi, C. R., Crutchfield, J. P. Computational mechanics: pattern and prediction, structure and simplicity. Journal of Statistical Physics 104(3–4), 817–879 (2001). DOI: 10.1023/A:1010388907793.

[20] Berry, M. V. Quantal phase factors accompanying adiabatic changes. Proceedings of the Royal Society A 392(1802), 45–57 (1984). DOI: 10.1098/rspa.1984.0023.

[21] Wilczek, F., Zee, A. Appearance of gauge structure in simple dynamical systems. Physical Review Letters 52(24), 2111–2114 (1984). DOI: 10.1103/PhysRevLett.52.2111.

[22] Landauer, R. Irreversibility and heat generation in the computing process. IBM Journal of Research and Development 5(3), 183–191 (1961). DOI: 10.1147/rd.53.0183.

[23] Bennett, C. H. The thermodynamics of computation—a review. International Journal of Theoretical Physics 21(12), 905–940 (1982). DOI: 10.1007/BF02084158.

[24] Ooguri, H., Vafa, C. On the geometry of the string landscape and the swampland. Nuclear Physics B 766(1–3), 21–33 (2007). DOI: 10.1016/j.nuclphysb.2006.08.027.'''
if old_refs in t:
    t = t.replace(old_refs, new_refs, 1); print('  [OK] 参考文献已扩展')
else:
    print('  [MISS] 参考文献锚点')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
