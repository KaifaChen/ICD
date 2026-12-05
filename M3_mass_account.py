# -*- coding: utf-8 -*-
r"""M3：SU(5) 结构关系 vs 观测质量比的账（M_Z 标度、跑动前；GJ 因子 3 的两种归属）。"""
md, ms, mb = 0.0047, 0.093, 4.18      # GeV, MS-bar 2 GeV 量级
me, mmu, mtau = 0.000511, 0.10566, 1.77686
r1 = (md/ms)/(me/mmu)
r2 = (ms/mb)/(mmu/mtau)
r3 = mb/mtau
print(f'm_d/m_s = {md/ms:.5f}, m_e/m_mu = {me/mmu:.5f}, 比 = {r1:.2f}')
print(f'm_s/m_b = {ms/mb:.5f}, m_mu/m_tau = {mmu/mtau:.5f}, 比 = {r2:.3f}')
print(f'm_b/m_tau = {r3:.3f}（GUT 跑动后 ~1）')
print()
print('GJ 约定 m_mu = 3 m_s:')
print(f'  一代：m_d/m_s = 3 m_e/m_mu -> 比 = {r1/3:.2f}')
print(f'  二代：m_s/m_b = m_mu/(3 m_tau) -> 比 = {r2*3:.3f}')
print()
print('结构关系（16 的 SU(5) 不变量）：M_u 对称、M_d=M_e^T、M_ν 独立')
