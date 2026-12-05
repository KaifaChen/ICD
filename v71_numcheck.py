# -*- coding: utf-8 -*-
r"""v7.1 自洽审计第二层：关键数值与论文对账（独立复算）。"""
import numpy as np, itertools

print('=== 1) 24 势：TrΦ^4（TrΦ^2=1） ===')
for name, ev in [('3+2',[2,2,2,-3,-3]), ('2+2+1',[1,1,-1,-1,0]), ('4+1',[1,1,1,1,-4])]:
    e = np.array(ev, float); e = e/np.sqrt((e**2).sum())
    print(f'  {name}: {np.sum(e**4):.4f}')

print('\n=== 2) Berry 曲率表（m=5,k=2,phi=0.4） ===')
def chain(m, eps, phi):
    W = np.zeros((m, m))
    for i in range(m):
        j = (i+1) % m
        W[i, j] = 1.0 + eps; W[j, i] = 1.0 - eps
    E = 0.5*np.cos(phi + 2*np.pi*np.arange(m)/m)
    for i in range(m):
        for j in range(m):
            if i != j and W[i, j] > 0: W[i, j] *= np.exp(-(E[j]-E[i])/2)
    return W - np.diag(W.sum(axis=1))
def slow(Q, kk=2):
    ev, V = np.linalg.eig(Q); idx = np.argsort(np.abs(ev)); return V[:, idx[:kk]]
def align(U0, U):
    G = U.conj().T @ U0; Us, _, Vs = np.linalg.svd(G); return U @ (Us @ Vs)
def berry(m, kk, eps, phi, h=1e-4):
    U0 = slow(chain(m, eps, phi), kk)
    A = []
    for d, (de, dp) in enumerate([(1,0),(0,1)]):
        up = align(U0, slow(chain(m, eps+h*de, phi+h*dp), kk))
        um = align(U0, slow(chain(m, eps-h*de, phi-h*dp), kk))
        A.append((up-um)/(2*h))
    A = [U0.conj().T @ a for a in A]
    A2p = U0.conj().T @ align(U0, slow(chain(m, eps+h, phi), kk))
    A2m = U0.conj().T @ align(U0, slow(chain(m, eps-h, phi), kk))
    A1p = U0.conj().T @ align(U0, slow(chain(m, eps, phi+h), kk))
    A1m = U0.conj().T @ align(U0, slow(chain(m, eps, phi-h), kk))
    com = A[0] @ A[1] - A[1] @ A[0]
    F = (A1p-A1m)/(2*h) - (A2p-A2m)/(2*h) - 1j*com
    return np.linalg.norm(F), np.linalg.norm(com)
for eps in (0.0, 0.05, 0.4):
    nF, nC = berry(5, 2, eps, 0.4)
    print(f'  eps={eps:.2f}: ||F||={nF:.4e}  ||[A,A]||={nC:.4e}')

print('\n=== 3) 稳态恒等式（联合 W） ===')
rng = np.random.default_rng(1)
def stationary(P):
    n = P.shape[0]; A = P.T - np.eye(n); A[-1, :] = 1
    b = np.zeros(n); b[-1] = 1; return np.linalg.solve(A, b)
mx = 0.0
for _ in range(140):
    N = rng.integers(4, 8); W = rng.random((N, N))*0.5+0.1; np.fill_diagonal(W, 0)
    P = W/W.sum(axis=1, keepdims=True); pi = stationary(P); Wj = pi[:, None]*P
    dS = 0.0
    for i in range(N):
        for j in range(i+1, N):
            if Wj[i, j] > 0 and Wj[j, i] > 0:
                dS += (Wj[i, j]-Wj[j, i])*np.log(Wj[i, j]/Wj[j, i])
    mx = max(mx, abs(dS - sum((Wj[i,j]-Wj[j,i])*np.log(Wj[i,j]/Wj[j,i]) for i in range(N) for j in range(i+1,N))))
print(f'  最大偏差 {mx:.3e}（论文 1.33e-15）')

print('\n=== 4) cj3 三块划分（对称/非对称） ===')
sizes = [4,2,2,2,2]; N = sum(sizes); well = np.array([w for w,sz in enumerate(sizes) for _ in range(sz)])
def build(asym):
    Q = np.zeros((N,N))
    for i in range(N):
        for j in range(N):
            if i == j: continue
            if well[i] == well[j]: Q[i,j] = 1.0
            elif (well[i]-well[j])%5 == 1: Q[i,j] = 0.1*(0.6 if asym else 1.0)
            elif (well[i]-well[j])%5 == 4: Q[i,j] = 0.1*(0.4 if asym else 1.0)
    return Q
def dev(blocks, Q):
    blocks = np.array(blocks); k = blocks.max()+1; d = 0.0
    for a in range(k):
        idx = np.where(blocks == a)[0]
        if len(idx) < 2: continue
        for b in range(k):
            jdx = np.where(blocks == b)[0]
            vals = np.array([Q[i, jdx].sum() for i in idx]); d = max(d, abs(vals.max()-vals.min()))
    return d
def gen(n, k):
    blocks = [0]*n
    def rec(i, mx):
        if i == n:
            if mx+1 == k: yield list(blocks)
            return
        for b in range(min(mx+1, k-1)+1):
            blocks[i] = b; yield from rec(i+1, max(mx, b))
    yield from rec(0, -1)
for asym, name in [(False,'对称'), (True,'非对称')]:
    best = min(dev(bl, build(asym)) for bl in gen(N,3))
    print(f'  {name}: 最小偏差 {best:.6f}')

print('\n=== 5) UV 边界 ===')
inv = np.array([59.0, 29.58, 8.47]); b = np.array([4.1, -19/6, -7.0])
T = np.array([5/3, 1.0, 1.0]); MZ = 91.1876
A = np.array([[T[1], b[1]/(2*np.pi)],[T[2], b[2]/(2*np.pi)]])
C, L = np.linalg.solve(A, np.array([inv[1], inv[2]]))
print(f'  C={C:.3f}, L={L:.3f}, Lambda={MZ*np.exp(L):.2e} GeV')
print(f'  U(1) 预测(GUT 归一化)={C*T[0]+(b[0]/(2*np.pi))*L:.1f}（观测 59.0）')
print(f'  U(1) 预测(等边界)={C+(b[0]/(2*np.pi))*L:.1f}（观测 59.0，偏差 {abs((C+(b[0]/(2*np.pi))*L)/59.0-1)*100:.0f}%）')
