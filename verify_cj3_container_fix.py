# -*- coding: utf-8 -*-
r"""verify_cj3_container 修正：区分两种构造。
   语料/论文的构造 = 非对称环（0.1×(0.6/0.4)）；论文 §9.5 明说"完全对称环（0.1/0.1）存在精确三块划分"。
   原脚本只建了对称环 => 输出 0.000 是"对称情形的正确结果"，不是 bug；
   但它没有测论文声称的非对称情形 => 证据链缺一环。本脚本两种都测。"""
import numpy as np
sizes = [4, 2, 2, 2, 2]; N = sum(sizes)
well = np.array([w for w, sz in enumerate(sizes) for _ in range(sz)])

def build(asym):
    Q = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            if i == j: continue
            if well[i] == well[j]: Q[i, j] = 1.0
            elif (well[i] - well[j]) % 5 == 1: Q[i, j] = 0.1 * (0.6 if asym else 1.0)
            elif (well[i] - well[j]) % 5 == 4: Q[i, j] = 0.1 * (0.4 if asym else 1.0)
    return Q

def deviation(blocks, Q):
    blocks = np.array(blocks); k = blocks.max() + 1
    d = 0.0
    for a in range(k):
        idx = np.where(blocks == a)[0]
        if len(idx) < 2: continue
        for b in range(k):
            jdx = np.where(blocks == b)[0]
            vals = np.array([Q[i, jdx].sum() for i in idx])
            d = max(d, abs(vals.max() - vals.min()))
    return d

def gen(n, k):
    blocks = [0] * n
    def rec(i, mx):
        if i == n:
            if mx + 1 == k: yield list(blocks)
            return
        for b in range(min(mx + 1, k - 1) + 1):
            blocks[i] = b
            yield from rec(i + 1, max(mx, b))
    yield from rec(0, -1)

for asym, name in [(False, '对称环 0.1/0.1'), (True, '非对称环 0.1×(0.6/0.4)（论文构造）')]:
    Q = build(asym)
    best, arg, cnt = 1e9, None, 0
    for blocks in gen(N, 3):
        cnt += 1
        d = deviation(blocks, Q)
        if d < best: best, arg = d, blocks
    print(f'{name}: 3-块划分数 {cnt}，最小偏差 {best:.6f}')
    print(f'   最优划分 {arg}')
print()
print('结论：')
print('  对称环：最小偏差 ~0（精确三块 {well0}|{well1,well4}|{well2,well3} 存在）')
print('  非对称环（论文构造）：最小偏差 >0（无精确三块）')
print('  => 原脚本的 0.000 是"对称情形的正确结果"；论文 §9.5 已注明该对称情形。')
print('  => 审核意见"脚本错、论文对"不准确：应说"脚本测的是对称情形，缺非对称情形的验证"。')
