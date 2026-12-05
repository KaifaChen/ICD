# -*- coding: utf-8 -*-
r"""Krajewski 字面实现（N=1，16 维）：H_m = ⊕ C^{n_a}⊗C^{m}⊗C^{n_b}；
   左 λ_a(a)⊗1⊗1，右 1⊗1⊗λ_b(a)^T；D = T^{2_R 1}_{2_L 1} + T^{2_R 3}_{2_L 3}。"""
import numpy as np
# reps: 0=1,1=1bar,2=2L,3=2R,4=3,5=3bar; n = 1,1,2,2,3,3
n=[1,1,2,2,3,3]
# A_LR mu_f 非零：(2L,1),(2L,3),(2R,1),(2R,3)，带符号 +,+,-,-
blocks=[(2,0),(2,4),(3,0),(3,4)]
# 基：每块 C^{n_a} x C^1 x C^{n_b}
def block_dim(a,b): return n[a]*n[b]
offs={}; s=0
for (a,b) in blocks:
    offs[(a,b)]=s; s+=block_dim(a,b)
D=s
print('dim',D,'blocks',[(a,b,block_dim(a,b)) for a,b in blocks])
# 左作用：lambda_a(x) 在第一个因子（a 的 rep），其余 I
def Lop(a_rep, mat, charge=0.0):
    M=np.zeros((D,D),dtype=complex)
    for (a,b) in blocks:
        if a!=a_rep: continue
        o=offs[(a,b)]; na=n[a]; nb=n[b]
        # 第一个因子 mat (na x na)，第二因子 1，第三因子 I_nb
        M[o:o+na*nb, o:o+na*nb]=np.kron(mat,np.eye(nb))
        M[o:o+na*nb, o:o+na*nb]+=charge*np.eye(na*nb)
    return M
# 右作用：I_{na} x 1 x lambda_b^T
def Rop(b_rep, mat):
    M=np.zeros((D,D),dtype=complex)
    for (a,b) in blocks:
        if b!=b_rep: continue
        o=offs[(a,b)]; na=n[a]; nb=n[b]
        M[o:o+na*nb, o:o+na*nb]=np.kron(np.eye(na),mat.T)
    return M
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex)
# A_F 子代数：C(z)、H_L(q) 在 2L、H_R(diag) 在 2R、M_3(m) 右作用在 3
tests=[]
for z in [1,1j]:
    M=np.zeros((D,D),dtype=complex)
    for (a,b) in blocks: 
        o=offs[(a,b)]; M[o:o+n[a]*n[b],o:o+n[a]*n[b]]=z*np.eye(n[a]*n[b])
    tests.append(M)
for q in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
    tests.append(Lop(2,q))
for lamv in [1,1j]:
    tests.append(Lop(3,np.diag([lamv,lamv.conjugate()])))
lam=[np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex),
     np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex),
     np.diag([1,-1,0]).astype(complex),
     np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex),
     np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex),
     np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex),
     np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex),
     np.diag([1,1,-2]).astype(complex)/np.sqrt(3)]
for mm in [np.eye(3,dtype=complex)]+lam:
    tests.append(Rop(4,mm))
# D_F：M1 (2x2) 从 (2L,1) 到 (2R,1)；M3 (2x2) x I3 从 (2L,3) 到 (2R,3)
rng=np.random.default_rng(0)
M1=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
M3=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
DF=np.zeros((D,D),dtype=complex)
o1=offs[(2,0)]; o2=offs[(3,0)]  # 1_dim blocks: 2x1
DF[o2:o2+2, o1:o1+2]=M1; DF[o1:o1+2, o2:o2+2]=M1.conj().T
o3=offs[(2,4)]; o4=offs[(3,4)]  # 2x3 blocks
B=np.kron(M3,np.eye(3))
DF[o4:o4+6, o3:o3+6]=B; DF[o3:o3+6, o4:o4+6]=B.conj().T
mx=0
for a in tests:
    for b in tests:
        C=(DF@a-a@DF)@b - b@(DF@a-a@DF)
        mx=max(mx,np.linalg.norm(C))
print('order-one max =',mx)
