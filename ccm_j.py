# -*- coding: utf-8 -*-
r"""在 256 维 order-one 解空间上，加 J（M=M^T）与再看维数。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_orderone.py", encoding="utf-8").read().split("u,s,vt=np.linalg.svd")[0])
u,s,vt=np.linalg.svd(A,full_matrices=False)
tol=max(A.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); null=vt[rank:].T
print('order-one 解空间（实）=',null.shape[1])
# 每个解 -> M；加 M=M^T
rows=[]
for k in range(null.shape[1]):
    coef=null[:,k]
    M=np.zeros((16,16),dtype=complex)
    for j in range(len(basisM)):
        M += (coef[2*j]+1j*coef[2*j+1])*basisM[j]
    C=M-M.T
    v=C.reshape(-1)
    rows.append(np.concatenate([v.real,v.imag]))
B=np.array(rows).T
u2,s2,vt2=np.linalg.svd(B,full_matrices=False)
tol2=max(B.shape)*np.finfo(float).eps*max(s2)*10
rank2=int(np.sum(s2>tol2))
print('加 M=M^T 后解空间（实）=',null.shape[1]-rank2)
print('  （对称 16x16 复 = 272 实；order-one 后应更小；CCM 物理是 31）')
