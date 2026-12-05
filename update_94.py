# -*- coding: utf-8 -*-
r"""按完整补入的内容更新 §9.4。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

old1 = '本文不声称十二态容器不存在可集总的三块划分——在双向环读法下存在精确划分 $\\{w_0\\},\\{w_1,w_4\\},\\{w_2,w_3\\}$；有向环读法下最小偏差为 $0.2$。此前版本给出的 $0.0909$/$0.0202$ 未复现。'
new1 = '本文不声称容器到味机存在可集总或非集总的桥——语料给出四重否证（精确 lumping 不存在 $0/86\\,526$；慢模维数只保留 $50\\%$；非 lumping 投影的 $\\varepsilon$-机无有限闭合；谱不交）。对完全对称的双向环（井间 $0.1/0.1$）存在精确三块划分，但本文采用语料的非对称环构造（$0.1\\times(0.6/0.4)$），其下不存在。'

old2 = '本文不声称解释宇宙学常数的量级。'
new2 = '本文不声称确定宇宙学常数的符号——单通道核给 AdS，全 MSR 核（号差 $2+,2-$）给 $c_0$ 可负、$\\Lambda$ 可正，两者未统一（见 §6.4.2）。'

old3 = '本文不声称预言宇宙学常数的符号。'
new3 = ''

for a, b in [(old1, new1), (old2, new2), (old3, new3)]:
    if a in t:
        t = t.replace(a, b, 1); print('[OK]', a[:30])
    else:
        print('[MISS]', a[:30])

open(p, 'w', encoding='utf-8').write(t)
print('完成; 总字符:', len(t))
