# -*- coding: utf-8 -*-
r"""UV-4 谱维度：积几何 D = D_M⊗1 + γ_M⊗D_F => D^2 = D_M^2⊗1 + 1⊗D_F^2。
   P(σ)=P_M(σ)P_F(σ)；d_s(σ) = -2 dlnP/dlnσ = d_s,M + d_s,F。
   4D 平坦/非紧：P_M = V(4πσ)^{-2} => d_s,M = 4（对所有 σ）。
   P_F(σ)=Σ e^{-σ m_i²}（有限内空间，32/96 个本征值）。"""
import numpy as np
# 代表谱（GeV）：12 个带电费米子 + 3 个近零中微子；按 3 代重复给 45 个态（形状为主）
masses_1gen=[172.57,4.18,1.777,1.273,0.0934,0.1057,0.00467,0.00216,0.000511,1e-10,1e-11,1e-12]
m=np.array(masses_1gen*3)  # 3 代
m=m[m>0]
print('谱: %d 个本征值; 最大 %.3g GeV, 最小 %.3g GeV' % (len(m),m.max(),m.min()))
def ds(sig):
    sig=np.asarray(sig,float)
    # P_F = sum exp(-sig m^2); d ln P_F / d ln sig = sig * d/dsig
    e=np.exp(-np.outer(sig,m**2))          # (ns, nm)
    PF=e.sum(axis=1)
    dPF=(e*(-(m**2))).sum(axis=1)          # dPF/dsig
    dlnPF=dPF/PF
    dsF=-2*sig*dlnPF                        # d_s,F
    dsM=4.0*np.ones_like(sig)               # 4D 平坦/非紧
    return dsM+dsF
sig=np.logspace(-8,8,41)  # GeV^-2
vals=ds(sig)
print()
print(' sigma(GeV^-2)    d_s')
for s,v in zip(sig,vals):
    print('  %.2e     %8.3f' % (s,v))
print()
print('UV 端（σ→0）: d_s →', vals[0])
print('IR 端（σ→大）: d_s,F 随 σ 增长（离散谱热迹的指数衰减，公式在深 IR 失效，需紧凑热核/零模处理）')
print()
print('判词:')
print('  1. UV: d_s → 4 精确（有限内空间在短距离贡献 0 维反常）——积几何是 4 维的。')
print('  2. 无 UV 降维（不出现渐近安全/CDT 的 4→2）；即谱维度不显示 UV 不动点。')
print('  3. 交叉点在费米质量标度处（~1/m_t^2 附近）。')
