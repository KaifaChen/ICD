# -*- coding: utf-8 -*-
r"""核对《计数口径裁决申请》：K_N 恒等式、味机商链、论文两处计数。"""
import os, re
import numpy as np

print('='*66)
print('1. K_N 恒等式（数学核验）')
print('='*66)
for N in range(2, 8):
    E = N*(N-1)//2
    rank = E - N + 1
    ang = N*(N-1)//2
    cp = (N-1)*(N-2)//2
    print(f'  N={N}: 边数 E={E}, 回路秩 E-N+1={rank} | 角 N(N-1)/2={ang}, CP (N-1)(N-2)/2={cp} | 一致: {"✓" if (E==ang and rank==cp) else "✗"}')

print()
print('='*66)
print('2. 味机商链：三块之间的块间边')
print('='*66)
# 论文的三块 M1={0,1}, M2={2,3}, M3={4}；边 0-1,1-0,2-3,3-2,1-4,4-2,3-0
edges = [(0,1),(1,0),(2,3),(3,2),(1,4),(4,2),(3,0)]
blocks = {0:1, 1:1, 2:2, 3:2, 4:3}
inter = []
for (i,j) in edges:
    if blocks[i] != blocks[j]:
        inter.append((blocks[i], blocks[j]))
inter_u = sorted(set(inter))
print('  块间边（有向）:', inter)
print('  块间边（去重）:', inter_u, ' 数量:', len(inter_u))
# 回路秩：E - V + 1（对底层无向图，V=3）
E = len(set([tuple(sorted(e)) for e in inter_u]))
print(f'  底层无向图的边数: {E}, 回路秩 = {E}-3+1 = {E-3+1}')

print()
print('='*66)
print('3. 论文的两处计数（原文）')
print('='*66)
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
i = t.find('### 5.6.4')
j = t.find('### 5.6.5')
seg = t[i:j]
print('--- §5.6.4 ---')
print(seg[:1500])
