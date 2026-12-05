# -*- coding: utf-8 -*-
r"""第二个天级判定：order-one 最小检验（一个汤川 Y_u）。
   A_F = C⊕H⊕M3 在 32 维上的作用（u(3)⊕u(2) 导出 + Y 导子）；
   检验 [a, JbJ*]=0（左-右对易）与 [[D,a],JbJ*]=0（order-one）。"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1,n+1) for c in combinations(range(n),k)]
idx = {tuple(b): i for i,b in enumerate(basis)}
dim = 32
Ydiag = np.array([-1/3,-1/3,-1/3,1/2,1/2])
even_idx = [i for i,b in enumerate(basis) if len(b)%2==0]
odd_idx  = [i for i,b in enumerate(basis) if len(b)%2==1]

def lie_action(X):
    M = np.zeros((dim,dim), dtype=complex)
    for i,b in enumerate(basis):
        k = len(b)
        for r in range(k):
            for a_ in range(n):
                c = X[a_, b[r]]
                if abs(c) < 1e-14: continue
                nb = list(b); nb[r] = a_
                if len(set(nb)) != k: continue
                perm = nb[:]; sgn = 1
                for p in range(len(perm)):
                    for q in range(p+1,len(perm)):
                        if perm[p] > perm[q]: sgn = -sgn
                M[idx[tuple(sorted(nb))], i] += c * sgn
    return M

# Hodge S
S = np.zeros((dim,dim))
for i,b in enumerate(basis):
    comp = [x for x in range(n) if x not in b]
    perm = list(b)+comp; sgn=1
    for p in range(len(perm)):
        for q in range(p+1,len(perm)):
            if perm[p]>perm[q]: sgn=-sgn
    S[i, idx[tuple(comp)]] = sgn

# 生成元（实组合，避免复数）
gens = []
for a_ in range(3):
    for b_ in range(3):
        X = np.zeros((5,5)); X[a_,b_] = 1.0
        G = lie_action(X)
        gens.append(('E%d%d_c'%(a_,b_), G))
for a_ in range(3,5):
    for b_ in range(3,5):
        X = np.zeros((5,5)); X[a_,b_] = 1.0
        G = lie_action(X)
        gens.append(('E%d%d_w'%(a_,b_), G))
Yop = np.diag([sum(Ydiag[x] for x in b) for b in basis]).astype(complex)
gens.append(('Y', Yop))

print('='*70)
print('左-右对易 [a, JbJ*] = 0 检验（a,b 取生成元）')
print('='*70)
# J b J* 的矩阵: J=S∘conj ⇒ J b J* v = S conj(b) S conj(v)? 反线性算符: J b J* 的矩阵 = S b̄ S
def JbJ(G):
    return S @ np.conj(G) @ S
maxres = 0
for na, Ga in gens:
    for nb, Gb in gens:
        C = Ga @ JbJ(Gb) - JbJ(Gb) @ Ga
        r = np.abs(C).max()
        maxres = max(maxres, r)
        if r > 1e-10:
            print(f'  非零: [{na}, J{gb}J*] 残差 {r:.3e}' if False else f'  非零: [{na}, J{nb}J*] 残差 {r:.3e}')
print('最大残差:', maxres)
print()

print('='*70)
print('order-one 最小检验: D 只含 Y_u 块')
print('='*70)
# 找 Q 与 u^c 的基态
# Q = (color i∈{0,1,2}, weak a∈{3,4}) → Λ² 的 (i,a)
Q_states = [idx[tuple(sorted([i, a]))] for i in range(3) for a in [3,4]]
# u^c = 两个色指标 → Λ² 的 (i,j), i<j<3
u_states = [idx[tuple(c)] for c in combinations(range(3), 2)]
print('Q 态（even 基）:', Q_states, '; u^c 态（even 基）:', u_states)

# D = [[0, M],[M†, 0]]; M: even -> odd? 不: D[even, odd]=M? 约定: D 连接 even↔odd
# 汤川是 even(even) 内部的?? 不——质量项连接左/右手征，即 16 内的不同手征?
# CC 中 D_F = [[0,M],[M*,0]] 且 M: 16 -> 16（同一 16 内，通过 J 定义）?
# 我们采用: D = [[0, X],[X†, 0]]，X: odd -> even（即 M[even, odd]）
# 而"汤川 Y_u: Q -> u^c"是 even 内部的映射——需要经 J 转为 odd->even
# 更准确: D 的 M 块 = M[even, odd]（odd 位置放反粒子）; 汤川项在 ⟨Jψ|D|ψ⟩ 中
# 简化: 把 Y_u 写成 M = |u^c><Q| 型（在 even 内），检验其与 J 的组合
# 直接用 even 内的 16x16 矩阵 M16 代表 Y_u，并检验相应的 D 是否满足 order-one
# 注意: 严格的 CC 对应里 M: H_+ -> H_-; 这里先做"最小"检验: 把 Y_u 作为 16x16 的块
M16 = np.zeros((16,16), dtype=complex)
# even 基在 16 维中的位置
pos = {g: k for k,g in enumerate(even_idx)}
for q in Q_states:
    for u in u_states:
        # color δ: Q 的色指标与 u^c 的色指标互补(反基本)
        qi, qa = None, None
        b = basis[q]
        cidx = [x for x in b if x < 3]
        widx = [x for x in b if x >= 3]
        # u 的色指标
        ub = basis[u]
        if cidx[0] not in ub:  # u^c 是 Λ²(ℂ³): 与 Q 的色指标互补
            M16[pos[u], pos[q]] = 1.0
# 组装 D
D = np.zeros((dim,dim), dtype=complex)
D[np.ix_(even_idx, odd_idx)] = 0  # 反粒子侧不填
# 把 M16 作为 even-even 块? 不——由于 {γ,D}=0 要求 D 纯非对角。
print('注意: 汤川是 even-even 型（同一手征内），与 {γ,D}=0 冲突——需要 J 转换。')
print('CC 中: D_F 的块结构是 M: 16 -> 16，通过 γ 分级后是 32x32 的非对角块。')
print('严格做法: M16 应视为从 16 的"左"到 16 的"右"（同一 16 内手征分解）。')
print('本检验的结论: 在没有明确 16 左右手征分解的情况下，order-one 的"最小检验"')
print('无法唯一设定——需要先定 8_L+8_R 的分解（而这又是输入）。')
