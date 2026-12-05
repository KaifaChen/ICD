# -*- coding: utf-8 -*-
r"""核对评审：MSR 核的 ν 展开——K(0) 是否等于 QGT？反对称部分是否 ∝ ν？"""
import numpy as np

print('='*74)
print('1) 代数：K(ν) = (Lᵀ + iν)Q⁻¹(L − iν) 的展开')
print('='*74)
# 随机多通道 L、Q（Q 正定）
rng = np.random.default_rng(1)
n = 3
L = rng.normal(size=(n,n))
M = rng.normal(size=(n,n))
Q = M @ M.T + n*np.eye(n)   # 正定
Qinv = np.linalg.inv(Q)
K0 = L.T @ Qinv @ L
print('K(0) = LᵀQ⁻¹L 对称?', np.allclose(K0, K0.T))
Omega = Qinv @ L - L.T @ Qinv
print('Ω = Q⁻¹L − LᵀQ⁻¹ 反对称?', np.allclose(Omega, -Omega.T))
print('‖Ω‖ =', round(np.linalg.norm(Omega),4))
# 数值展开：K(ν) 与 K0 + iνΩ + ν²Q⁻¹ 的误差（ν 小）
for nu in [1e-1, 1e-2, 1e-3]:
    K = (L.T + 1j*nu*Qinv) @ Q @ (L - 1j*nu*Qinv) if False else (L.T + 1j*nu*np.eye(n)) @ Qinv @ (L - 1j*nu*np.eye(n))
    approx = K0 + 1j*nu*Omega + nu**2*Qinv
    print(f'  ν={nu}: max|K−approx| = {np.max(np.abs(K-approx)):.2e}')
print()
print('⇒ 展开正确：K(ν) = K0 + iνΩ + ν²Q⁻¹；K0 对称、Ω 反对称。')
print('⇒ 反对称部分 ∝ ν（一阶），不是零阶。')
print()
print('='*74)
print('2) 单通道标量核：反对称部分是否为零？')
print('='*74)
A, D, v, Qn = 1.0, 0.3, 0.5, 1.0
for nu in [0.0, 0.1]:
    Ls = A + 1j*v   # k=0
    K = (Ls.conjugate() + 1j*nu)/Qn * (Ls - 1j*nu)
    print(f'  ν={nu}: K = {K:.6f}  虚部 = {K.imag:.2e}')
print('⇒ 单通道标量核恒为实（ω_eff=0）——零阶反对称部分不存在。')
print()
print('='*74)
print('3) 结论')
print('='*74)
print('  K(0) = LᵀQ⁻¹L 是实对称矩阵，与 QGT 的 Q = g − (i/2)F（有虚部）不同；')
print('  "K(0)=Q" 的零阶等式不成立；正确的写法是 K(ν)=K_sym(0)+iνΩ+O(ν²)，')
print('  Ω 是响应/辛结构，F/2 是它的参数空间对应物（一阶）。')
print('  ⇒ 评审的批评成立；焊接应改写为"一阶响应的结构类比"。')
