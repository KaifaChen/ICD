# -*- coding: utf-8 -*-
r"""调试：朴素 J 下 D=I 是否在第一个约束的零空间里。"""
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
A=pi32(gen[0]); RB=R(gen[0])
cols=[]
for j in range(1024):
    D=Harr[j].reshape(32,32)
    Cm=(D@A@RB-A@D@RB)-(RB@D@A-RB@A@D)
    v=Cm.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
M=np.array(cols).T
print('M shape',M.shape)
eI=np.zeros(1024); eI[:32]=1
print('||M e_I|| =',np.linalg.norm(M@eI))
u,s,vt=np.linalg.svd(M,full_matrices=False)
tol=max(M.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); print('rank',rank,'null dim',1024-rank,'tol',tol,'smin',s[-1],'smax',s[0])
# 直接检查第一个约束的零空间是否含 eI
null=vt[rank:].T
print('distance of eI to null space =',np.linalg.norm(eI-null@(null.T@eI)))
