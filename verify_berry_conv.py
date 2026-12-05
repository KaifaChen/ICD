# -*- coding: utf-8 -*-
r"""收敛性检查：投影子法在不同 h 下的 F 是否稳定。"""
import numpy as np

def chain(m, eps, phi):
    W = np.zeros((m, m))
    for i in range(m):
        j = (i+1) % m
        W[i, j] = 1.0 + eps
        W[j, i] = 1.0 - eps
    E = 0.5*np.cos(phi + 2*np.pi*np.arange(m)/m)
    for i in range(m):
        for j in range(m):
            if i != j and W[i, j] > 0:
                W[i, j] *= np.exp(-(E[j]-E[i])/2)
    return W - np.diag(W.sum(axis=1))

def slow_projector(Q, kk):
    ev, V = np.linalg.eig(Q)
    idx = np.argsort(np.abs(ev))
    Vk = V[:, idx[:kk]]
    return Vk @ Vk.conj().T, ev[idx[:kk]]

def curv(m, kk, eps, phi, h):
    P0, ev = slow_projector(chain(m, eps, phi), kk)
    dp_de = (slow_projector(chain(m, eps+h, phi), kk)[0] - slow_projector(chain(m, eps-h, phi), kk)[0])/(2*h)
    dp_dp = (slow_projector(chain(m, eps, phi+h), kk)[0] - slow_projector(chain(m, eps, phi-h), kk)[0])/(2*h)
    com = dp_de @ dp_dp - dp_dp @ dp_de
    F = 1j*(P0 @ com @ P0)
    Qr, _ = np.linalg.qr(P0)
    U = Qr[:, :kk]
    return np.linalg.norm(U.conj().T @ F @ U), abs(np.trace(U.conj().T @ F @ U))

print('h 收敛性检查（m=5, k=2, eps=0.1, phi=0.4）:')
for h in (1e-2, 5e-3, 1e-3, 5e-4, 1e-4, 1e-5):
    nF, tF = curv(5, 2, 0.1, 0.4, h)
    print(f'  h={h:8.0e}  ||F||={nF:.6e}  |TrF|={tF:.6e}')

print()
print('h 收敛性检查（m=5, k=2, eps=0.2, phi=0.4）:')
for h in (1e-2, 5e-3, 1e-3, 5e-4, 1e-4, 1e-5):
    nF, tF = curv(5, 2, 0.2, 0.4, h)
    print(f'  h={h:8.0e}  ||F||={nF:.6e}  |TrF|={tF:.6e}')

print()
print('h 收敛性检查（m=3, k=2, eps=0.4, phi=0.4）:')
for h in (1e-2, 5e-3, 1e-3, 5e-4, 1e-4):
    nF, tF = curv(3, 2, 0.4, 0.4, h)
    print(f'  h={h:8.0e}  ||F||={nF:.6e}  |TrF|={tF:.6e}')
