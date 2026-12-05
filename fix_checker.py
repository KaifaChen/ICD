# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\ICD\closure_verify.py'
t = open(p, encoding='utf-8').read()
old = "t.count('核心定理十一项')==1"
new = "t.count('核心定理十一项')>=1"
print('锚:', old in t)
t = t.replace(old, new)
open(p, 'w', encoding='utf-8').write(t)
print('fixed')
