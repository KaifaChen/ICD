# -*- coding: utf-8 -*-
r"""CCM 双模的左右作用：3^0 上取 m 还是 m^T？用 [L,R]=0 判定。"""
import numpy as np
NR=3
# 块：b1=2L (2), b2=2R (2), b3=2L x 3^0 (6), b4=2R x 3^0 (6)；E^0 共轭
# 模块维数 16 (E) + 16 (E^0) = 32
def blk(n): return np.zeros(n,dtype=complex)
# 左作用：qL 在 b1, b3 的 2 指标；qR 在 b2, b4；m 在 b3, b4 的 3 指标
def L(qL,qR,m,conj=False):
    M=np.zeros((32,32),dtype=complex)
    # b1: 2
    M[0:2,0:2]=qL
    # b2: 2
    M[2:4,2:4]=qR
    # b3: 2x3 = kron(qL, m^T?)；b4: kron(qR, m^T?)
    mm = m.T.conj() if conj else m
    M[4:10,4:10]=np.kron(qL,mm)
    M[10:16,10:16]=np.kron(qR,mm)
    # E^0：共轭（暂取逐元共轭）
    M[16:18,16:18]=qL.conj()
    M[18:20,18:20]=qR.conj()
    M[20:26,20:26]=np.kron(qL.conj(),mm.conj())
    M[26:32,26:32]=np.kron(qR.conj(),mm.conj())
    return M
def R(qL,qR,m,conj=False):
    # 右作用：转置（opposite），作用在 E 的右因子
    M=np.zeros((32,32),dtype=complex)
    mm = m if conj else m.T
    M[0:2,0:2]=np.eye(2)  # 1^0 上平凡
    M[2:4,2:4]=np.eye(2)
    M[4:10,4:10]=np.kron(np.eye(2),mm)
    M[10:16,10:16]=np.kron(np.eye(2),mm)
    M[16:18,16:18]=np.eye(2)
    M[18:20,18:20]=np.eye(2)
    M[20:26,20:26]=np.kron(np.eye(2),mm.conj())
    M[26:32,26:32]=np.kron(np.eye(2),mm.conj())
    return M
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex)
lam=np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex)
for conj in [False,True]:
    mx=0
    for qL in [s1,s2,s3,1j*s1]:
        for m in [lam, lam.T.conj()]:
            Lm=L(qL,np.eye(2),m,conj); Rm=R(np.eye(2),np.eye(2),m,conj)
            mx=max(mx,np.linalg.norm(Lm@Rm-Rm@Lm))
    print('conj=',conj,' max ||[L,R]|| =',mx)
