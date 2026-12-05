# -*- coding: utf-8 -*-
"""ICD v7.0 x 味结构 对接复算（第二轮）

核对：
 1. K_N 计数恒等式：角度数 = E = N(N-1)/2；CP 相位 = E-V+1 = (N-1)(N-2)/2
 2. 味机（5 态 7 边）与商链（3 块）的回路数
 3. 混合矩阵信道：chi_cl 是否等于 ln3 - H(row)（均匀输入）
 4. 味结构两个候选 H：关系层谱熵（0.914）vs 混合矩阵行熵
 5. theta = ln3 - H 的两种读数
"""
import numpy as np
from math import log, sqrt, pi, cos, sin, exp

print("=" * 78)
print("1. K_N counting identity")
print("=" * 78)
print(" N   E=N(N-1)/2   rank=E-N+1   SM angles   SM CP phases")
for N in range(2, 8):
    E = N * (N - 1) // 2
    rank = E - N + 1
    ang = N * (N - 1) // 2
    cp = (N - 1) * (N - 2) // 2
    ok = (E == ang) and (rank == cp)
    print(f"{N:2d}   {E:9d}   {rank:10d}   {ang:9d}   {cp:11d}   {'OK' if ok else 'MISMATCH'}")

print()
print("=" * 78)
print("2. flavour machine: 5 states, 7 edges; quotient 3 blocks, 3 edges")
print("=" * 78)
E5, V5 = 7, 5
print(f"  5-state machine: E={E5}, V={V5}, independent cycles = E-V+1 = {E5-V5+1}")
print("    of which: two 2-cycles (0<->1, 2<->3) have zero affinity (trivial); one 5-cycle is non-trivial")
E3, V3 = 3, 3
print(f"  block quotient (K3): E={E3}, V={V3}, independent cycles = {E3-V3+1}")

print()
print("=" * 78)
print("3. mixing channel: chi_cl vs ln3 - H(row)")
print("=" * 78)

lam = 0.225
A = 0.0416 / lam**2
Vub = 0.0034
J = 3.0e-5
rho_eta = Vub / (A * lam**3)
eta = J / (A**2 * lam**6 * (1 - lam**2 / 2))
rho = sqrt(max(rho_eta**2 - eta**2, 0.0))
print(f"  CKM inputs: lambda={lam}, A={A:.5f}, rhobar={rho:.5f}, etabar={eta:.5f}")

def ckm(lam, A, rho, eta):
    # standard parameterization
    s12, s23, s13 = lam, A * lam**2, A * lam**3 * sqrt(rho**2 + eta**2)
    c12, c23, c13 = sqrt(1-s12**2), sqrt(1-s23**2), sqrt(1-s13**2)
    delta = np.arctan2(eta, rho)
    V = np.zeros((3,3), dtype=complex)
    V[0,0] = c12*c13; V[0,1] = s12*c13; V[0,2] = s13*np.exp(-1j*delta)
    V[1,0] = -s12*c23 - c12*s23*s13*np.exp(1j*delta)
    V[1,1] = c12*c23 - s12*s23*s13*np.exp(1j*delta)
    V[1,2] = s23*c13
    V[2,0] = s12*s23 - c12*c23*s13*np.exp(1j*delta)
    V[2,1] = -c12*s23 - s12*c23*s13*np.exp(1j*delta)
    V[2,2] = c23*c13
    return V

Vckm = ckm(lam, A, rho, eta)
print("  |V_CKM| ="); print(np.round(np.abs(Vckm), 5))

def pmns(t12, t23, t13, dcp):
    s12, s23, s13 = sin(t12), sin(t23), sin(t13)
    c12, c23, c13 = cos(t12), cos(t23), cos(t13)
    d = dcp
    U = np.zeros((3,3), dtype=complex)
    U[0,0] = c12*c13; U[0,1] = s12*c13; U[0,2] = s13*np.exp(-1j*d)
    U[1,0] = -s12*c23 - c12*s23*s13*np.exp(1j*d)
    U[1,1] = c12*c23 - s12*s23*s13*np.exp(1j*d)
    U[1,2] = s23*c13
    U[2,0] = s12*s23 - c12*c23*s13*np.exp(1j*d)
    U[2,1] = -c12*s23 - s12*c23*s13*np.exp(1j*d)
    U[2,2] = c23*c13
    return U

th12 = np.arcsin(sqrt(0.3205)); th23 = np.arcsin(sqrt(0.5479)); th13 = np.arcsin(sqrt(0.0214))
Upmns = pmns(th12, th23, th13, 0.9866*pi)
print("  |U_PMNS| ="); print(np.round(np.abs(Upmns), 5))
print("  |U_PMNS|^2 ="); print(np.round(np.abs(Upmns)**2, 5))

def row_entropies(P):
    P = np.asarray(P, dtype=float)
    return -np.sum(np.where(P > 0, P*np.log(np.where(P>0,P,1.0)), 0.0), axis=1)

def mutual_info(P, pi_in):
    P = np.asarray(P, float)
    out = np.asarray(pi_in, float) @ P
    Hout = -np.sum(np.where(out>0, out*np.log(np.where(out>0,out,1.0)), 0.0))
    Hcond = np.sum([pi_in[j]*(-np.sum(np.where(P[:,j]>0, P[:,j]*np.log(np.where(P[:,j]>0,P[:,j],1.0)), 0.0))) for j in range(P.shape[1])])
    return Hout - Hcond

def blahut_arimoto(P, iters=4000):
    P = np.asarray(P, float)
    m = P.shape[1]
    pi_in = np.ones(m)/m
    for _ in range(iters):
        # standard BA
        out = pi_in @ P
        with np.errstate(divide='ignore', invalid='ignore'):
            D = np.where(P > 0, np.log(P / out[None, :]).T, 0.0).sum(axis=1)  # sum_i p(i|j) ln(p(i|j)/p(i))
        pi_new = np.exp(D - D.max()); pi_new /= pi_new.sum()
        if np.max(np.abs(pi_new - pi_in)) < 1e-13:
            pi_in = pi_new; break
        pi_in = pi_new
    return mutual_info(P, pi_in), pi_in

for name, Uu in [("CKM", Vckm), ("PMNS", Upmns)]:
    P = np.abs(Uu)**2
    Hr = row_entropies(P)
    Hbar = Hr.mean()
    Iu = mutual_info(P, np.ones(3)/3)
    chi, pim = blahut_arimoto(P)
    print(f"\n  {name}: row entropies = {np.round(Hr,6)}, mean = {Hbar:.6f}")
    print(f"    ln3 - Hbar        = {log(3)-Hbar:.6f}")
    print(f"    I(uniform input)  = {Iu:.6f}")
    print(f"    chi_cl (BA)       = {chi:.6f}")
    print(f"    I(u) - (ln3-Hbar) = {Iu-(log(3)-Hbar):+.2e}")
    print(f"    chi - (ln3-Hbar)  = {chi-(log(3)-Hbar):+.6f}")
    print(f"    capacity-achieving input = {np.round(pim,5)}")

print()
print("=" * 78)
print("5. flavour relation spectrum vs mixing-matrix deficits")
print("=" * 78)
w = np.array([1.0, 0.4529, 0.0576]); rho_l = 1.2022
m = np.array([rho_l**1*sqrt(w[0]*w[1]), rho_l**2*sqrt(w[1]*w[2]), rho_l**0*sqrt(w[0]*w[2])])
p = m/m.sum(); H = -np.sum(p*np.log(p))
print(f"  relation spectrum p = {np.round(p,6)}, H_rel = {H:.6f}, ln3-H_rel = {log(3)-H:.6f}")
print(f"  paper: theta_rel = 0.184267 ; theta_L = 0.9588 ; chi_cl(CKM) = 0.9565 ; chi_cl(PMNS) = 0.1991")
