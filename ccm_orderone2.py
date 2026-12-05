# -*- coding: utf-8 -*-
r"""修正 order-one 的线性系统维度：未知=1024 实系数，约束矩阵 (N*2048, 1024)。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_orderone.py", encoding="utf-8").read().split("# 约束：[[D,L(a)],R(b)]=0")[0])
# 正确构造：每个 (Lm,Rm) 一个 (2048,1024) 块
blocks=[]
for Lm in Ls:
    for Rm in Rs:
        cols=[]
        for D in Dlist:
            C=(D@Lm-Lm@D)@Rm - Rm@(D@Lm-Lm@D)
            v=C.reshape(-1)
            cols.append(np.concatenate([v.real,v.imag]))
        blocks.append(np.array(cols).T)   # 2048 x 1024
A=np.vstack(blocks)
print('A shape',A.shape)
u,s,vt=np.linalg.svd(A,full_matrices=False)
tol=max(A.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
print('rank',rank,' 解空间（实）=',1024-rank)
