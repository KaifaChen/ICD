# -*- coding: utf-8 -*-
r"""v7.1 Witten 段修正：Tr((-1)^N e^{-tL}) 恒为 0（L=H(2N)H ≠ 2N），删除错误等式。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = (r"另一个结构量是分级迹：$\mathrm{Tr}\,(-1)^N e^{-tL_{Q_5}}=(1-e^{-2t})^5$，$t\to0$ 时为零、$t\to\infty$ 时为一；"
       r"因此 $Q_5$ 的基态简并度为 $1$（只有一个基态，$k=0$ 的 Fock 真空）；"
       r"分级维度 $\mathrm{Tr}\,(-1)^N=0$（$16-16$）；"
       r"分级迹 $\mathrm{Tr}\,(-1)^N e^{-tL_{Q_5}}=\sum_k\binom{5}{k}(-1)^ke^{-2tk}=(1-e^{-2t})^5$ 是 Fock 数 $N=\sum_i a_i^\dagger a_i$ 的分级迹（二项式展开）。"
       r"这里没有超对称，分级迹随 $t$ 变化，$t\to\infty$ 的值 $1$ 只是基态简并度的类比，不是拓扑意义下的 Witten 指数。")
new = (r"另一个结构量是分级迹。注意 $L_{Q_5}=H(2N)H$ 与 $2N$ 只是相似，不是相等：$e^{-tL_{Q_5}}=H e^{-2tN}H$，故"
       "\n\n"
       r"$$\mathrm{Tr}\,(-1)^N e^{-tL_{Q_5}}=\mathrm{Tr}\bigl(H(-1)^NH\,e^{-2tN}\bigr)=0$$"
       "\n\n"
       r"对一切 $t$ 为零：$H(-1)^NH$ 是 Walsh 分级（全比特翻转 $X^{\otimes5}$），在 Fock 基下对角元全为零；"
       r"等价地，$e^{-tL}$ 在 Fock 基上的对角元为常数（立方体顶点传递性），分级求和相消。"
       r"而 $\sum_k\binom{5}{k}(-1)^ke^{-2tk}=(1-e^{-2t})^5$ 是 $\mathrm{Tr}\,((-1)^Ne^{-2tN})$ 的展开，不是 $\mathrm{Tr}\,((-1)^Ne^{-tL_{Q_5}})$。"
       r"$Q_5$ 只有唯一的基态（$k=0$ 的 Fock 真空），基态简并度为 $1$；分级维度 $\mathrm{Tr}\,(-1)^N=0$（$16-16$）。"
       r"这里没有超对称，本文不主张非零的 Witten 指数。")
print('count', t.count(old))
if t.count(old) == 1:
    t = t.replace(old, new)
    print('[OK] Witten 段重写')
else:
    print('[FAIL] 未唯一匹配')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
