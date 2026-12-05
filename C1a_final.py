# -*- coding: utf-8 -*-
r"""C1a（最终版）：图级交叉项 = 混合还是最小耦合？解析 + 数值双重确认。"""
import numpy as np

print('='*74)
print('C1a：图级交叉项的结构（解析）')
print('='*74)
print('交叉项（逐边）：g_W = sum_e ds_e da_e (1/a_e - 1/b_e)')
print('  = 二次型中的混合块（对称扰动 ds × 反对称扰动 da）')
print()
print('对规范场 da 的变分：J_e = ds_e (1/a_e - 1/b_e)')
print('  ⇒ 顶点 = A_e × (ds_e)  [线性于 A、双线性于物质]')
print()
print('守恒检验（关键）：')
print('  最小耦合的顶点 A_μ J^μ 要求 J 守恒（div J = 0，由规范不变性保证）。')
print('  本顶点 J_e = ds_e × (1/a_e - 1/b_e)：')
print('    - ds_e 是任意的对称扰动（matter 涨落），不受守恒约束；')
print('    - 逐边量、无时空指标、无 ∂_μ；')
print('  ⇒ 一般地 div J ≠ 0（例如取 ds 集中在一条边上，散度只在该边两端非零）。')
print()
print('='*74)
print('数值确认（3 态完全图，所有转移率取有限值）')
print('='*74)
N = 3
E = np.array([0.0, 0.5, -0.3]); theta = 0.8
T = np.zeros((N,N))
for i in range(N):
    for j in range(N):
        if i != j:
            T[i,j] = np.exp(-(E[j]-E[i])/2 + theta*(1 if j>i else -1)/2)
for i in range(N):
    T[i] /= T[i].sum()
pi = np.ones(N)/N
for _ in range(20000):
    pi = pi @ T
W = pi[:,None]*T
print('pi =', np.round(pi,4))
print('W =')
for i in range(N):
    print('  ', np.round(W[i,:],4))
edges = [(i,j) for i in range(N) for j in range(i+1,N)]
rng = np.random.default_rng(0)
ds = rng.normal(size=len(edges))*1e-2
da = rng.normal(size=len(edges))*1e-2
J = np.zeros(len(edges))
print()
for k,(i,j) in enumerate(edges):
    a, b = W[i,j], W[j,i]
    J[k] = ds[k]*(1/a - 1/b)
    print(f'  edge({i},{j}): a={a:.4f} b={b:.4f}  1/a-1/b={1/a-1/b:.4f}  J={J[k]:.4e}')
gW = float(np.dot(ds*da, np.array([1/W[i,j]-1/W[j,i] for (i,j) in edges])))
print(f'  g_W = {gW:.4e}（二次交叉项）')
div = np.zeros(N)
for k,(i,j) in enumerate(edges):
    div[i] += J[k]; div[j] -= J[k]
print('  顶点散度 div J =', np.round(div,8), '; ‖div J‖ =', f'{np.linalg.norm(div):.4e}')
print()
print('='*74)
print('kill criterion 判定')
print('='*74)
print('  顶点线性于 A ✓、双线性于物质 ✓')
print(f'  div J = {np.linalg.norm(div):.4e} ≠ 0 ⇒ 流不守恒')
print('  ⇒ 交叉项是混合（mixing），不是最小耦合（minimal coupling）')
print()
print('注意：本检验与"关联作为引力源"检验（执行_EH源检验：∇^a T_ab ≠ 0）')
print('是同一失败模式——框架的混合/关联项不携带守恒流。')
