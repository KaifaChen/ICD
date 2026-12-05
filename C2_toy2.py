# -*- coding: utf-8 -*-
r"""C2（B toy 口径）：非阿贝尔 cQAC——Im Q 与 F 的分解。"""
import numpy as np

rng = np.random.default_rng(5)
# 10 能级；前 5 严格简并
def gen10():
    M = rng.normal(size=(10,10)) + 1j*rng.normal(size=(10,10))
    return (M - M.conj().T)/2
L1, L2 = gen10(), gen10()
def U(th, ph):
    M = th*L1 + ph*L2
    w, V = np.linalg.eigh(1j*M)
    return V @ np.diag(np.exp(-1j*w)) @ V.conj().T
P0 = np.zeros((10,10),dtype=complex); P0[:5,:5] = np.eye(5)   # 简并子空间
def dU(mu, th, ph, h=1e-5):
    if mu==0: return (U(th+h,ph)-U(th-h,ph))/(2*h)
    else: return (U(th,ph+h)-U(th,ph-h))/(2*h)
th, ph = 0.3, 0.4
U0 = U(th,ph)
# WZ 联络 A_μ = P0 U† ∂_μU P0（5×5 块）
def Amu(mu, th, ph):
    Ux = U(th,ph)
    return (P0 @ (Ux.conj().T @ dU(mu,th,ph)) @ P0)[:5,:5]
A0, A1 = Amu(0,th,ph), Amu(1,th,ph)
h=1e-5
dA0 = (Amu(0,th,ph+h)-Amu(0,th,ph-h))/(2*h)
dA1 = (Amu(1,th+h,ph)-Amu(1,th-h,ph))/(2*h)
curl = dA1 - dA0
comm = A0@A1 - A1@A0
# 曲率：两种符号约定
F_plus = curl + comm
F_minus = curl - comm
# QGT：Q_θφ = ⟨∂θu|(1−P)|∂φu⟩，P = U P0 U†
Pproj = U0 @ P0 @ U0.conj().T
Pfull = np.eye(10) - Pproj
Q = (dU(0,th,ph).conj().T @ Pfull @ dU(1,th,ph))[:5,:5]
ImQ = np.imag(Q)
print('‖Q‖ =', round(np.linalg.norm(Q),6), '; ‖Im Q‖ =', round(np.linalg.norm(ImQ),6))
print('‖curl‖ =', round(np.linalg.norm(curl),6), '; ‖comm‖ =', round(np.linalg.norm(comm),6))
print()
for name, F in [('curl+comm', F_plus), ('curl−comm', F_minus)]:
    for sgn, label in [(-1,'−F/2'), (1,'F/2')]:
        for c in [0, 0.5, 1.0, 2.0]:
            res = np.linalg.norm(ImQ - (sgn*F/2 - c*comm))
            print(f'  {name}: ‖Im Q − ({label} − {c}[A,A])‖ = {res:.6f}')
    print()
print('='*70)
print('判定')
print('='*70)
print('比较 ‖Im Q − (−F/2)‖（B toy 的 0.64 残差）与加回对易子后的残差：')
best = None
for name, F in [('curl+comm', F_plus), ('curl−comm', F_minus)]:
    for c in np.linspace(-1,1,21):
        res = np.linalg.norm(ImQ - (-F/2 + c*comm))
        if best is None or res < best[0]:
            best = (res, name, c)
print(f'  最佳：残差 {best[0]:.6e}（F={best[1]}, c={best[2]:.3f}）')
print(f'  对照：仅 −F/2（c=0, F=curl+comm）残差 = {np.linalg.norm(ImQ - (-F_plus/2)):.6f}')
print(f'        仅 −F/2（c=0, F=curl−comm）残差 = {np.linalg.norm(ImQ - (-F_minus/2)):.6f}')
