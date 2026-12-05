# -*- coding: utf-8 -*-
r"""论文收尾：加 §9.4.7（NCG 对照与 no-go）与 §9.4.8（方法论的真空胜利）。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

anchor = '⇒ 本文的定位是：把上述标准工具组织成一条从信息约束到动力学结构的链条，并在此链条上给出具体结果（四项链、稳态谱恒等式、景观命题、复结构定理、两支的链、两能标）。凡工具本身均为已有结果，本文不声称发现它们。'
if anchor not in t:
    print('锚缺失'); raise SystemExit

new = anchor + r'''

### 9.4.7 与非交换几何谱作用量的对照

Connes–Chamseddine 的谱作用量把标准模型（含引力）编码在一个有限谱三元组 $(A_F,H_F,D_F,\gamma,J)$ 上，其中 $A_F=\mathbb C\oplus\mathbb H\oplus M_3(\mathbb C)$、$\gamma$ 是手征分级、$J$ 是实结构，谱作用量 $\mathrm{Tr}\,f(D/\Lambda)+\langle J\psi|D|\psi\rangle$ 同时给出 EH 引力、Yang–Mills、Higgs 势与费米子动能。

本文的 $\Lambda^\bullet\mathbb C^5$ 与这一框架有一个值得记录的接触点：其偶部

$$
\Lambda^0\oplus\Lambda^2\oplus\Lambda^4=1+\bar3+6+1+2+\bar3=16
$$

在 $SU(3)\times SU(2)\times U(1)$ 下恰为一代费米子（含右手中微子），超荷逐项正确；$H=\Lambda^\bullet\mathbb C^5$、$\gamma=(-1)^k$、$J=S\circ\mathrm{conj}$（Hodge 共轭）在 $32$ 维空间上给出 KO-dim $(+1,+1,-1)$ 的符号组。

**但这一接触点在代数层面不成立**，必须如实记录两条否证：

1. **左作用不是共轭作用。** NCG 的公理是代数级的：在 $\Lambda^2\mathbb C^3$（$\bar3$）上，$A_F$ 的左作用应为 $a\mapsto\bar a$，而外代数的自然作用是 $a\mapsto\Lambda^2(a)$。对酉元二者一致（$SU(3)$ 上 $\Lambda^2(u)=\det(u)u^{-T}=\bar u$）；对代数元素不一致（$a=\mathrm{diag}(1,2,3)$ 时 $\Lambda^2(a)=\mathrm{diag}(2,3,6)$ 而 $\bar a=\mathrm{diag}(1,2,3)$）。因此"$\Lambda^\bullet\mathbb C^5$ 导出表示"在代数层面不成立。
2. **额外 U(1) 与单态失配。** 自然的双分级作用生成 $u(3)\oplus u(2)$（13 维），超荷 $Y=-\tfrac13p+\tfrac12q$ 是其内的组合；额外的 $U(1)$ 在 $\nu_R^c=\Lambda^5$ 上带 $(p,q)=(3,2)$ 的相位，而在标准模型中两个中微子单态都是严格单态。

**⇒ 本文的记录是：$\Lambda^\bullet\mathbb C^5$ 与一代费米子空间的对应是表示论层面的巧合，不是代数层面的构造。** 非交换几何路线在本框架内的可行性因此是开放的，而不是被本文支持的。

### 9.4.8 两条方法论的否证

本文在核对两条外部路线时记录了两次"真空胜利"，它们的教训值得作为方法论留存。

第一，**"满足公理但什么都不产生"**。在谱三元组的检验中，若取 Majorana 扇区作为自由 Dirac 算子，三条公理全部满足——但这是因为 Majorana 双线性与整个 $A_F$ 对易，内涨落恒为零，不产生规范场与 Higgs。公理满足不蕴含物理内容。

第二，**"交换子小但群不对"**。交换子维数（无重数）只说明表示没有多余的重复，不说明规范群是标准模型群：$\mathbb C^{12}$ 的酉群与 $SU(3)\times SU(2)\times U(1)$ 维数相同而群不同；真正的判据是生成代数的结构与物理量子数逐项对上。

⇒ 判据必须是"生成代数的结构与物理量子数逐项对上"，不是"某个数字好看"。
'''

t = t.replace(anchor, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('已加 §9.4.7/9.4.8;', n0, '->', len(t))
