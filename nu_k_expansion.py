# -*- coding: utf-8 -*-
r"""线索三：核的 νk 展开——X 是混合还是 RF²/最小耦合？"""
import numpy as np

print('='*74)
print('1) 单通道标量核：K(ν,k) = [(A−Dk²)² + (vk−ν)²]/Q 的 νk 交叉项')
print('='*74)
A, D, v, Q = 1.0, 0.3, 0.5, 1.0
def Kscalar(nu, k):
    return ((A - D*k*k)**2 + (v*k - nu)**2)/Q
# 解析：νk 项 = −2v νk / Q
print('解析：K = [(A−Dk²)² + v²k² + ν² − 2vνk]/Q ⇒ νk 交叉系数 X = −2v/Q =', -2*v/Q)
# 数值：用二阶差分提取 νk 系数
h = 1e-4
K_pp = Kscalar(h, h); K_pm = Kscalar(h, -h); K_mp = Kscalar(-h, h); K_mm = Kscalar(-h, -h)
X_num = (K_pp - K_pm - K_mp + K_mm)/(4*h*h)
print('数值：X =', round(X_num,8), '（解析', round(-2*v/Q,8), '）')
print('⇒ X 为实数（耗散型）；核本身为实 ⇒ 无虚部、无 Re/Im 交叉项。')
print()
print('='*74)
print('2) 多通道矩阵核：νk 项的 Hermitian/反 Hermitian 性质')
print('='*74)
rng = np.random.default_rng(2)
n = 3
L0 = rng.normal(size=(n,n))
L1 = rng.normal(size=(n,n))      # k 的一阶
M = rng.normal(size=(n,n)); Qm = M@M.T + n*np.eye(n); Qinv = np.linalg.inv(Qm)
L0t = L0.T; L1t = L1.T           # 实 L 的转置 = 共轭转置的实部
Om1 = Qinv@L1 - L1.T@Qinv
print('Ω₁ = Q⁻¹L₁ − L₁ᵀQ⁻¹ 反对称?', np.allclose(Om1, -Om1.T), '; ‖Ω₁‖ =', round(np.linalg.norm(Om1),4))
print('⇒ νk 项 = iνkΩ₁：反 Hermitian（虚部方向）——属于响应扇区（ω_eff），不是实部耗散。')
print()
print('='*74)
print('3) 判定')
print('='*74)
print('  单通道标量核：X = −2v/Q 实 ⇒ 混合（频率–动量混合），无虚部 ⇒ 无 RF² 型项。')
print('  多通道矩阵核：νk 项 = iνkΩ₁ 反 Hermitian ⇒ 响应扇区（ω_eff）内的结构。')
print('  两情形都没有"守恒流的线性顶点"出现 ⇒ 与 C1a 一致：交叉项是混合，不是最小耦合。')
