# -*- coding: utf-8 -*-
r"""修复 \rVert 被拆成回车的问题。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

# 情况： "$\lVert F" + "\r" + "Vert=..." 或 "$\lVert F\nVert=..."
t = t.replace('$\\lVert F\rVert=3.6\\times10^{-7}$', '$\\lVert F\\rVert=3.6\\times10^{-7}$')
# 处理被拆行的情况
lines = t.split('\n')
out = []
i = 0
while i < len(lines):
    if i + 1 < len(lines) and lines[i].rstrip().endswith('$\\lVert F') and lines[i+1].lstrip().startswith('Vert='):
        merged = lines[i].rstrip() + '\\rVert=' + lines[i+1].lstrip()[len('Vert='):]
        out.append(merged)
        i += 2
        print('合并修复:', merged[:120])
        continue
    out.append(lines[i])
    i += 1
t = '\n'.join(out)
open(p, 'w', encoding='utf-8').write(t)

# 检查
lines = t.split('\n'); inb = False; bad = 0
for l in lines:
    if l.strip() == '$$':
        inb = not inb; continue
    if inb: continue
    if l.count('$') % 2: bad += 1
print('剩余不配平:', bad, '; 总字符:', len(t))
