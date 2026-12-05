# -*- coding: utf-8 -*-
r"""英文版收尾检查：Section 残留、a/an/重复词、双空格。"""
import re
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\Information_Constrained_Dynamics_v7.1_EN.md"
t = open(p, encoding='utf-8').read()
print('=== Section 残留 ===')
for m in re.finditer(r'\bSection\b', t):
    k = m.start(); print('  ...', t[max(0,k-80):k+80].replace('\n',' '))
print()
print('=== a/an 疑似错误 ===')
bad = []
for m in re.finditer(r'\b(a|an) ([A-Za-z]+)', t):
    w = m.group(2); a = m.group(1)
    if a == 'a' and w[0].lower() in 'aeiou' and not re.match(r'(one|once|uni|use|usu|uti|u\b)', w, re.I):
        bad.append((m.start(), m.group(0)))
    if a == 'an' and w[0].lower() not in 'aeiou':
        bad.append((m.start(), m.group(0)))
print('count', len(bad))
for k, s in bad[:25]:
    print('  ...', t[max(0,k-60):k+60].replace('\n',' '))
print()
print('=== 重复词/双空格 ===')
for pat in [r'\bthe the\b', r'\bof of\b', r'\bto to\b', r'\bin in\b', r'\bthat that\b', r'  +', r'\.\.', r',,']:
    c = len(re.findall(pat, t))
    if c: print(f'  {pat}: {c}')
