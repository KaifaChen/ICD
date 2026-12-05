# -*- coding: utf-8 -*-
r"""128 维 order-one 解空间 ∩ SM 不变块（18 实）→ 维数；再加 J (M=M^T)。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_orderone2.py", encoding="utf-8").read().split("u,s,vt=np.linalg.svd")[0])
u,s,vt=np.linalg.svd(A,full_matrices=False)
tol=max(A.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); N=vt[rank:].T
print('order-one 解空间',N.shape[1])
# SM 不变 M 的 18 实基：vu(2),vd(2),ve(2),vnu(2),mR(1) 各复
labels2=[]
for c in range(3):
    for i in range(2): labels2.append(('Q',c,i))
for c in range(3): labels2.append(('uc',c))
for c in range(3): labels2.append(('dc',c))
for i in range(2): labels2.append(('L',i))
labels2+= [('ec',),('nuc',)]
def ix(l): return labels2.index(l)
def coef(M):
    # 系数向量：Dlist 顺序 E_ij, iE_ij
    v=np.zeros(512)
    for i in range(16):
        for j in range(16):
            v[2*(i*16+j)]=M[i,j].real
            v[2*(i*16+j)+1]=M[i,j].imag
    return v
S=[]
# vu: Q(c,i)-uc(c) = vu_i
for comp in range(2):
    M=np.zeros((16,16),dtype=complex)
    vv=np.zeros(2,dtype=complex); vv[comp]=1
    for c in range(3):
        for i in range(2): M[ix(('Q',c,i)),ix(('uc',c))]=vv[i]
    S.append(coef(M))
    M2=M*1j; S.append(coef(M2))
# vd
for comp in range(2):
    M=np.zeros((16,16),dtype=complex)
    vv=np.zeros(2,dtype=complex); vv[comp]=1
    for c in range(3):
        for i in range(2): M[ix(('Q',c,i)),ix(('dc',c))]=vv[i]
    S.append(coef(M)); S.append(coef(M*1j))
# ve
for comp in range(2):
    M=np.zeros((16,16),dtype=complex)
    vv=np.zeros(2,dtype=complex); vv[comp]=1
    for i in range(2): M[ix(('L',i)),ix(('ec',))]=vv[i]
    S.append(coef(M)); S.append(coef(M*1j))
# vnu
for comp in range(2):
    M=np.zeros((16,16),dtype=complex)
    vv=np.zeros(2,dtype=complex); vv[comp]=1
    for i in range(2): M[ix(('L',i)),ix(('nuc',))]=vv[i]
    S.append(coef(M)); S.append(coef(M*1j))
# mR
M=np.zeros((16,16),dtype=complex); M[ix(('nuc',)),ix(('nuc',))]=1
S.append(coef(M)); S.append(coef(M*1j))
S=np.array(S).T
print('SM 不变基维数',S.shape[1])
P=N@(N.T@S)
u2,s2,vt2=np.linalg.svd(P,full_matrices=False)
tol2=1e-8*s2[0]
r2=int(np.sum(s2>tol2))
print('∩ 维数 =',r2)
# 加 J：M=M^T 的约束在 ∩ 上
# 对 ∩ 的基向量（在 S 系数空间），构造 M 并查 M-M^T
Q=vt2[:r2].T  # (18, r2) 系数
rows=[]
for k in range(r2):
    Msum=np.zeros((16,16),dtype=complex)
    # 从 S 的基重建
    for j in range(18):
        Msum += Q[j,k]*np.array([[S[2*(i*16+j2)+0,0] for j2 in range(0)]]) if False else 0
    # 简化：直接用 S 的列（512 向量）组合
    v=S@Q[:,k]
    M=np.zeros((16,16),dtype=complex)
    for i in range(16):
        for j in range(16):
            M[i,j]=v[2*(i*16+j)]+1j*v[2*(i*16+j)+1]
    C=M-M.T
    rows.append(np.concatenate([C.reshape(-1).real,C.reshape(-1).imag]))
B=np.array(rows).T
u3,s3,vt3=np.linalg.svd(B,full_matrices=False)
tol3=1e-8*(s3[0] if len(s3) else 1)
r3=int(np.sum(s3>tol3))
print('加 J（M=M^T）后维数 =',r2-r3)
