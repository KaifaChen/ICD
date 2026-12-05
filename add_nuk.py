# -*- coding: utf-8 -*-
r"""§6.5.5 补 νk 展开结果（线索三）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '边界：归一化（$g_{\\rm Fisher}=4\\,\\mathrm{Re}\\,Q$ 的因子四、$F=-2\\,\\mathrm{Im}\\,Q$ 的因子二、量纲桥）；非阿贝尔的协变导数 $\\nabla^{(e)}$ 未构造；核的 $(k,\\nu)$ 依赖如何给出非绝热的修正，本文不展开。'
new = '边界：归一化（$g_{\\rm Fisher}=4\\,\\mathrm{Re}\\,Q$ 的因子四、$F=-2\\,\\mathrm{Im}\\,Q$ 的因子二、量纲桥）；非阿贝尔的协变导数 $\\nabla^{(e)}$ 未构造。\n\n非绝热项的一步。把核展开到 $\\nu k$ 阶：单通道标量核给出 $K=[(A-Dk^2)^2+(vk-\\nu)^2]/Q$，$\\nu k$ 交叉系数为 $-2v/Q$（实数，频率–动量混合），核本身为实、无虚部，因此没有 $RF^2$ 型项；多通道矩阵核的 $\\nu k$ 项为 $\\mathrm i\\nu k\\,\\Omega_1$，其中 $\\Omega_1=Q^{-1}L_1-L_1^{\\mathsf T}Q^{-1}$ 反对称（反 Hermitian，属响应扇区）。两种情形都不出现"守恒流的线性顶点"，因此 $\\nu k$ 阶的交叉项仍是混合，不是最小耦合——这与 §6.5.4 的 C1a 结果一致。'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
