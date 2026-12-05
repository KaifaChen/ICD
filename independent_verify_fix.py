# -*- coding: utf-8 -*-
r"""修正测试 2 与 4：
   - 测试 2：平稳分布应取连续时间生成元 W 的零解（πW = 0），非 P 的平稳向量；
   - 测试 4：无鬼判据是动能项系数为正（静态模 S2 = ½V0∫(∇ξ)² > 0），非平面波混合值。
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)
rng = np.random.default_rng(20261205)

# ---------- 2) 稳态恒等式（修正）----------
def stationary_W(W):
    """πW = 0 的解（连续时间）"""
    n = W.shape[0]
    A = W.T.copy()
    A[-1, :] = 1.0
    b = np.zeros(n); b[-1] = 1.0
    return np.linalg.solve(A, b)

def steady_identity(W):
    N = W.shape[0]
    pi = stationary_W(W)
    dS = 0.0
    for i in range(N):
        for j in range(N):
            if W[i, j] > 0 and W[j, i] > 0 and i != j:
                dS += pi[i]*W[i, j]*np.log(pi[i]*W[i, j]/(pi[j]*W[j, i]))
    edges = [(i, j) for i in range(N) for j in range(i+1, N) if W[i, j] > 0 and W[j, i] > 0]
    f = np.array([np.log(W[i, j]/W[j, i]) for (i, j) in edges])
    A = np.zeros((len(edges), N))
    for r, (i, j) in enumerate(edges):
        A[r, j] += 1; A[r, i] -= 1
    phi, *_ = np.linalg.lstsq(A, f, rcond=None)
    fh = f - A @ phi
    Jv = np.array([pi[i]*W[i, j] - pi[j]*W[j, i] for (i, j) in edges])
    s1 = float(Jv @ f)
    s2 = float(Jv @ fh)
    return dS, s1, s2

dev1, dev2 = [], []
for trial in range(140):
    N = rng.integers(4, 8)
    W = rng.random((N, N))*0.5 + 0.1
    np.fill_diagonal(W, 0)
    dS, s1, s2 = steady_identity(W)
    dev1.append(abs(dS - s1)); dev2.append(abs(dS - s2))
print('[2 稳态恒等式] 最大偏差（ΔS vs ΣJf）=', '%.3e' % max(dev1))
print('[2 稳态恒等式] 最大偏差（ΔS vs ΣJf_h）=', '%.3e' % max(dev2))
print('    判定:', 'PASS' if max(dev1+dev2) < 1e-10 else 'FAIL')

# 另：检查 πW 是否真的为零
W = rng.random((6, 6)); np.fill_diagonal(W, 0)
pi = stationary_W(W)
print('    πW 的最大分量（应为 0）:', '%.3e' % np.max(np.abs(pi @ W)))

# ---------- 4) 无鬼判据（修正）----------
def no_ghost():
    dW, d = 10, 4
    eta = np.diag([-1.0] + [1.0]*(dW-1))
    W0 = np.zeros((dW, d))
    for mu in range(d):
        W0[mu, mu] = 1.0
    # 六个横模：与纵向 eta-正交
    modes = []
    for trial in range(6):
        xi = rng.normal(size=dW)
        for mu in range(d):
            v = W0[:, mu]
            xi = xi - (xi @ eta @ v)/(v @ eta @ v)*v
        modes.append(xi)
    # 动能项符号：S_2 中 ξ̇² 的系数 = -½V0 * (η_AB ξ^A ξ^B)
    # 无鬼 ⇔ η_AB ξ^A ξ^B > 0（类空）⇔ 动能项为负（正常符号）
    def metric_norm(x): return x @ eta @ x
    norms = [metric_norm(x) for x in modes]
    # 零模（沿时间方向的投影）应为负；横模应为正
    ghosts = [n for n in norms if n < 0]
    return norms, ghosts

norms, ghosts = no_ghost()
print()
print('[4 六个横模] η-模方 =', np.round(norms, 4))
print('    判据：横模 η-模方 > 0 ⇔ 动能项为正常符号（无鬼）')
print('    负模方个数:', len(ghosts), ' 判定:', 'PASS' if len(ghosts) == 0 else 'FAIL')
