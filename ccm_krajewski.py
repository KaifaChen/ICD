# -*- coding: utf-8 -*-
r"""按 Cacic §3.5/§4.6 建 CCM 双模：μ_f 的 4 个非零块，D_F = 两个 6x6 矩阵（N=3）。
   检验 order-one（对子代数 A_F）与 J。"""
import numpy as np
N=3
# 48 维 H_f：L1(2xN=6), R1(6), L3(2x3xN=18), R3(18)
dims=[2*N, 2*N, 2*3*N, 2*3*N]
offs=np.cumsum([0]+dims); D=sum(dims)
print('H_f dim',D,'blocks',dims)
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex)
lam=[np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex),
     np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex),
     np.diag([1,-1,0]).astype(complex),
     np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex),
     np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex),
     np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex),
     np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex),
     np.diag([1,1,-2]).astype(complex)/np.sqrt(3)]
# 左作用：C(ζ)、H_L(q) 在 L1/L3 的 2 指标、H_R(diag) 在 R1/R3
def Lop(z,qL,qR):
    M=np.zeros((D,D),dtype=complex)
    # L1: 2xN -> qL kron I_N
    M[offs[0]:offs[0]+2*N, offs[0]:offs[0]+2*N]=np.kron(qL,np.eye(N))
    M[offs[1]:offs[1]+2*N, offs[1]:offs[1]+2*N]=np.kron(qR,np.eye(N))
    # L3: 2x3xN -> (qL kron I_3) kron I_N
    M[offs[2]:offs[2]+2*3*N, offs[2]:offs[2]+2*3*N]=np.kron(np.kron(qL,np.eye(3)),np.eye(N))
    M[offs[3]:offs[3]+2*3*N, offs[3]:offs[3]+2*3*N]=np.kron(np.kron(qR,np.eye(3)),np.eye(N))
    return M
# 右作用：色 m 在 L3/R3 的 3 指标（右作用 = 在 3 上）
def Rop(m):
    M=np.zeros((D,D),dtype=complex)
    M[offs[2]:offs[2]+2*3*N, offs[2]:offs[2]+2*3*N]=np.kron(np.kron(np.eye(2),m.T),np.eye(N))
    M[offs[3]:offs[3]+2*3*N, offs[3]:offs[3]+2*3*N]=np.kron(np.kron(np.eye(2),m.T),np.eye(N))
    return M
# D_F：L1->R1 的 M1 (6x6)，L3->R3 的 M3 (6x6) kron I3
rng=np.random.default_rng(0)
M1=rng.normal(size=(2*N,2*N))+1j*rng.normal(size=(2*N,2*N))
M3=rng.normal(size=(2*N,2*N))+1j*rng.normal(size=(2*N,2*N))
DF=np.zeros((D,D),dtype=complex)
DF[offs[1]:offs[1]+2*N, offs[0]:offs[0]+2*N]=M1
DF[offs[0]:offs[0]+2*N, offs[1]:offs[1]+2*N]=M1.conj().T
B3=np.kron(M3,np.eye(3))
DF[offs[3]:offs[3]+2*3*N, offs[2]:offs[2]+2*3*N]=B3
DF[offs[2]:offs[2]+2*3*N, offs[3]:offs[3]+2*3*N]=B3.conj().T
# order-one：[[D,L(a)],R(b)]=0，a in A_F (C, H_L, H_R_diag, M_3右作用)
# 子代数 a=(z,q,m)：Lop(z,q,diag) 与 Rop(m)
tests=[]
for qL in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
    tests.append(Lop(0,qL,np.eye(2,dtype=complex)))
for z in [1,1j]:
    tests.append(Lop(z,np.eye(2,dtype=complex),np.eye(2,dtype=complex)))
# H_R：diag(λ,λ̄)；取 λ=1 与 λ=i（U(1)）
for lamv in [1,1j]:
    tests.append(Lop(0,np.eye(2,dtype=complex),np.diag([lamv,lamv.conjugate()])))
for mm in [np.eye(3,dtype=complex)]+lam:
    tests.append(Rop(mm))
mx=0
for a in tests:
    for b in tests:
        C=(DF@a-a@DF)@b - b@(DF@a-a@DF)
        mx=max(mx,np.linalg.norm(C))
print('order-one max =',mx)
