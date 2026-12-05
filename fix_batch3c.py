# -*- coding: utf-8 -*-
r"""批次 3c：修 §4.2 的 F 公式符号（-i[A,A]）。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
old = 'F_{\\mu\\nu} = \\partial_\\mu A_\\nu-\\partial_\\nu A_\\mu+[A_\\mu,A_\\nu]$ 的取值也是反厄米的。'
new = 'F_{\\mu\\nu} = \\partial_\\mu A_\\nu-\\partial_\\nu A_\\mu-\\mathrm{i}[A_\\mu,A_\\nu]$ 的取值也是反厄米的。'
if old in t:
    t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
    print('§4.2 曲率符号已修正')
else:
    print('未找到')
# 最终完整性检查
import re
print('总字符:', len(t))
print('行内 $ 配平检查:')
lines = t.split('\n'); inb=False; bad=0
for i,l in enumerate(lines):
    if l.strip()=='$$': inb = not inb; continue
    if inb: continue
    if l.count('$')%2: bad+=1
print('  不配平行数:', bad)
print('$$ 行数:', sum(1 for l in lines if l.strip()=='$$'))
