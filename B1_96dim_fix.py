# -*- coding: utf-8 -*-
r"""修正 96 维：SM 不变 Yukawa 块 x 3x3 代矩阵；重算 one-form 与投影。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\B1_inner_fluct.py", encoding="utf-8").read().split("print('内涨落 one-form 空间维数")[0])
NR=3
rng=np.random.default_rng(2)
def gm(): return rng.normal(size=(NR,NR))+1j*rng.normal(size=(NR,NR))
Yu,Yd,Ye,Ynu,MR=gm(),gm(),gm(),gm(),gm(); MR=(MR+MR.T)/2
vu=np.array([0.7,0.3]); vd=np.array([0.2,0.9]); ve=np.array([0.4,0.6]); vnu=np.array([0.8,0.1])
# SM 不变的单代块（16x16）
def block_Qu(): 
    M=np.zeros((16,16),complex)
    for c in range(3):
        for i in range(2): M[idx(('Q',c,i)),idx(('uc',c))]=vu[i]
    return M
def block_Qd():
    M=np.zeros((16,16),complex)
    for c in range(3):
        for i in range(2): M[idx(('Q',c,i)),idx(('dc',c))]=vd[i]
    return M
def block_Le():
    M=np.zeros((16,16),complex)
    for i in range(2): M[idx(('L',i)),idx(('ec',))]=ve[i]
    return M
def block_Ln():
    M=np.zeros((16,16),complex)
    for i in range(2): M[idx(('L',i)),idx(('nuc',))]=vnu[i]
    return M
def block_MR():
    M=np.zeros((16,16),complex); M[idx(('nuc',)),idx(('nuc',))]=0.5; return M
blocks=[(block_Qu(),Yu),(block_Qd(),Yd),(block_Le(),Ye),(block_Ln(),Ynu),(block_MR(),MR)]
M96=np.zeros((48,48),complex)
for B,Y in blocks: M96+=np.kron(B,Y)
D96=np.zeros((96,96),complex); D96[:48,48:]=M96; D96[48:,:48]=M96.conj().T
def pi96(g): return np.kron(pi32(g),np.eye(NR))
algs=[]
for g in gen: algs.append(pi96(g)); algs.append(1j*pi96(g))
forms=[A@(D96@B-B@D96) for A in algs for B in algs]
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); basis=vt[:rank].conj().T
print('SM 不变 96 维 one-form（复）=',rank)
def idx96(l,g):
    i=idx(l) if isinstance(l,tuple) else labels.index(l)
    return i*NR+g
def proj(positions):
    cols=[]
    for k in range(rank):
        C=(F@basis[:,k]).reshape(96,96)
        v=np.array([C[r,c+48] for r,c in positions])
        cols.append(np.concatenate([v.real,v.imag]))
    M=np.array(cols).T
    return np.linalg.matrix_rank(M,tol=1e-8)
# H_u 位置：(L,ec) 与 (ec,L)
posu=[]
for a in range(NR):
    for b in range(NR):
        for i in range(2):
            posu.append((idx96(('L',i),a), idx96(('ec',),b)))
            posu.append((idx96(('ec',),a), idx96(('L',i),b)))
print('H_u 投影（实）=',proj(posu))
posd=[]
for a in range(NR):
    for b in range(NR):
        for i in range(2):
            posd.append((idx96(('L',i),a), idx96(('nuc',),b)))
            posd.append((idx96(('nuc',),a), idx96(('L',i),b)))
print('H_d 投影（实）=',proj(posd))
