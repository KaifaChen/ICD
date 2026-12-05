# -*- coding: utf-8 -*-
r"""§5.2.2：去重复 + 加非平衡范围限定。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '（全文统一采用这一符号约定）。因此，$\\varphi$ 的局部极小就是系统倾向于停留的位置。'
new = '（全文统一采用这一符号约定）。在非平衡驱动下这一对应是结构性的：$\\varphi$ 的极小给出系统倾向于停留的位置，但不保证与严格势的极小逐点相同；详细平衡情形下二者精确一致。'
print('count', t.count(old))
if t.count(old) == 1:
    t = t.replace(old, new)
    print('[OK]')
else:
    print('[FAIL]')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
