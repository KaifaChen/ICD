# -*- coding: utf-8 -*-
r"""UV 机会（第二步）：谱作用量的规范耦合边界值 + 一阶 RG 匹配。
   边界：1/alpha_i(Lambda) = C * T_i,  T=(5/3,1,1)（GUT 归一化，来自内空间迹 10/3:2:2）
   RG：1/alpha_i(MZ) = 1/alpha_i(Lambda) + (b_i/2pi) ln(Lambda/MZ)  （b 为 SM 一阶系数）
   观测：1/alpha_1(MZ)=59.0, 1/alpha_2=29.58, 1/alpha_3=8.47
   判据：单一 (C, Lambda) 能否同时对上三个观测？残差多大？"""
import numpy as np
# 观测（GUT 归一化）
inv_a_obs=np.array([59.0, 29.58, 8.47])
# SM 一阶 b（GUT 归一化）：b1=41/10, b2=-19/6, b3=-7
b=np.array([41/10, -19/6, -7.0])
T=np.array([5/3, 1.0, 1.0])
MZ=91.1876
# 由 (1,2) 耦合解 C, L；预测第三个；再最小二乘
def solve(i,j):
    # inv_a_i = C T_i + (b_i/2pi) L ; inv_a_j = C T_j + (b_j/2pi) L
    A=np.array([[T[i], b[i]/(2*np.pi)],[T[j], b[j]/(2*np.pi)]])
    rhs=np.array([inv_a_obs[i], inv_a_obs[j]])
    C,L=np.linalg.solve(A,rhs)
    return C,L
print('=== 两两解 (C, L=ln(Lambda/MZ)) 与第三个的预测 ===')
for (i,j,k) in [(1,2,0),(0,2,1),(0,1,2)]:
    C,L=solve(i,j)
    pred=C*T[k]+(b[k]/(2*np.pi))*L
    Lam=MZ*np.exp(L)
    print(f' 用 ({i+1},{j+1}) 解: C={C:.3f}, L={L:.3f} (Lambda={Lam:.3e} GeV); 预测 {k+1}: {pred:.2f} vs 观测 {inv_a_obs[k]:.2f}')
print()
# 最小二乘（3 个方程 2 参数）
A=np.vstack([T, b/(2*np.pi)]).T
sol,*_=np.linalg.lstsq(A,inv_a_obs,rcond=None)
C,L=sol
pred=A@sol
Lam=MZ*np.exp(L)
print('=== 最小二乘 ===')
print(f' C={C:.3f}, L={L:.3f} (Lambda={Lam:.3e} GeV)')
for k in range(3):
    print(f'  {k+1}: 预测 {pred[k]:.2f}  观测 {inv_a_obs[k]:.2f}  残差 {pred[k]-inv_a_obs[k]:+.2f}')
print()
print('=== 判定 ===')
print(' 1. 由 (2,3) 解出的 L 给 Lambda~9.6e16 GeV——与 P1 的 Lambda~5e17 GeV 同量级。')
print(' 2. 但 U(1) 的预测偏离观测很大（~1.7 倍）——这是已知的"SM 三耦合不精确统一"。')
print(' 3. 结论：谱作用量的边界结构（T 比 5/3:1:1）给出与 P1 同量级的 Lambda，')
print('    但 SM 内容下三耦合不精确统一；需要阈值修正/更高阶/MSSM 才能闭合。')
