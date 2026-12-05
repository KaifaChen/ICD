# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '图级的交叉项 $g_W=\\sum_e\\delta_s\\delta_a(1/w_{ij}-1/w_{ji})$ 是二次混合项'
new = '图级的交叉项 $g_W=\\sum_e\\delta_s\\delta_a(1/w_{ij}-1/w_{ji})$（$\\delta_s$、$\\delta_a$ 为对合 $W\\mapsto W^{\\mathsf T}$ 下的对称与反对称扰动）是二次混合项'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('字符:', n0, '->', len(t))
