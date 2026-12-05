# -*- coding: utf-8 -*-
r"""M2：24 势的极小、GUT/EW 层级、与标度律两标度的对照、双态-三重态分裂。"""
import numpy as np
Mp=1.2209e19
DG, DE = 7.2534, 38.4121
muG, muE = Mp*np.exp(-DG), Mp*np.exp(-DE)
print(f'mu_GUT = {muG:.4e} GeV, mu_EW = {muE:.4f} GeV')
print(f'层级比 mu_GUT/mu_EW = {muG/muE:.4e}')
print(f'标度律两标度比 e^(DE-DG) = {np.exp(DE-DG):.4e}')
print(f'比值 = {(muG/muE)/np.exp(DE-DG):.6f}')
# 24 势极小：V = -m^2/2 TrPhi^2 + a/4 (TrPhi^2)^2 + b/2 TrPhi^4
# Phi = v diag(2,2,2,-3,-3)/sqrt(30): TrPhi^2=v^2, TrPhi^4=7/30 v^4
# dV/dv=0 => v^2 = m^2/(a + 7b/15)
for (m,a,b) in [(1.0,0.1,0.5),(1.0,0.5,0.5),(1.0,0.1,0.1)]:
    v=np.sqrt(m**2/(a+7*b/15))
    print(f'm={m}, a={a}, b={b}: v_24 = {v:.4f}  (单位 m)')
# 双态-三重态分裂：5_H 的质量项 m_H H_u H_d + m_T T Tbar
# SU(5) 对称极限 m_H=m_T；分裂需额外机制（45_H / 精细调节 / 高维）
print()
print('双态-三重态分裂：SU(5) 对称极限 m_H=m_T=GUT 标度；')
print('  观测 m_H ~ 100 GeV，比 m_T 小 ~14 个量级；24 势本身不提供分裂。')
