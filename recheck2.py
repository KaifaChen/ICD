# -*- coding: utf-8 -*-
r"""复核：朴素 J 下 order-one 的真实 D 空间（更稳的秩判定；每步打印）。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\order_one.py", encoding="utf-8").read().split("# ---------- order-one")[0])
def pi32(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g; M[16:,16:]=g.conj(); return M
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def R(g):
    M=pi32(g); return Jm@M.conj()@Jm
Herm=[]
for i in range(32):
    E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
for i in range(32):
    for j in range(i+1,32):
        E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
        E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
Harr=np.array([H.reshape(-1) for H in Herm])
P=[pi32(g) for g in gen]
coef=np.eye(1024)
for ia,A in enumerate(P):
    for ib,Bm in enumerate(P):
        RB=R(gen[ib])
        cols=[]
        for j in range(coef.shape[1]):
            c=coef[:,j]; D=(c@Harr).reshape(32,32)
            Cm=(D@A@RB-A@D@RB)-(RB@D@A-RB@A@D)
            v=Cm.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
        M=np.array(cols).T
        u,s,vt=np.linalg.svd(M,full_matrices=False)
        smax=s[0] if len(s) else 1.0
        for rel in (1e-12,1e-10,1e-8,1e-6):
            r=int(np.sum(s>rel*smax))
            if rel==1e-8: rank=r
        coef=coef@vt[rank:].T
        print(f'a{ia+1} b{ib+1} k={coef.shape[1]} smin/smax={s[-1]/smax:.1e}')
        if coef.shape[1]==0: break
    if coef.shape[1]==0: break
print('final dim =',coef.shape[1])
