# -*- coding: utf-8 -*-
r"""按评审修正 §6.5.5：K(0)=Q 零阶不成立 → 一阶响应；删循环数值；如实标注类比。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '''复量子几何张量还有一个动力学侧面。附录 F 的 MSR 有效核在频域分解为

$$
K(\\nu)=g_{\\rm eff}(\\nu)-\\mathrm i\\,\\omega_{\\rm eff}(\\nu),
\\tag{6.16d}
$$

其中对称部分 $g_{\\rm eff}$ 是耗散（度规型），反对称部分 $\\omega_{\\rm eff}$ 是响应（辛型）。若在绝热极限（$\\nu\\to0$、$k\\to0$）取核，则

$$
K(0)=Q,
\\tag{6.16e}
$$

即 $g_{\\rm eff}=\\mathrm{Re}\\,Q$、$\\omega_{\\rm eff}=-\\mathrm{Im}\\,Q=F/2$。因此 MSR 核与量子几何张量是同一个对象的两个极限：核给出完整的频率依赖，$Q$ 是其绝热极限。两能级族的数值校验：$g_{\\theta\\theta}=0.25$、$g_{\\phi\\phi}=\\sin^2\\theta/4$、$F_{\\theta\\phi}=-\\sin\\theta/2$，与解析值一致（$10^{-11}$）。

这一对接的意义与边界如下。意义：两支的"对象"在动力学层面也有了同一个身份——核的对称部分对应度规、反对称部分对应曲率；分块对角的合拢若要有底层对象，这个对象就是 $K$（或等价的 $Q$）。边界：归一化仍需钉死（$g_{\\rm Fisher}=4\\,\\mathrm{Re}\\,Q$ 的因子四、$F=-2\\,\\mathrm{Im}\\,Q$ 的因子二、以及核的速率量纲到几何的无量纲之间的量纲桥）；非阿贝尔的协变导数 $\\nabla^{(e)}$ 仍未构造；核的 $(k,\\nu)$ 依赖如何给出非绝热的修正，本文不展开。'''
new = '''复量子几何张量还有一个动力学侧面。附录 F 的 MSR 有效核为

$$
K(\\nu)=(L^{\\mathsf T}+\\mathrm i\\nu)Q_{\\rm noise}^{-1}(L-\\mathrm i\\nu),
\\tag{6.16d}
$$

展开到一阶：

$$
K(\\nu)=K_{\\rm sym}(0)+\\mathrm i\\nu\\,\\Omega+O(\\nu^2),\\qquad
K_{\\rm sym}(0)=L^{\\mathsf T}Q_{\\rm noise}^{-1}L,\\qquad
\\Omega=Q_{\\rm noise}^{-1}L-L^{\\mathsf T}Q_{\\rm noise}^{-1}.
\\tag{6.16e}
$$

$K_{\\rm sym}(0)$ 实对称（静态、度规型）；$\\Omega$ 实反对称（一阶响应、辛型）。二者的对应为：$\\mathrm{Re}\\,K(0)$ 对应 $\\mathrm{Re}\\,Q$（度规面）；$\\nu$ 一阶的 $\\Omega$ 对应参数空间的 $F/2$（一阶响应）。需要强调：零阶的反对称部分恒为零（$K(0)$ 对称），因此"$K(0)=Q$"这一零阶等式不成立；单通道标量核的反对称部分也恒为零（$\\omega_{\\rm eff}=0$），与上述一致。正确的表述是：核与量子几何张量在一阶响应上对应，不是在同一零阶值上相等。

这一对应是结构类比，不是定理。边界：归一化（$g_{\\rm Fisher}=4\\,\\mathrm{Re}\\,Q$ 的因子四、$F=-2\\,\\mathrm{Im}\\,Q$ 的因子二、量纲桥）；非阿贝尔的协变导数 $\\nabla^{(e)}$ 未构造；核的 $(k,\\nu)$ 依赖如何给出非绝热的修正，本文不展开。'''
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
