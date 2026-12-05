# -*- coding: utf-8 -*-
r"""核对 H4 报告的两个断言：
(1) 交换子 pi(A)' 维数 = 6；
(2) pi(b) 是否"不是块对角"（按外代数次数 k 分块）。
"""
import numpy as np
from itertools import combinations

states = []
for k in range(6):
    for S in combinations(range(5), k):
        v = 0
        for i in S: v |= (1 << i)
        states.append((v, k))
states.sort()
dim = 32
deg = np.array([k for v, k in states])
def annihilation(i):
    A = np.zeros((dim, dim))
    for col, (v, k) in enumerate(states):
        if (v >> i) & 1:
            sign = (-1) ** bin(v & ((1 << i) - 1)).count('1')
            row = states.index((v ^ (1 << i), k - 1))
            A[row, col] = sign
    return A
a = [annihilation(i) for i in range(5)]
ad = [x.T for x in a]
pi = {}
for i in range(5):
    for j in range(5):
        pi[(i, j)] = ad[i] @ a[j]

Herm = []
for i in range(dim):
    E = np.zeros((dim, dim), dtype=complex); E[i, i] = 1; Herm.append(E)
for i in range(dim):
    for j in range(i + 1, dim):
        E = np.zeros((dim, dim), dtype=complex); E[i, j] = 1; E[j, i] = 1; Herm.append(E)
        E = np.zeros((dim, dim), dtype=complex); E[i, j] = 1j; E[j, i] = -1j; Herm.append(E)
Harr = np.array([H.reshape(-1) for H in Herm])   # 1024 x 1024

# 每个 P：B[j] = vec([H_j, P])，实系统 [Re; Im]
blocks = []
for key, P in pi.items():
    B = np.array([(H @ P - P @ H).reshape(-1) for H in Herm])  # 1024 x 1024 (行=基, 列=分量)
    # 约束值 = B^T x = 0 → 用 B 的转置作为系数矩阵： (1024分量 x 1024未知)
    Bt = B.T
    blocks.append(np.vstack([Bt.real, Bt.imag]))
A = np.vstack(blocks)
print('约束矩阵形状 =', A.shape)
u, s, vt = np.linalg.svd(A, full_matrices=False)
tol = max(A.shape) * np.finfo(float).eps * max(s) * 10
rank = int(np.sum(s > tol))
print(f'rank = {rank}; 交换子（Hermitian X，实系数）维数 = {len(Herm) - rank}  （期望 6）')

blocks_k = [np.where(deg == k)[0] for k in range(6)]
def blockoff(P):
    mx = 0
    for k in range(6):
        for l in range(6):
            if k != l and len(blocks_k[k]) and len(blocks_k[l]):
                mx = max(mx, np.linalg.norm(P[np.ix_(blocks_k[k], blocks_k[l])]))
    return mx
mx_off = max(blockoff(P) for P in pi.values())
print(f'max 非块对角分量（按 k 分块）= {mx_off:.3e}  （0 ⇒ pi(b) 全部块对角）')
print(f'span{{pi(E_ij)}} 维数 = {np.linalg.matrix_rank(np.array([P.reshape(-1) for P in pi.values()]).T)}  （期望 25）')
