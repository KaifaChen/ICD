# -*- coding: utf-8 -*-
r"""修正平稳分布的计算：用线性方程组 (P^T - I)p=0, sum p = 1。"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)

def stationary(P):
    n = P.shape[0]
    A = P.T - np.eye(n)
    A[-1, :] = 1.0
    b = np.zeros(n); b[-1] = 1.0
    p = np.linalg.solve(A, b)
    return p

def build(edges, n):
    M = np.zeros((n, n))
    for (i, j, w) in edges:
        M[i, j] = w
    return M

# ---------- 5 顶点环三类驱动 ----------
V = 5
beta = 1.0; c = 2.0
Hv = np.array([0.0, 0.5, 1.0, 1.5, 2.0])

def ring_edges(fun):
    e = []
    for i in range(V):
        j = (i + 1) % V
        fij = fun(i, j)
        e.append((i, j, np.exp(fij / 2)))
        e.append((j, i, np.exp(-fij / 2)))
    return e

def f_cycle(i, j):  return c
def f_grad(i, j):   return -beta * (Hv[j] - Hv[i])
def f_mix(i, j):    return -beta * (Hv[j] - Hv[i]) + c

for name, fun in [('(a) 纯循环', f_cycle), ('(b) 纯梯度', f_grad), ('(c) 混合', f_mix)]:
    M = build(ring_edges(fun), V)
    P = M / M.sum(axis=1, keepdims=True)
    p = stationary(P)
    print(name, ' pi =', np.round(p, 5), ' log pi =', np.round(np.log(p), 4))

# Hodge 恰当部分
def hodge(M):
    n = M.shape[0]
    E = [(i, j) for i in range(n) for j in range(i + 1, n)
         if M[i, j] > 1e-15 or M[j, i] > 1e-15]
    f = np.where(M > 0, np.log(np.where(M > 0, M, 1) / np.where(M.T > 0, M.T, 1)), 0.0)
    A = np.zeros((len(E), n)); bvec = np.zeros(len(E))
    for r, (i, j) in enumerate(E):
        A[r, j] += 1.0; A[r, i] -= 1.0
        bvec[r] = f[i, j]
    phi, *_ = np.linalg.lstsq(A, bvec, rcond=None)
    resid = A @ phi - bvec
    return phi, np.linalg.norm(resid)

print()
for name, fun in [('(a) 纯循环', f_cycle), ('(b) 纯梯度', f_grad), ('(c) 混合', f_mix)]:
    M = build(ring_edges(fun), V)
    phi, res = hodge(M)
    print(name, ' 恰当部分 phi =', np.round(phi - phi[0], 4), ' 残差 =', '%.2e' % res)

# ---------- 5.4 容器平稳分布 ----------
sizes = [4, 2, 2, 2, 2]
N = sum(sizes)
well = np.array([a for a, s in enumerate(sizes) for _ in range(s)])
mu, gam = 1.0, 0.1
W = np.zeros((N, N))
for a, s in enumerate(sizes):
    idx = np.where(well == a)[0]
    for i in idx:
        for j in idx:
            if i != j:
                W[i, j] = mu / (s - 1)
for a in range(5):
    b = (a + 1) % 5
    ia = np.where(well == a)[0]; ib = np.where(well == b)[0]
    for i in ia:
        for j in ib:
            W[i, j] += gam / len(ib)
P = W / W.sum(axis=1, keepdims=True)
pi = stationary(P)
print()
print('容器 平稳分布（按井求和）:', [round(pi[np.where(well == a)[0]].sum(), 6) for a in range(5)])
print('容器 井内分布:', [round(v, 6) for v in pi])
