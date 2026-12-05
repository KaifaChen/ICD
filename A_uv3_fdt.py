# -*- coding: utf-8 -*-
r"""UV-3：(a) MSR→FP 的噪声-扩散关系；(b) 若 Q=2D，r 只剩 D 依赖；(c) D 能否由 ICD 定。
   标准 MSR：S=int[rho_hat(dt rho - L rho) - 1/2 rho_hat Q rho_hat]
   => FP: dt P = L P + (Q/2) d^2 P  => D_FP = Q/2 即 Q=2D_FP（归一化，不是预言）。"""
import numpy as np
print('=== (a) MSR→FP 归一化 ===')
print('  消去响应场：S = 1/2 int (dt rho - L rho) Q^-1 (dt rho - L rho)')
print('  Gaussian 积分给出 FP: dt P = L P + (Q/2) d^2P  => D_FP = Q/2  => Q = 2 D_FP（归一化恒等）')
print()
print('=== (b) Q=2D 时 r(D) ===')
r=lambda D: np.sqrt(2*D)/(4*np.sqrt(np.pi)*D)
for D in [0.25,0.5,1.0,2.0,4.0]:
    print(f'  D={D}: r = {r(D):.4f}')
print('  解析: r = sqrt(2D)/(4 sqrt(pi) D) = sqrt2/(4 sqrt(pi) sqrt D) —— 仍依赖 D')
print()
print('=== (c) D 在 ICD 里的地位 ===')
print('  论文 §2: D_0 = gamma k_B T（扩散常数，温度标度）；Kramers 率 gamma_ij ∝ exp(-DeltaH/D_0)')
print('  景观参数（井深/垒高/噪声/温度）是输入 => D_0 是输入')
print('  => r = sqrt2/(4 sqrt(pi D)) 依赖输入 => 不是无参数预言')
print()
print('=== 判词 ===')
print('  定义层: PASS (r 可算)')
print('  FDT 缩减: Q=2D 是归一化恒等，可把两参数减到一参数 (D)')
print('  预言层: 不成立——剩余 D 是输入（温度/扩散标度）')
print('  结论: UV 比值依赖那个"单标度"输入；这与"绝对标度=输入"是同一件事的两面。')
