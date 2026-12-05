# -*- coding: utf-8 -*-
r"""分析 4 维纯非对角（Yukawa 型）D 空间的支撑：哪些 (i,j) 元非零。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\recheck4.py", encoding="utf-8").read().split("if dim-rank>0")[0])
# 纯非对角解
Mdiag=np.zeros((2*256, dim))
for k in range(dim):
    Mdiag[:,k]=A[k,:2*256].real
u,s,vt=np.linalg.svd(Mdiag, full_matrices=False)
rank=int(np.sum(s>1e-8*s[0]))
print('纯非对角维数',dim-rank)
labels=[]
for c in range(3):
    for i in range(2): labels.append(f'Q{c}{i}')
for c in range(3): labels.append(f'uc{c}')
for c in range(3): labels.append(f'dc{c}')
for i in range(2): labels.append(f'L{i}')
labels+=['ec','nuc']
for k in range(dim-rank):
    coef=vt[rank+k]
    D=sum(coef[j]*Dmats[j] for j in range(dim))
    M=D[:16,16:]
    nz=[(labels[i],labels[j],round(abs(M[i,j]),3)) for i in range(16) for j in range(16) if abs(M[i,j])>1e-6]
    print(f'解{k}: nnz={len(nz)}')
    print('   ',nz[:20])
