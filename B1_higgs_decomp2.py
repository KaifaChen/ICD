# -*- coding: utf-8 -*-
r"""B1 第二步修正：分量 Y = Y_i + Y_j（16bar 的电荷为负）；找 (1,2,±1/2) 的位置并投影。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\B1_inner_fluct.py", encoding="utf-8").read().split("print('内涨落 one-form 空间维数")[0])
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); basis=vt[:rank].conj().T
print('one-form 维数',rank)
def col_rep(l):
    if l[0]=='Q': return '3'
    if l[0] in ('uc','dc'): return '3b'
    return '1'
def weak_rep(l):
    if l[0] in ('Q','L'): return '2'
    return '1'
def conj_rep(r):
    return {'3':'3b','3b':'3','1':'1'}[r]
pos_up=[]; pos_dn=[]
for i in range(16):
    for j in range(16):
        Yi,Yj=Y[labels[i][0]],Y[labels[j][0]]
        Yc=round(Yi+Yj,4)
        ci,cj=col_rep(labels[i]),conj_rep(col_rep(labels[j]))
        wi,wj=weak_rep(labels[i]),weak_rep(labels[j])
        csing=(ci==cj)
        wdouble=((wi,wj) in [('2','1'),('1','2')])
        if csing and wdouble:
            if abs(Yc-0.5)<1e-6: pos_up.append((i,j))
            if abs(Yc+0.5)<1e-6: pos_dn.append((i,j))
print('(1,2,1/2):',[(labels[i],labels[j]) for i,j in pos_up])
print('(1,2,-1/2):',[(labels[i],labels[j]) for i,j in pos_dn])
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
# 颜色三重态 Higgs (3,1,-1/3) 与 (3bar,1,1/3)
posT=[];posTb=[]
for i in range(16):
    for j in range(16):
        Yi,Yj=Y[labels[i][0]],Y[labels[j][0]]
        Yc=round(Yi+Yj,4)
        ci,cj=col_rep(labels[i]),conj_rep(col_rep(labels[j]))
        wi,wj=weak_rep(labels[i]),weak_rep(labels[j])
        if wi==wj=='1':
            if ci=='3' and cj=='3b' and abs(Yc+1/3)<1e-6: posT.append((i,j))
            if ci=='3b' and cj=='3' and abs(Yc-1/3)<1e-6: posTb.append((i,j))
print('(3,1,-1/3) 位置数',len(posT),' 投影维数',proj_rank(posT) if posT else 0)
print('(3bar,1,1/3) 位置数',len(posTb),' 投影维数',proj_rank(posTb) if posTb else 0)
