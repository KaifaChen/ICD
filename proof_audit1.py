# -*- coding: utf-8 -*-
r"""推导链证明级审计（第一批）：闭式链环的独立重推。"""
import numpy as np

print('=== 1) 四项链：4s g_i 恒等式与 g_i>=0（随机 v） ===')
def chain_parts(v, s=1.0):
    JS = s*(v*np.sinh(v) - np.cosh(v)*np.log(np.cosh(v)))
    H4 = 16*s*np.sinh(v/2)**2
    dS = 4*s*v*np.sinh(v)
    FH2 = 4*s*np.sinh(v)**2*np.cosh(v)
    return 4*JS, H4, dS, FH2
worst = [0,0,0]
for v in np.linspace(0.001, 2.5, 200):
    a,b,c,d = chain_parts(v)
    g1 = (b-a)/(4*1.0)   # 4H-4JS
    g2 = (c-b)/(4*1.0)   # dS-4H
    g3 = (d-c)/(4*1.0)   # ½FH-dS
    g1_ref = 4*np.sinh(v/2)**2 + np.cosh(v)*np.log(np.cosh(v)) - v*np.sinh(v)
    g2_ref = v*np.sinh(v) - 4*np.sinh(v/2)**2
    g3_ref = np.sinh(v)**2*np.cosh(v) - v*np.sinh(v)
    worst[0] = max(worst[0], abs(g1-g1_ref)); worst[1] = max(worst[1], abs(g2-g2_ref)); worst[2] = max(worst[2], abs(g3-g3_ref))
    assert b >= a-1e-12 and c >= b-1e-12 and d >= c-1e-12, v
print('  g1/g2/g3 恒等式最大偏差:', worst, '| 链方向 200 点全过 ✓')

print('\n=== 2) 三态单向环本征值（定理 4.6 的 (4.6b)） ===')
w = 1.0
Q = w*np.array([[-1,1,0],[0,-1,1],[1,0,-1]], float)
lam = np.linalg.eigvals(Q)
target = np.array([0, w*(-1.5+np.sqrt(3)/2*1j), w*(-1.5-np.sqrt(3)/2*1j)])
print('  数值本征值:', np.round(np.sort_complex(lam),6))
print('  公式(4.6b):', np.round(np.sort_complex(target),6))
print('  最大偏差:', np.max(np.abs(np.sort_complex(lam)-np.sort_complex(target))))

print('\n=== 3) 一般 m 环：λ_k = w(ω^k−1) ===')
for m in (3,5,7):
    W = np.zeros((m,m))
    for i in range(m): W[i,(i+1)%m] = 1.0
    Qm = W - np.diag(W.sum(axis=1))
    lam = np.sort_complex(np.linalg.eigvals(Qm))
    om = np.exp(2j*np.pi/m)
    target = np.sort_complex(np.array([1.0*(om**k - 1) for k in range(m)]))
    print(f'  m={m}: 偏差 {np.max(np.abs(lam-target)):.2e}')

print('\n=== 4) Hess = −Fisher（一维指数族） ===')
x = np.arange(3.0)
def Z(t): return np.exp(-t*x).sum()
def F(t): return -np.log(Z(t))
for th in (0.3, 0.7, 1.2):
    h = 1e-5
    hess = (F(th+h) - 2*F(th) + F(th-h))/h**2
    p = np.exp(-th*x)/Z(th)
    mean = p @ x
    fisher = p @ (x-mean)**2
    print(f'  θ={th}: Hess={hess:.8f}  −Fisher={-fisher:.8f}  偏差={abs(hess+fisher):.2e}')

print('\n=== 5) 细致平衡：φ = ln π + const ===')
rng = np.random.default_rng(2)
for _ in range(3):
    N = 5
    E = rng.random(N); pi = np.exp(-E); pi /= pi.sum()
    W = np.zeros((N,N))
    for i in range(N):
        for j in range(N):
            if i != j: W[i,j] = np.exp(-E[j])*rng.random() if False else (pi[j])*rng.random()*10
    # 构造满足 detailed balance 的转移：W_ij π_i = W_ji π_j
    T = rng.random((N,N)); T = T/T.sum(axis=1,keepdims=True)
    W = pi[:,None]*T
    # 检查 detailed balance 是否显式成立（用对称化）
    W = pi[:,None]*(T + T.T)/2
    lnf = np.log(W[0,1]/W[1,0]) - (np.log(pi[1])-np.log(pi[0]))
    print('  ln(W_01/W_10) − (lnπ_1−lnπ_0) =', lnf)

print('\n=== 6) 谱作用量系数（a2/a4 → EH/YM） ===')
from numpy import pi as PI
print('  EH: (1/(4π)^2)·(1/6) =', 1/(16*PI**2*6), ' 1/(96π²) =', 1/(96*PI**2))
print('  YM: (1/(4π)^2)·(1/12)·4 =', 4/(16*PI**2*12), ' 1/(48π²) =', 1/(48*PI**2))
print('  比值 (f2/f4)Λ² N_F/(2T_g)，N_F=96, T_g=6: 系数 =', 96/(2*6))
