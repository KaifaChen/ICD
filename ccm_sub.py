# -*- coding: utf-8 -*-
r"""CCM：order-one 只对子代数 A_F = C + H_diag + M_3 施加（full A_LR 会 force D=0）。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_final.py", encoding="utf-8").read().split("# order-one")[0])
# 子代数生成元：C(2)、H_diag(4)、M_3(18)
sub=[]
sub.append(Cdiag([1,1,1,1])); sub.append(1j*Cdiag([1,1,1,1]))
for S in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
    M=np.zeros((16,16),dtype=complex)
    M[0:2,0:2]=S; M[4:10,4:10]=np.kron(S,np.eye(3))
    M[2:4,2:4]=S; M[10:16,10:16]=np.kron(S,np.eye(3))
    sub.append(M)
for mm in [np.eye(3,dtype=complex)]+lam:
    M=np.zeros((16,16),dtype=complex); M[4:10,4:10]=np.kron(np.eye(2),mm); M[10:16,10:16]=np.kron(np.eye(2),mm); sub.append(M)
Dlist=[]
for i in range(16):
    for j in range(16):
        for im in [0,1]:
            M=np.zeros((16,16),dtype=complex); M[i,j]=1j**im
            D=np.zeros((32,32),dtype=complex); D[:16,16:]=M; D[16:,:16]=M.conj().T
            Dlist.append(D)
blocks=[]
for a in sub:
    Lm=Lop(a); Rm=Rop(a)
    cols=[]
    for D in Dlist:
        C=(D@Lm-Lm@D)@Rm - Rm@(D@Lm-Lm@D)
        v=C.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
    blocks.append(np.array(cols).T)
A=np.vstack(blocks)
u,s,vt=np.linalg.svd(A,full_matrices=False)
tol=max(A.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
print('子代数 order-one 解空间（实）=',len(Dlist)-rank,' / 512')
