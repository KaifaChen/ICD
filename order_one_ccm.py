# -*- coding: utf-8 -*-
r"""order-one 的正确检验：按 CCM 实结构 J = C o K 构造右作用，再求 D 空间。

与 order_one.py 的差别：
  - 朴素 J = swap o conj 给出 R = pi（右作用=左作用），order-one 只剩 D=0；
  - 正确 J = [[0,C],[C^{-1},0]] o K，其中 C 满足 C g = gbar C（电荷共轭矩阵）；
  - 此时 R(g) = J pi(g) J^{-1} = diag(gbar, g) = pi^op(g)（相反代数作用）。
"""
import numpy as np

# ---------- 16 维分量（与 order_one.py 相同）----------
labels = []
for c in range(3):
    for i in range(2):
        labels.append(('Q', c, i))
for c in range(3):
    labels.append(('uc', c))
for c in range(3):
    labels.append(('dc', c))
for i in range(2):
    labels.append(('L', i))
labels += [('ec',), ('nuc',)]
Y = {'Q': 1/6, 'uc': -2/3, 'dc': 1/3, 'L': -1/2, 'ec': 1, 'nuc': 0}
def idx(l): return labels.index(l)

gen = []
# U(1)_Y
M = np.zeros((16, 16), dtype=complex)
for k, l in enumerate(labels):
    M[k, k] = Y[l[0]]
gen.append(M)
# SU(2)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.diag([1, -1]).astype(complex)
for S in [sx/2, sy/2, sz/2]:
    M = np.zeros((16, 16), dtype=complex)
    for c in range(3):
        for i in range(2):
            for j in range(2):
                M[idx(('Q', c, i)), idx(('Q', c, j))] += S[i, j]
    for i in range(2):
        for j in range(2):
            M[idx(('L', i)), idx(('L', j))] += S[i, j]
    gen.append(M)
# SU(3)
lam = []
lam.append(np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=complex))
lam.append(np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=complex))
lam.append(np.diag([1, -1, 0]).astype(complex))
lam.append(np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=complex))
lam.append(np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]], dtype=complex))
lam.append(np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex))
lam.append(np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=complex))
lam.append(np.diag([1, 1, -2]).astype(complex) / np.sqrt(3))
for L in lam:
    M = np.zeros((16, 16), dtype=complex)
    for c in range(3):
        for c2 in range(3):
            M[idx(('Q', c, 0)), idx(('Q', c2, 0))] += L[c, c2] / 2
            M[idx(('Q', c, 1)), idx(('Q', c2, 1))] += L[c, c2] / 2
    for c in range(3):
        for c2 in range(3):
            M[idx(('uc', c)), idx(('uc', c2))] += -L[c, c2].conj() / 2
            M[idx(('dc', c)), idx(('dc', c2))] += -L[c, c2].conj() / 2
    gen.append(M)
print(f'生成元数 = {len(gen)}')
# 检验生成元是 Hermitian
print('Hermitian 检验:', max(np.linalg.norm(g - g.conj().T) for g in gen))

# ---------- 求电荷共轭矩阵 C：C g = gbar C，gbar = conj(g) ----------
# vec(C g - gbar C) = (g^T ⊗ I - I ⊗ gbar) vec(C) = 0
rows = []
for g in gen:
    gb = g.conj()
    A = np.kron(g.T, np.eye(16)) - np.kron(np.eye(16), gb)
    rows.append(A)
A = np.vstack(rows)
u, s, vt = np.linalg.svd(A)
tol = max(A.shape) * np.finfo(float).eps * max(s) * 10
rank = int(np.sum(s > tol))
null = vt[rank:].conj().T          # 256 x (256-rank)
print(f'C 的零空间维数 = {null.shape[1]}（每扇区一个相位）')

# 取一个 C（零空间基的线性组合），检查可逆与 J^2
C0 = null[:, 0].reshape(16, 16)
print('C0 条件数 =', np.linalg.cond(C0))
print('C0 g - gbar C0 最大残差 =', max(np.linalg.norm(C0 @ g - g.conj() @ C0) for g in gen))
# J = [[0,C],[C^{-1},0]] o K  => J pi(g) J^{-1} = diag(gbar, g)
Ci = np.linalg.inv(C0)
def pi32(g):
    M = np.zeros((32, 32), dtype=complex)
    M[:16, :16] = g
    M[16:, 16:] = g.conj()
    return M
def J_op():
    U = np.zeros((32, 32), dtype=complex)
    U[:16, 16:] = C0
    U[16:, :16] = Ci
    return U
U = J_op()
J2 = U @ U.conj()
print('J^2 与 1 的偏差 =', np.linalg.norm(J2 - np.eye(32)))
def R(g):
    M = pi32(g)
    return U @ M.conj() @ np.linalg.inv(U)
# 检查 R(g) == diag(gbar, g)
target = np.zeros((32, 32), dtype=complex)
target[:16, :16] = gen[0].conj() * 0  # placeholder
maxdev = 0
for g in gen:
    t = np.zeros((32, 32), dtype=complex)
    t[:16, :16] = g.conj()
    t[16:, 16:] = g
    maxdev = max(maxdev, np.linalg.norm(R(g) - t))
print('R(g) = diag(gbar,g) 最大偏差 =', maxdev)

# ---------- order-one：[[D, pi(a)], R(b)] = 0，D Hermitian，实系数 ----------
# Hermitian 基（实系数）
Herm = []
for i in range(32):
    E = np.zeros((32, 32), dtype=complex); E[i, i] = 1; Herm.append(E)
for i in range(32):
    for j in range(i + 1, 32):
        E = np.zeros((32, 32), dtype=complex); E[i, j] = 1; E[j, i] = 1; Herm.append(E)
        E = np.zeros((32, 32), dtype=complex); E[i, j] = 1j; E[j, i] = -1j; Herm.append(E)
print(f'Hermitian 基维数 = {len(Herm)}')
algs = []
for g in gen:
    algs.append(g); algs.append(1j * g)
# 用 R 的正确形式（含 C）
Rlist = [R(a) for a in algs]
Plist = [pi32(a) for a in algs]
# 约束矩阵：对每个 (a,b)，对每个基 H_j 计算 [[H_j, P_a], R_b] 的 vec
rows = []
for a in range(len(algs)):
    Pa = Plist[a]
    for b in range(len(algs)):
        Rb = Rlist[b]
        for H in Herm:
            Cm = (H @ Pa @ Rb - Pa @ H @ Rb) - (Rb @ H @ Pa - Rb @ Pa @ H)
            v = Cm.reshape(-1)
            rows.append(np.concatenate([v.real, v.imag]))
A2 = np.array(rows)
print('约束矩阵形状 =', A2.shape)
u2, s2, vt2 = np.linalg.svd(A2, full_matrices=False)
tol2 = max(A2.shape) * np.finfo(float).eps * max(s2) * 10
rank2 = int(np.sum(s2 > tol2))
null2 = vt2[rank2:].T
print(f'order-one 的 D 空间维数（实系数）= {null2.shape[1]}')
if null2.shape[1] > 0:
    for k in range(min(3, null2.shape[1])):
        coef = null2[:, k]
        Dm = sum(coef[j] * Herm[j] for j in range(len(Herm)))
        print(f'  解 {k}: ||D11||={np.linalg.norm(Dm[:16,:16]):.3e} '
              f'||D22||={np.linalg.norm(Dm[16:,16:]):.3e} '
              f'||D12||={np.linalg.norm(Dm[:16,16:]):.3e} '
              f'厄米偏差={np.linalg.norm(Dm-Dm.conj().T):.2e}')
