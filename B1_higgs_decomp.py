# -*- coding: utf-8 -*-
r"""B1 第二步：78 维 one-form 空间按 SM 量子数分解——找 (1,2,±1/2) 的 Higgs 分量。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\B1_inner_fluct.py", encoding="utf-8").read().split("print('内涨落 one-form 空间维数")[0])
# 重建 one-form 基（复秩）
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
basis=vt[:rank].conj().T   # 1024 x rank
print('one-form 维数',rank)
# 分量：M_{ij} 的 SM 量子数 = (color_i ⊗ color_j*, weak_i ⊗ weak_j*, Y_i - Y_j)
# 找 (1,2,1/2) 与 (1,2,-1/2) 的矩阵元位置
def comp_rep(i,j):
    li, lj = labels[i], labels[j]
    Yi, Yj = Y[li[0]], Y[lj[0]]
    # color rep: Q=3, uc=3bar, dc=3bar, L=1, ec=1, nuc=1
    def col(l):
        if l[0]=='Q': return '3'
        if l[0] in ('uc','dc'): return '3b'
        return '1'
    def weak(l):
        if l[0] in ('Q','L'): return '2'
        return '1'
    return (col(li), col(lj), weak(li), weak(lj), round(Yi-Yj,4))
# 列出所有 (1,2,1/2) 与 (1,2,-1/2) 的位置
pos_up=[]; pos_dn=[]
for i in range(16):
    for j in range(16):
        c1,c2,w1,w2,dY=comp_rep(i,j)
        # 色单态：c1==c2（3 与 3bar 不算）；弱：一个 2 一个 1
        if c1==c2=='1' and {w1,w2}=={'2','1'}:
            if abs(dY-0.5)<1e-6: pos_up.append((i,j))
            if abs(dY+0.5)<1e-6: pos_dn.append((i,j))
print('(1,2,1/2) 位置:',[(labels[i],labels[j]) for i,j in pos_up])
print('(1,2,-1/2) 位置:',[(labels[i],labels[j]) for i,j in pos_dn])
# 投影：one-form 空间在这些位置上的秩
def proj_rank(positions):
    cols=[]
    for k in range(rank):
        C=(F@basis[:,k]).reshape(32,32)[:16,16:]
        v=np.array([C[i,j] for i,j in positions])
        cols.append(np.concatenate([v.real,v.imag]))
    M=np.array(cols).T
    return np.linalg.matrix_rank(M,tol=1e-8)
print('H_u (1,2,1/2) 投影维数 =',proj_rank(pos_up))
print('H_d (1,2,-1/2) 投影维数 =',proj_rank(pos_dn))
