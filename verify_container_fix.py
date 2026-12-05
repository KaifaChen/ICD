# -*- coding: utf-8 -*-
r"""修正版：十二态五井容器的精确 3-块划分枚举。
   Q = W - diag(row sums)；π 由 Q^T π = 0 归一化；行和判据用 Σ_{j∈b} Q_ij（j≠i）。
"""
import numpy as np, itertools

sizes = [4,2,2,2,2]
N = sum(sizes)
well = np.array(sum([[w]*sz for w,sz in enumerate(sizes)], []))
W = np.zeros((N,N))
for i in range(N):
    for j in range(N):
        if i != j and well[i] == well[j]:
            W[i,j] = 1.0
        elif i != j and (well[i]-well[j]) % 5 in (1,4):
            W[i,j] = 0.1
Q = W - np.diag(W.sum(axis=1))

# 平稳分布：Q^T π = 0
n = N
A = np.zeros((n+1,n))
A[:n,:] = Q.T
A[n,:] = 1.0
b = np.zeros(n+1); b[n] = 1.0
pi = np.linalg.lstsq(A, b, rcond=None)[0]
print(f'π 求和: {pi.sum():.10f}；最小分量: {pi.min():.3e}')

def deviation(blocks, symmetric=False):
    """可集总的行和偏差：对每对块 (a,b)，块 a 内各状态到 b 的速率和应相等"""
    blocks = np.array(blocks)
    k = blocks.max()+1
    M = (Q + Q.T)/2 if symmetric else Q
    # 跳过对角贡献
    M = M.copy()
    np.fill_diagonal(M, 0.0)
    dev = 0.0
    for a in range(k):
        idx = np.where(blocks==a)[0]
        if len(idx) < 2: continue
        for bset in [np.where(blocks==bb)[0] for bb in range(k)]:
            vals = np.array([M[i, bset].sum() for i in idx])
            dev = max(dev, abs(vals.max()-vals.min()))
    return dev

def gen_partitions(n, k):
    blocks = [0]*n
    def rec(i, mx):
        if i == n:
            if mx+1 == k: yield list(blocks)
            return
        for bb in range(min(mx+1, k-1)+1):
            blocks[i] = bb
            yield from rec(i+1, max(mx, bb))
    yield from rec(0, -1)

best_d = best_b = 1e9
cnt = 0
for blocks in gen_partitions(N, 3):
    cnt += 1
    d = deviation(blocks, symmetric=False)
    if d < best_d: best_d = d
    db = deviation(blocks, symmetric=True)
    if db < best_b: best_b = db
print(f'枚举 3-块划分数: {cnt}')
print(f'有向读法最小偏差: {best_d:.6f}   （论文值 0.0909）')
print(f'双向读法最小偏差: {best_b:.6f}   （论文值 0.0202）')
print()
# 检查井划分本身的可集总偏差（5 块）
dev5 = deviation(well)
print(f'五井划分（5 块）的偏差: {dev5:.3e}（论文称精确可集总，应≈0）')
