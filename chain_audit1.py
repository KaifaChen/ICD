# -*- coding: utf-8 -*-
r"""推导链审计（第一遍）：抽取各章结论的传递句与主链环。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
import re
print('=== 章末"交给/用于"传递句 ===')
for m in re.finditer(r'[^。\n]{0,80}(交给第[一二三四五六七八九十]+章|用于第[一二三四五六七八九十]+章|将在第[一二三四五六七八九十]+章)[^。\n]{0,120}。', t):
    print('  -', m.group(0)[:180])
print()
print('=== "由...给出/导出" 的主链声明（抽样） ===')
keys = ['恰当部给出', '调和部给出', '由外代数', '复化给出', '非阿贝尔曲率', '谱作用量', '两耦合',
        '16/24', '24 势', '标度律给出', '两个能标']
for kw in keys:
    for m in re.finditer(r'[^。\n]{0,60}' + re.escape(kw) + r'[^。\n]{0,100}。', t):
        s = m.group(0)
        if len(s) < 220:
            print(f'  [{kw}]', s[:200])
            break
