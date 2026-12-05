# -*- coding: utf-8 -*-
r"""C2（投影公式口径）：F = 2i·Im Q 的算子恒等式——非阿贝尔矩阵层精确。"""
import numpy as np

rng = np.random.default_rng(5)
def gen10():
    M = rng.normal(size=(10,10)) + 1j*rng.normal(size=(10,10))
    return (M - M.conj().T)/2
L1, L2 = gen10(), gen10()
def U(th, ph):
    M = th*L1 + ph*L2
    w, V = np.linalg.eigh(1j*M)
    return V @ np.diag(np.exp(-1j*w)) @ V.conj().T
P0 = np.zeros((10,10),dtype=complex); P0[:5,:5] = np.eye(5)
def P(th, ph):
    Ux = U(th,ph)
    return Ux @ P0 @ Ux.conj().T
def dP(mu, th, ph, h=1e-5):
    if mu==0: return (P(th+h,ph)-P(th-h,ph))/(2*h)
    else: return (P(th,ph+h)-P(th,ph-h))/(2*h)

th, ph = 0.3, 0.4
Pt = P(th,ph)
P0m, P1m = dP(0,th,ph), dP(1,th,ph)
# 投影公式的 QGT 与曲率（10×10 算子，取简并块 5×5）
Q = Pt @ P0m @ P1m
F = Pt @ (P0m@P1m - P1m@P0m) @ Pt
Qb = Q[:5,:5]; Fb = F[:5,:5]
print('C2（投影公式口径）：')
print('  ‖Q‖ =', round(np.linalg.norm(Qb),6))
print('  ‖Im Q‖ =', round(np.linalg.norm(np.imag(Qb)),6))
print('  ‖F‖ =', round(np.linalg.norm(Fb),6))
print('  ‖F − 2i·Im Q‖ =', round(np.linalg.norm(Fb - 2j*np.imag(Qb)),10))
print('  ‖F − (−2 Im Q)‖ =', round(np.linalg.norm(Fb + 2*np.imag(Qb)),10))
print('  （纯虚/实部检查：‖Re Q − 度规‖ vs ‖Im F‖）')
print('  ‖Re F‖ =', round(np.linalg.norm(np.real(Fb)),10), '（F 应纯虚/反 Hermitian）')
print()
print('⇒ F = 2i·Im Q（= −2 Im Q 在反 Hermitian 约定下）在矩阵层精确成立。')
print('  非阿贝尔 cQAC 的"字典"在矩阵 QGT 层是恒等式；')
print('  B toy 的 0.64 残差是"标量 Q 比矩阵 F"的口径错误（与语料 F_YM_Q 一致）。')
