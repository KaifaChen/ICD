# -*- coding: utf-8 -*-
r"""C3：Ω 的拉回与 Berry 曲率 F/2 的独立核对（两能级开放系统）。"""
import numpy as np

def bloch(nt):  # 参数空间点的布洛赫向量
    th, ph = nt
    return np.array([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])

def dbloch(th, ph, h=1e-6):
    dth = (bloch((th+h, ph)) - bloch((th-h, ph)))/(2*h)
    dph = (bloch((th, ph+h)) - bloch((th, ph-h)))/(2*h)
    return dth, dph

def berryF(th, ph):
    # 基态 Berry 曲率：F_θφ = -sinθ/2
    return -np.sin(th)/2

print('='*74)
print('C3：Ω 拉回 vs Berry 曲率 F/2（两能级开放系统）')
print('='*74)
print('模型：d r/dt = n×r - (γ/2)(r - n)，噪声 D = (γ/2) I（各向同性）')
print('  ⇒ 平稳态 r_ss = n（基态）；L = [n]_× - (γ/2) I')
print('  ⇒ Ω = D⁻¹L - LᵀD⁻¹ = (2/γ)(L - Lᵀ) = (4/γ)[n]_×')
print()
for gamma in [0.5, 1.0, 2.0]:
    print(f'γ = {gamma}:')
    for (th, ph) in [(0.9, 0.3), (1.2, 1.7)]:
        dth, dph = dbloch(th, ph)
        # Ω = (4/γ)[n]_× ; 拉回 Ω_θφ = (4/γ) n·(∂θ n × ∂φ n)
        n = bloch((th, ph))
        cross = np.dot(n, np.cross(dth, dph))   # = sinθ
        Omega_pull = (4/gamma)*cross
        halfF = berryF(th, ph)/2
        print(f'  θ={th}: Ω_θφ={Omega_pull:.6f}, F_θφ/2={halfF:.6f}, 比值={Omega_pull/halfF:.4f}')
    print()
print('='*74)
print('判定')
print('='*74)
print('  · 形状：Ω_θφ ∝ sinθ（与 F/2 同形，都是立体角形式）——一致；')
print('  · 归一化：Ω_θφ/(F/2) = -16/γ ——依赖弛豫率 γ（参数），不是普适常数；')
print('  · ⇒ 拉回比较不是定理：形状一致、归一化参数依赖。')
print('  · Ω 的物理意义：态空间辛型响应矩阵（D⁻¹L 的反对称部分），不是参数空间的曲率。')
print()
print('结论：记录为"结构类比（形状一致、归一化模型依赖）"，与评审先验一致。')
