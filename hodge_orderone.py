# -*- coding: utf-8 -*-
r"""CCM 实结构：在 Lambda^* C^5 上取 Hodge 共轭 J = S o conj（S = Hodge 星），
   检验 SM 子代数（u(3)+u(2)+Y）的 order-zero 与 order-one。"""
import numpy as np
from itertools import combinations
np.set_printoptions(precision=3, suppress=True)

n=5; dim=32
basis=[()] + [c for k in range(1,n+1) for c in combinations(range(n),k)]
basis.sort(key=lambda t:(len(t),t))
idx={t:i for i,t in enumerate(basis)}
# 费米子产生/湮灭
def ann(i):
    A=np.zeros((dim,dim))
    for col,t in enumerate(basis):
        if i in t:
            # 符号：i 之前占据数
            s=(-1)**sum(1 for j in t if j<i)
            t2=tuple(x for x in t if x!=i)
            A[idx[t2],col]=s
    return A
a=[ann(i) for i in range(n)]; ad=[x.T for x in a]
def E(i,j): return ad[i]@a[j]

# SM 生成元：u(3) 在 0,1,2；u(2) 在 3,4；Y
sm=[]
for i in range(3):
    for j in range(3):
        sm.append(E(i,j))
for i in range(3,5):
    for j in range(3,5):
        sm.append(E(i,j))
Y=np.zeros((dim,dim))
for i in range(3): Y+= -1/3*E(i,i)
for i in range(3,5): Y+= 1/2*E(i,i)
sm.append(Y)
# 去掉恒等/冗余：保留 12 个线性无关 Hermitian 生成元
# u(3): 9 个（含单位）→ 取 8 个 SU(3) + 1 个 U(1)_3；u(2): 4 个 → 3 个 SU(2) + 1 个 U(1)_2；再 Y
gen=[]
for i in range(3):
    for j in range(i,3):
        M=E(i,j) if i==j else (E(i,j)+E(j,i))
        gen.append(M.astype(complex))
        if i!=j: gen.append((1j*(E(i,j)-E(j,i))).astype(complex))
for i in range(3,5):
    for j in range(i,5):
        M=E(i,j) if i==j else (E(i,j)+E(j,i))
        gen.append(M.astype(complex))
        if i!=j: gen.append((1j*(E(i,j)-E(j,i))).astype(complex))
gen.append(Y.astype(complex))
# 线性无关化
def indep(mats):
    out=[]; 
    for M in mats:
        v=M.reshape(-1)
        if not out: out.append(M); continue
        B=np.array([X.reshape(-1) for X in out]).T
        # 残差
        coef,res,rank,sv=np.linalg.lstsq(B,v,rcond=None)
        if np.linalg.norm(v-B@coef)>1e-9*max(1,np.linalg.norm(v)): out.append(M)
    return out
gen=indep(gen)
print('SM 生成元（线性无关）:',len(gen))

# Hodge 星 S
def sign_perm(seq):
    seq=list(seq); s=1
    for i in range(len(seq)):
        for j in range(i+1,len(seq)):
            if seq[i]>seq[j]: s=-s
    return s
S=np.zeros((dim,dim))
for col,t in enumerate(basis):
    comp=tuple(x for x in range(n) if x not in t)
    s=sign_perm(t+comp)
    S[idx[comp],col]=s
print('S^2 - 1 =',np.linalg.norm(S@S-np.eye(dim)),' S^T-S =',np.linalg.norm(S.T-S))
# J = S o conj；R(a)=J pi(a) J^-1 = S pi(a)* S
def R(M): return S@M.conj()@S
# order-zero: [pi(a), R(b)] = 0
mx=0
for A in gen:
    for B in gen:
        mx=max(mx,np.linalg.norm(A@R(B)-R(B)@A))
print('order-zero (SM 子代数, Hodge J) max ||[pi(a),R(b)]|| =',mx)

# order-one: [[D,pi(a)],R(b)]=0，D Hermitian 实系数，迭代投影
Herm=[]
for i in range(dim):
    X=np.zeros((dim,dim),dtype=complex); X[i,i]=1; Herm.append(X)
for i in range(dim):
    for j in range(i+1,dim):
        X=np.zeros((dim,dim),dtype=complex); X[i,j]=1; X[j,i]=1; Herm.append(X)
        X=np.zeros((dim,dim),dtype=complex); X[i,j]=1j; X[j,i]=-1j; Herm.append(X)
Harr=np.array([X.reshape(-1) for X in Herm])
basis_coef=np.eye(len(Herm))
for ia,A in enumerate(gen):
    for ib,B in enumerate(gen):
        Rb=R(B)
        cols=[]
        for j in range(basis_coef.shape[1]):
            coef=basis_coef[:,j]
            D=(coef@Harr).reshape(dim,dim)
            Cm=(D@A@Rb-A@D@Rb)-(Rb@D@A-Rb@A@D)
            v=Cm.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
        M=np.array(cols).T
        u,s,vt=np.linalg.svd(M,full_matrices=False)
        tol=max(M.shape)*np.finfo(float).eps*max(s)*10
        rank=int(np.sum(s>tol))
        if rank==basis_coef.shape[1]:
            basis_coef=np.zeros((len(Herm),0)); break
        basis_coef=basis_coef@vt[rank:].T
    if basis_coef.shape[1]==0: break
print('order-one D 空间维数（实系数, Hodge J, SM 子代数）=',basis_coef.shape[1])
if basis_coef.shape[1]>0:
    for k0 in range(min(3,basis_coef.shape[1])):
        D=(basis_coef[:,k0]@Harr).reshape(dim,dim)
        print(f'  解{k0}: ||D_even||={np.linalg.norm(D[np.ix_([i for i,t in enumerate(basis) if len(t)%2==0],[i for i,t in enumerate(basis) if len(t)%2==0])]):.2e} '
              f'||D_off||={np.linalg.norm(D[np.ix_([i for i,t in enumerate(basis) if len(t)%2==0],[i for i,t in enumerate(basis) if len(t)%2==1])]):.2e}')
