# -*- coding: utf-8 -*-
r"""B1 第一步：内涨落 A = sum a_i [D,b_i] —— 单代 32 维上，看规范场与 Higgs 是否出现。
   D = [[0,M],[M^dag,0]]，M 含 Q-u^c、Q-d^c、L-e^c、L-nu^c 的 Yukawa 块。"""
import numpy as np
np.set_printoptions(precision=3, suppress=True)
# 16 分量
labels=[]
for c in range(3):
    for i in range(2): labels.append(('Q',c,i))
for c in range(3): labels.append(('uc',c))
for c in range(3): labels.append(('dc',c))
for i in range(2): labels.append(('L',i))
labels += [('ec',),('nuc',)]
Y={'Q':1/6,'uc':-2/3,'dc':1/3,'L':-1/2,'ec':1,'nuc':0}
def idx(l): return labels.index(l)
gen=[]
M=np.zeros((16,16),dtype=complex)
for k,l in enumerate(labels): M[k,k]=Y[l[0]]
gen.append(M)
sx=np.array([[0,1],[1,0]],dtype=complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
for S in [sx/2,sy/2,sz/2]:
    M=np.zeros((16,16),dtype=complex)
    for c in range(3):
        for i in range(2):
            for j in range(2): M[idx(('Q',c,i)),idx(('Q',c,j))]+=S[i,j]
    for i in range(2):
        for j in range(2): M[idx(('L',i)),idx(('L',j))]+=S[i,j]
    gen.append(M)
lam=[np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex),
     np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex),
     np.diag([1,-1,0]).astype(complex),
     np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex),
     np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex),
     np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex),
     np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex),
     np.diag([1,1,-2]).astype(complex)/np.sqrt(3)]
for L in lam:
    M=np.zeros((16,16),dtype=complex)
    for c in range(3):
        for c2 in range(3):
            M[idx(('Q',c,0)),idx(('Q',c2,0))]+=L[c,c2]/2
            M[idx(('Q',c,1)),idx(('Q',c2,1))]+=L[c,c2]/2
    for c in range(3):
        for c2 in range(3):
            M[idx(('uc',c)),idx(('uc',c2))]+=-L[c,c2].conj()/2
            M[idx(('dc',c)),idx(('dc',c2))]+=-L[c,c2].conj()/2
    gen.append(M)
print('生成元',len(gen))
def pi32(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g; M[16:,16:]=g.conj(); return M
# Yukawa 块 M (16x16)：Q-uc, Q-dc, L-ec, L-nuc, nuc-nuc
rng=np.random.default_rng(0)
Yuk=np.zeros((16,16),dtype=complex)
# Q-uc: 6x3
for (Qidx,uidx) in [(idx(('Q',c,i)),idx(('uc',c2))) for c in range(3) for i in range(2) for c2 in range(3)]:
    Yuk[Qidx,uidx]=rng.normal()
# Q-dc
for (Qidx,didx) in [(idx(('Q',c,i)),idx(('dc',c2))) for c in range(3) for i in range(2) for c2 in range(3)]:
    Yuk[Qidx,didx]=rng.normal()
# L-ec
for (l,e) in [(idx(('L',i)),idx(('ec',))) for i in range(2)]:
    Yuk[l,e]=rng.normal()
# L-nuc
for (l,n) in [(idx(('L',i)),idx(('nuc',))) for i in range(2)]:
    Yuk[l,n]=rng.normal()
# nu-nu Majorana
Yuk[idx(('nuc',)),idx(('nuc',))]=rng.normal()
# D = [[0, M],[M^dag, 0]]
D=np.zeros((32,32),dtype=complex); D[:16,16:]=Yuk; D[16:,:16]=Yuk.conj().T
# 代数元素：12 Hermitian + i 倍
algs=[]
for g in gen: algs.append(pi32(g)); algs.append(1j*pi32(g))
# 内涨落 one-form：a [D,b]
forms=[]
for A in algs:
    for B in algs:
        C=A@(D@B-B@D)
        forms.append(C)
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
print('内涨落 one-form 空间维数（复）=',rank)
# 取一组基，分对角/非对角
basis=vt[:rank].conj().T  # 1024 x rank（复系数）
diag_block=[]; off_block=[]
for k in range(rank):
    C=(F@basis[:,k]).reshape(32,32)
    diag_block.append(np.concatenate([C[:16,:16].reshape(-1),C[16:,16:].reshape(-1)]))
    off_block.append(np.concatenate([C[:16,16:].reshape(-1),C[16:,:16].reshape(-1)]))
Dg=np.array(diag_block).T; Of=np.array(off_block).T
rd=np.linalg.matrix_rank(Dg,tol=1e-8); ro=np.linalg.matrix_rank(Of,tol=1e-8)
print('对角（规范型）秩 =',rd,' 非对角（Higgs 型）秩 =',ro)
# 非对角块的张成：与 5_H 的分量对照
print('非对角秩的期望：5_H 双态 2 复分量 → 4 实维；若含三态则更多')
