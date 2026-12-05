# -*- coding: utf-8 -*-
r"""归一化对接：附录 E 补 g 的约定说明（g = Re Q = Fisher/4）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '两个对象不可混用：本文正文的四项链用逐边标量（附录 A），本附录的迹恒等式用矩阵 QGT。'
new = '两个对象不可混用：本文正文的四项链用逐边标量（附录 A），本附录的迹恒等式用矩阵 QGT。\n\n同样需要固定度规的归一化。本附录的 $g$ 指量子几何张量的实部，即 $g=\\mathrm{Re}\\,Q$（单量子比特 $g_{\\theta\\theta}=1/4$）；正文 §6.2 的度规 $g$ 指 Fisher 度规，二者差因子四：$g_{\\rm Fisher}=4g=4\\,\\mathrm{Re}\\,Q$（§6.5.4 的 (6.16b)）。本附录的公式全部用前者；正文的物理度规用后者。'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
