# -*- coding: utf-8 -*-
r"""测试 2 最终修正：生成元 Q = W - diag(rowsum)，π 取 Q^T 的零空间。"""
import numpy as np
rng = np.random.default_rng(7)

def stationary_Q(W):
    N = W.shape[0]
    Q = W - np.diag(W.sum(axis=1))
    # πQ = 0 ⇔ Q^T π^T = 0，取零空间
    u, s, vt = np.linalg.svd(Q.T)
    pi = vt[-1, :]
    pi = np.abs(pi) / np.abs(pi).sum()
    return pi, Q

def check(W):
    N = W.shape[0]
    pi, Q = stationary_Q(W)
    assert np.max(np.abs(pi @ Q)) < 1e-12, 'π 不是平稳分布'
    ep = 0.0
    for i in range(N):
        for j in range(N):
            if i != j and W[i, j] > 0 and W[j, i] > 0:
                ep += pi[i]*W[i, j]*np.log(pi[i]*W[i, j]/(pi[j]*W[j, i]))
    edges = [(i, j) for i in range(N) for j in range(i+1, N) if W[i, j] > 0 and W[j, i] > 0]
    f = np.array([np.log(W[i, j]/W[j, i]) for (i, j) in edges])
    Jv = np.array([pi[i]*W[i, j] - pi[j]*W[j, i] for (i, j) in edges])
    s1 = float(Jv @ f)
    A = np.zeros((len(edges), N))
    for r, (i, j) in enumerate(edges):
        A[r, j] += 1; A[r, i] -= 1
    phi, *_ = np.linalg.lstsq(A, f, rcond=None)
    fh = f - A @ phi
    s2 = float(Jv @ fh)
    return ep, s1, s2

dev1 = []; dev2 = []
for t in range(140):
    N = rng.integers(4, 8)
    W = rng.random((N, N))*2 + 0.05
    np.fill_diagonal(W, 0)
    ep, s1, s2 = check(W)
    dev1.append(abs(ep-s1)); dev2.append(abs(ep-s2))
print('ΔS vs ΣJf   最大偏差:', '%.3e' % max(dev1))
print('ΔS vs ΣJf_h 最大偏差:', '%.3e' % max(dev2))
print('判定:', 'PASS' if max(dev1+dev2) < 1e-10 else 'FAIL')
