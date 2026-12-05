# -*- coding: utf-8 -*-
r"""独立复算 1/5：Berry 曲率表与定理 4.6 的本征值条件。
   构造与语料 F_Berry曲率_正确构造.py 相同（环 + 驱动 eps + 能量调制 phi），
   但本脚本独立实现并额外做：本征值实/复判定、∥F∥ vs ∥[A,A]∥、A<1 检验。
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)

def chain(m, eps, phi):
    W = np.zeros((m, m))
    for i in range(m):
        j = (i+1) % m
        W[i, j] = 1.0 + eps
        W[j, i] = 1.0 - eps
    E = 0.5*np.cos(phi + 2*np.pi*np.arange(m)/m)
    for i in range(m):
        for j in range(m):
            if i != j and W[i, j] > 0:
                W[i, j] *= np.exp(-(E[j]-E[i])/2)
    return W - np.diag(W.sum(axis=1))

def slow_basis(Q, kk):
    ev, V = np.linalg.eig(Q)
    idx = np.argsort(np.abs(ev))
    return V[:, idx[:kk]], ev[idx[:kk]]

def align(U0, U):
    G = U.conj().T @ U0
    Usvd, _, Vsvd = np.linalg.svd(G)
    return U @ (Usvd @ Vsvd)

def berry(m, kk, eps, phi, h=1e-4):
    U0, ev = slow_basis(chain(m, eps, phi), kk)
    dU = []
    for d, (de, dp) in enumerate([(1,0),(0,1)]):
        up, _ = slow_basis(chain(m, eps+h*de, phi+h*dp), kk)
        um, _ = slow_basis(chain(m, eps-h*de, phi-h*dp), kk)
        up = align(U0, up); um = align(U0, um)
        dU.append((up-um)/(2*h))
    A = [U0.conj().T @ dU[d] for d in (0,1)]
    # ∂_1 A_2 - ∂_2 A_1
    A2p = slow_basis(chain(m, eps+h, phi), kk)[0]; A2m = slow_basis(chain(m, eps-h, phi), kk)[0]
    A1p = slow_basis(chain(m, eps, phi+h), kk)[0]; A1m = slow_basis(chain(m, eps, phi-h), kk)[0]
    U0c = U0
    A2p = U0c.conj().T @ align(U0c, A2p); A2m = U0c.conj().T @ align(U0c, A2m)
    A1p = U0c.conj().T @ align(U0c, A1p); A1m = U0c.conj().T @ align(U0c, A1m)
    dA2_de = (A2p-A2m)/(2*h); dA1_dp = (A1p-A1m)/(2*h)
    com = A[0] @ A[1] - A[1] @ A[0]
    F = dA1_dp - dA2_de - 1j*com
    return F, A, U0, ev

print('='*78)
print('A. 本征值实/复判定（m=3 与 m=5，phi=0.4）')
print('='*78)
for m in (3, 5):
    print(f'\n--- m={m} ---')
    print(f"{'eps':>6} {'本征值（非零）':>40} {'含复？':>6}")
    for eps in (0.0, 0.05, 0.1, 0.2, 0.4, 0.6):
        Q = chain(m, eps, 0.4)
        ev = np.linalg.eigvals(Q)
        ev = ev[np.argsort(np.abs(ev))][1:]  # 去掉 0
        imax = np.max(np.abs(ev.imag))
        print(f"{eps:6.2f} {str(np.round(ev,4)):>40} {('是' if imax>1e-8 else '否'):>6}")

print()
print('='*78)
print('B. Berry 曲率表（m=5, k=2, phi=0.4）')
print('='*78)
print(f"{'eps':>6} {'||F||':>12} {'||[A,A]||':>12} {'差':>10} {'含复本征值?':>10}")
for eps in (0.0, 0.05, 0.1, 0.2, 0.4):
    F, A, U0, ev = berry(5, 2, eps, 0.4)
    com = A[0] @ A[1] - A[1] @ A[0]
    evn = ev[np.argsort(np.abs(ev))]
    imax = np.max(np.abs(evn.imag))
    print(f"{eps:6.2f} {np.linalg.norm(F):12.4e} {np.linalg.norm(com):12.4e} {np.linalg.norm(F)-np.linalg.norm(com):10.1e} {('是' if imax>1e-8 else '否'):>10}")

print()
print('='*78)
print('C. 结论性判定')
print('='*78)
print('  语料表（m=5,k=2）：0.05→1.14e-3, 0.10→4.94e-3, 0.20→1.08e-2, 0.40→1.59e-2')
print('  本脚本值应与之吻合（独立实现，同一构造）。')
print('  判别：A<1（eps>0）时 m=5 的本征值是否变复？')
