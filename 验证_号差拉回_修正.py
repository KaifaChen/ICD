# -*- coding: utf-8 -*-
r"""
修正版：方阵情形 dW=d（物理：m-1=4=d）+ 广义本征值查号差
"""
import numpy as np
rng = np.random.default_rng(11)

def rand_spd(n):
    M = rng.normal(size=(n, n)); return M @ M.T + n*np.eye(n)

def check(d=4, ntest=300):
    maxdev = 0.0; maxsig = 0.0; worst = None
    for _ in range(ntest):
        h = rand_spd(d); E = rng.normal(size=(d, d))
        if abs(np.linalg.det(E)) < 1e-3: continue
        g = E.T @ h @ E
        A = rng.normal(size=d); u = A @ E
        ginv = np.linalg.inv(g)
        gt = g - 2*np.outer(u,u)/(u @ ginv @ u)
        ht = h - 2*np.outer(A,A)/(A @ np.linalg.inv(h) @ A)
        dev = np.linalg.norm(gt - E.T @ ht @ E)/np.linalg.norm(gt)
        maxdev = max(maxdev, dev)
        # 号差：广义本征值 ht v = lam h v
        import numpy.linalg as la
        # 用 h^{-1/2} ht h^{-1/2} 的对称化
        ev_h, Vh = la.eigh(h); hh = Vh @ np.diag(ev_h**0.5) @ Vh.T
        hih = Vh @ np.diag(ev_h**-0.5) @ Vh.T
        M = hih @ ht @ hih
        ev = np.sort(la.eigvalsh(M))
        sigdev = np.max(np.abs(ev - np.r_[-1.0, np.ones(d-1)]))
        if sigdev > maxsig: maxsig = sigdev; worst = ev
    return maxdev, maxsig, worst

print("=" * 88)
print("修正版：方阵 dW=d（物理 m-1=4=d）")
print("=" * 88)
for d in (2,3,4,5):
    dev, sig, worst = check(d)
    print("  d=%d : ||gt - E^T ht E||/||gt|| = %.2e ;  号差谱偏差 = %.2e" % (d, dev, sig))
    if worst is not None and d==4:
        print("          d=4 号差谱 =", np.round(worst, 8))
print()
print("判据：dev ~1e-13 => 翻转后仍是拉回；号差谱 = (-1,1,1,1)")
print()
print("物理情形：m=5 => W-空间维 m-1=4 = d(时空) => 方阵 => 命题成立")
print("[DONE]")
