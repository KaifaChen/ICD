# -*- coding: utf-8 -*-
"""信道容量核对（修正 BA 广播错误）

约定：P[y,x] = P(y|x) = |U_{y x}|^2，y = 质量态，x = 味态。
"""
import numpy as np
from math import log, pi, sin, cos, sqrt

def mi(P, q):
    P = np.asarray(P, float); q = np.asarray(q, float)
    p = P @ q                       # output dist (y)
    with np.errstate(divide='ignore', invalid='ignore'):
        L = np.where(P > 0, np.log(P / p[:, None]), 0.0)
    return float(np.sum((q[None, :] * P) * L))

def ba(P, iters=30000, tol=1e-15):
    P = np.asarray(P, float)
    n_in = P.shape[1]
    q = np.ones(n_in) / n_in
    cur = mi(P, q)
    for it in range(iters):
        p = P @ q
        with np.errstate(divide='ignore', invalid='ignore'):
            D = np.where(P > 0, P * np.log(P / p[:, None]), 0.0).sum(axis=0)
        qn = q * np.exp(D - D.max())
        qn /= qn.sum()
        new = mi(P, qn)
        delta = np.max(np.abs(qn - q))
        q, cur = qn, new
        if delta < 1e-15:
            break
    return cur, q, it

# validation
Ptest = np.array([[0.5,0.5,0.0],[0.5,0.5,0.0],[0.0,0.0,1.0]])
print(f"validation (true ln2 = {log(2):.6f}): BA = {ba(Ptest)[0]:.6f}, q* = {np.round(ba(Ptest)[1],4)}")

rng = np.random.default_rng(7)
def rand_unitary(n):
    A = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    Q, R = np.linalg.qr(A)
    return Q * (np.diag(R)/np.abs(np.diag(R)))

print("\nrandom unitaries: chi vs I(uniform) = ln3 - Hbar")
mx = -9; mn = 9
for k in range(10):
    U = rand_unitary(3)
    P = (np.abs(U)**2).T
    Hbar = np.mean(-np.sum(np.where(P>0, P*np.log(np.where(P>0,P,1.0)), 0.0), axis=1))
    Iu = mi(P, np.ones(3)/3)
    chi, qs, _ = ba(P)
    mx = max(mx, chi-Iu); mn = min(mn, chi-Iu)
    print(f"  {k}: ln3-Hbar={log(3)-Hbar:.6f}  I(u)={Iu:.6f}  chi={chi:.6f}  chi-Iu={chi-Iu:+.3e}")
print(f"  range of chi-Iu = [{mn:.3e}, {mx:.3e}]  (must be >= 0)")

# paper matrices
lam=0.225; A=0.0416/lam**2; Vub=0.0034; J=3.0e-5
re_=Vub/(A*lam**3); eta=J/(A**2*lam**6*(1-lam**2/2)); rho=sqrt(max(re_**2-eta**2,0))
def ckm(lam,A,rho,eta):
    s12,s23,s13=lam,A*lam**2,A*lam**3*sqrt(rho**2+eta**2)
    c12,c23,c13=sqrt(1-s12**2),sqrt(1-s23**2),sqrt(1-s13**2); d=np.arctan2(eta,rho)
    V=np.zeros((3,3),complex)
    V[0,0]=c12*c13;V[0,1]=s12*c13;V[0,2]=s13*np.exp(-1j*d)
    V[1,0]=-s12*c23-c12*s23*s13*np.exp(1j*d);V[1,1]=c12*c23-s12*s23*s13*np.exp(1j*d);V[1,2]=s23*c13
    V[2,0]=s12*s23-c12*c23*s13*np.exp(1j*d);V[2,1]=-c12*s23-s12*c23*s13*np.exp(1j*d);V[2,2]=c23*c13
    return V
def pmns(t12,t23,t13,d):
    s12,s23,s13=sin(t12),sin(t23),sin(t13);c12,c23,c13=cos(t12),cos(t23),cos(t13)
    U=np.zeros((3,3),complex)
    U[0,0]=c12*c13;U[0,1]=s12*c13;U[0,2]=s13*np.exp(-1j*d)
    U[1,0]=-s12*c23-c12*s23*s13*np.exp(1j*d);U[1,1]=c12*c23-s12*s23*s13*np.exp(1j*d);U[1,2]=s23*c13
    U[2,0]=s12*s23-c12*c23*s13*np.exp(1j*d);U[2,1]=-c12*s23-s12*c23*s13*np.exp(1j*d);U[2,2]=c23*c13
    return U
Vckm=ckm(lam,A,rho,eta)
Upmns=pmns(np.arcsin(sqrt(0.3205)),np.arcsin(sqrt(0.5479)),np.arcsin(sqrt(0.0214)),0.9866*pi)

print("\npaper channels (reconstructed from reported observables):")
w = np.array([1.0, 0.4529, 0.0576]); pi_w = w / w.sum()
for name, U in [("CKM", Vckm), ("PMNS", Upmns)]:
    A2 = np.abs(U) ** 2
    for lab, P in [("input=mass", A2), ("input=flavor", A2.T)]:
        Hr = -np.sum(np.where(P > 0, P * np.log(np.where(P > 0, P, 1.0)), 0.0), axis=1)
        Hbar = Hr.mean(); Iu = mi(P, np.ones(3) / 3); Iw = mi(P, pi_w)
        chi, qs, it = ba(P)
        print(f"  {name} {lab:12s}: Hbar={Hbar:.6f} ln3-Hbar=I(u)={Iu:.6f} I(w)={Iw:.6f} chi={chi:.6f} "
              f"(chi/Iu-1={100*(chi/Iu-1):+.2f}%) q*={np.round(qs,4)}")
print("\n  paper: chi_cl(CKM)=0.9565 ; chi_cl(PMNS)=0.1991 ; I=0.576/0.100 ; theta_L=0.9588 ; 2I_PMNS=0.2000")
