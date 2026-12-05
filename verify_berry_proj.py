# -*- coding: utf-8 -*-
r"""独立复算（更严格）：用投影子公式 F = i P[dP,dP]P 计算 Berry 曲率，
   绕开本征向量的规范选择问题。同时复算本征值条件与语料表。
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

def slow_projector(Q, kk):
    ev, V = np.linalg.eig(Q)
    idx = np.argsort(np.abs(ev))
    Vk = V[:, idx[:kk]]
    return Vk @ Vk.conj().T, ev[idx[:kk]]

def curvature_projector(m, kk, eps, phi, h=1e-4):
    """F = i P[dP,dP]P；返回慢子空间上的 F 矩阵与 Tr(F)"""
    P0, ev = slow_projector(chain(m, eps, phi), kk)
    # 数值导数 dP/deps, dP/dphi
    dp_de = (slow_projector(chain(m, eps+h, phi), kk)[0] - slow_projector(chain(m, eps-h, phi), kk)[0])/(2*h)
    dp_dp = (slow_projector(chain(m, eps, phi+h), kk)[0] - slow_projector(chain(m, eps, phi-h), kk)[0])/(2*h)
    com = dp_de @ dp_dp - dp_dp @ dp_de
    F = 1j * (P0 @ com @ P0)
    # 慢子空间上的表示：取 U（P0 的列）
    ev2, U = np.linalg.eig(P0)
    # 用 P0 的像空间的任意正交基
    Q_, _ = np.linalg.qr(P0)
    U = Q_[:, :kk]
    Fk = U.conj().T @ F @ U
    return Fk, np.linalg.norm(Fk), np.trace(Fk), ev

print('='*78)
print('A. 投影子法：Tr(F)（U(1) 部分，规范不变）与纽结')
print('='*78)
print(f"{'m':>2} {'eps':>5} {'||F_k||':>12} {'|Tr F|':>12} {'本征值含复?':>10}")
for m in (3, 5):
    for eps in (0.0, 0.05, 0.1, 0.2, 0.4):
        Fk, nF, trF, ev = curvature_projector(m, 2 if m>2 else 1, eps, 0.4) if m>2 else curvature_projector(3, 2, eps, 0.4)
        imax = np.max(np.abs(ev.imag))
        print(f"{m:>2} {eps:5.2f} {nF:12.4e} {abs(trF):12.4e} {('是' if imax>1e-8 else '否'):>10}")

print()
print('='*78)
print('B. 与语料表对照（m=5, k=2, phi=0.4）')
print('='*78)
print('  语料：0.05→1.14e-3, 0.10→4.94e-3, 0.20→1.08e-2, 0.40→1.59e-2')
for eps in (0.05, 0.1, 0.2, 0.4):
    Fk, nF, trF, ev = curvature_projector(5, 2, eps, 0.4)
    print(f"  eps={eps:.2f}: 投影子法 ||F_k|| = {nF:.4e}, |TrF| = {abs(trF):.4e}")

print()
print('='*78)
print('C. 判据')
print('='*78)
print('  若语料"||F||=||[A,A]|| 精确"成立，则 U(1) 部分（Tr F）应为零。')
print('  投影子法给出规范不变的 Tr F；若 |TrF| 与 ||F_k|| 同量级，则阿贝尔部分不为零。')
