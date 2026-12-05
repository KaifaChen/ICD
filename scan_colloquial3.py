# -*- coding: utf-8 -*-
r"""列出 反正/吃掉/好看/跑到 的上下文。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
for kw in ['反正', '吃掉', '好看', '跑到', '钉死']:
    print('=====', kw, '=====')
    for m in re.finditer(kw, t):
        k = m.start()
        print('  ...', t[max(0,k-90):k+90].replace('\n',' '))
    print()
