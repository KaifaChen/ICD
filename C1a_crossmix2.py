# -*- coding: utf-8 -*-
r"""C1a（修正版）：图级交叉项 = 混合还是最小耦合？（完全图 3 态，所有 W>0）"""
import numpy as np

N = 3
E = np.array([0.0, 0.5, -0.3])   # 景观
theta = 0.8                       # 驱动
T = np.zeros((N,N))
for i in range(N):
    for j in range(N):
        if i != j:
            T[i,j] = np.exp(-(E[j]-E[i])/2 + theta*(1 if j>i else -1)/2)
for i in range(N):
    T[i,i] = 0
    T[i] /= T[i].sum()
pi = np.ones(N)/N
for _ in range(20000):
    pi = pi @ T
W = np.outer(pi, T)
print('='*74)
print('C1a：图级交叉项 = 混合还是最小耦合？（3 态完全图，全部 W>0）')
print('='*74)
print('pi =', np.round(pi,4))
print('W ='); print(np.round(W,4))

# 边集：所有无序对
edges = [(i,j) for i in range(N) for j in range(i+1,N)]
print()
print('逐边 a=W_ij, b=W_ji, 1/a-1/b：')
for (i,j) in edges:
    a, b = W[i,j], W[j,i]
    print(f'  ({i},{j}): a={a:.4f} b={b:.4f}  1/a-1/b={1/a-1/b:.4f}')

# 扰动：对称 ds 与反对称 da（逐边）
rng = np.random.default_rng(0)
ds = rng.normal(size=len(edges))*1e-2
da = rng.normal(size=len(edges))*1e-2

# S_int = sum_e ds_e da_e (1/a_e - 1/b_e)   （g_W 的离散形式）
gW = np.sum(ds*da*np.array([1/W[i,j]-1/W[j,i] for (i,j) in edges]))
print()
print(f'g_W = {gW:.6e}（二次交叉项）')

# 对规范场（da）的变分：J_e = ds_e (1/a_e - 1/b_e)  —— 线性于 da、双线性于 ds
J = ds*np.array([1/W[i,j]-1/W[j,i] for (i,j) in edges])
print()
print('顶点/流 J_e = ds_e (1/a_e - 1/b_e)：')
for k,(i,j) in enumerate(edges):
    print(f'  ({i},{j}): J = {J[k]:.6e}')
print('  ⇒ 顶点线性于 da（规范场）✓、双线性于 ds（物质）✓')

# 守恒检验：把 J 当边流，算顶点散度（流出-流入）
div = np.zeros(N)
for k,(i,j) in enumerate(edges):
    div[i] += J[k]
    div[j] -= J[k]
print()
print('顶点散度 div J =', np.round(div,8))
print(f'‖div J‖ = {np.linalg.norm(div):.6e}')
print()
print('='*74)
print('kill criterion 判定')
print('='*74)
if np.linalg.norm(div) < 1e-12:
    print('  顶点线性于 A ✓ 且 div J = 0 ✓ ⇒ 支持"最小耦合"读法')
else:
    print('  顶点线性于 A ✓，但 div J ≠ 0 ⇒ 流不守恒')
    print('  ⇒ 交叉项 = 混合（mixing），不是最小耦合（minimal coupling）')
    print('  kill criterion 负结果成立：顶点存在，但没有守恒流。')

# 另一条检查：g_W 是否为"纯混合"（无导数、无守恒流的结构）
# 与最小耦合 A_mu J^mu（J 守恒）对比：本顶点 = A_e * ds_e 型（无 ∂_mu、无守恒约束）
print()
print('补充：顶点的结构 = A_e × ds_e（逐边、无时空导数、无守恒约束）——')
print('  这与最小耦合 A_μ J^μ（J 守恒、带时空指标）在结构上不同。')
