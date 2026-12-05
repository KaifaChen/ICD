# -*- coding: utf-8 -*-
r"""P1 干净复核（修正两处）：只用 12 个 Hermitian 生成元（i 倍约束线性蕴含）；
   投影用 Hermitian 基的系数（<A,B>=tr(A^dag B)），不用 vec.real。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\order_one.py", encoding="utf-8").read().split("# ---------- order-one")[0])
def pi32(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g; M[16:,16:]=g.conj(); return M
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def R(g):
    M=pi32(g); return Jm@M.conj()@Jm
P=[pi32(g) for g in gen]
Rl=[R(g) for g in gen]
Herm=[]
for i in range(32):
    E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
for i in range(32):
    for j in range(i+1,32):
        E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
        E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
Harr=np.array([H.reshape(-1) for H in Herm])
# Gram
G=np.zeros((1024,1024))
for A in P:
    for RB in Rl:
        C=np.zeros((2048,1024))
        for j in range(1024):
            D=Harr[j].reshape(32,32)
            Cm=(D@A@RB-A@D@RB)-(RB@D@A-RB@A@D)
            v=Cm.reshape(-1); C[:1024,j]=v.real; C[1024:,j]=v.imag
        G+=C.T@C
w,V=np.linalg.eigh(G)
dim=int(np.sum(w<1e-8*max(w)))
print('P1（12 生成元）D 空间维数 =',dim)
# 系数投影：c_k = <D,H_k>/<H_k,H_k>
norms=np.array([np.real(np.vdot(H,H)) for H in Harr])
def coeff(D):
    v=D.reshape(-1)
    return np.array([np.real(np.vdot(Harr[k],v))/norms[k] for k in range(1024)])
Q=V[:,:dim]
labels=[]
for c in range(3):
    for i in range(2): labels.append(f'Q{c}{i}')
for c in range(3): labels.append(f'uc{c}')
for c in range(3): labels.append(f'dc{c}')
for i in range(2): labels.append(f'L{i}')
labels+=['ec','nuc']
def block_op(rows,cols):
    D=np.zeros((32,32),dtype=complex)
    for i in rows:
        for j in cols:
            D[i,16+j]=1; D[16+j,i]=1
    return D
blocks={'Q-uc':(range(0,6),range(6,9)),'Q-dc':(range(0,6),range(9,12)),
        'L-ec':(range(12,14),[14]),'L-nuc':(range(12,14),[15]),
        'ec-ec':([14],[14]),'nuc-nuc':([15],[15]),
        'Q-Q':(range(0,6),range(0,6)),'uc-dc':(range(6,9),range(9,12))}
for name,(ri,rj) in blocks.items():
    D=block_op(list(ri),list(rj))
    c=coeff(D); n=np.linalg.norm(c)
    frac=np.linalg.norm(Q.T@c)/max(n,1e-30)
    print(f'{name}: 系数投影占比 = {frac:.3f}')
# 单态质量与对角的投影
for name,(ri,rj) in {'ec-ec':([14],[14]),'nuc-nuc':([15],[15])}.items():
    D=block_op(list(ri),list(rj)); c=coeff(D)
    print(name,'在空间内的残差 =',np.linalg.norm(c-Q@(Q.T@c)))
