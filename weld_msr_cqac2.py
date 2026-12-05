# -*- coding: utf-8 -*-
r"""MSR 核 ↔ cQAC 对接（解析版）：2 能级族的 QGT 精确值 + 绝热极限的核。"""
import numpy as np

def state(th, ph):
    return np.array([np.cos(th/2), np.exp(1j*ph)*np.sin(th/2)])

def dstate(mu, th, ph, h=1e-6):
    if mu == 0:
        return (state(th+h, ph)-state(th-h, ph))/(2*h)
    else:
        return (state(th, ph+h)-state(th, ph-h))/(2*h)

def QGT(th, ph):
    u = state(th, ph)
    P = np.outer(u, u.conj())
    d0, d1 = dstate(0, th, ph), dstate(1, th, ph)
    Q = np.zeros((2,2), dtype=complex)
    for i,d in enumerate([d0,d1]):
        for j,e in enumerate([d0,d1]):
            Q[i,j] = d.conj() @ (np.eye(2)-P) @ e
    return Q

print('='*72)
print('2 能级族的 QGT（解析态 |u⟩=(cos θ/2, e^{iφ} sin θ/2)）')
print('='*72)
for (th,ph) in [(0.9,0.3),(1.2,1.7)]:
    Q = QGT(th,ph)
    g = np.real(Q); F = -2*np.imag(Q)
    print(f'θ={th}: g_θθ={g[0,0]:.6f}  g_φφ={g[1,1]:.6f}  g_θφ={g[0,1]:.2e}')
    print(f'       F_θφ={F[0,1]:.6f}  （理论 g_θθ=0.25, g_φφ={np.sin(th)**2/4:.6f}, F_θφ={-np.sin(th)/2:.6f}）')
print()
print('='*72)
print('对接：核 = QGT 的绝热极限')
print('='*72)
print('MSR 核（附录 F.9）：K(ν) = g_eff(ν) − iω_eff(ν)')
print('cQAC（式 6.16a）：  Q = g − (i/2)F')
print('若 K(ν→0,k→0) = Q，则：')
print('  g_eff = Re Q = g（对称部分：耗散/度规）')
print('  ω_eff = −Im Q = F/2（反对称部分：响应/曲率的一半）')
print('  ⇒ H (对称) ↔ Re Q；Ω (反对称) ↔ F/2；核与 QGT 是同一对象的两个极限')
print()
print('剩余：归一化（Fisher = 4 Re Q 的因子 4、F = −2 Im Q 的因子 2、量纲桥）')
print('      非阿贝尔完成（∇^(e)）')
