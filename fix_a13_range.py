# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
old = '对 $v\\ge1$：左端 $=3\\cosh^2v-2\\ge\\frac34e^{2v}-2$'
new = '对 $v\\ge2$：左端 $=3\\cosh^2v-2\\ge\\frac34e^{2v}-2$'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('字符:', len(t))
