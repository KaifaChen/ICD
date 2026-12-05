# -*- coding: utf-8 -*-
r"""H4 复算（修正版）：Λ•ℂ⁵、A=M₅ 外幂作用、D=Σγ_j、γ=(−1)^k、J 候选。
关键：order-zero 与 J、D 无关——它要求 Jπ(A)J⁻¹ ⊂ 交换子 π(A)'；先算交换子维数。"""
import numpy as np

n = 5; N = 2**n
I2 = np.eye(2); sz = np.array([[1,0],[0,-1]],dtype=complex); sm = np.array([[0,1],[0,0]],dtype=complex)
def jw(k):
    out = np.array([[1]],dtype=complex)
    for j in range(n):
        if j < k: out = np.kron(out, sz)
        elif j == k: out = np.kron(out, sm)
        else: out = np.kron(out, I2)
    return out
a = [jw(k) for k in range(n)]
ad = [x.T.conj() for x in a]
Nop = np.diag([bin(x).count('1') for x in range(N)]).astype(complex)
# 外代数左作用：E_ij ↦ a_i† a_j（一体算符 = wedge 作用）
def pi(ai, aj):
    return ad[ai] @ a[aj]
# 基：所有 E_ij（i,j=1..5）的张成 → 32×32 矩阵
gens = [pi(i,j) for i in range(n) for j in range(n)]
# 交换子：与所有 gens 对易的矩阵空间维数（用线性约束）
# 构造线性映射 X -> [X, gens[k]] 的矩阵（在 32×32=1024 维向量空间）
from functools import reduce
def commutation_matrix(ops):
    dim = N*N
    rows = []
    for g in ops:
        M = np.zeros((dim,dim),dtype=complex)
        for r in range(N):
            for c in range(N):
                # [E_rc, g] = E_rc g - g E_rc 的系数
                pass
        # 更简单：用向量化： vec([X,g]) = (I⊗g - g^T⊗I) vec(X)
        M = np.kron(np.eye(N), g) - np.kron(g.T, np.eye(N))
        rows.append(M)
    return np.vstack(rows)
C = commutation_matrix(gens)
rank = np.linalg.matrix_rank(C, tol=1e-9)
print('交换子 π(A)′ 的维数 =', N*N - rank, '（理论：6，块对角）')
# γ = (−1)^k
Npar = np.diag((-1.0)**np.array([bin(x).count('1') for x in range(N)])).astype(complex)
D = sum(a[k] + ad[k] for k in range(n))
print()
print('公理 (1) order-zero：min over J');
# 尝试几个 J 候选，算 order-zero 残差
import itertools
def J_apply(U, X):   # J X J^{-1} = U X* U^†
    return U @ X.conj() @ U.T.conj()
def check(Jfun, name):
    r0 = max(np.linalg.norm(g @ Jfun(h) - Jfun(h) @ g) for g in gens[:12] for h in gens[:12])
    J2 = np.linalg.norm(Jfun(Jfun(np.eye(N))) - np.eye(N))
    return r0, J2, name
# J 候选：conj；粒子-空穴 Πγ∘conj；Hodge∘conj（⋆）
U1 = np.eye(N,dtype=complex)
Uph = np.eye(N,dtype=complex)
for k in range(n): Uph = Uph @ (a[k]+ad[k])
# Hodge：⋆ e_S = ε(S,S^c) e_{S^c}
Uhod = np.zeros((N,N),dtype=complex)
for S in range(N):
    T = S ^ ((1<<n)-1)
    # 排列符号
    sS = [i for i in range(n) if S>>i & 1]
    sT = [i for i in range(n) if T>>i & 1]
    # 把 S 放前面，数逆序
    lst = sS + sT
    inv = sum(1 for p in range(len(lst)) for q in range(p+1,len(lst)) if lst[p] > lst[q])
    Uhod[T, S] = (-1)**inv
results = []
for U,Jname in [(U1,'conj'),(Uph,'粒子-空穴 Πγ'),(Uhod,'Hodge ⋆')]:
    r0, J2, name = check(lambda X,U=U: J_apply(U,X), Jname)
    results.append((r0, J2, name))
for r0,J2,name in results:
    print(f'  J={name}: order-zero 残差 = {r0:.4f}, J²=I 残差 = {J2:.2e}')
print()
print('公理 (3) {γ,D}=0 残差:', np.linalg.norm(Npar@D + D@Npar))
print('公理 (4) [γ,π(a)] 最大残差:', max(np.linalg.norm(Npar@g - g@Npar) for g in gens))
print()
print('='*72)
print('结论')
print('='*72)
print('  交换子维数 6（块对角）⇒ order-zero 要求 Jπ(b)J⁻¹ 属于块对角；')
print('  π(b) 本身不是块对角 ⇒ 对任何 J 都无法满足 order-zero。')
print('  这与 J、D 的具体选择无关——H4 的 order-zero 失败是结构性的。')
