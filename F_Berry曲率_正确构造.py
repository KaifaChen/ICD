# -*- coding: utf-8 -*-
r"""
F = 慢模纤维丛的 Berry 曲率（正确构造）
关键洞察：A<1（不可逆）⇒ 生成元本征值变复数 ⇒ 慢模子空间是复的 ⇒ Berry 曲率 ≠ 0
模型：3/5 态环 + 驱动 eps + 能量调制 phi（两参数）
  慢模子空间 = |lambda| 最小的 k 个本征向量（复化）
  A_mu = <u_a|∂_mu u_b>,  F = ∂_1 A_2 - ∂_2 A_1 - i[A_1,A_2]
"""
import numpy as np
np.set_printoptions(precision=5, suppress=True)
ln2 = np.log(2)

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
    """把 U 的列相位/旋转对齐到 U0（保持子空间）"""
    # SVD: U0 ≈ U G
    G = U.conj().T @ U0
    # 极分解取正交部分
    Usvd, _, Vsvd = np.linalg.svd(G)
    return U @ (Usvd @ Vsvd)

def berry(m, kk, eps, phi, h=1e-4):
    U0, ev = slow_basis(chain(m, eps, phi), kk)
    dU = []
    for d in (0, 1):
        up, _ = slow_basis(chain(m, eps+h, phi) if d==0 else chain(m, eps, phi+h), kk)
        um, _ = slow_basis(chain(m, eps-h, phi) if d==0 else chain(m, eps, phi-h), kk)
        up = align(U0, up); um = align(U0, um)
        dU.append((up-um)/(2*h))
    A = [U0.conj().T @ dU[d] for d in (0,1)]
    # 曲率矩阵 F = ∂_1 A_2 - ∂_2 A_1 - i[A_1,A_2]
    dA1 = (align_dU(m, kk, eps, phi, 0, 1, h) - align_dU(m, kk, eps, phi, 0, -1, h))/(2*h)
    dA2 = (align_dU(m, kk, eps, phi, 1, 1, h) - align_dU(m, kk, eps, phi, 1, -1, h))/(2*h)
    F = dA1 - dA2 - 1j*(A[0] @ A[1] - A[1] @ A[0])
    return F, A

def align_dU(m, kk, eps, phi, comp, sign, h):
    """A_comp 对另一参数的分量差分（近似）"""
    if comp == 0:  # ∂_2 A_1
        e2, p1, p2 = eps, phi, phi
    else:
        e2, p1, p2 = eps, phi, phi
    # 简化为对 phi 或 eps 的差分
    if comp == 0:
        up, _ = slow_basis(chain(m, eps, phi+h), kk)
        um, _ = slow_basis(chain(m, eps, phi-h), kk)
        U0, _ = slow_basis(chain(m, eps, phi), kk)
        up = align(U0, up); um = align(U0, um)
        dU = (up-um)/(2*h)
        return U0.conj().T @ dU
    else:
        up, _ = slow_basis(chain(m, eps+h, phi), kk)
        um, _ = slow_basis(chain(m, eps-h, phi), kk)
        U0, _ = slow_basis(chain(m, eps, phi), kk)
        up = align(U0, up); um = align(U0, um)
        dU = (up-um)/(2*h)
        return U0.conj().T @ dU

print("="*96)
print("F = 慢模 Berry 曲率（正确构造）")
print("="*96)
for m_, kk_ in ((3,2),(5,2),(5,3)):
    print("\n--- m=%d, 慢模数 k=%d ---" % (m_, kk_))
    print("  %8s %14s %14s %14s" % ("eps", "||F||", "||[A,A]||", "||F||/eps"))
    for eps in (0.0, 0.05, 0.1, 0.2, 0.4):
        F, A = berry(m_, kk_, eps, 0.4)
        com = A[0] @ A[1] - A[1] @ A[0]
        print("  %8.2f %14.4e %14.4e %14.4e" % (eps, np.linalg.norm(F), np.linalg.norm(com),
                                                  np.linalg.norm(F)/eps if eps>0 else np.nan))
print()
print("判据：")
print("  eps=0（可逆/DB）=> 本征值实数 => F 应为 0（或很小）")
print("  eps>0（不可逆/A<1）=> 本征值复数 => F ≠ 0；[A,A] ≠ 0 => 非阿贝尔")
print()
# 本征值检查
ev3, _ = slow_basis(chain(3, 0.2, 0.4), 3)
print("m=3, eps=0.2 的全部本征值 =", np.round(np.linalg.eigvals(chain(3,0.2,0.4)), 5))
print("[DONE]")
