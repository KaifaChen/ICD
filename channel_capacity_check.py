# -*- coding: utf-8 -*-
"""信道容量核对：正确 Blahut-Arimoto + 混合矩阵通道

约定：输入 x = 味态（列），输出 y = 质量态（行），P(y|x) = |U_{y x}|^2
"""
import numpy as np
from math import log, pi, sin, cos, sqrt

def mi(P, q):
    """P[y,x] = P(y|x); q[x] input distribution. returns I (nats)."""
    P = np.asarray(P, float)
    q = np.asarray(q, float)
    p = q @ P.T           # output dist
    # I = sum_x q_x sum_y P(y|x) ln(P(y|x)/p_y)
    with np.errstate(divide='ignore', invalid='ignore'):
        L = np.where(P > 0, np.log(P / p[None, :]), 0.0)
    return float(np.sum(q[:, None] * P * L))

def ba(P, iters=20000, tol=1e-14):
    P = np.asarray(P, float)
    n_in = P.shape[1]
    q = np.ones(n_in) / n_in
    prev = mi(P, q)
    for it in range(iters):
        p = q @ P.T
        with np.errstate(divide='ignore', invalid='ignore'):
            D = np.where(P > 0, P * np.log(P / p[None, :]), 0.0).sum(axis=0)  # per input x
        qn = q * np.exp(D)
        s = qn.sum()
        if not np.isfinite(s) or s <= 0:
            break
        qn /= s
        cur = mi(P, qn)
        if cur - prev < tol and np.max(np.abs(qn - q)) < 1e-12:
            q = qn; prev = cur; break
        q, prev = qn, cur
    return prev, q, it

# --- validate on a known case: [[.5,.5,0],[.5,.5,0],[0,0,1]] capacity = ln2
Ptest = np.array([[0.5,0.5,0.0],[0.5,0.5,0.0],[0.0,0.0,1.0]])
chi_test, q_test, _ = ba(Ptest)
print(f"validation: true chi = {log(2):.6f}, BA = {chi_test:.6f}, q* = {np.round(q_test,4)}")

# --- identity test: random unitaries, chi vs ln3 - Hbar
rng = np.random.default_rng(7)
def rand_unitary(n):
    A = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    Q, R = np.linalg.qr(A)
    return Q * (np.diag(R)/np.abs(np.diag(R)))

print("\nrandom unitaries: is chi == ln3 - Hbar ?")
worst = 0.0
for k in range(12):
    U = rand_unitary(3)
    P = (np.abs(U)**2).T          # P[y,x]
    Hbar = np.mean(-np.sum(np.where(P>0, P*np.log(np.where(P>0,P,1.0)), 0.0), axis=1))
    Iu = mi(P, np.ones(3)/3)
    chi, qs, _ = ba(P)
    worst = max(worst, chi - (log(3)-Hbar))
    print(f"  {k:2d}: ln3-Hbar={log(3)-Hbar:.6f}  I(u)={Iu:.6f}  chi={chi:.6f}  chi-I(u)={chi-Iu:+.2e}")
print(f"  max(chi - (ln3-Hbar)) over draws = {worst:.3e}")

# --- paper's matrices
lam = 0.225; A = 0.0416/lam**2; Vub = 0.0034; J = 3.0e-5
re_ = Vub/(A*lam**3); eta = J/(A**2*lam**6*(1-lam**2/2)); rho = sqrt(max(re_**2-eta**2, 0))
def ckm(lam, A, rho, eta):
    s12, s23, s13 = lam, A*lam**2, A*lam**3*sqrt(rho**2+eta**2)
    c12, c23, c13 = sqrt(1-s12**2), sqrt(1-s23**2), sqrt(1-s13**2)
    d = np.arctan2(eta, rho)
    V = np.zeros((3,3), complex)
    V[0,0]=c12*c13; V[0,1]=s12*c13; V[0,2]=s13*np.exp(-1j*d)
    V[1,0]=-s12*c23-c12*s23*s13*np.exp(1j*d); V[1,1]=c12*c23-s12*s23*s13*np.exp(1j*d); V[1,2]=s23*c13
    V[2,0]=s12*s23-c12*c23*s13*np.exp(1j*d); V[2,1]=-c12*s23-s12*c23*s13*np.exp(1j*d); V[2,2]=c23*c13
    return V
def pmns(t12,t23,t13,d):
    s12,s23,s13=sin(t12),sin(t23),sin(t13); c12,c23,c13=cos(t12),cos(t23),cos(t13)
    U=np.zeros((3,3),complex)
    U[0,0]=c12*c13; U[0,1]=s12*c13; U[0,2]=s13*np.exp(-1j*d)
    U[1,0]=-s12*c23-c12*s23*s13*np.exp(1j*d); U[1,1]=c12*c23-s12*s23*s13*np.exp(1j*d); U[1,2]=s23*c13
    U[2,0]=s12*s23-c12*c23*s13*np.exp(1j*d); U[2,1]=-c12*s23-s12*c23*s13*np.exp(1j*d); U[2,2]=c23*c13
    return U

Vckm = ckm(lam,A,rho,eta)
Upmns = pmns(np.arcsin(sqrt(0.3205)), np.arcsin(sqrt(0.5479)), np.arcsin(sqrt(0.0214)), 0.9866*pi)

print("\npaper channels:")
for name, U in [("CKM", Vckm), ("PMNS", Upmns)]:
    P = (np.abs(U)**2).T
    Hr = -np.sum(np.where(P>0, P*np.log(np.where(P>0,P,1.0)), 0.0), axis=1)
    Hbar = Hr.mean(); Iu = mi(P, np.ones(3)/3)
    chi, qs, it = ba(P)
    print(f"  {name}: rows H = {np.round(Hr,6)}, Hbar = {Hbar:.6f}")
    print(f"        ln3-Hbar = {log(3)-Hbar:.6f} ; I(u) = {Iu:.6f} ; chi = {chi:.6f} (iters {it})")
    print(f"        q* = {np.round(qs,6)}")
    print(f"        chi - I(u) = {chi-Iu:+.3e}")
print("\n  paper reports: chi_cl(CKM)=0.9565, chi_cl(PMNS)=0.1991, theta_L=0.9588, 2I_PMNS=0.2000")
