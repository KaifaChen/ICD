# -*- coding: utf-8 -*-
r"""P1 的 c_g 判定：用论文 §6.16b 的归一化（ReQ=¼Fisher、g=4ReQ、F=-2ImQ）钉 c_g，
   代入 F_YM_Q §4.3 的 g^2*8πG = 8π c_g/c_F，看能给出什么关系。"""
import numpy as np
print('=== 归一化（论文 §6.16b） ===')
print('  Re Q = (1/4) g_Fisher  => g_phys = 4 Re Q  => c_g = 4')
print('  F = -2 Im Q            => tr F^2 = 4 tr(ImQ)^2 => 1/g^2 系数 => c_F = 1')
print()
c_g, c_F = 4.0, 1.0
print('=== F_YM_Q §4.3 关系 ===')
print('  g^2 * 8πG = 8π c_g / c_F = 8π * 4 / 1 = %.3f (几何单位)' % (8*np.pi*c_g/c_F))
print()
print('=== 由 8πG = 1/(2c2) 反解 g^2（模型单位） ===')
for c2 in [0.25,0.5,1.0,1.09,2.0]:
    G = 1/(8*np.pi*2*c2)  # 8πG=1/(2c2)
    g2 = (8*np.pi*c_g/c_F)/(8*np.pi*G)
    print(f'  c2={c2:5.2f}: G={G:.4f}, g^2 = {g2:.1f}   （= 8π c_g /(c_F * 1/(2c2))? 校验）')
print()
print('  解析: g^2 = (8π c_g/c_F) / (8π G) = c_g/(c_F G) = c_g * 16πc2 / c_F = %.1f * c2' % (16*np.pi*c_g/c_F))
c2=1.09
print('  c2=1.09: g^2 = %.1f （模型单位）；SM g^2≈0.42 => 比值 %.0f 倍' % (16*np.pi*c_g/c_F*c2, (16*np.pi*c_g/c_F*c2)/0.42))
print()
print('=== 判定 ===')
print('  1. c_g 由论文 §6.16b 钉死 = 4（ReQ=¼Fisher 的 4 倍）；')
print('  2. 乘积关系 g^2*8πG = 32π 是归一化恒等（在几何单位下）；')
print('  3. 物理绝对值仍需一个标度（模型单位 vs SM 差 ~10^2-10^3），即"单标度输入"；')
print('  4. 旧 no-go 的"参数依赖比值"作废（σ 候选是猜的）；正确表述:')
print('     两耦合乘积被归一化固定，比值/绝对值依赖单标度输入 => P1 = 半分合一（乘积关系成立，数值不预言）。')
