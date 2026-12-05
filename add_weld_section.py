# -*- coding: utf-8 -*-
r"""论文：新增 §6.5.5 与 MSR 核的对接。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '## 6.6 本章结论'
new = '''### 6.5.5 与 MSR 核的对接

复量子几何张量还有一个动力学侧面。附录 F 的 MSR 有效核在频域分解为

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

这一对接的意义与边界如下。意义：两支的"对象"在动力学层面也有了同一个身份——核的对称部分对应度规、反对称部分对应曲率；分块对角的合拢若要有底层对象，这个对象就是 $K$（或等价的 $Q$）。边界：归一化仍需钉死（$g_{\\rm Fisher}=4\\,\\mathrm{Re}\\,Q$ 的因子四、$F=-2\\,\\mathrm{Im}\\,Q$ 的因子二、以及核的速率量纲到几何的无量纲之间的量纲桥）；非阿贝尔的协变导数 $\\nabla^{(e)}$ 仍未构造；核的 $(k,\\nu)$ 依赖如何给出非绝热的修正，本文不展开。

## 6.6 本章结论'''
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
