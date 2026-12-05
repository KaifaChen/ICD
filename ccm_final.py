# -*- coding: utf-8 -*-
r"""CCM 正确结构：左 L(a) 在 E；右 R(a) = L(a)^T 在 E^0（opposite，不是共轭）；J=swap。
   order-zero 应自动 0；order-one 求 D 空间。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_lr3.py", encoding="utf-8").read().split("mx=0")[0])
# L(a) 是 32 维上、只在 E（0:16）非零的块对角；R(a) = 在 E^0（16:32）上的转置
def Lop(a):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=a; return M
def Rop(a):
    M=np.zeros((32,32),dtype=complex); M[16:,16:]=a.T; return M
# 代数生成元：C(2)、H_L(4)、H_R(4)、M_3(18) 作为 16x16 块
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex)
lam=[np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex),
     np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex),
     np.diag([1,-1,0]).astype(complex),
     np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex),
     np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex),
     np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex),
     np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex),
     np.diag([1,1,-2]).astype(complex)/np.sqrt(3)]
gen16=[]
# C: 4 块同相位（用 16x16 对角：b1,b2,b3,b4 各块）
def Cdiag(vals):
    M=np.zeros((16,16),dtype=complex)
    M[0:2,0:2]=vals[0]*np.eye(2); M[2:4,2:4]=vals[1]*np.eye(2)
    M[4:10,4:10]=vals[2]*np.eye(6); M[10:16,10:16]=vals[3]*np.eye(6)
    return M
gen16.append(Cdiag([1,1,1,1])); gen16.append(1j*Cdiag([1,1,1,1]))
for S in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
    M=np.zeros((16,16),dtype=complex); M[0:2,0:2]=S; M[4:10,4:10]=np.kron(S,np.eye(3)); gen16.append(M)
for S in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
    M=np.zeros((16,16),dtype=complex); M[2:4,2:4]=S; M[10:16,10:16]=np.kron(S,np.eye(3)); gen16.append(M)
for mm in [np.eye(3,dtype=complex)]+lam:
    M=np.zeros((16,16),dtype=complex); M[4:10,4:10]=np.kron(np.eye(2),mm); M[10:16,10:16]=np.kron(np.eye(2),mm); gen16.append(M)
# order-one
Dlist=[]
for i in range(16):
    for j in range(16):
        for im in [0,1]:
            M=np.zeros((16,16),dtype=complex); M[i,j]=1j**im
            D=np.zeros((32,32),dtype=complex); D[:16,16:]=M; D[16:,:16]=M.conj().T
            Dlist.append(D)
blocks=[]
for a in gen16:
    Lm=Lop(a); Rm=Rop(a)
    cols=[]
    for D in Dlist:
        C=(D@Lm-Lm@D)@Rm - Rm@(D@Lm-Lm@D)
        v=C.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
    blocks.append(np.array(cols).T)
A=np.vstack(blocks)
print('A',A.shape)
u,s,vt=np.linalg.svd(A,full_matrices=False)
tol=max(A.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
print('order-one 解空间（实）=',len(Dlist)-rank)
# order-zero 检查
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
mx=0
for a in gen16:
    for b in gen16:
        Rb=Jm@Lop(b).conj()@Jm
        mx=max(mx,np.linalg.norm(Lop(a)@Rb-Rb@Lop(a)))
print('order-zero max =',mx)
