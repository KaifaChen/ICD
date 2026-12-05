# -*- coding: utf-8 -*-
r"""列出 v7.1 中"收口/缺口/死"的全部上下文，供改写。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
for kw in ['收口', '缺口', '死']:
    print('=====', kw, '=====')
    for m in re.finditer(kw, t):
        k = m.start()
        print('  ...', t[max(0,k-70):k+70].replace('\n',' '))
    print()
