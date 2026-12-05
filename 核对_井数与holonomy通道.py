# -*- coding: utf-8 -*-
r"""
核第 4 条：亚稳态（井数 m）是否 = holonomy 通道数？
做法：
 1) 构造 m 个井 + 边；算回路秩 c = E - V + 1（调和空间维数 = holonomy 通道数）
 2) 对具体边亲和 f_e = ln(W_e/W_e^T) 做 Hodge 分解 f = dφ + f_h
 3) 比较 m（井数）与 c（holonomy 通道数）
"""
import numpy as np
from itertools import combinations

def cycle_rank(V, edges):
    E = len(edges)
    # 连通分量数
    parent = list(range(V))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for (i, j) in edges:
        ri, rj = find(i), find(j)
        if ri != rj: parent[ri] = rj
    comps = len({find(i) for i in range(V)})
    return E - V + comps

def hodge(f, V, edges):
    """把边 1-形式 f 分解为 dφ + f_h；返回 dim(harm) 与 ||f_h||"""
    E = len(edges)
    B = np.zeros((V, E))          # 关联矩阵
    for k, (i, j) in enumerate(edges):
        B[i, k] = -1; B[j, k] = 1
    # dφ = B^T φ ; 最小二乘求 φ
    phi, *_ = np.linalg.lstsq(B.T, f, rcond=None)
    exact = B.T @ phi
    harm = f - exact
    return harm, exact

print("=" * 90)
print("A. 回路秩 c = E - V + 1（holonomy 通道数）随井数与边结构变化")
print("=" * 90)
print("%6s %8s %8s %10s" % ("井数 m", "边数 E", "回路秩 c", "关系"))
for m in (3, 4, 5, 6):
    # 环：每个井连成环
    ring = [(m-1, 0)] + [(i, i+1) for i in range(m-1)]
    c_ring = cycle_rank(m, ring)
    # 完全图
    comp = list(combinations(range(m), 2))
    c_comp = cycle_rank(m, comp)
    # 树（无回路）
    tree = [(i, i+1) for i in range(m-1)]
    c_tree = cycle_rank(m, tree)
    print("%6d %8s %8s %10s" % (m, f"环{len(ring)}/完全{len(comp)}/树{len(tree)}",
          f"{c_ring}/{c_comp}/{c_tree}", f"环: c={c_ring}≠m={m}" if c_ring != m else ""))

print()
print("=" * 90)
print("B. 具体 Hodge 分解：5 井环（m=5, E=5）与 5 井+2 边（E=7）")
print("=" * 90)
rng = np.random.default_rng(7)
for (name, m, edges) in [
    ("5 井环", 5, [(4,0),(0,1),(1,2),(2,3),(3,4)]),
    ("5 井+2边", 5, [(4,0),(0,1),(1,2),(2,3),(3,4),(0,2),(1,3)]),
    ("5 井完全图", 5, list(combinations(range(5),2))),
]:
    E = len(edges)
    f = rng.normal(size=E) * 0.5
    harm, exact = hodge(f, m, edges)
    c = cycle_rank(m, edges)
    print("  %-10s m=%d E=%d  回路秩 c=%d  ||f_h||=%.4f  ||f_h||/||f||=%.3f"
          % (name, m, E, c, np.linalg.norm(harm), np.linalg.norm(harm)/np.linalg.norm(f)))

print()
print("=" * 90)
print("C. 判据")
print("=" * 90)
print("  若 c = m 处处成立 => 多井 = 多 holonomy 通道")
print("  若 c 随边结构变    => 井数 ≠ holonomy 通道数（两者由不同结构决定）")
print()
print("  结论：m（井数）决定【纤维维数】C^m；c（回路秩）决定【holonomy 通道数】。")
print("       环：c=1 与 m 无关；完全图：c=m(m-1)/2-m+1。两者不是同一个数。")
print("[DONE]")
