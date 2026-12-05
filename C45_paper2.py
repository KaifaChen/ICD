# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '相应地，$Q_5$ 的慢模是一粒子扇区（$k=1$ 的五重简并），这是"内容 $\\to$ 动力学"的谱连接，不给出三代，也不给出相互作用。'
new = old + '相似变换本身有具体形式：它就是五维 Walsh–Hadamard 变换 $H$（$H_{xy}=(-1)^{\\mathrm{popcount}(x\\wedge y)}/\\sqrt{32}$，正交），即 $L_{Q_5}=H\\,(2N)\\,H$——容器的拉普拉斯等于二倍费米数算子在 Hadamard 基下的对角化。另一个结构量是分级迹：$\\mathrm{Tr}\\,(-1)^N e^{-tL_{Q_5}}=(1-e^{-2t})^5$，$t\\to0$ 时为零、$t\\to\\infty$ 时为一；因此 $Q_5$ 的 Witten 指数（基态简并度）为 $1$——容器只有一个基态（$k=0$ 的 Fock 真空）。'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
