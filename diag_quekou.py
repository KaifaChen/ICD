# -*- coding: utf-8 -*-
r"""诊断剩余 缺口 的精确码点。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
for m in re.finditer('缺口', t):
    k = m.start()
    seg = t[k-4:k+12]
    print('seg:', seg)
    print('codepoints:', [hex(ord(c)) for c in seg])
    print()
