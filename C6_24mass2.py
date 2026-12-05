# -*- coding: utf-8 -*-
r"""C6（修正版）：24 势在 (3,2) 真空的 Hessian 与规范玻色子质量（标准 GG 计算）。"""
import numpy as np

N = 5
def basis():
    T = []
    for k in range(N-1):
        M = np.zeros((N,N),dtype=complex)
        for i in range(k+1): M[i,i] = 1.0
        M[k+1,k+1] = -(k+1)
        M = M/np.sqrt(2*(k+1)*(k+2))
        T.append(M.astype(complex))
    for i in range(N):
        for j in range(i+1,N):
            S = np.zeros((N,N),dtype=complex); S[i,j]=0.5; S[j,i]=0.5
            A = np.zeros((N,N),dtype=complex); A[i,j]=-0.5j; A[j,i]=0.5j
            T.append(S); T.append(A)
    return T
T = basis()
G = np.array([[np.trace(T[a]@T[b]).real for b in range(24)] for a in range(24)])
print('Tr(TT)=0.5 I:', np.allclose(G, 0.5*np.eye(24), atol=1e-12))

v = 1.0
Phi0 = v*np.diag([2,2,2,-3,-3])/np.sqrt(30)
k0 = v/np.sqrt(30)
phi0 = np.array([2*np.trace(Phi0@T[k]).real for k in range(24)])

def V(phi, m2, a, b):
    Phi = sum(phi[k]*T[k] for k in range(24))
    t2 = np.trace(Phi@Phi).real
    t4 = np.trace(Phi@Phi@Phi@Phi).real
    return -0.5*m2*t2 + 0.25*a*t2*t2 + 0.5*b*t4

a, b = 0.1, 0.5
# 标准 GG 驻定条件：m² = a v² + (7/15) b v²
m2 = a*v**2 + (7/15)*b*v**2
print(f'a={a}, b={b}, m2={m2:.6f}')
# 梯度（在 24 维 adjoint 基上）
h = 1e-6
grad = np.array([(V(phi0+h*np.eye(24)[k],m2,a,b)-V(phi0-h*np.eye(24)[k],m2,a,b))/(2*h) for k in range(24)])
print('梯度最大分量:', np.max(np.abs(grad)))

# Hessian
H = np.zeros((24,24))
for i in range(24):
    for j in range(i,24):
        ei = np.zeros(24); ej = np.zeros(24); ei[i]=h; ej[j]=h
        H[i,j] = (V(phi0+ei+ej,m2,a,b)-V(phi0+ei-ej,m2,a,b)-V(phi0-ei+ej,m2,a,b)+V(phi0-ei-ej,m2,a,b))/(4*h*h)
        H[j,i] = H[i,j]
ev = np.sort(np.linalg.eigvalsh(H))
print()
print('Hessian 本征值:', np.round(ev,6))
print('零模数:', int(np.sum(np.abs(ev)<1e-6)))

# 规范玻色子质量（X,Y）
M2 = np.zeros((24,24))
for i in range(24):
    for j in range(24):
        ci = T[i]@Phi0 - Phi0@T[i]
        cj = T[j]@Phi0 - Phi0@T[j]
        M2[i,j] = -2*np.trace(ci@cj).real
evM = np.sort(np.linalg.eigvalsh(M2))
print()
print('规范质量² 非零本征值:', np.round([x for x in evM if x>1e-8],6), '（g=1）')
print('理论 m_X² = (5/6) v² =', round(5/6,6))

print()
print('='*70)
print('C6 结果（v=1, a=0.1, b=0.5）')
print('='*70)
phys = ev[np.abs(ev)>1e-6]
print('物理标量质量²:', np.round(phys,6))
print('零模（Goldstone）数:', int(np.sum(np.abs(ev)<1e-6)), '（应为 12）')
print('m_X² =', round([x for x in evM if x>1e-8][0],6), '（= 5/6 g²v²）')
print('标量/规范比:', np.round(np.array(phys)/(5/6),4))
