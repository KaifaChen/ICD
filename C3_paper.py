# -*- coding: utf-8 -*-
r"""C3 结果写入 §6.5.5：拉回形状一致、归一化参数依赖 ⇒ 类比。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '这一对应是结构类比，不是定理。边界：归一化（$g_{\\rm Fisher}=4\\,\\mathrm{Re}\\,Q$ 的因子四、$F=-2\\,\\mathrm{Im}\\,Q$ 的因子二、量纲桥）；非阿贝尔的协变导数 $\\nabla^{(e)}$ 未构造。'
new = '这一对应是结构类比，不是定理。独立的拉回检验给出：把 $\\Omega$ 沿场 $W(x)$ 拉回，得到的二维形式与 Berry 曲率同形（都是立体角形式 $\\propto\\sin\\theta$），但归一化依赖模型参数（两能级开放系统：比值 $=-16/\\gamma$，随弛豫率 $\\gamma$ 变化），不是普适常数。因此 $\\Omega$ 的物理意义是态空间的辛型响应矩阵（$D^{-1}L$ 的反对称部分），不是参数空间的曲率。边界：归一化（$g_{\\rm Fisher}=4\\,\\mathrm{Re}\\,Q$ 的因子四、$F=-2\\,\\mathrm{Im}\\,Q$ 的因子二、量纲桥）；非阿贝尔的协变导数 $\\nabla^{(e)}$ 未构造。'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
