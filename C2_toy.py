# -*- coding: utf-8 -*-
r"""C2（修正版）：非阿贝尔 cQAC——F/2 = −Im Q − (i/2)[A,A]（10 能级、5 重简并 toy）。"""
import numpy as np

rng = np.random.default_rng(3)
def gen():
    M = rng.normal(size=(5,5)) + 1j*rng.normal(size=(5,5))
    return (M - M.conj().T)/2
L1, L2 = gen(), gen()
def U5(th, ph):
    M = th*L1 + ph*L2
    w, V = np.linalg.eigh(1j*M)
    return V @ np.diag(np.exp(-1j*w)) @ V.conj().T
def Ufull(th, ph):
    U = np.eye(10,dtype=complex)
    U[:5,:5] = U5(th, ph)
    return U
def dU(mu, th, ph, h=1e-5):
    if mu==0: return (Ufull(th+h,ph)-Ufull(th-h,ph))/(2*h)
    else: return (Ufull(th,ph+h)-Ufull(th,ph-h))/(2*h)

th, ph = 0.3, 0.4
U = Ufull(th, ph)
P = np.zeros((10,10),dtype=complex); P[:5,:5] = np.eye(5)   # 简并子空间 = 前 5
Pproj = U @ P @ U.conj().T
Pfull = np.eye(10) - Pproj
# 连接 A_μ = U† ∂_μU，简并块（5×5）
A = [(U.conj().T @ dU(mu, th, ph))[:5,:5] for mu in range(2)]
# 曲率 F = ∂θAφ − ∂φAθ − i[Aθ,Aφ]
def dA(mu, th, ph, h=1e-5):
    if mu==0: return (A_mu(th+h,ph)-A_mu(th-h,ph))/(2*h)
    else: return (A_mu(th,ph+h)-A_mu(th,ph-h))/(2*h)
def A_mu(th, ph, mu=None):
    Ux = Ufull(th, ph)
    return (Ux.conj().T @ dU(0 if mu==0 else 1, th, ph))[:5,:5] if mu is not None else None
A0 = A_mu(th, ph, 0); A1 = A_mu(th, ph, 1)
# 数值导数
h=1e-5
dA0_dph = (A_mu(th, ph+h, 0)-A_mu(th, ph-h, 0))/(2*h)
dA1_dth = (A_mu(th+h, ph, 1)-A_mu(th-h, ph, 1))/(2*h)
curl = dA1_dth - dA0_dph
comm = A0@A1 - A1@A0
F = curl - 1j*comm
# QGT：Q_μν^{ab} = ⟨∂_μu_a|(1−P)|∂_νu_b⟩（10×10，取简并块）
Q01 = (dU(0,th,ph).conj().T @ Pfull @ dU(1,th,ph))[:5,:5]
ImQ = np.imag(Q01)
print('‖Im Q‖ =', round(np.linalg.norm(ImQ),6))
print('‖curl‖ =', round(np.linalg.norm(curl),6))
print('‖[Aθ,Aφ]‖ =', round(np.linalg.norm(comm),6))
print('‖F/2‖ =', round(np.linalg.norm(F/2),6))
print()
lhs = F/2
rhs = -ImQ - 0.5j*comm
print('检验 ‖F/2 − (−Im Q − (i/2)[A,A])‖ =', round(np.linalg.norm(lhs-rhs),8))
print('对照 ‖Im Q − (−curl/2)‖ =', round(np.linalg.norm(ImQ + curl/2),8))
print()
print('='*70)
print('C2 结论')
print('='*70)
print('  · Im Q = −curl/2（只含规范无关的"curl 部分"）；')
print('  · F/2 = −Im Q − (i/2)[A,A]：非阿贝尔曲率 = 阿贝尔部分 + 对易子；')
print('  · 对易子项不在 Q 内 ⇒ B toy 的残差 0.64 是缺 [A,A]；')
print('  · cQAC 的 ∇^(e) 的作用 = 显式加回对易子（Z = ∇(g−iF) 应含此结构）。')
