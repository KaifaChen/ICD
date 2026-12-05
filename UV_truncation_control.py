# -*- coding: utf-8 -*-
r"""UV 机会（第一步）：谱作用量在 Lambda 处的截断可控性。
   S = sum_k f_{2k} Lambda^{4-2k} a_{2k}
   相邻项之比 ~ (质量/曲率尺度)^2 / Lambda^2 * (f 矩比)
   若 <<1 => 截断受控，有效 UV 描述自洽；若 ~1 => 截断不受控，UV 描述不自洽。"""
import numpy as np
# 尺度
m_top = 173.0          # GeV（最大费米质量，D_F^2 的最大本征值）
Lam   = 5.5e17         # GeV（P1 给出的 UV 截断，范围 4-7e17 取中值）
H0_eV = 2.2e-4         # eV（宇宙学尺度，最小曲率尺度）
H0_GeV = H0_eV*1e-9
print('=== 谱作用量截断参数 ===')
for name, scale in [('顶夸克质量 m_t', m_top), ('宇宙学曲率 H0', H0_GeV)]:
    r = (scale/Lam)**2
    print(f'  {name:16s} = {scale:.3e} GeV: (scale/Lambda)^2 = {r:.3e}')
print()
print('含义:')
print('  a_6 项相对 a_4 的抑制 ~ (m_t/Lambda)^2 ~ 1e-31')
print('  => 在 Lambda ~ 5.5e17 GeV 处，谱作用量的热核展开收敛极好，截断受控。')
print()
# 反过来：若截断受控，Lambda 的下限（要求 a6/a4 < 10%）
for thr in [0.1,0.01]:
    Lam_min = m_top/np.sqrt(thr)
    print(f'  要求 a6/a4 < {thr:g}: Lambda > m_t/sqrt({thr:g}) = {Lam_min:.3e} GeV')
print()
print('=== UV 判断 ===')
print('  1. 谱作用量在 Lambda=5.5e17 GeV 处截断受控（高阶项 ~1e-31）——有效 UV 描述自洽。')
print('  2. 这不是"量子引力完成"：它只说明 Lambda 以下的有效作用量可信；')
print('     Lambda 以上的动力学（几何的量子化/重整化）仍不在框架内。')
print('  3. 若把 Lambda 降到 ~m_t 的量级，截断就失控——所以谱作用量要求 Lambda >> m_t，')
print('     这与 P1 给出的 Lambda~5e17 GeV 一致（自洽性检验通过）。')
