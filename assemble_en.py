# -*- coding: utf-8 -*-
r"""拼装 v7.1 英文版：part1..part12 → Information_Constrained_Dynamics_v7.1_EN.md
并做结构检查：式标签数/重复、$ 配平、标题层级、字符数。"""
import os, re, glob
D = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\EN_v71"
OUT = os.path.join(D, "Information_Constrained_Dynamics_v7.1_EN.md")
parts = [os.path.join(D, f"part{i}.md") for i in range(1, 13)]
missing = [p for p in parts if not os.path.exists(p)]
if missing:
    print("MISSING:", [os.path.basename(p) for p in missing]); raise SystemExit(1)
chunks = []
for p in parts:
    t = open(p, encoding='utf-8').read().strip()
    chunks.append(t)
full = "\n\n".join(chunks) + "\n"
open(OUT, 'w', encoding='utf-8', newline='').write(full)
print('written', OUT)
print('chars', len(full), '| lines', full.count('\n') + 1)
tags = re.findall(r'tag\{([0-9A-Za-z.]+)\}', full)
print('tags', len(tags), 'dups', len(tags) - len(set(tags)))
print('$ even', full.count('$') % 2 == 0, '| $$ even', full.count('$$') % 2 == 0)
print('bold', full.count('**'))
h1 = re.findall(r'^# [^\n]+', full, re.M)
h2 = re.findall(r'^## [^\n]+', full, re.M)
print('H1', len(h1), '| H2', len(h2))
for h in h1: print('  ', h[:90])
