# -*- coding: utf-8 -*-
r"""CCM 实结构 C 的构造：在 32 维 = 16 + 16bar 上，对候选相反作用 R(a)，
   解 C pi(a)* C^{-1} = R(a)，检查 J=C K 的 J^2、J gamma、order-one D 空间。

候选 R：
  R1(a) = diag(rho(a)*, rho(a))        （朴素 swap 的像）
  R2(a) = diag(rho(a).T, rho(a).conj().T)   （右作用=转置）
  R3(a) = diag(rho(a).conj().T, rho(a).T)
"""
import numpy as np
np.set_printoptions(precision=3, suppress=True)

# ---------- 16 维 SM 表示（与 order_one.py 相同）----------
labels = []
for c in range(3):
    for i in range(2): labels.append(('Q', c, i))
for c in range(3): labels.append(('uc', c))
for c in range(3): labels.append(('dc', c))
for i in range(2): labels.append(('L', i))
labels += [('ec',), ('nuc',)]
Y = {'Q': 1/6, 'uc': -2/3, 'dc': 1/3, 'L': -1/2, 'ec': 1, 'nuc': 0}
def idx(l): return labels.index(l)
gen = []
M = np.zeros((16,16), dtype=complex)
for k,l in enumerate(labels): M[k,k] = Y[l[0]]
gen.append(M)
sx=np.array([[0,1],[1,0]],dtype=complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
for S in [sx/2, sy/2, sz/2]:
    M=np.zeros((16,16),dtype=complex)
    for c in range(3):
        for i in range(2):
            for j in range(2): M[idx(('Q',c,i)),idx(('Q',c,j))] += S[i,j]
    for i in range(2):
        for j in range(2): M[idx(('L',i)),idx(('L',j))] += S[i,j]
    gen.append(M)
lam=[]
lam.append(np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex))
lam.append(np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex))
lam.append(np.diag([1,-1,0]).astype(complex))
lam.append(np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex))
lam.append(np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex))
lam.append(np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex))
lam.append(np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex))
lam.append(np.diag([1,1,-2]).astype(complex)/np.sqrt(3))
for L in lam:
    M=np.zeros((16,16),dtype=complex)
    for c in range(3):
        for c2 in range(3):
            M[idx(('Q',c,0)),idx(('Q',c2,0))] += L[c,c2]/2
            M[idx(('Q',c,1)),idx(('Q',c2,1))] += L[c,c2]/2
    for c in range(3):
        for c2 in range(3):
            M[idx(('uc',c)),idx(('uc',c2))] += -L[c,c2].conj()/2
            M[idx(('dc',c)),idx(('dc',c2))] += -L[c,c2].conj()/2
    gen.append(M)
print('gen:', len(gen), 'Hermitian maxdev:', max(np.linalg.norm(g-g.conj().T) for g in gen))

def pi32(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g; M[16:,16:]=g.conj(); return M
def R1(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g.conj(); M[16:,16:]=g; return M
def R2(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g.T; M[16:,16:]=g.conj().T; return M
def R3(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g.conj().T; M[16:,16:]=g.T; return M

def solve_C(Rfun):
    rows=[]
    for a in gen:
        P = pi32(a)
        Ra = Rfun(a)
        # C P* - Ra C = 0  ->  (conj(P) ⊗ I) vec(C) - (I ⊗ Ra) vec(C) = 0? 用 vec: vec(C P*) = (P*^T ⊗ I) vec(C)
        A = np.kron(P.conj().T, np.eye(32)) - np.kron(np.eye(32), Ra)
        rows.append(A)
    A=np.vstack(rows)
    u,s,vt=np.linalg.svd(A)
    tol=max(A.shape)*np.finfo(float).eps*max(s)*10
    rank=int(np.sum(s>tol))
    null=vt[rank:].conj().T
    return null, rank

for name,Rfun in [('R1',R1),('R2',R2),('R3',R3)]:
    null,rank=solve_C(Rfun)
    print(f'\n=== {name}: 零空间维数 = {null.shape[1]} (rank {rank}) ===')
    if null.shape[1]==0:
        print('  无解：该相反作用不能由反线性 J 在 16+16bar 上实现')
        continue
    # 找可逆且满足 J^2=1 的组合：先看基向量是否可逆
    for k in range(min(null.shape[1],6)):
        C=null[:,k].reshape(32,32)
        Cd=np.linalg.cond(C)
        if np.isfinite(Cd) and Cd<1e8:
            J2=C@C.conj()
            print(f'  基 {k}: cond={Cd:.2e}, ||J^2-1||={np.linalg.norm(J2-np.eye(32)):.2e}')
