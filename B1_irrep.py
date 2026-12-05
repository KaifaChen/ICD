# -*- coding: utf-8 -*-
r"""下一步：68 维 one-form 空间的 SM 不可约分解（色单态部分）。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\B1_invariant.py", encoding="utf-8").read().split("print('SM 不变 D：one-form 空间")[0])
# 重新算 one-form 基
algs=[]
for g in gen: algs.append(pi32(g)); algs.append(1j*pi32(g))
forms=[A@(D@B-B@D) for A in algs for B in algs]
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); basis=vt[:rank].conj().T
print('one-form 维数',rank)
# 色：Q=3, uc/dc=3bar, L/ec/nuc=1
def col(l):
    if l[0]=='Q': return '3'
    if l[0] in ('uc','dc'): return '3b'
    return '1'
def weak(l):
    if l[0] in ('Q','L'): return '2'
    return '1'
def Yv(l): return Y[l[0]]
# 色单态对：c_i == c_j（行色 = 列标签色）
groups={}
for i in range(16):
    for j in range(16):
        if col(labels[i])!=col(labels[j]): continue
        w=tuple(sorted([weak(labels[i]),weak(labels[j])]))
        y=round(Yv(labels[i])+Yv(labels[j]),4)
        groups.setdefault((w,y),[]).append((i,j))
for key,positions in sorted(groups.items()):
    cols=[]
    for k in range(rank):
        C=(F@basis[:,k]).reshape(32,32)[:16,16:]
        v=np.array([C[i,j] for i,j in positions])
        cols.append(np.concatenate([v.real,v.imag]))
    M=np.array(cols).T
    r=np.linalg.matrix_rank(M,tol=1e-8)
    print(f'弱 {key[0]}, Y={key[1]:+.2f}: 位置 {len(positions)}, 投影维数(实) {r}')
