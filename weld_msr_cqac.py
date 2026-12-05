# -*- coding: utf-8 -*-
r"""MSR 核 ↔ cQAC 对接：2 能级族的 QGT 与绝热极限的核。"""
import numpy as np

def H2(th, ph):
    sx = np.array([[0,1],[1,0]],dtype=complex)
    sy = np.array([[0,-1j],[1j,0]])
    sz = np.array([[1,0],[0,-1]],dtype=complex)
    return 0.5*(np.sin(th)*np.cos(ph)*sx + np.sin(th)*np.sin(ph)*sy + np.cos(th)*sz)

def ground(th, ph):
    w, v = np.linalg.eigh(H2(th, ph))
    return v[:,0]

def QGT(th, ph, h=1e-5):
    # Q_ij = <du_i|(1-P)|du_j>
    p = ground(th, ph)
    P = np.outer(p, p.conj())
    def du(mu):
        if mu == 0:
            pp, pm = ground(th+h, ph), ground(th-h, ph)
            return (pp-pm)/(2*h)
        else:
            pp, pm = ground(th, ph+h), ground(th, ph-h)
            return (pp-pm)/(2*h)
    Q = np.zeros((2,2),dtype=complex)
    for i in range(2):
        for j in range(2):
            Q[i,j] = du(i).conj() @ (np.eye(2)-P) @ du(j)
    return Q

for (th, ph) in [(0.9, 0.3), (1.2, 1.7)]:
    Q = QGT(th, ph)
    g = (Q + Q.conj().T)/2
    F = -2*np.imag(Q)
    print(f'θ={th}, φ={ph}:')
    print('  Q ='); print(np.round(Q,6))
    print('  g = Re Q ='); print(np.round(g,6))
    print('  F = -2 Im Q ='); print(np.round(F,6))
    # 已知：g_θθ=1/4, g_φφ=sin²θ/4, g_θφ=0; F_θφ=-sinθ/2
    print(f'  理论: g_θθ={0.25:.6f} g_φφ={np.sin(th)**2/4:.6f} F_θφ={-np.sin(th)/2:.6f}')
    print()

print('='*70)
print('对接结论')
print('='*70)
print('MSR 核：K(ν) = g_eff(ν) − iω_eff(ν)（对称部分 = 耗散/度规；反对称 = 响应）')
print('cQAC  ：Q = g − (i/2)F（实部 = 度量；虚部 = 曲率）')
print('绝热极限：K(ν→0, k→0) = Q（核 = QGT）')
print('  ⇒ H (对称) ↔ Re Q；Ω (反对称) ↔ Im Q；同一对象、两个极限。')
print('剩余：归一化（因子 4/2、量纲）与非阿贝尔完成。')
