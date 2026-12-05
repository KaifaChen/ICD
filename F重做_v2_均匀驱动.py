# -*- coding: utf-8 -*-
r"""F 重做 v2：均匀环路驱动（亲和≠0 ⇒ A<1）+ 能量调制（第二参数 + 破 lumpability）"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)
ln2 = np.log(2); m = 5

def chain(u, phi):
    W = np.zeros((m, m))
    for i in range(m):
        j = (i+1) % m
        W[i, j] = 1.0 + u          # 均匀前向
        W[j, i] = 1.0 - u          # 均匀后向
    E = np.cos(phi + 2*np.pi*np.arange(m)/m)     # 能量调制（phi 参数）
    for i in range(m):
        for j in range(m):
            if i != j and W[i, j] > 0:
                W[i, j] *= np.exp(-(E[j]-E[i])/2)
    Q = W - np.diag(W.sum(axis=1))
    return Q

def stat(Q):
    ev, V = np.linalg.eig(Q.T); k = np.argmin(np.abs(ev))
    pi = np.real(V[:, k]); return pi/np.abs(pi).sum()

def A_of(Q):
    pi = stat(Q); JS = 0.0
    for i in range(m):
        for j in range(i+1, m):
            a = pi[i]*Q[i, j]; b = pi[j]*Q[j, i]; mg = (a+b)/2
            if mg > 1e-30 and a > 0 and b > 0:
                JS += 0.5*a*np.log(a/mg) + 0.5*b*np.log(b/mg)
    return 1 - np.sqrt(max(JS,0)/ln2)

def basis(Q, kk=2):
    ev, V = np.linalg.eig(Q); idx = np.argsort(np.abs(ev))
    return V[:, idx[:kk]].astype(complex)

def qgt(u, phi, h=1e-4):
    U0 = basis(chain(u, phi))
    dU = []
    for d in (0, 1):
        up = basis(chain(u+h, phi)) if d==0 else basis(chain(u, phi+h))
        um = basis(chain(u-h, phi)) if d==0 else basis(chain(u, phi-h))
        for arr in (up, um):
            for a in range(arr.shape[1]):
                ov = np.vdot(U0[:, a], arr[:, a])
                if abs(ov) > 1e-14:
                    arr[:, a] *= np.exp(-1j*np.angle(ov))
        dU.append((up-um)/(2*h))
    P = U0 @ U0.conj().T
    Qg = np.zeros((2,2), complex)
    for a in range(2):
        for b in range(2):
            Qg[a,b] = np.trace(dU[a].conj().T @ (np.eye(m)-P) @ dU[b])
    return Qg

print("="*96)
print("F 重做 v2：均匀环路驱动 + 能量调制")
print("="*96)
print("  %6s %14s %14s %14s %14s" % ("u","A","||F||","||F||/(1-A)","||F||/(1-A)²"))
rows=[]
for u in (0.05,0.1,0.2,0.4,0.6,0.8):
    Q0 = chain(u, 0.4); A = A_of(Q0)
    F = -2*qgt(u, 0.4).imag; nF = np.linalg.norm(F)
    d1=1-A; d2=d1**2
    rows.append((u,A,nF))
    print("  %6.2f %14.10f %14.4e %14.4e %14.4e" % (u,A,nF, nF/d1 if d1>1e-14 else np.nan, nF/d2 if d2>1e-14 else np.nan))
print()
print("  判据：u 增大 => A 下降、||F|| 上升；看哪个归一稳定")
print("  若 ||F||/(1-A)² 稳定 => F ∝ (1-A)²；若 ||F||/(1-A) 稳定 => F ∝ (1-A)")
print()
# 幂律拟合
us = np.array([r[0] for r in rows]); As = np.array([r[1] for r in rows]); Fs = np.array([r[2] for r in rows])
mask = (1-As) > 1e-6
if mask.sum() >= 3:
    p = np.polyfit(np.log(1-As[mask]), np.log(Fs[mask]), 1)
    print("  幂律拟合：log||F|| = %.3f * log(1-A) + const  => F ∝ (1-A)^%.2f" % (p[0], p[0]))
print("[DONE]")
