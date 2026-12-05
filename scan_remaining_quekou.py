# -*- coding: utf-8 -*-
r"""剩余 缺口 上下文。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
for m in re.finditer('缺口', t):
    k = m.start()
    print('...', repr(t[max(0,k-120):k+120]))
    print()
