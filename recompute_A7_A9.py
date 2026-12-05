# -*- coding: utf-8 -*-
r"""重算 §5.2.4 三类驱动的正确平稳分布（πQ=0），以及 §5.6.5 的精确枚举。"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)

# ---------- A7：三类驱动（πQ=0） ----------
V = 5; beta = 1.0; c = 2.0
H = np.array([0., .5, 1., 1.5, 2.])
def ring(fun):
    W = np.zeros((V, V))
    for i in range(V):
        j = (i+1) % V
        f = fun(i, j)
        W[i, j] = np.exp(f/2); W[j, i] = np.exp(-f/2)
    return W
def stat_W(W):
    Q = W - np.diag(W.sum(axis=1))
    u, s, vt = np.linalg.svd(Q.T)
    pi = np.abs(vt[-1]); return pi/pi.sum()
cases = {
 '纯循环': lambda i,j: c,
 '纯梯度': lambda i,j: -beta*(H[j]-H[i]),
 '混合':   lambda i,j: -beta*(H[j]-H[i]) + c,
}
print('=== A7：正确的平稳分布 ===')
pis = {}
for name, fun in cases.items():
    W = ring(fun); pi = stat_W(W); pis[name] = pi
    print(f'  {name}: {np.round(pi,4)}')
# 检验纯梯度是否等于 e^{-H}/Z
e = np.exp(-beta*H); e /= e.sum()
print('  e^{-H}/Z =', np.round(e,4), ' 与纯梯度一致:', np.allclose(pis['纯梯度'], e))
print('  ln pi+H 极差（纯梯度）:', '%.2e' % np.ptp(np.log(pis['纯梯度'])+H))

# ---------- A9：精确枚举 12 态容器的三块划分 ----------
print()
print('=== A9：精确枚举三块划分的可集总偏差 ===')
sizes = [4,2,2,2,2]; N = 12
well = np.array([a for a,s in enumerate(sizes) for _ in range(s)])
mu, gam = 1.0, 0.1
def buildW(directed=True):
    W = np.zeros((N,N))
    for a,s in enumerate(sizes):
        idx = np.where(well==a)[0]
        for i in idx:
            for j in idx:
                if i!=j: W[i,j] = mu/(s-1)
    for a in range(5):
        b = (a+1)%5
        ia = np.where(well==a)[0]; ib = np.where(well==b)[0]
        for i in ia:
            for j in ib: W[i,j] += gam/len(ib)
    if not directed:
        W = W + W.T
    return W
def dev_of(P, assign, nblk=3):
    d = 0.0
    for A in range(nblk):
        ia = np.where(assign==A)[0]
        if len(ia) < 2: continue
        for B in range(nblk):
            ib = np.where(assign==B)[0]
            sums = P[np.ix_(ia, ib)].sum(axis=1)
            d = max(d, sums.max()-sums.min())
    return d
# 枚举 3^12 划分（限制：块非空），用受限增长串
def partitions(n, k):
    a = [0]*n
    def rec(i, mx):
        if i == n:
            if mx == k-1: yield tuple(a)
            return
        for v in range(min(mx+2, k)):
            a[i] = v
            yield from rec(i+1, max(mx, v))
    yield from rec(0, -1)
for directed in [True, False]:
    W = buildW(directed)
    P = W/W.sum(axis=1, keepdims=True)
    best = 1e9; cnt_exact = 0
    for assign in partitions(N, 3):
        a = np.array(assign)
        if len(set(a)) < 3: continue
        d = dev_of(P, a)
        if d < best: best = d
        if d < 1e-12: cnt_exact += 1
    print(f'  {"有向" if directed else "双向"}：最小偏差 = {best:.4f}；精确可集总划分个数 = {cnt_exact}')
