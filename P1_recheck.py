# -*- coding: utf-8 -*-
r"""P1 复核：朴素 J 下 16 维 D 空间的独立验证 + 夸克/轻子 Yukawa 块的投影检验。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\order_one.py", encoding="utf-8").read().split("# ---------- order-one")[0])
def pi32(g):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=g; M[16:,16:]=g.conj(); return M
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def R(g):
    M=pi32(g); return Jm@M.conj()@Jm
# 24 个代数元素（含 i 倍，正确 pi(ig)=i pi(g)）
algs=[]
for g in gen:
    algs.append(g); algs.append(1j*g)
P=[pi32(a) for a in algs]
Rl=[R(a) for a in algs]
# Hermitian 基
Herm=[]
for i in range(32):
    E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
for i in range(32):
    for j in range(i+1,32):
        E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
        E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
Harr=np.array([H.reshape(-1) for H in Herm])
# Gram 累积（24x24 对）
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
print('P1 复核：D 空间维数 =',dim)
# 每个基解的残差（对 24 元素）
basis=V[:,:dim]
mx=0
for k in range(dim):
    D=(basis[:,k]@Harr).reshape(32,32)
    for A in P:
        for RB in Rl:
            Cm=(D@A@RB-A@D@RB)-(RB@D@A-RB@A@D)
            mx=max(mx,np.linalg.norm(Cm))
print('16 个基解的最大残差 =',mx)
# 夸克/轻子 Yukawa 块的投影检验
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
        'ec-ec':([14],[14]),'nuc-nuc':([15],[15])}
Q=np.linalg.qr(basis)[0]  # 正交基（dim 列）
for name,(ri,rj) in blocks.items():
    D=block_op(list(ri),list(rj))
    v=D.reshape(-1)
    vv=v.real  # Hermitian D 的实向量
    proj=Q@(Q.T@vv)
    frac=np.linalg.norm(proj)/max(1e-30,np.linalg.norm(vv))
    print(f'{name}: 投影占比 = {frac:.3f}  (1=在 D 空间内, 0=不在)')
