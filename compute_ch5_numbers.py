# -*- coding: utf-8 -*-
r"""计算第五章需要的具体数值：
   1) 五井容器（12 态，井大小 4,2,2,2,2，环状连接，μ=1, γ=0.1）的行和与可集总偏差；
   2) 三类驱动的平稳分布（纯循环/纯梯度/混合），检验景观=恰当部分；
   3) 井与曲率的具体数值。
"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)

# ---------- 5.4 容器 ----------
sizes = [4, 2, 2, 2, 2]
N = sum(sizes)
well = np.zeros(N, dtype=int)
k = 0
for a, s in enumerate(sizes):
    for _ in range(s):
        well[k] = a
        k += 1
mu, gam = 1.0, 0.1
W = np.zeros((N, N))
# 井内：完整图，速率 mu/(size-1)
for a, s in enumerate(sizes):
    idx = np.where(well == a)[0]
    for i in idx:
        for j in idx:
            if i != j:
                W[i, j] = mu / (s - 1)
# 井间：环状，速率 gam
for a in range(5):
    b = (a + 1) % 5
    ia = np.where(well == a)[0]
    ib = np.where(well == b)[0]
    for i in ia:
        for j in ib:
            W[i, j] += gam / len(ib)
# 平稳分布：对角化，取 lambda=0 的右本征向量
evals, evecs = np.linalg.eig(W.T)
idx0 = np.argmin(np.abs(evals))
pi = np.real(evecs[:, idx0])
pi = pi / pi.sum()
# 行和条件检验
T = W.copy()
row = T.sum(axis=1, keepdims=True)
P = T / row
maxdev = 0.0
for a in range(5):
    ia = np.where(well == a)[0]
    for b in range(5):
        ib = np.where(well == b)[0]
        sums = P[np.ix_(ia, ib)].sum(axis=1)
        maxdev = max(maxdev, sums.max() - sums.min())
print('=== 5.4 容器 ===')
print('状态数 N =', N)
print('可集总最大偏差 =', '%.3e' % maxdev)
print('平稳分布（按井求和）:', [round(pi[np.where(well==a)[0]].sum(), 6) for a in range(5)])

# 谱：慢模数
ev = np.sort(np.real(np.linalg.eigvals(W)))
nz = ev[np.abs(ev) > 1e-9]
nz_sorted = np.sort(np.abs(nz))
print('非零本征值（按绝对值）:', np.round(nz_sorted, 4))
print('慢模数（|lambda|<0.5）:', int(np.sum(nz_sorted < 0.5)))

# ---------- 5.2.4 三类驱动 ----------
print()
print('=== 5.2.4 三类驱动（5 顶点环） ===')
V = 5
def build(W_edges):
    M = np.zeros((V, V))
    for (i, j, w) in W_edges:
        M[i, j] = w
    return M
def stationary(M):
    evals, evecs = np.linalg.eig(M.T)
    i0 = np.argmin(np.abs(evals))
    p = np.real(evecs[:, i0]); p = p / p.sum()
    return p

# (a) 纯循环：每条边 f = c => W_ij/W_ji = e^c
c = 2.0
edges_c = []
for i in range(V):
    j = (i + 1) % V
    edges_c.append((i, j, 1.0 * np.exp(c / 2)))
    edges_c.append((j, i, 1.0 * np.exp(-c / 2)))
M_c = build(edges_c)
p_c = stationary(M_c)
print('(a) 纯循环: pi =', np.round(p_c, 4), '  log pi =', np.round(np.log(p_c), 4))

# (b) 纯梯度：W_ij/W_ji = e^{-beta(H_j-H_i)}
Hv = np.array([0.0, 0.5, 1.0, 1.5, 2.0])
beta = 1.0
edges_g = []
for i in range(V):
    j = (i + 1) % V
    fij = -beta * (Hv[j] - Hv[i])
    edges_g.append((i, j, np.exp(fij / 2)))
    edges_g.append((j, i, np.exp(-fij / 2)))
M_g = build(edges_g)
p_g = stationary(M_g)
print('(b) 纯梯度: pi =', np.round(p_g, 6), '  -beta*H =', np.round(-beta * (Hv - Hv[0]), 4), '  log pi =', np.round(np.log(p_g), 4))

# (c) 混合：梯度 + 循环
edges_m = []
for i in range(V):
    j = (i + 1) % V
    fij = -beta * (Hv[j] - Hv[i]) + c
    edges_m.append((i, j, np.exp(fij / 2)))
    edges_m.append((j, i, np.exp(-fij / 2)))
M_m = build(edges_m)
p_m = stationary(M_m)
print('(c) 混合:  pi =', np.round(p_m, 6), '  log pi =', np.round(np.log(p_m), 4))

# 恰当部分（Hodge）：解 div(f - dphi)=0
def hodge(M):
    f = np.log(M / M.T)
    # 只取上三角边
    E = [(i, j) for i in range(V) for j in range(i + 1, V) if M[i, j] > 1e-15 or M[j, i] > 1e-15]
    # 最小二乘：f_e = phi_j - phi_i （沿 j>i 方向取 i->j）
    # 固定 phi_0 = 0
    A = np.zeros((len(E), V)); bvec = np.zeros(len(E))
    for r, (i, j) in enumerate(E):
        A[r, j] += 1.0
        A[r, i] -= 1.0
        bvec[r] = f[i, j]
    phi, *_ = np.linalg.lstsq(A, bvec, rcond=None)
    resid = A @ phi - bvec
    return phi, np.linalg.norm(resid)

for name, M in [('(a)循环', M_c), ('(b)梯度', M_g), ('(c)混合', M_m)]:
    phi, res = hodge(M)
    print(name, ' 恰当部分 phi =', np.round(phi - phi[0], 4), ' 残差 =', '%.3e' % res)
