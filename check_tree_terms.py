# -*- coding: utf-8 -*-
r"""核对逻辑树中的术语/编号与当前论文的一致性。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
print('味机:', t.count('味机'), '| 味景:', t.count('味景'))
print('k_BT 出现:', t.count('k_BT'))
for m in re.finditer(r'D_?0?\s*=\s*[^，。\n]{0,18}k_BT', t):
    print('  D=...k_BT:', m.group(0)[:40])
print()
print('§9.5 的"本文不声称"条目数:', len(re.findall(r'本文不声称', t)))
print('"八输入"/"8 输入":', t.count('八输入'), t.count('8 输入'))
print('"12 定理":', t.count('12 定理'), '| "12 项":', t.count('12 项'))
print()
# 核心定理表编号与内容
i = t.find('| 全局编号 |')
print(t[i:i+900])
