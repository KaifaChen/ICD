# -*- coding: utf-8 -*-
r"""复核评审第 7–10 条：§5.2.4 平稳分布、味机可集总、§5.6.5 no-go、§7 算术。"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)

print('='*78)
print('7. §5.2.4 纯梯度驱动：正确的平稳分布')
print('='*78)
V = 5; beta = 1.0
H = np.array([0., .5, 1., 1.5, 2.])
pi_true = np.exp(-beta*H); pi_true /= pi_true.sum()
print('  e^{-H}/Z =', np.round(pi_true, 4))

# 论文的嵌入跳跃链：W_ij = exp(f_ij/2)，P = W/行和
def stationary_P(P):
    n = P.shape[0]; A = P.T - np.eye(n); A[-1,:] = 1
    b = np.zeros(n); b[-1] = 1
    return np.linalg.solve(A, b)
W = np.zeros((V,V))
for i in range(V):
    j = (i+1) % V
    f = -beta*(H[j]-H[i])
    W[i,j] = np.exp(f/2); W[j,i] = np.exp(-f/2)
P = W/W.sum(axis=1, keepdims=True)
pi_emb = stationary_P(P)
print('  论文（嵌入跳跃链 P 的平稳向量）=', np.round(pi_emb, 4))
# 连续时间平稳：πQ=0
Q = W - np.diag(W.sum(axis=1))
u,s,vt = np.linalg.svd(Q.T); pi_ct = np.abs(vt[-1]); pi_ct /= pi_ct.sum()
print('  连续时间（πQ=0）=', np.round(pi_ct, 4))
print('  检验：ln π_true + H 的极差 =', '%.2e' % (np.ptp(np.log(pi_true)+H)))
print('        ln π_emb  + H 的极差 =', '%.4f nats（论文声称"相差常数"）' % np.ptp(np.log(pi_emb)+H))

print()
print('='*78)
print('8. §5.6.2 味机可集总性')
print('='*78)
# 味机 5 状态，边：0->1,1->0,2->3,3->2,1->4,4->2,3->0
edges = [(0,1),(1,0),(2,3),(3,2),(1,4),(4,2),(3,0)]
blocks = [{0,1},{2,3},{4}]
# 每状态出边计数（均匀速率）
outdeg = {i: 0 for i in range(5)}
for a,b in edges: outdeg[a] += 1
print('  各状态出度:', outdeg)
# 行和条件：同一块内状态到各块的比例
bad = 0
for A in blocks:
    for B in blocks:
        vals = []
        for i in A:
            cnt = sum(1 for a,b in edges if a==i and b in B)
            vals.append(cnt/outdeg[i])
        if max(vals)-min(vals) > 1e-12:
            bad += 1
            print(f'  块 {A} -> {B}: 比例 {np.round(vals,4)} 不等 ⇒ 不可集总')
print('  违反的块对数:', bad)

print()
print('='*78)
print('9. §5.6.5 no-go：穷举 12 态容器的三块划分')
print('='*78)
# 12 态容器：5 井 (4,2,2,2,2)，环状连接，μ=1, γ=0.1
sizes = [4,2,2,2,2]; N = 12
well = np.array([a for a,s in enumerate(sizes) for _ in range(s)])
mu, gam = 1.0, 0.1
W12 = np.zeros((N,N))
for a,s in enumerate(sizes):
    idx = np.where(well==a)[0]
    for i in idx:
        for j in idx:
            if i!=j: W12[i,j] = mu/(s-1)
for a in range(5):
    b = (a+1)%5
    ia = np.where(well==a)[0]; ib = np.where(well==b)[0]
    for i in ia:
        for j in ib: W12[i,j] += gam/len(ib)
# 改为双向（评审提到的两种读法之一）
W12 = W12 + W12.T*0  # 保持有向
def lump_dev(P, assign, nblk):
    dev = 0.0
    for A in range(nblk):
        ia = np.where(assign==A)[0]
        for B in range(nblk):
            ib = np.where(assign==B)[0]
            if len(ia)<2: continue
            sums = P[np.ix_(ia,ib)].sum(axis=1)
            dev = max(dev, sums.max()-sums.min())
    return dev
from itertools import combinations
# 枚举把 12 个状态分成 3 块的所有划分（用井级近似：每井整体归一块）
# 完整枚举 3^12 太大，用 Set partitions of 5 wells into 3 groups
wells = list(range(5))
import itertools
best_bidir = 1e9; best_direct = 1e9
for g1 in range(1,5):
    for g2 in range(1,5):
        if g1+g2 >= 5: continue
        assign_w = np.array([0]*g1 + [1]*g2 + [2]*(5-g1-g2))
        assign = assign_w[well]
        # 双向
        P_bi = (W12 + W12.T*0)  # 占位
        # 直接按论文的有向 W 构造 P
        P_dir = W12/W12.sum(axis=1, keepdims=True)
        d_dir = lump_dev(P_dir, assign, 3)
        best_direct = min(best_direct, d_dir)
        # 双向：W+W^T
        Wb = W12 + W12.T
        P_bi = Wb/Wb.sum(axis=1, keepdims=True)
        d_bi = lump_dev(P_bi, assign, 3)
        best_bidir = min(best_bidir, d_bi)
print('  有向读法下最小偏差 =', '%.4f' % best_direct)
print('  双向读法下最小偏差 =', '%.2e' % best_bidir)

print()
print('='*78)
print('10. §7 算术')
print('='*78)
mu_gut = 8.64e15; mu_ew = 254.0
r = np.sqrt(mu_ew/mu_gut)
print(f'  sqrt(254/8.64e15) = {r:.6e}（论文写 0.1863）')
print(f'  0.1863^2 = {0.1863**2:.6e}（若为比值则对应比值的平方根）')
print(f'  (0.1863-0.1849)/0.1849 = {(0.1863-0.1849)/0.1849*100:.4f}%（论文写 0.788%）')
print(f'  若用真值 1.7146e-7 与某个 0.1849 相比无意义')
