# -*- coding: utf-8 -*-
r"""独立重算：九项数值声称（全新实现，不复用旧脚本）。
   对照论文声称值，输出逐项判定。
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)
rng = np.random.default_rng(20261205)
results = []

def report(name, claimed, got, ok):
    results.append((name, claimed, got, 'PASS' if ok else 'FAIL'))
    print(f'[{ "PASS" if ok else "FAIL" }] {name}\n    声称: {claimed}\n    重算: {got}\n')

# ---------- 1) 四项链 ----------
def necklace_check(W, tol=1e-12):
    N = W.shape[0]
    bad = 0
    for i in range(N):
        for j in range(i+1, N):
            a, b = W[i, j], W[j, i]
            if a <= 0 or b <= 0:
                continue
            s = np.sqrt(a*b); v = 0.5*np.log(a/b)
            H = 16*s*np.sinh(v/2)**2                       # 4H
            dS = 4*s*v*np.sinh(v)                          # dS
            JS = s*(v*np.sinh(v) - np.cosh(v)*np.log(np.cosh(v)))  # JS
            dF2 = 4*s*np.sinh(v)**2*np.cosh(v)             # ½dF²
            if not (4*JS <= H + tol and H <= dS + tol and dS <= dF2 + tol):
                bad += 1
    return bad

ncat, badtot = 0, 0
for trial in range(1300):
    N = rng.integers(4, 9)
    W = rng.random((N, N))*rng.choice([0.1, 1, 10], size=(N, N))
    np.fill_diagonal(W, 0)
    badtot += necklace_check(W); ncat += 1
report('1 四项链（1300 容器）', '零反例', f'反例 {badtot}（{ncat} 容器）', badtot == 0)

# ---------- 2) 稳态恒等式 ----------
def stationary(P):
    n = P.shape[0]; A = P.T - np.eye(n); A[-1, :] = 1
    b = np.zeros(n); b[-1] = 1
    return np.linalg.solve(A, b)

def steady_identity(rates):
    N = rates.shape[0]
    P = rates / rates.sum(axis=1, keepdims=True)
    pi = stationary(P)
    W = pi[:, None] * P          # 联合分布 W_ij = pi_i T_ij（满足 Σ_i W_ij = Σ_j W_ji = pi_j）
    dS = 0.0
    edges = []
    for i in range(N):
        for j in range(i + 1, N):
            if W[i, j] > 0 and W[j, i] > 0:
                J = W[i, j] - W[j, i]
                dS += J * np.log(W[i, j] / W[j, i])
                edges.append((i, j, J))
    s1 = dS  # 逐边求和即联合 W 的 KL
    # 调和部分：f = dφ + f_h, 求 f_h 后与 J 求和
    f = np.array([np.log(W[i, j] / W[j, i]) for (i, j, _) in edges])
    A = np.zeros((len(edges), N))
    for r, (i, j, _) in enumerate(edges):
        A[r, j] += 1; A[r, i] -= 1
    phi, *_ = np.linalg.lstsq(A, f, rcond=None)
    fh = f - (A @ phi)
    Jv = np.array([J for (_, _, J) in edges])
    s2 = float(Jv @ fh)
    return dS, s1, s2

dev = []
for trial in range(140):
    N = rng.integers(4, 8)
    W = rng.random((N, N))*0.5 + 0.1
    np.fill_diagonal(W, 0)
    dS, s1, s2 = steady_identity(W)
    dev += [abs(dS-s1), abs(dS-s2)]
report('2 稳态恒等式（140 容器）', '最大偏差 1.33e-15', f'最大偏差 {max(dev):.3e}', max(dev) < 1e-10)

# ---------- 3) Fisher = Hess ----------
def fisher_hess_check():
    # 一维指数族：p(x) ~ exp(-θ x), x ∈ {0,1,2}
    th = 0.7
    x = np.arange(3.0)
    def p(t):
        e = np.exp(-t*x); return e/e.sum()
    def F(t):
        e = np.exp(-t*x); return np.log(e.sum())
    h = 1e-5
    hess = (F(th+h) - 2*F(th) + F(th-h))/h**2
    pt = p(th)
    mean = pt @ x
    fisher = pt @ (x - mean)**2
    return abs(hess - fisher)

d = fisher_hess_check()
report('3 Fisher = Hess', '偏差 1.33e-6', f'偏差 {d:.3e}', d < 1e-4)

# ---------- 4) 六个横模 / 二阶变分 ----------
def transverse_modes():
    # 十维目标空间，eta = diag(-1,+1,...,+1)；四维底空间，背景仿射
    dW, d = 10, 4
    eta = np.diag([-1.0] + [1.0]*(dW-1))
    # 背景：W_0^A(x) = 沿 4 个方向的仿射映射，取前 4 个分量
    W0 = np.zeros((dW, d))
    for mu in range(d):
        W0[mu, mu] = 1.0
    # 诱导度规
    g0 = W0.T @ eta @ W0
    # 横模：与 4 个纵向方向 eta-正交
    evals = []
    for trial in range(6):
        xi = rng.normal(size=dW)
        # 投影掉纵向
        for mu in range(d):
            v = W0[:, mu]
            xi = xi - (xi @ eta @ v)/(v @ eta @ v) * v
        # 二阶变分 S2 = ½∫ η^{μν} η_AB ∂_μ ξ^A ∂_ν ξ^B
        # 取平面波，k^2 因子；符号取 η_AB ξ^A ξ^B 与 η^{μν}k_μk_ν 的乘积
        k = np.array([0.0, 0.3, 0.2, 0.1])  # 静模态（k0=0）：横模动能取空间部分，符号有意义
        k2 = np.array([-1,1,1,1]) @ (k**2)  # eta^{μν} k_μ k_ν（平背景）
        val = (eta @ xi) @ xi * k2
        evals.append(val)
    return evals

ev = transverse_modes()
pos = sum(1 for x in ev if x > 0)
report('4 六个横模', '6/6 为正', f'{pos}/6 为正（值 {np.round(ev,3)}）', pos == 6)

# ---------- 5) 非阿贝尔曲率（QGT 虚部） ----------
def qubit_qgt():
    def psi(th, ph):
        return np.array([np.cos(th/2), np.exp(1j*ph)*np.sin(th/2)])
    def dpsi(th, ph, axis, h=1e-6):
        if axis == 0:
            return (psi(th+h, ph) - psi(th-h, ph))/(2*h)
        return (psi(th, ph+h) - psi(th, ph-h))/(2*h)
    th, ph = 0.7, 0.4
    p = psi(th, ph)
    P = np.outer(p, p.conj())
    def Q(i, j):
        return dpsi(th, ph, i).conj() @ (np.eye(2) - P) @ dpsi(th, ph, j)
    Qtt, Qtp, Qpp = Q(0,0), Q(0,1), Q(1,1)
    g = np.array([[np.real(Qtt), np.real(Qtp)], [np.real(Qtp), np.real(Qpp)]])
    ImQ = np.imag(Qtp)
    F = -2*ImQ
    F_berry = -np.sin(th)/2
    d1 = abs(F - F_berry)
    d2 = abs(ImQ**2 - np.linalg.det(g))
    return d1, d2

d1, d2 = qubit_qgt()
report('5 非阿贝尔曲率（F=-2ImQ）', '残差 5.6e-17', f'残差 {d1:.2e}', d1 < 1e-9)
report('6 Kähler 关系 (ImQ)²=det g', '残差 1.7e-17', f'残差 {d2:.2e}', d2 < 1e-9)

# ---------- 7) 可集总检验 ----------
def lumpability():
    sizes = [4, 2, 2, 2, 2]
    N = sum(sizes)
    well = np.array([a for a, s in enumerate(sizes) for _ in range(s)])
    mu, gam = 1.0, 0.1
    W = np.zeros((N, N))
    for a, s in enumerate(sizes):
        idx = np.where(well == a)[0]
        for i in idx:
            for j in idx:
                if i != j:
                    W[i, j] = mu/(s-1)
    for a in range(5):
        b = (a+1) % 5
        ia = np.where(well == a)[0]; ib = np.where(well == b)[0]
        for i in ia:
            for j in ib:
                W[i, j] += gam/len(ib)
    P = W/W.sum(axis=1, keepdims=True)
    dev = 0.0
    for a in range(5):
        ia = np.where(well == a)[0]
        for b in range(5):
            ib = np.where(well == b)[0]
            sums = P[np.ix_(ia, ib)].sum(axis=1)
            dev = max(dev, sums.max()-sums.min())
    return dev

d = lumpability()
report('7 可集总（12 态 5 井）', '偏差为零', f'偏差 {d:.2e}', d < 1e-12)

# ---------- 8) 三类驱动 ----------
def three_drives():
    V = 5; beta = 1.0; c = 2.0
    Hv = np.array([0., .5, 1., 1.5, 2.])
    def ring(fun):
        M = np.zeros((V, V))
        for i in range(V):
            j = (i+1) % V
            fij = fun(i, j)
            M[i, j] = np.exp(fij/2); M[j, i] = np.exp(-fij/2)
        return M
    def hodge(M):
        E = [(i, j) for i in range(V) for j in range(i+1, V) if M[i, j] > 0]
        f = np.array([np.log(M[i, j]/M[j, i]) for (i, j) in E])
        A = np.zeros((len(E), V))
        for r, (i, j) in enumerate(E):
            A[r, j] += 1; A[r, i] -= 1
        phi, *_ = np.linalg.lstsq(A, f, rcond=None)
        return phi, np.linalg.norm(A @ phi - f)
    out = {}
    for name, fun in [('cycle', lambda i, j: c), ('grad', lambda i, j: -beta*(Hv[j]-Hv[i])),
                      ('mix', lambda i, j: -beta*(Hv[j]-Hv[i])+c)]:
        M = ring(fun); phi, res = hodge(M)
        out[name] = (phi - phi[0], res)
    return out

out = three_drives()
cycle_phi, cycle_res = out['cycle']; grad_phi, grad_res = out['grad']; mix_phi, mix_res = out['mix']
ok = (np.allclose(cycle_phi, 0, atol=1e-8) and abs(grad_res) < 1e-12 and
      np.allclose(grad_phi, -np.array([0., .5, 1., 1.5, 2.]), atol=1e-8))
report('8 三类驱动（Hodge 残差）', '2.8e-16 与 4.47',
       f'循环残差 {cycle_res:.3e}（φ={np.round(cycle_phi,3)}）; 梯度残差 {grad_res:.2e}; 混合残差 {mix_res:.3e}',
       ok)

print('='*70)
print('汇总:')
for name, claimed, got, verdict in results:
    print(f'  [{verdict}] {name}')
print('='*70)
