# -*- coding: utf-8 -*-
r"""最新数据（PDG 2024/2025 + NuFIT 6.0）的费米子质量比。"""
# 夸克 MS-bar 2 GeV
mu, md, ms = 2.16e-3, 4.67e-3, 93.4e-3      # GeV
mc, mb, mt = 1.27, 4.18, 162.5              # GeV (mc(mc), mb(mb), mt(mt))
# 带电轻子（on-shell）
me, mmu, mtau = 0.51099895e-3, 105.6583755e-3, 1776.86e-3  # GeV
print('=== 绝对质量（GeV）===')
print(f'mu={mu:.3e} md={md:.3e} ms={ms:.3e} mc={mc} mb={mb} mt={mt}')
print(f'me={me:.6e} mmu={mmu:.6e} mtau={mtau:.6e}')
print()
print('=== 关键质量比 ===')
print(f'mu/mt = {mu/mt:.4e}')
print(f'mc/mt = {mc/mt:.5e}')
print(f'md/ms = {md/ms:.5f}')
print(f'ms/mb = {ms/mb:.5f}')
print(f'md/mb = {md/mb:.5e}')
print(f'me/mmu = {me/mmu:.6f}')
print(f'mmu/mtau = {mmu/mtau:.6f}')
print(f'me/mtau = {me/mtau:.5e}')
print(f'mb/mtau = {mb/mtau:.4f}')
print(f'mt/mb = {mt/mb:.2f}')
print()
print('=== SU(5) 关系检验（最新数据）===')
r1=(md/ms)/(me/mmu); print(f'(md/ms)/(me/mmu) = {r1:.3f}；GJ 后 {r1/3:.3f}')
r2=(ms/mb)/(mmu/mtau); print(f'(ms/mb)/(mmu/mtau) = {r2:.4f}；GJ 后 {r2*3:.4f}')
print()
print('=== 味结构论文输入 vs 最新 ===')
print(f'论文 me/mtau=2.714e-4；最新 {me/mtau:.4e}；差 {(2.714e-4/(me/mtau)-1)*100:+.1f}%')
print(f'论文 mmu/mtau=5.605e-2；最新 {mmu/mtau:.4e}；差 {(5.605e-2/(mmu/mtau)-1)*100:+.1f}%')
print(f'论文 mu/mt=2e-5；最新 {mu/mt:.4e}；差 {(2e-5/(mu/mt)-1)*100:+.1f}%')
print(f'论文 mc/mt=6e-3；最新 {mc/mt:.4e}；差 {(6e-3/(mc/mt)-1)*100:+.1f}%')
