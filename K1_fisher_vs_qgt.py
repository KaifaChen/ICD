# -*- coding: utf-8 -*-
r"""K1（1 天级判定）：现实检验种子 B 的可证伪形式。
   在驱环上算两个 2x2 矩阵：
     g_Fisher: NESS pi(eps,phi) 的 Fisher 信息（真实概率族）；
     Re Q    : 慢模本征向量的 QGT 实部（复本征向量族）。
   检验：Re Q ∝ g_Fisher？（允许共形因子）"""
import numpy as np

# ---------- 模型：5 态环，参数 (eps, phi) ----------
N = 5
def generator(eps, phi, A=1.0):
    """W_ij = exp(-(E_j-E_i)/2 + eps/2 * dir)；dir 沿环方向。"""
    E = A*np.cos(2*np.pi*np.arange(N)/N + phi)
    W = np.zeros((N,N))
    for i in range(N):
        j = (i+1) % N
        W[i,j] += np.exp(-(E[j]-E[i])/2 + eps/2)
        W[j,i] += np.exp(-(E[i]-E[j])/2 - eps/2)
    Q = W - np.diag(W.sum(axis=1))
    return Q

def nss(Q):
    """pi Q = 0，归一化。"""
    N = len(Q)
    A = np.zeros((N+1,N)); A[:N,:] = Q.T; A[N,:] = 1.0
    b = np.zeros(N+1); b[N] = 1.0
    pi = np.linalg.lstsq(A, b, rcond=None)[0]
    return pi

def fisher_2x2(eps0, phi0, h=1e-4):
    """pi(eps,phi) 的 Fisher 信息 2x2。"""
    def pi_of(e,p):
        return nss(generator(e,p))
    def dln(e,p):
        pm = pi_of(e-h,p); pp = pi_of(e+h,p)
        return (np.log(pp)-np.log(pm))/(2*h)
    def dln_phi(e,p):
        pm = pi_of(e,p-h); pp = pi_of(e,p+h)
        return (np.log(pp)-np.log(pm))/(2*h)
    pi = pi_of(eps0,phi0)
    a = dln(eps0,phi0); b = dln_phi(eps0,phi0)
    g = np.array([[np.sum(pi*a*a), np.sum(pi*a*b)],
                  [np.sum(pi*a*b), np.sum(pi*b*b)]])
    return g

def slow_eigvec(eps0, phi0):
    """慢模右本征向量（|lambda| 最小的非零本征值）。"""
    Q = generator(eps0,phi0)
    ev, evec = np.linalg.eig(Q)
    idx = np.argsort(np.abs(ev))
    # idx[0] 是零模；取 idx[1]
    k = idx[1]
    v = evec[:,k]
    return v/np.linalg.norm(v), ev[k]

def qgt_real(eps0, phi0, h=1e-4, variants=('right','biorth')):
    """慢模本征向量的 QGT 实部（2x2）。"""
    def vec(e,p):
        v, lam = slow_eigvec(e,p)
        # 相位规范固定: 第一个非零分量为正实数
        k = np.argmax(np.abs(v))
        v = v*np.exp(-1j*np.angle(v[k]))
        return v
    v0 = vec(eps0,phi0)
    def dvec(e,p,axis):
        vm = vec(e-h,p) if axis==0 else vec(e,p-h)
        vp = vec(e+h,p) if axis==0 else vec(e,p+h)
        return (vp-vm)/(2*h)
    dv_e = dvec(eps0,phi0,0); dv_p = dvec(eps0,phi0,1)
    P = np.outer(v0, np.conj(v0))
    M = np.eye(N) - P
    # Q_ab = <dv_a| M |dv_b>
    Q = np.array([[np.conj(dv_e)@M@dv_e, np.conj(dv_e)@M@dv_p],
                  [np.conj(dv_p)@M@dv_e, np.conj(dv_p)@M@dv_p]])
    return Q

print('='*70)
print('K1：驱环上的 2x2 比较')
print('='*70)
for (e0,p0) in [(1.0,0.0),(1.0,0.6),(0.6,1.2)]:
    print(f'\n点 (eps,phi) = ({e0},{p0}):')
    g = fisher_2x2(e0,p0)
    Q = qgt_real(e0,p0)
    print('  g_Fisher =', np.round(g,4).tolist())
    print('  Re Q     =', np.round(Q.real,4).tolist())
    print('  Im Q     =', np.round(Q.imag,4).tolist())
    # 共形比较: g vs Re Q
    gs, Qs = g, Q.real
    # 检查 2x2 的两个不变量: 行列式比与迹比
    print(f'  det(g)={np.linalg.det(gs):.4e}, det(ReQ)={np.linalg.det(Qs):.4e}')
    print(f'  tr(g)={np.trace(gs):.4e}, tr(ReQ)={np.trace(Qs):.4e}')
    # 共形性: Qs = c*gs?
    if abs(np.linalg.det(gs)) > 1e-14:
        c = np.sqrt(abs(np.linalg.det(Qs)/np.linalg.det(gs)))
        print(f'  共形因子 c≈{c:.4e}; |ReQ − c·g|max = {np.abs(Qs - c*gs).max():.4e}')
    print(f'  ReQ 是否对称: {np.allclose(Qs, Qs.T, atol=1e-8)}')
