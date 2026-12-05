# -*- coding: utf-8 -*-
r"""朴素 J 下 order-one 的 D 空间：用 Gram 累积（G = sum M^T M）避免迭代投影漂移。"""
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
G=np.zeros((1024,1024))
P=[pi32(g) for g in gen]
for ia,A in enumerate(P):
    for ib,Bm in enumerate(P):
        RB=R(gen[ib])
        # M: 2048 x 1024, 列=基，行=实/虚约束
        C = np.zeros((2048,1024))
        for j in range(1024):
            D=Harr[j].reshape(32,32)
            Cm=(D@A@RB-A@D@RB)-(RB@D@A-RB@A@D)
            v=Cm.reshape(-1)
            C[:1024,j]=v.real; C[1024:,j]=v.imag
        G += C.T @ C
    print('a',ia+1,'done')
w,V=np.linalg.eigh(G)
print('最小 20 个本征值:',np.round(w[:20],6))
for rel in (1e-12,1e-10,1e-8,1e-6,1e-4):
    print(f'tol={rel}: dim =',int(np.sum(w < rel*max(w))))
