# -*- coding: utf-8 -*-
r"""统一最后 1 处 味景观 → 味机链。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
c = t.count('味景观')
print('味景观:', c)
t = t.replace('味景观', '味机链')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('味景 remaining:', t.count('味景'))
print('chars', len(t))
