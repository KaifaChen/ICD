# -*- coding: utf-8 -*-
r"""v7.1：从 Witten 段删除错误闭式 (1-e^{-2t})^5（只保留级数形式作为误认标识）。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
old = r"\sum_k\binom{5}{k}(-1)^ke^{-2tk}=(1-e^{-2t})^5$ 是"
new = r"\sum_k\binom{5}{k}(-1)^ke^{-2tk}$ 是"
print('found', t.count(old))
if t.count(old) == 1:
    t = t.replace(old, new)
    print('[OK]')
else:
    print('[FAIL]')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('(1-e^{-2t})^5 remaining', t.count('(1-e^{-2t})^5'))
print('chars', len(t))
