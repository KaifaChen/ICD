# -*- coding: utf-8 -*-
r"""CCM 双模的正确左右分工：左在左因子（2_L/2_R/C），右在右因子（3^0 的 M_3）。
   验证 [L,R]=0，并写 J_F（swap）与 D_F（不变 Yukawa）。"""
import numpy as np
# 32 维：b1=2L(2), b2=2R(2), b3=2L⊗3^0(6), b4=2R⊗3^0(6), 然后 E^0 的 16
def L(lam1,lam2,lam3,lam4,qL,qR,conj=False):
    M=np.zeros((32,32),dtype=complex)
    M[0:2,0:2]=lam1*qL
    M[2:4,2:4]=lam2*qR
    M[4:10,4:10]=lam3*np.kron(qL,np.eye(3))
    M[10:16,10:16]=lam4*np.kron(qR,np.eye(3))
    if conj:
        M=M.conj()
    return M
def R(m,conj=False):
    M=np.zeros((32,32),dtype=complex)
    M[4:10,4:10]=np.kron(np.eye(2),m)
    M[10:16,10:16]=np.kron(np.eye(2),m)
    if conj:
        M=M.conj()
    return M
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex)
m=np.array([[1,2,3],[0,4,5],[0,0,6]],dtype=complex)
mx=0
for qL in [s1,s2,s3]:
    for qR in [s1,s3]:
        for mm in [m,m.T.conj()]:
            for conj in [False,True]:
                Lm=L(0.3,0.5,0.7,0.2,qL,qR,conj); Rm=R(mm,conj)
                mx=max(mx,np.linalg.norm(Lm@Rm-Rm@Lm))
print('max ||[L,R]|| =',mx)
# J_F：swap E <-> E^0 + conj
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
print('J^2 - 1 =',np.linalg.norm(Jm@Jm.conj()-np.eye(32)))
