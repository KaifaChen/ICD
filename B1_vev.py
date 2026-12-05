# -*- coding: utf-8 -*-
r"""下一步：VEV/小群分析——4 实维色单态空间里，沿 VEV 与横向各多少。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\B1_invariant.py", encoding="utf-8").read().split("print('SM 不变 D：one-form 空间")[0])
algs=[pi32(g) for g in gen]+[1j*pi32(g) for g in gen]
forms=[A@(D@B-B@D) for A in algs for B in algs]
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); basis=vt[:rank].conj().T
# 色单态 4 实维的子空间：投影到 (1,2,±1/2) 位置
posu=[(idx(('L',i)),idx(('ec',))) for i in range(2)]+[(idx(('ec',)),idx(('L',i))) for i in range(2)]
posd=[(idx(('L',i)),idx(('nuc',))) for i in range(2)]+[(idx(('nuc',)),idx(('L',i))) for i in range(2)]
pos=posu+posd
# 4 个实向量：one-form 基在这些位置的投影
cols=[]
for k in range(rank):
    C=(F@basis[:,k]).reshape(32,32)[:16,16:]
    v=np.concatenate([np.array([C[i,j] for i,j in pos])])
    cols.append(np.concatenate([v.real,v.imag]))
M=np.array(cols).T
u2,s2,vt2=np.linalg.svd(M,full_matrices=False)
r2=int(np.sum(s2>1e-8)); Q=u2[:,:r2]
print('色单态投影维数',r2)
# VEV：H_u 方向 ve=(0.4,0.6) 放在 (L,ec)
ve=np.array([0.4,0.6])
v=np.zeros(2*len(posu)+2*len(posd))
# posu 的前 4 个是 (L_i,ec)，后 4 个 (ec,L_i)；VEV 只在 (L_i,ec) 的 i=0,1
for i in range(2):
    v[i]=ve[i]
vv=np.concatenate([v.real,v.imag])
proj=Q@(Q.T@vv)
print('VEV 在子空间内的分量范数 =',np.linalg.norm(proj),' / 总',np.linalg.norm(vv))
# 小群：生成元 X 满足 X ve = 0（在 H_u 的 2 维上）
little=[]
for g in gen:
    # 取 L 块（2x2）作用在 ve 上
    sub=np.array([[g[idx(('L',i)),idx(('L',j))] for j in range(2)] for i in range(2)])
    if np.linalg.norm(sub@ve)<1e-9: little.append(np.linalg.norm(g))
print('小群生成元数（X ve=0）=',len(little))
print('破缺生成元数 =',len(gen)-len(little))
