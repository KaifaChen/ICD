# -*- coding: utf-8 -*-
r"""独立复算 3+4：
   3) C-J3 自动机的 Myhill–Nerode 三态可分性；
   4) 十二态五井容器的精确 3-块划分枚举（有向/双向读法的最小偏差）。
"""
import numpy as np, itertools

print('='*76)
print('3. C-J3 自动机：三态两两可分（Myhill–Nerode）')
print('='*76)
# 状态转移：(state, output) -> next
delta = {(1,'a'):2, (2,'a'):1, (2,'b'):3, (2,'c'):3, (3,'b'):2, (3,'c'):2}
outs = {1: {'a'}, 2: {'a','b','c'}, 3: {'b','c'}}
print(' 状态1 的可输出字母:', outs[1])
print(' 状态2 的可输出字母:', outs[2])
print(' 状态3 的可输出字母:', outs[3])
dist = outs[1] != outs[2] and outs[1] != outs[3] and outs[2] != outs[3]
print(' 一步可分（输出支持不同）:', dist)
# 精确 Myhill-Nerode：按未来长度 L 的输出分布分桶
def future_signature(s, L, memo):
    key = (s, L)
    if key in memo: return memo[key]
    if L == 0:
        r = ()
    else:
        r = tuple(sorted((o, future_signature(delta[(s,o)], L-1, memo)) for o in outs[s]))
    memo[key] = r
    return r
for L in (1,2,3,4):
    memo = {}
    sigs = {s: future_signature(s, L, memo) for s in (1,2,3)}
    n_classes = len(set(sigs.values()))
    print(f'  L={L}: 不同签名数 = {n_classes} {"✓" if n_classes==3 else "✗"}')

print()
print('='*76)
print('4. 十二态五井容器的精确 3-块划分枚举')
print('='*76)
# 容器：5 井，尺寸 4,2,2,2,2（共 12 态）；井内全连接速率 1；井间沿 5-环速率 0.1
sizes = [4,2,2,2,2]
N = sum(sizes)
well = []
for w, sz in enumerate(sizes):
    well += [w]*sz
well = np.array(well)
Q = np.zeros((N,N))
for i in range(N):
    for j in range(N):
        if i != j and well[i] == well[j]:
            Q[i,j] = 1.0
        elif i != j and (well[i]-well[j]) % 5 in (1,4):
            Q[i,j] = 0.1
def stationary(Q):
    n = Q.shape[0]
    A = np.zeros((n+1, n+1))
    A[:n,:n] = Q.T
    A[n,:n] = 1.0
    b = np.zeros(n+1); b[n] = 1.0
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    return x[:n]
pi = stationary(Q)
print(f' 平稳分布求和偏差: {abs(pi.sum()-1):.2e}；最小分量: {pi.min():.2e}')

def deviation(blocks, bidir=False):
    """块划分的最小行和偏差（可集总判据）"""
    k = max(blocks)+1
    P = np.zeros((N,k))
    for i,b in enumerate(blocks): P[i,b] = 1.0
    if bidir:
        M = pi[:,None]*(Q + Q.T)
    else:
        M = pi[:,None]*Q
    S = P.T @ M @ P   # k×k 块间流
    T = P.T @ M        # 每状态到每块的流（k×N）
    # 行和条件：对每个块对 (a,b)，块 a 内各状态到块 b 的概率和相等
    dev = 0.0
    for a in range(k):
        idx = np.where(np.array(blocks)==a)[0]
        if len(idx) < 2: continue
        for b in range(k):
            vals = T[b, idx]
            dev = max(dev, abs(vals.max()-vals.min()))
    return dev

# 枚举全部 3-块划分（受限增长串，S(12,3) = 86526）
def gen_partitions(n, k):
    blocks = [0]*n
    def rec(i, mx):
        if i == n:
            if mx+1 == k: yield list(blocks)
            return
        for b in range(min(mx+1, k-1)+1):
            blocks[i] = b
            yield from rec(i+1, max(mx, b))
    yield from rec(0, -1)

best_d, best_b = 1e9, 1e9
cnt = 0
for blocks in gen_partitions(N, 3):
    cnt += 1
    d = deviation(blocks, bidir=False)
    if d < best_d: best_d = d
    db = deviation(blocks, bidir=True)
    if db < best_b: best_b = db
print(f' 枚举 3-块划分数: {cnt}')
print(f' 有向读法最小偏差: {best_d:.6f}   （论文值 0.0909）')
print(f' 双向读法最小偏差: {best_b:.6f}   （论文值 0.0202）')
