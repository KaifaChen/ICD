# -*- coding: utf-8 -*-
r"""读各章结论的手递句与章结构，核对链条。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
# 章标题
print('=== 章标题 ===')
for m in re.finditer(r'^# 第[一二三四五六七八九十]+章[^\n]*', t, re.M):
    print(' ', m.group(0))
print()
# 各章最后 500 字
heads = [m.start() for m in re.finditer(r'^# 第[一二三四五六七八九十]+章', t, re.M)]
ends = heads[1:] + [t.find('# 附录 A')]
for i, (h, e) in enumerate(zip(heads, ends)):
    seg = t[h:e]
    print(f'=== 第{i+1}章末 ===')
    print('  ...', seg[-420:].replace('\n',' '))
    print()
