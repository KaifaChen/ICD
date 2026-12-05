# -*- coding: utf-8 -*-
r"""K1 补充：双正交（biorthogonal）QGT 的 Re 部分，与 Fisher 比较。"""
import numpy as np

N = 5
def generator(eps, phi, A=1.0):
    E = A*np.cos(2*np.pi*np.arange(N)/N + phi)
    W = np.zeros((N,N))
    for i in range(N):
        j = (i+1) % N
        W[i,j] += np.exp(-(E[j]-E[i])/2 + eps/2)
        W[j,i] += np.exp(-(E[i]-E[j])/2 - eps/2)
    return W - np.diag(W.sum(axis=1))

def nss(Q):
    N = len(Q)
    A = np.zeros((N+1,N)); A[:N,:] = Q.T; A[N,:] = 1.0
    b = np.zeros(N+1); b[N] = 1.0
    return np.linalg.lstsq(A, b, rcond=None)[0]

def fisher(eps0, phi0, h=1e-4):
    def pi_(e,p): return nss(generator(e,p))
    pi = pi_(eps0,phi0)
    def dl(e,p,a):
        if a==0: pm, pp = pi_(e-h,p), pi_(e+h,p)
        else: pm, pp = pi_(e,p-h), pi_(e,p+h)
        return (np.log(pp)-np.log(pm))/(2*h)
    a = dl(eps0,phi0,0); b = dl(eps0,phi0,1)
    return np.array([[np.sum(pi*a*a), np.sum(pi*a*b)],[np.sum(pi*a*b), np.sum(pi*b*b)]])

def eigpair(eps, phi):
    Q = generator(eps,phi)
    ev, R = np.linalg.eig(Q)
    evL, L = np.linalg.eig(Q.T)
    idx = np.argsort(np.abs(ev))
    k = idx[1]
    v = R[:,k]; w = L[:,k]
    # 双正交归一: <w|v> = 1
    v = v/np.vdot(w,v)
    return v, w, ev[k]

def qgt_biorth(eps0, phi0, h=1e-4):
    v0,w0,_ = eigpair(eps0,phi0)
    # 规范固定: 第一分量为正实
    k0 = np.argmax(np.abs(v0)); ph = np.angle(v0[k0]); v0 = v0*np.exp(-1j*ph); w0 = w0*np.exp(-1j*ph)
    def dvec(e,p,a):
        vm,_,_ = eigpair(e-h if a==0 else e, p if a==0 else p-h)
        vp,_,_ = eigpair(e+h if a==0 else e, p if a==0 else p+h)
        # 相位固定（对每次）
        for v in (vm,vp):
            kk = np.argmax(np.abs(v)); v *= np.exp(-1j*np.angle(v[kk]))
        return (vp-vm)/(2*h)
    dv_e = dvec(eps0,phi0,0); dv_p = dvec(eps0,phi0,1)
    P = np.outer(v0, np.conj(w0))
    M = np.eye(N) - P
    Q = np.array([[np.conj(dv_e)@M@dv_e, np.conj(dv_e)@M@dv_p],
                  [np.conj(dv_p)@M@dv_e, np.conj(dv_p)@M@dv_p]])
    return Q

print('='*70)
print('K1 补充：双正交 QGT vs Fisher')
print('='*70)
for (e0,p0) in [(1.0,0.0),(0.6,1.2)]:
    g = fisher(e0,p0); Q = qgt_biorth(e0,p0)
    print(f'\n(eps,phi)=({e0},{p0}):')
    print('  g_Fisher =', np.round(g,4).tolist())
    print('  Re Q     =', np.round(Q.real,4).tolist())
    print('  Im Q     =', np.round(Q.imag,4).tolist())
    # 共形检验
    c = np.trace(Q.real)/np.trace(g) if abs(np.trace(g))>1e-14 else 0
    print(f'  迹比 c={c:.4e}; |ReQ − c·g|max = {np.abs(Q.real - c*g).max():.4e}')
    print(f'  |g|max={np.abs(g).max():.4e}; |ReQ|max={np.abs(Q.real).max():.4e}')
    # 两个对角元比值
    print(f'  对角比: ReQ00/g00={Q.real[0,0]/g[0,0]:.4f}, ReQ11/g11={Q.real[1,1]/g[1,1]:.4f}, 交叉比={Q.real[0,1]/g[0,1]:.4f}')
