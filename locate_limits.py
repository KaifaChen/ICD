# -*- coding: utf-8 -*-
r"""定位两处待补限定句的位置。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
print('=== 定理 2.5 段末 ===')
i = t.find('定理 2.5（条件陈述）')
print(repr(t[i:i+520]))
print()
print('=== 局部极小 上下文 ===')
for m in re.finditer('局部极小', t):
    k = m.start()
    print('  ...', t[max(0,k-120):k+100].replace('\n',' '))
print()
print('=== 命题 5.1 段 ===')
i = t.find('命题 5.1')
print(repr(t[i:i+500]))
