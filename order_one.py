# -*- coding: utf-8 -*-
r"""order-one 检验：在 32 维 CCM 空间（SM 作用）上，求满足 [[D,π(a)],Jπ(b)J⁻¹]=0 的 D 空间。"""
import numpy as np

# ---------- 16 维分量 ----------
labels=[]
for c in range(3):
    for i in range(2): labels.append(('Q',c,i))
for c in range(3): labels.append(('uc',c))
for c in range(3): labels.append(('dc',c))
for i in range(2): labels.append(('L',i))
labels += [('ec',),('nuc',)]
Y={'Q':1/6,'uc':-2/3,'dc':1/3,'L':-1/2,'ec':1,'nuc':0}
def idx(l): return labels.index(l)
# ---------- 12 个 SM 生成元（16 维上的 Hermitian 矩阵）----------
gen=[]
# U(1)_Y
M=np.zeros((16,16),dtype=complex)
for k,l in enumerate(labels): M[k,k]=Y[l[0]]
gen.append(M)
# SU(2)：T1,T2,T3 只作用在 Q、L 的二重态
sx=np.array([[0,1],[1,0]],dtype=complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
for S in [sx/2, sy/2, sz/2]:
    M=np.zeros((16,16),dtype=complex)
    for c in range(3):
        for i in range(2):
            for j in range(2):
                M[idx(('Q',c,i)),idx(('Q',c,j))] += S[i,j]
    for i in range(2):
        for j in range(2):
            M[idx(('L',i)),idx(('L',j))] += S[i,j]
    gen.append(M)
# SU(3)：Gell-Mann 只作用在 Q、uc、dc 的三重态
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
            M[idx(('uc',c)),idx(('uc',c2))] += -L[c,c2].conj()/2   # 反三重态
            M[idx(('dc',c)),idx(('dc',c2))] += -L[c,c2].conj()/2
    gen.append(M)
print(f'生成元数 = {len(gen)}（1+3+8=12）')

# ---------- 32 维：π(g) = diag(ρ(g), ρ̄(g))；R(g) = Jπ(g)J⁻¹ = diag(ρ̄(g)*, ρ(g)*) ----------
def pi32(g):
    M=np.zeros((32,32),dtype=complex)
    M[:16,:16]=g
    M[16:,16:]=g.conj()
    return M
def R32(g):
    M=np.zeros((32,32),dtype=complex)
    M[:16,:16]=g.conj().conj()  # ρ̄(g)* = g 的共轭复共轭 = g 的共轭（对实生成元即 g）
    M[16:,16:]=g
    return M
# 更准确：R = Jπ(g)J^{-1}，J = swap∘conj ⇒ R = diag(conj(ρ̄(g)), conj(ρ(g))) = diag(g, conj(g))?
# 直接构造 J 并计算
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def R(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g; M[16:,16:]=g.conj()
    return Jm @ M.conj() @ Jm

# ---------- order-one：求 D 空间 ----------
# Hermitian 32x32 基：E_ii (32) + 实/虚 对 (E_ij) 共 1024 个
Herm=[]
for i in range(32):
    E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
for i in range(32):
    for j in range(i+1,32):
        E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
        E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
print(f'Hermitian 基维数 = {len(Herm)}')
basis = np.array([M.reshape(-1) for M in Herm], dtype=complex).T  # 1024 x 1024
k = basis.shape[1]
print(f'初始 D 空间维数 = {k}')
# 约束：对 12 个生成元（及 i 倍）的 24×24 对
algs = []
for g in gen:
    algs.append(g)          # Hermitian
    algs.append(1j*g)       # anti-Hermitian
# π、R 对 i 倍：线性
def piA(a):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=a; M[16:,16:]=a.conj(); return M.reshape(-1)
def RA(a):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=a; M[16:,16:]=a.conj()
    return (Jm @ M.conj() @ Jm).reshape(-1)
# 对每个 (a,b) 用当前基做约束：[[D,πa],Rb]=0 ⇒ D πa Rb − πa D Rb − Rb D πa + Rb πa D = 0
for ia,a in enumerate(algs):
    pa = piA(a)
    for ib,b in enumerate(algs):
        rb = RA(b)
        # 作用在基上：对每个基向量 d（1024 维 vec(D)），计算约束向量
        # 用矩阵形式：D = 基矩阵；πa、rb 为 32x32
        # 先恢复基矩阵
        cols = basis  # 1024 x k
        out = []
        for j in range(cols.shape[1]):
            Dm = cols[:,j].reshape(32,32)
            C = Dm@pa.reshape(32,32)@rb.reshape(32,32) - pa.reshape(32,32)@Dm@rb.reshape(32,32) - rb.reshape(32,32)@Dm@pa.reshape(32,32) + rb.reshape(32,32)@pa.reshape(32,32)@Dm
            out.append(C.reshape(-1))
        M = np.array(out).T  # 1024 x k
        # 求 M 的零空间（在 k 维参数空间）
        u,s,vt = np.linalg.svd(M, full_matrices=False)
        tol = max(M.shape)*np.finfo(float).eps*max(s) if len(s)>0 else 1e-12
        rank = int(np.sum(s>tol))
        null = vt[rank:].T   # k x (k-rank)
        if null.shape[1]==0:
            basis = np.zeros((1024,0),dtype=complex)
            break
        basis = basis @ null
    if basis.shape[1]==0: break
    print(f'  生成元对 ({ia}/24)：剩余 D 空间维数 = {basis.shape[1]}')
print()
print(f'最终满足 order-one 的 D 空间维数 = {basis.shape[1]}')
if basis.shape[1]>0:
    D0 = basis[:,0].reshape(32,32)
    print('一个解 D 的块结构（||D 上对角块||, ||D 下对角块||, ||D 非对角块||）：')
    print('  ', np.linalg.norm(D0[:16,:16]), np.linalg.norm(D0[16:,16:]), np.linalg.norm(D0[:16,16:]))
