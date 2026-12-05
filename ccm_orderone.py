# -*- coding: utf-8 -*-
r"""CCM order-one（正确左右分工）：[[D,L(a)],R(b)]=0，D=[[0,M],[M^dag,0]]，求 M 空间。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_lr3.py", encoding="utf-8").read().split("mx=0")[0])
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex)
lam=[np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex),
     np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex),
     np.diag([1,-1,0]).astype(complex),
     np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex),
     np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex),
     np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex),
     np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex),
     np.diag([1,1,-2]).astype(complex)/np.sqrt(3)]
# 左生成元：C(1)、H_L(4)、H_R(4) = 9；右生成元：M_3(9 复，取 18 实)
Ls=[]
# C：四个块同相位？取 λ1=λ2=λ3=λ4=1（整体 U(1)）与 i 倍
Ls.append(L(1,1,1,1,np.eye(2,dtype=complex),np.eye(2,dtype=complex)))
Ls.append(1j*Ls[0])
for S in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
    Ls.append(L(0,0,0,0,S,np.eye(2,dtype=complex)))
for S in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
    Ls.append(L(0,0,0,0,np.eye(2,dtype=complex),S))
Rs=[]
for mm in [np.eye(3,dtype=complex)]+lam:
    Rs.append(R(mm)); Rs.append(1j*R(mm))
# D = [[0,M],[M^dag,0]]；M 的 256 复参数（基 E_ij）
basisM=[]
for i in range(16):
    for j in range(16):
        E=np.zeros((16,16),dtype=complex); E[i,j]=1
        basisM.append(E)
        E2=np.zeros((16,16),dtype=complex); E2[i,j]=1j
        basisM.append(E2)
Dlist=[]
for M in basisM:
    D=np.zeros((32,32),dtype=complex); D[:16,16:]=M; D[16:,:16]=M.conj().T
    Dlist.append(D)
# 约束：[[D,L(a)],R(b)]=0
rows=[]
for Lm in Ls:
    for Rm in Rs:
        for D in Dlist:
            C=(D@Lm-Lm@D)@Rm - Rm@(D@Lm-Lm@D)
            v=C.reshape(-1)
            rows.append(np.concatenate([v.real,v.imag]))
A=np.array(rows)
u,s,vt=np.linalg.svd(A,full_matrices=False)
tol=max(A.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
print('M 空间实参数 =',len(basisM)*2,'; 约束秩 =',rank,'; 解空间实维 =',len(basisM)*2-rank)
print('  （CCM 的 31 参数是 moduli，解空间应 >=31）')
