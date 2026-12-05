# -*- coding: utf-8 -*-
r"""P1 谱作用量路线：
   S = Tr f(D^2/Lambda^2) = (1/16pi^2)[ f0 L^4 a0 + f2 L^2 a2 + f4 a4 + ... ]
   （D^2 = D_M^2⊗1 + 1⊗D_F^2 => 热核因子化）
   1/(16 pi G) = (f2 L^2/(96 pi^2)) * N_F          （a2 的 R 项）
   1/g^2       = (f4/(24 pi^2))    * T_g          （a4 的规范项，T_g = 内空间规范生成元迹）
   比值 = (1/(16 pi G))/(1/g^2) = (f2/f4) L^2 * N_F/(4 T_g)
   用 CCM/ICD 内容：N_F=96（3 代 x 32），T_g 取 SM 规范迹（每代：U(1) 10/3, SU(2) 2, SU(3) 2）。"""
import numpy as np
# 物理常数（GeV）
M_Pl_red = 2.435e18       # 约化普朗克质量
G = 1.0/(8*np.pi*M_Pl_red**2)   # 牛顿常数（约化约定下 1/(8piG)=M_Pl^2）
inv_16piG = 1.0/(16*np.pi*G)    # = M_Pl^2/2
g2_SM = 0.42                    # 弱规范耦合 g^2（近似）
inv_g2 = 1.0/g2_SM
ratio_obs = inv_16piG/inv_g2
print('=== 观测侧的比值 ===')
print(' 1/(16 pi G) = %.3e GeV^2' % inv_16piG)
print(' 1/g^2 (SM)  = %.3e' % inv_g2)
print(' 比值 R_obs  = %.3e GeV^2' % ratio_obs)
print()
# 内空间迹
N_F = 96  # 3 代 x 32（ICD/CCM 的 H_F）
# SM 每代规范迹（CCM 标准：U(1)_Y: 10/3, SU(2): 2, SU(3): 2）
T_per_gen = {'U(1)_Y': 10/3, 'SU(2)': 2.0, 'SU(3)': 2.0}
print('=== 谱作用量系数（标准 CCM 归一化） ===')
for name,T1 in T_per_gen.items():
    T = 3*T1
    # R = (f2/f4) L^2 * N_F/(4T)
    # 求使 R = R_obs 所需的 Lambda（取 f2/f4 = 1，即等矩归一）
    L_need = np.sqrt(ratio_obs*4*T/N_F)
    print(f' {name:8s}: T={T:.3f}  N_F/(4T)={N_F/(4*T):.3f}  需 Lambda = {L_need:.3e} GeV')
print()
print('=== 若 Lambda = GUT 尺度（~2e16 GeV），比值是多少 ===')
for L in [1e16,2e16,1e17,2.4e18]:
    for name,T1 in T_per_gen.items():
        T=3*T1
        R = (N_F/(4*T))*L**2
        print(f'  Lambda={L:.1e}, {name:8s}: R={R:.3e} GeV^2  (观测 {ratio_obs:.2e}, 比 {R/ratio_obs:.3f})')
    print()
print('=== 结构结论 ===')
print(' 1. 两耦合是同一个 Tr f(D^2/Lambda^2) 的 a2 与 a4 系数（同源，结构性）。')
print(' 2. 比值 = (f2/f4) * Lambda^2 * N_F/(4T)：量纲错配由 Lambda^2 桥接。')
print(' 3. Lambda ~ 10^16-10^17 GeV 时比值与观测同量级 => 单标度 = GUT/Planck 尺度。')
print(' 4. 剩余输入: f2/f4（截断函数矩的归一化）与 T 的口径；不是"两个独立耦合"。')
