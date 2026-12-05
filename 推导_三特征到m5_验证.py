# -*- coding: utf-8 -*-
r"""
推导链的数值验证：
  链：三特征 (H,ΔS,A) + 归一化 --秩条件--> 零性 --最小性--> m=5 --实/复投影--> 几何+内容
  A. 约束矩阵 4×m 的秩/零性（m=3..7）
  B. 实投影：单纯形 Δ^{m-1} 的维数 = m-1
  C. 复投影：Λ^•C^m 的维数、16/24 的分解
"""
import numpy as np
from itertools import combinations

rng = np.random.default_rng(7)

def features(P, Q):
    """H, ΔS, A 及其对 P 的梯度（Q 固定为锚源）"""
    P = np.clip(P, 1e-300, None); Q = np.clip(Q, 1e-300, None)
    H = -np.sum(P * np.log(P))
    dS = np.sum(P * np.log(P / Q))
    M = 0.5 * (P + Q)
    JS = 0.5 * np.sum(P * np.log(P / M)) + 0.5 * np.sum(Q * np.log(Q / M))
    A = 1 - JS / np.log(2)
    # 梯度（对 P）
    gH = -np.log(P) - 1
    gdS = np.log(P / Q) + 1
    # 数值梯度 A（对 P）
    gA = np.zeros_like(P)
    eps = 1e-6
    for k in range(len(P)):
        dP = np.zeros_like(P); dP[k] = eps
        Pp = np.clip(P + dP, 1e-300, None); Pm = np.clip(P - dP, 1e-300, None)
        def A_of(X):
            Mx = 0.5 * (X + Q)
            return 1 - (0.5*np.sum(X*np.log(X/Mx)) + 0.5*np.sum(Q*np.log(Q/Mx)))/np.log(2)
        gA[k] = (A_of(Pp) - A_of(Pm)) / (2 * eps)
    return H, dS, A, gH, gdS, gA

def constraint_matrix(m, seed):
    r = np.random.default_rng(seed)
    P = r.dirichlet(np.ones(m)); Q = r.dirichlet(np.ones(m))
    H, dS, A, gH, gdS, gA = features(P, Q)
    M = np.vstack([np.ones(m), gH, gdS, gA])   # 4×m
    return M

print("=" * 88)
print("A. 约束矩阵 4×m 的秩与零性（m=3..7，多个随机种子取最小秩）")
print("=" * 88)
print("%4s %8s %8s %10s" % ("m", "秩", "零性=m-秩", "判定"))
for m in range(3, 8):
    ranks = []
    for seed in range(20):
        M = constraint_matrix(m, seed)
        s = np.linalg.svd(M, compute_uv=False)
        rank = int(np.sum(s > 1e-10))
        ranks.append(rank)
    rank = min(ranks)              # 最小秩（保守）
    null = m - rank
    verdict = "零性=0（符号可约→违反本体）" if null == 0 else ("零性=1（对偶活着）" if null == 1 else "零性>1（违反最小性）")
    print("%4d %8d %8d   %s" % (m, rank, null, verdict))

print()
print("=" * 88)
print("B. 实投影：单纯形 Δ^{m-1} 的维数")
print("=" * 88)
for m in (3, 4, 5, 6, 7):
    print("  m=%d  Δ^{m-1} 维数 = %d   %s" % (m, m - 1, "<-- m=5 给 d=4" if m == 5 else ""))

print()
print("=" * 88)
print("C. 复投影：Λ^•C^m 的维数与 16/24")
print("=" * 88)
for m in (4, 5):
    dims = [len(list(combinations(range(m), k))) for k in range(m + 1)]
    total = sum(dims)
    even = sum(dims[0::2]); odd = sum(dims[1::2])
    print("  m=%d: Λ^k 维数 = %s  总数 = %d  偶/奇 = %d/%d" % (m, dims, total, even, odd))
    if m == 5:
        print("      16 = 1 + 10 + 5bar?  dims: 1,5,10,10,5,1")
        print("      偶部 = 1+10+5 = %d ; 16 = 1+10+5bar（复共轭）" % (1 + 10 + 5))
        print("      24 = m^2-1 = %d" % (m*m - 1))
        print("      PU(m) 维数 = m^2-1 = %d ; SU(m) = %d ; SM 嵌入 12" % (m*m-1, m*m-1))
print()
print("判据：A 表显示零性只在 m>=5 时 >=1；B 显示 m=5 -> d=4；C 显示 16/24 从 m=5 直接出。")
print("[DONE]")
