# -*- coding: utf-8 -*-
r"""B1 第三步：96 维（3 代）的内涨落——H_u/H_d 投影是否补全到 4 实维。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\B1_inner_fluct.py", encoding="utf-8").read().split("print('内涨落 one-form 空间维数")[0])
# 单代 32 维的 Yukawa 块（与之前相同），加 3x3 代矩阵
rng=np.random.default_rng(1)
NR=3
def gen_matrix():
    return rng.normal(size=(NR,NR))+1j*rng.normal(size=(NR,NR))
Yu,Yd,Ye,Ynu,MR = gen_matrix(),gen_matrix(),gen_matrix(),gen_matrix(),gen_matrix()
MR=(MR+MR.T)/2
# 单代 16x16 的块：用投影矩阵 P_sector 表示
def P(rows,cols):
    M=np.zeros((16,16),dtype=complex)
    for i in rows:
        for j in cols: M[i,j]=1
    return M
Q=range(0,6); UC=range(6,9); DC=range(9,12); L=range(12,14); EC=[14]; NUC=[15]
blocks=[(P(Q,UC),Yu),(P(Q,DC),Yd),(P(L,EC),Ye),(P(L,NUC),Ynu),(P(NUC,NUC),MR)]
# 96 维：M = sum block (16x16) kron Y (3x3)；D = [[0,M],[M^dag,0]]
M96=np.zeros((48,48),dtype=complex)
for B,Y in blocks:
    M96 += np.kron(B,Y)
D96=np.zeros((96,96),dtype=complex); D96[:48,48:]=M96; D96[48:,:48]=M96.conj().T
# 代数：pi_32(a) kron I3
def pi96(g):
    return np.kron(pi32(g),np.eye(NR))
algs=[]
for g in gen:
    algs.append(pi96(g)); algs.append(1j*pi96(g))
forms=[]
for A in algs:
    for B in algs:
        forms.append(A@(D96@B-B@D96))
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
print('96 维 one-form 空间（复）=',rank,'  （单代是 78）')
basis=vt[:rank].conj().T
# 96 维的指标：16 分量 x 3 代
def idx96(l,g): 
    i=idx(l) if isinstance(l,tuple) else labels.index(l)
    return i*NR+g
# H_u 位置：(L_i, e^c) 与 (e^c, L_i)，带代指标
pos=[]
for a in range(NR):
    for b in range(NR):
        for i in range(2):
            pos.append((idx96(('L',i),a), idx96(('ec',),b)))
            pos.append((idx96(('ec',),a), idx96(('L',i),b)))
# 96x96 矩阵的 (row, col)：上半 48 是 16x3，下半 48 是 16bar x3
# 一形式在 (L,ec) 块：行 = 16 的 L，列 = 16bar 的 ec（列偏移 +48）
pos2=[(r, c+48) for (r,c) in pos]
def proj_rank_positions(positions, D=96):
    cols=[]
    for k in range(rank):
        C=(F@basis[:,k]).reshape(D,D)
        v=np.array([C[r,c] for r,c in positions])
        cols.append(np.concatenate([v.real,v.imag]))
    M=np.array(cols).T
    return np.linalg.matrix_rank(M,tol=1e-8)
print('H_u (1,2,1/2) 96 维投影维数（实）=',proj_rank_positions(pos2))
# H_d
posd=[]
for a in range(NR):
    for b in range(NR):
        for i in range(2):
            posd.append((idx96(('L',i),a), idx96(('nuc',),b)))
            posd.append((idx96(('nuc',),a), idx96(('L',i),b)))
posd2=[(r,c+48) for (r,c) in posd]
print('H_d (1,2,-1/2) 96 维投影维数（实）=',proj_rank_positions(posd2))
