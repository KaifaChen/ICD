# -*- coding: utf-8 -*-
r"""Seed B（MSR 核路线）K1：核的对称/反对称分解与"两支=两个拉回"的结构检验。"""
import numpy as np

# ---------- 驱环：5 态环，双向驱动 ----------
N = 5
def generator(eps=1.0, phi=0.0, A=1.0):
    E = A*np.cos(2*np.pi*np.arange(N)/N + phi)
    W = np.zeros((N,N))
    for i in range(N):
        j = (i+1)%N
        W[i,j] += np.exp(-(E[j]-E[i])/2 + eps/2)
        W[j,i] += np.exp(-(E[i]-E[j])/2 - eps/2)
    return W - np.diag(W.sum(axis=1))

Q = generator()
print('='*70)
print('1) 生成元 Q 的对称/反对称分解（MSR 核的静态部分）')
print('='*70)
H = (Q + Q.T)/2
Om = (Q - Q.T)/2
print('‖H‖ =', round(np.linalg.norm(H),4), '; ‖Ω‖ =', round(np.linalg.norm(Om),4))
print('Ω 非零 ⇒ 非可逆驱动（有反对称/回路部分）')
print('Q 的非正规性 ‖QQᵀ−QᵀQ‖ =', round(np.linalg.norm(Q@Q.T-Q.T@Q),6))

print()
print('='*70)
print('2) 两支的"拉回"结构')
print('='*70)
print('EI 支：g_μν = H_AB ∂_μW^A ∂_νW^B（H = 核的对称部分）')
print('YM 支：F_μν = Ω_AB ∂_μW^A ∂_νW^B（Ω = 核的反对称部分）')
# 数值：给定一个仿射 W(x)（4 维时空），取目标空间 5 维
W0 = np.zeros((5,4))  # 5x4: W^A 对 x^μ 的导数
rng = np.random.default_rng(1)
W0 = rng.normal(size=(5,4))
g = W0.T @ H @ W0
F = W0.T @ Om @ W0
print('  g_μν（4x4）: 对称 =', np.allclose(g,g.T), '; 号差（本征值）:', np.round(np.linalg.eigvalsh(g),3))
print('  F_μν（4x4）: 反对称 =', np.allclose(F,-F.T), '; 非零元数:', int(np.sum(np.abs(F)>1e-12)))
print('  ⇒ 同一 W(x) 与同一核 (H,Ω) 给出：对称的 g 与反对称的 F')
print()
print('='*70)
print('3) 障碍检查')
print('='*70)
print('  (a) 量纲: [H] = 速率, [Ω] = 速率; [g] = 速率·[∂W]^2; [F] = 速率·[∂W]^2')
print('      而 [g_μν] 无量纲、[F_μν] = 质量^2 ⇒ 需要一个标度桥（与 EH 支的 c0,c2 同类问题）')
print('  (b) 非阿贝尔: 常系数 Ω 的拉回复现的是阿贝尔 2-形式; 非阿贝尔需 Berry 联络（QGT 支）')
print('  (c) 与 QGT 支的关系: QGT 的 F 来自本征向量族的虚部（参数空间=时空）；')
print('      核的 Ω 来自漂移矩阵的反对称（目标空间）；两者是否等同未证')
print()
print('='*70)
print('4) 判定')
print('='*70)
print('  结构上：两支可以是"同一个核 (H,Ω) 沿 W(x) 的两个拉回"——这是第一个自洽的"一个核"图像；')
print('  但三个障碍（量纲桥、非阿贝尔完成、与 QGT 的等同）未解决 ⇒ K1 = 条件通过（非 no-go、非全通过）')
