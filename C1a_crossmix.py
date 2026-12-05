# -*- coding: utf-8 -*-
r"""C1a：图级交叉项写成 S_int 并变分——kill criterion：顶点是否线性于规范场且流守恒。"""
import numpy as np

# ---------- 最小模型：3 态环（两条独立边） ----------
# W_ij = pi_i T_ij; 对合 iota: W -> W^T
# 取一个非平衡环：T 顺时针偏置
N = 3
def build_W(eps=0.6):
    T = np.zeros((N,N))
    for i in range(N):
        j = (i+1) % N
        T[i,j] = np.exp(eps/2)
        T[i,(i-1)%N] = np.exp(-eps/2)
    for i in range(N):
        T[i] /= T[i].sum()
    # 平稳分布
    pi = np.ones(N)/N
    for _ in range(10000):
        pi = pi @ T
    W = np.outer(pi, T)
    return W, pi, T

W, pi, T = build_W()
print('='*72)
print('C1a：图级交叉项 = 混合还是最小耦合？')
print('='*72)
print('W ='); print(np.round(W,4))

# ---------- 逐边参数 ----------
# 无向对 {i,j}: a = W_ij, b = W_ji, R=(a+b)/2, I=(a-b)/2, chi=I/R
edges = [(0,1),(1,2),(2,0)]
print()
print('逐边参数：')
for i,j in edges:
    a, b = W[i,j], W[j,i]
    R, I = (a+b)/2, (a-b)/2
    print(f'  edge({i},{j}): a={a:.4f} b={b:.4f} R={R:.4f} I={I:.4f} chi={I/R:.4f}')

# ---------- 交叉项 g_W ----------
# 对称扰动 delta_s、反对称扰动 delta_a（逐边）
rng = np.random.default_rng(0)
ds = rng.normal(size=len(edges))*1e-3
da = rng.normal(size=len(edges))*1e-3
gW = 0.0
for k,(i,j) in enumerate(edges):
    a, b = W[i,j], W[j,i]
    gW += ds[k]*da[k]*(1/a - 1/b)
print()
print(f'g_W = {gW:.6e}  （二次交叉项）')

# ---------- "变分"：S_int = ∫ g_W 对规范场（= delta_a）的变分 ----------
# 顶点 = dS_int/d(delta_a) = ds[k] * (1/a - 1/b)
print()
print('顶点（对 delta_a 的变分）：')
for k,(i,j) in enumerate(edges):
    a, b = W[i,j], W[j,i]
    print(f'  edge({i},{j}): J = {ds[k]*(1/a-1/b):.6e}')
print('  ⇒ 顶点线性于 delta_a（规范场）、双线性于 delta_s（物质）')

# ---------- kill criterion：流守恒？ ----------
# 电流 J_e；顶点处（每条边）的守恒要求：sum_e J_e = 0（环上的净流）或 div J = 0
# 在图上，守恒流要求：每个顶点处流入=流出；这里 J 定义在边上（环），
# 守恒检查：环上电流的求和（Kirchhoff）——对本模型，检查净和与逐点散度
J = np.array([ds[k]*(1/W[i,j]-1/W[j,i]) for k,(i,j) in enumerate(edges)])
print()
print(f'J = {J}')
print(f'净和 sum J = {J.sum():.6e}  （守恒流需在无源处 sum=0，但这里无约束）')
# 更诚实的检验：把 J 当作边流，问是否存在顶点源 r 使 div J = r；对环：div 定义
# 顶点 i 的流出减流入
div = np.zeros(N)
for k,(i,j) in enumerate(edges):
    div[i] += J[k]
    div[j] -= J[k]
print(f'顶点散度 div J = {div}')
print(f'‖div J‖ = {np.linalg.norm(div):.6e}')
print()
print('='*72)
print('判定')
print('='*72)
if np.linalg.norm(div) < 1e-12:
    print('  顶点线性于 A ✓ 且流守恒 ✓ ⇒ 支持"最小耦合"读法')
else:
    print('  顶点线性于 A ✓，但 div J ≠ 0 ⇒ 流不守恒')
    print('  ⇒ 交叉项是"混合"（mixing），不是最小耦合（minimal coupling）')
    print('  这正是 kill criterion 的负结果：交叉项给出的是混合型顶点，')
    print('  没有守恒流——与"关联作为引力源"检验（执行_EH源检验）的失败模式同类。')
