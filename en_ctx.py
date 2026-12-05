# -*- coding: utf-8 -*-
r"""一致性修复前的上下文检查。"""
import re
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\Information_Constrained_Dynamics_v7.1_EN.md"
t = open(p, encoding='utf-8').read()
for kw, pat in [('this work', r'\bthis work\b'), ('the paper', r'\bthe paper\b'),
                ('Section', r'\bSection \d'), ('eq.', r'\beq\.'), ('QGT', r'QGT')]:
    print(f'===== {kw} =====')
    for m in re.finditer(pat, t):
        k = m.start(); print('  ...', t[max(0,k-80):k+80].replace('\n',' '))
    print()
