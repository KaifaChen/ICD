# -*- coding: utf-8 -*-
r"""高效版：A_F 交换子（按 Y 本征空间分块）。"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1,n+1) for c in combinations(range(n),k)]
idx = {tuple(b): i for i,b in enumerate(basis)}
dim = 32
Ydiag = np.array([-1/3,-1/3,-1/3,1/2,1/2])
Yv = np.array([sum(Ydiag[x] for x in b) for b in basis])
print('Y 本征值分布:')
uniq, counts = np.unique(np.round(Yv, 10), return_counts=True)
for u, c in zip(uniq, counts): print(f'  Y={u:+.4f}: {c} 态')

def lie_action(X):
    M = np.zeros((dim,dim))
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

# 生成元: u(3) 的 9 个 E_ab, u(2) 的 4 个 E_ab, 加上 Y
gens = []
for a_ in range(3):
    for b_ in range(3):
        X = np.zeros((5,5), dtype=complex); X[a_,b_] = 1.0
        gens.append(('color', a_, b_, lie_action(X)))
for a_ in range(3,5):
    for b_ in range(3,5):
        X = np.zeros((5,5), dtype=complex); X[a_,b_] = 1.0
        gens.append(('weak', a_, b_, lie_action(X)))
# 交换子: 分块（Y 本征空间）
blocks = {}
for i in range(dim):
    key = round(Yv[i], 10)
    blocks.setdefault(key, []).append(i)
total_dim = 0
print()
print('按 Y 本征空间分块的交换子维数:')
for key, inds in blocks.items():
    m = len(inds)
    # 在该块内，色/弱生成元的限制矩阵
    gs = []
    for name,a_,b_,G in gens:
        Gb = G[np.ix_(inds, inds)]
        if np.abs(Gb).max() > 1e-12:
            gs.append(Gb)
    # 求与所有 Gb 对易的 m×m 矩阵空间维数
    # 构造实线性系统: [M,Gb]=0
    rows = []
    for Gb in gs:
        op = np.kron(Gb.T, np.eye(m)) - np.kron(np.eye(m), Gb)
        rows.append(op)
    if not rows:
        d = m*m  # 无约束
    else:
        T = np.vstack(rows)
        Tr = np.vstack([T.real, T.imag]) if np.iscomplexobj(T) else T
        Tr2 = np.vstack([np.hstack([T.real, -T.imag]), np.hstack([T.imag, T.real])])
        s = np.linalg.svd(Tr2, compute_uv=False)
        d = int(np.sum(s < 1e-7))
    print(f'  Y={key:+.4f} ({m} 态): 交换子实维数 {d}')
    total_dim += d
print(f'\n总交换子实维数 = {total_dim}（32x32 复矩阵 = 2048 实维）')
print('预期（6 个不可约表示 + 反粒子 6 个 = 12 个标量 + 可能的额外）: 12 实维?')
print('注: 每个不可约表示给 1 复维 = 2 实维; 6+6=12 个 irrep → 24 实维')
