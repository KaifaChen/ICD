# -*- coding: utf-8 -*-
r"""复核 order_one.py 的对象：朴素 J 下，order-one 的真实 D 空间维数（实系数，正确投影）。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\order_one.py", encoding="utf-8").read().split("# ---------- order-one")[0])

def pi32(g):
    M = np.zeros((32,32), dtype=complex); M[:16,:16]=g; M[16:,16:]=g.conj(); return M
Jm = np.zeros((32,32), dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def R(g):
    M = pi32(g); return Jm @ M.conj() @ Jm
# 检查 R(g) 是否 == pi32(g)
dev = max(np.linalg.norm(R(g)-pi32(g)) for g in gen)
print('max ||R(g)-pi(g)|| =', dev)
# Hermitian 基（实系数）
Herm=[]
for i in range(32):
    E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
for i in range(32):
    for j in range(i+1,32):
        E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
        E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
Harr=np.array([H.reshape(-1) for H in Herm])   # 1024 x 1024
coef=np.eye(len(Herm))
P=[pi32(g) for g in gen]
for ia,A in enumerate(P):
    for ib,B in enumerate(P):
        RB=R(gen[ib])
        # 约束：[[D,A],RB] = 0；对每个基 H_j 算 2048 维向量；矩阵 M (2048 x k)
        cols=[]
        for j in range(coef.shape[1]):
            c=coef[:,j]
            D=(c@Harr).reshape(32,32)
            Cm=(D@A@RB - A@D@RB) - (RB@D@A - RB@A@D)
            v=Cm.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
        M=np.array(cols).T
        u,s,vt=np.linalg.svd(M,full_matrices=False)
        tol=max(M.shape)*np.finfo(float).eps*max(s)*10
        rank=int(np.sum(s>tol))
        if rank==coef.shape[1]:
            coef=np.zeros((len(Herm),0)); break
        coef=coef@vt[rank:].T
    if coef.shape[1]==0: break
    print(f'  a={ia+1}/12 dim={coef.shape[1]}')
print('朴素 J 的 order-one D 空间维数（实系数）=', coef.shape[1])
