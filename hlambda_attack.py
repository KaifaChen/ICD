# -*- coding: utf-8 -*-
r"""H-Λ′ 攻击执行（方向 2 与方向 1/K2）：
   (a) 第三容器检验：固定驱动 θ，检查 RMS(θ) 是否与容器尺寸无关（有限尺寸涨落）；
   (b) 单参数全局 θ 检验：GUT 与 EW 两能标所需的 r=RMS 是否一致；
   (c) K2：c 加倍（D→2D）是否被能标排除。
"""
import numpy as np

def torus_chain(Lx, Ly, theta, rng, Eamp=0.5):
    """2D torus，双向驱动 θ；能量调制 E_i = Eamp*cos(phase + 2π k/N)。"""
    N = Lx * Ly
    k = np.arange(N)
    E = Eamp * np.cos(2*np.pi*k/N + 0.0)
    W = np.zeros((N, N))
    for i in range(N):
        x, y = i % Lx, i // Lx
        for (dx, dy) in ((1,0),(0,1)):
            j = ((x+dx) % Lx) + Lx*((y+dy) % Ly)
            # 正向：i->j；反向：j->i
            W[i, j] += np.exp(-(E[j]-E[i])/2 + theta/2)
            W[j, i] += np.exp(-(E[i]-E[j])/2 - theta/2)
    # 行随机归一
    for i in range(N):
        s = W[i].sum()
        W[i] /= s
    return W, E

def stationary(W):
    N = len(W)
    A = np.zeros((N+1, N))
    A[:N, :] = W.T - np.eye(N)
    A[N, :] = 1.0
    b = np.zeros(N+1); b[N] = 1.0
    pi = np.linalg.lstsq(A, b, rcond=None)[0]
    return pi

def rms_of(W, pi):
    N = len(W)
    ds = []
    for i in range(N):
        for j in range(N):
            if i < j:
                a = pi[i]*W[i, j]; b = pi[j]*W[j, i]
                if a > 0 and b > 0:
                    chi = abs(a-b)/(a+b)
                    ds.append(np.arcsin(chi))
    ds = np.array(ds)
    return np.sqrt(np.mean(ds**2)), ds

theta = 3.0
print('='*70)
print(f'(a) 第三容器检验：固定 θ={theta}，不同尺寸的 2D torus')
print('='*70)
rng = np.random.default_rng(0)
print(f"{'Lx×Ly':>8} {'N':>5} {'E边':>5} {'RMS':>10} {'RMS/√2':>10} {'std':>8}")
base = None
for (Lx, Ly) in [(4,4),(6,6),(8,8),(12,12),(16,16),(24,24)]:
    W, E = torus_chain(Lx, Ly, theta, rng)
    pi = stationary(W)
    rms, ds = rms_of(W, pi)
    if base is None: base = rms
    print(f"{Lx}×{Ly:>4} {Lx*Ly:>5} {2*Lx*Ly:>5} {rms:10.6f} {rms/np.sqrt(2):10.6f} {ds.std():8.2e}")

print()
print('='*70)
print('(b) 单参数全局 θ 检验：两能标所需的 r=RMS')
print('='*70)
Mp = 1.22e19
scales = [('GUT', 8.64e15, 80), ('EW', 253.81, 2304), ('EW饱和', 179.37, 2304)]
for name, mu, E in scales:
    D = np.log(Mp/mu)
    r = D/np.sqrt(E)
    # 反解 θ：r = arcsin(tanh(θ/2)) / √2? 用数值 r(θ) 插值
    ths = np.linspace(1.0, 4.0, 3001)
    rs = np.array([np.arcsin(np.tanh(t/2))/np.sqrt(2) for t in ths])
    th = np.interp(r, rs, ths)
    print(f'  {name:6s}: μ={mu:.3e}, E={E}, D={D:.4f}, r=D/√E={r:.6f}, ⇒ θ={th:.4f}')

print()
print('='*70)
print('(c) K2：c 加倍是否被能标排除')
print('='*70)
for name, mu, E in [('GUT', 8.64e15, 80), ('EW', 253.81, 2304)]:
    D = np.log(Mp/mu)
    mu2 = Mp*np.exp(-2*D)
    print(f'  {name}: D={D:.4f} → 2D={2*D:.4f} → μ(2D)={mu2:.3e} GeV（偏离 {np.log10(mu2/mu):+.2f} 个量级）')
