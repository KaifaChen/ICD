# -*- coding: utf-8 -*-
import numpy as np
src = open('核对_辛部分.py', encoding='utf-8').read().split('ImQ = Q[0, 1].imag')[0]
exec(src)
ImQ = Q[0, 1].imag
print('=' * 88)
print('测试：迹关系 vs 逐元素（我此前只测了逐元素）')
print('=' * 88)
tr_ImQ = np.trace(ImQ)
tr_F = np.trace(F)
print('  Tr(ImQ)    = %.12f' % tr_ImQ.real)
print('  -1/2 Tr(F) = %.12f' % (-0.5 * tr_F).real)
d = abs(tr_ImQ + 0.5 * tr_F)
print('  绝对差 = %.3e   相对差 = %.3e' % (d, d / max(abs(0.5 * tr_F), 1e-30)))
print()
print('  sum(ImQ)    = %.10f' % ImQ.sum().real)
print('  -1/2 sum(F) = %.10f' % (-0.5 * F.sum()).real)
print('  相对差 = %.3e' % (abs(ImQ.sum() + 0.5 * F.sum()) / max(abs(0.5 * F.sum()), 1e-30)))
print()
dev = np.abs(ImQ + 0.5 * F)
print('  逐元素最大绝对偏差 = %.4f' % dev.max())
print('  逐元素最大相对偏差 = %.4f' % (dev / np.maximum(np.abs(0.5 * F), 1e-9)).max())
print()
print('  逐元素比值 (ImQ / (-F/2)) 非零处：')
for a in range(K):
    row = []
    for b in range(K):
        t = -0.5 * F[a, b]
        if abs(t) > 1e-9:
            row.append('%7.4f' % (ImQ[a, b] / t))
        else:
            row.append('   --  ')
    print('   ', ' '.join(row))
print()
print('  结论：若 Tr 的相对差 ~1e-15，则 F 组的"残差 1e-15"指迹关系；')
print('        逐元素偏差 O(1) => 矩阵层不闭合（与 C-N 一致）。')
print('[DONE]')
