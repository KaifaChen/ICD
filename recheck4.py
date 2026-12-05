# -*- coding: utf-8 -*-
r"""分析朴素 J 下 16 维 D 空间的块结构：对角块 vs 非对角（Yukawa 型）块。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\recheck3.py", encoding="utf-8").read().split("w,V=np.linalg.eigh")[0])
w,V=np.linalg.eigh(G)
dim=int(np.sum(w<1e-8*max(w)))
print('D dim =',dim)
basis=V[:, :dim]  # 1024 x dim
# 分析每个基解的块结构
Dmats=[]
for k in range(dim):
    D=(basis[:,k]@Harr).reshape(32,32)
    Dmats.append(D)
# 对角/非对角能量
diag_norm=np.array([np.linalg.norm(D[:16,:16])+np.linalg.norm(D[16:,16:]) for D in Dmats])
off_norm=np.array([np.linalg.norm(D[:16,16:])+np.linalg.norm(D[16:,:16]) for D in Dmats])
print('对角块范数:',np.round(diag_norm,3))
print('非对角块范数:',np.round(off_norm,3))
# 投影：纯非对角子空间（D12 部分）的维数
# 构造映射：每个解 -> (D11,D22,D12,D21) 的 vec；用 SVD 求非对角部分秩
rows=[]
for D in Dmats:
    rows.append(np.concatenate([D[:16,:16].reshape(-1), D[16:,16:].reshape(-1), D[:16,16:].reshape(-1), D[16:,:16].reshape(-1)]))
A=np.array(rows)
# 非对角部分（D12,D21）的秩
Aoff=A[:, 2*256:]
print('非对角部分秩 =',np.linalg.matrix_rank(Aoff, tol=1e-8))
Adiag=A[:, :2*256]
print('对角部分秩 =',np.linalg.matrix_rank(Adiag, tol=1e-8))
# 找纯 Yukawa 型（D11=D22=0, D12≠0）的解
# 零空间：把 D11,D22 的系数设为 0 的约束
Mdiag=np.zeros((2*256, dim))
for k in range(dim):
    Mdiag[:,k]=A[k,:2*256]
u,s,vt=np.linalg.svd(Mdiag, full_matrices=False)
tol=1e-8*s[0]
rank=int(np.sum(s>tol))
print('对角约束秩 =',rank,'纯非对角解维数 =',dim-rank)
if dim-rank>0:
    coef=vt[rank:].T  # dim x (dim-rank)
    for k in range(min(3,coef.shape[1])):
        D=sum(coef[j,k]*Dmats[j] for j in range(dim))
        print(f'  纯非对角解{k}: ||D11||={np.linalg.norm(D[:16,:16]):.2e} ||D22||={np.linalg.norm(D[16:,16:]):.2e} ||D12||={np.linalg.norm(D[:16,16:]):.3e}')
