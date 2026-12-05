# -*- coding: utf-8 -*-
r"""
攻两条有出路的：
 (1) Λ 符号：核矩改用 η-内积 => c0 可负 => Λ>0
 (2) F_μν：参数空间（模空间）+ 驱动打破 lumpability => F ≠ 0，且非阿贝尔
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)
ln2 = np.log(2)

print("=" * 92)
print("(1) Λ 符号：c0 用 η-内积 能否为负")
print("=" * 92)
dimW = 10
n = np.zeros(dimW); n[0] = 1.0
eta = np.eye(dimW) - 2*np.outer(n, n)
print("  η 本征值（前3）= ", np.linalg.eigvalsh(eta)[:3])
print()
print("  c0^(δ) = AᵀδA = |A|² ≥ 0（旧：PSD）")
print("  c0^(η) = AᵀηA = |A|² − 2(A·n)²（新：可负）")
print()
print("  %-28s %12s %12s %s" % ("A（单位化）", "c0^(δ)", "c0^(η)", "Λ 符号"))
for ang in (0, 15, 30, 44, 45, 46, 60, 90):
    th = np.deg2rad(ang)
    A = np.cos(th)*n.copy()
    A[1] = np.sin(th)
    c_d = A @ A
    c_e = A @ eta @ A
    sign = "Λ>0" if c_e < 0 else ("Λ=0" if abs(c_e) < 1e-14 else "Λ<0")
    print("  θ=%3d° (与 n 夹角)            %12.6f %12.6f  %s" % (ang, c_d, c_e, sign))
print()
print("  判据：|A·n| > |A|/√2（即与 n 夹角 <45°）=> c0^(η) < 0 => Λ > 0")
print("  物理：源 A 主要沿方向性 n（时间方向）=> Λ > 0（de Sitter）")
print()

# =================
print("=" * 92)
print("(2) F_μν：参数空间 QGT + 驱动破 lumpability")
print("=" * 92)

def build_chain(eps, phi):
    """5 态环，驱动 eps，相位 phi；eps=0 时精确 lumpable（对称）"""
    m = 5
    W = np.zeros((m, m))
    for i in range(m):
        j = (i+1) % m
        w = 0.1*(1 + eps*np.cos(phi + 2*np.pi*i/m))
        W[i, j] = w
        W[j, i] = 0.1*(1 - eps*np.cos(phi + 2*np.pi*i/m))
    Q = W - np.diag(W.sum(axis=1))
    return Q

def A_of(Q):
    """A = 1 - sqrt(JS/ln2)，逐边 JS"""
    m = len(Q)
    pi = None
    ev, evec = np.linalg.eig(Q.T)
    k = np.argmin(np.abs(ev))
    pi = np.real(evec[:, k]); pi = pi/np.abs(pi).sum()
    JS = 0.0
    for i in range(m):
        for j in range(i+1, m):
            a = pi[i]*Q[i, j]; b = pi[j]*Q[j, i]
            mg = (a+b)/2
            if mg > 1e-30:
                JS += 0.5*a*np.log(a/mg) + 0.5*b*np.log(b/mg)
    return 1 - np.sqrt(max(0, JS)/ln2), pi

def qgt(eps, phi, d=1e-4):
    """参数空间矩阵 QGT（对 eps, phi 两参数）"""
    Q0 = build_chain(eps, phi)
    # 慢模（|λ| 最小非零）
    ev, U = np.linalg.eig(Q0)
    idx = np.argsort(np.abs(ev))
    # 取前 2 个慢模作为 fiber
    kk = 2
    u = U[:, idx[:kk]]
    u, _ = np.linalg.qr(u)
    P = u @ u.conj().T
    def dQ(dp):
        if dp == 0:   Qp, Qm = build_chain(eps+d, phi), build_chain(eps-d, phi)
        else:         Qp, Qm = build_chain(eps, phi+d), build_chain(eps, phi-d)
        return (Qp - Qm)/(2*d)
    du = []
    for dp in (0, 1):
        # 慢模对参数的导数（用投影后的基的有限差分）
        if dp == 0: Qp, Qm = build_chain(eps+d, phi), build_chain(eps-d, phi)
        else:       Qp, Qm = build_chain(eps, phi+d), build_chain(eps, phi-d)
        _, Up = np.linalg.eig(Qp); _, Um = np.linalg.eig(Qm)
        # 用 (1-P) 投影差
        du.append(dQ(dp))
    # Q_μν = Tr(du_μ† (1-P) du_ν) / 归一
    Qgt = np.zeros((2, 2), complex)
    for a in range(2):
        for b in range(2):
            Qgt[a, b] = np.trace(du[a].conj().T @ (np.eye(len(Q0)) - P) @ du[b])
    return Qgt

print("  %8s %12s %14s %14s" % ("eps", "A", "|F|", "|F|/(1-A)²"))
for eps in (0.0, 0.05, 0.1, 0.2, 0.4):
    Qg = qgt(eps, 0.0)
    F = -2*Qg.imag
    A, _ = A_of(build_chain(eps, 0.0))
    normF = np.linalg.norm(F)
    denom = (1-A)**2 if (1-A) > 1e-12 else np.nan
    print("  %8.2f %12.8f %14.4e %14.4e" % (eps, A, normF, normF/denom if denom==denom else np.nan))
print()
print("  判据：eps=0 => F=0（精确 lumpable）；eps>0 => F≠0；F 随 eps 增长")
print("        且 |F|/(1-A)² 若近似常数 => F ∝ (1-A)²（与语料 (1-A)² 响应一致）")
print()
print("[DONE]")
