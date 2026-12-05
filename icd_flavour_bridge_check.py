# -*- coding: utf-8 -*-
"""ICD x 味结构 对接数值核对（一次性审计脚本，不改动任何论文文件）

核对项：
 1. chi^2=2.85, dof=8 的正确 p 值（对照味结构论文 §4.1 的 p≈0.27）
 2. 由锁定参数 (rho, w, r) 复原幅值谱 -> H, theta_rel = ln3 - H
 3. Delta S^dir = D_KL(p||u) 与 1/2 d_F^2(p,u)（Fisher-Rao）的数值差
    —— "1 nat = 1 rad" 的几何读数与三阶残差
 4. Delta S^EP（ICD 定义：D_KL(W||W^T)）与 ln3 - H 是否同一泛函
    —— 对称 T（细致平衡）反例：DeltaS^EP=0 而 ln3-H>0
 5. 锚定 A 的下限 1 - sqrt(ln2)/ln2
 6. 有效代数 e^H
"""
import numpy as np
from math import log, sqrt, acos

np.set_printoptions(precision=10, suppress=False)

print("=" * 72)
print("1. chi^2 p-value check")
print("=" * 72)
from math import erf, exp
# chi2 survival for even dof = 8: Q(x) = exp(-x/2) * sum_{k=0}^{3} (x/2)^k / k!
def chi2_sf(x, dof=8):
    assert dof % 2 == 0
    m = dof // 2
    t = x / 2.0
    s = sum(t**k / np.math.factorial(k) if hasattr(np, 'math') else t**k / __import__('math').factorial(k) for k in range(m))
    return exp(-t) * s

x = 2.85
print(f"chi2 = {x}, dof = 8")
print(f"  P(chi2 >= {x})        = {chi2_sf(x):.6f}   <- 正确 p 值")
print(f"  exp(-chi2/2)          = {exp(-x/2):.6f}   <- 论文 p≈0.27 附近的来源之一")
print(f"  chi2 = 2.74 -> p = {chi2_sf(2.74):.6f}")
print(f"  chi2 = 2.83 -> p = {chi2_sf(2.83):.6f}")

print()
print("=" * 72)
print("2. amplitude spectrum reproduction")
print("=" * 72)
rho = 1.2022
w = np.array([1.0, 0.4529, 0.0576])
r = (1, 2, 0)   # r12, r23, r13
m = np.array([rho**r[0] * sqrt(w[0] * w[1]),
              rho**r[1] * sqrt(w[1] * w[2]),
              rho**r[2] * sqrt(w[0] * w[2])])
p = m / m.sum()
H = -(p * np.log(p)).sum()
theta_rel = log(3.0) - H
print(f"  m = {m}")
print(f"  p = {p}")
print(f"  H = {H:.10f}   (论文 0.914)")
print(f"  ln3-H = {theta_rel:.10f}   (论文 0.184)")

print()
print("=" * 72)
print("3. nat vs rad: D_KL(p||u) vs 1/2 d_F^2")
print("=" * 72)
u = np.ones(3) / 3.0
dkl_pu = float(np.sum(p * np.log(p / u)))       # = ln3 - H
dkl_up = float(np.sum(u * np.log(u / p)))
dkl_sym = 0.5 * (dkl_pu + dkl_up)
BC = float(np.sum(np.sqrt(p * u)))              # Bhattacharyya coefficient
JS = float(np.sum(p * np.log(p / ((p + u) / 2))) * 0.5 + np.sum(u * np.log(u / ((p + u) / 2))) * 0.5)
dF = 2 * acos(BC)                               # Fisher-Rao distance
half_dF2 = 0.5 * dF**2
print(f"  D_KL(p||u)      = {dkl_pu:.10f}")
print(f"  D_KL(u||p)      = {dkl_up:.10f}")
print(f"  0.5*d_F^2       = {half_dF2:.10f}")
print(f"  JS              = {JS:.10f}")
print(f"  d_F (rad)       = {dF:.10f}")
print(f"  rel gap (D_KL vs 0.5 dF^2) = {(half_dF2-dkl_pu)/dkl_pu*100:+.3f} %")
print(f"  rho from ln3-H  = {np.exp(theta_rel):.6f}")
print(f"  rho from 0.5dF2 = {np.exp(half_dF2):.6f}")
print(f"  rel gap rho     = {(np.exp(half_dF2)-np.exp(theta_rel))/np.exp(theta_rel)*100:+.4f} %")

print()
print("=" * 72)
print("4. is DeltaS^EP the same functional as ln n - H ?")
print("=" * 72)
def entropy_row(T):
    """mean row entropy of a row-stochastic matrix T (nats)"""
    S = -np.sum(T * np.log(np.where(T > 0, T, 1.0)), axis=1)
    return float(np.mean(S))

def entropy_prod_uniform_pi(T):
    """T doubly stochastic (uniform stationary). W_ij = T_ij/n.
    DeltaS^EP = D_KL(W||W^T) = (1/n) sum_{i<j} (T_ij-T_ji) ln(T_ij/T_ji)"""
    n = T.shape[0]
    tot = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            if T[i, j] > 0 and T[j, i] > 0:
                tot += (T[i, j] - T[j, i]) * log(T[i, j] / T[j, i])
    return tot / n

rng = np.random.default_rng(20261205)

# (a) detailed balance T (symmetric)
T_sym = np.array([[0.6, 0.2, 0.2],
                  [0.2, 0.6, 0.2],
                  [0.2, 0.2, 0.6]], dtype=float)
# (b) asymmetric doubly stochastic
T_asym = np.array([[0.70, 0.25, 0.05],
                   [0.10, 0.60, 0.30],
                   [0.20, 0.15, 0.65]], dtype=float)
for name, T in [("symmetric (detailed balance)", T_sym), ("asymmetric doubly stochastic", T_asym)]:
    Hs = entropy_row(T)
    ds_dir = log(3) - Hs
    ds_ep = entropy_prod_uniform_pi(T)
    print(f"  {name:34s}: ln3-H(row) = {ds_dir:.6f} ; DeltaS^EP = {ds_ep:.6f} ; ratio = {ds_ep/ds_dir if abs(ds_dir)>1e-12 else float('nan'):.4f}")

# (c) random doubly stochastic families
print("  random doubly stochastic (Sinkhorn-normalised), 8 draws:")
for k in range(8):
    A = rng.random((3, 3)) + 0.05
    # Sinkhorn to double stochasticity
    for _ in range(200):
        A = A / A.sum(axis=1, keepdims=True)
        A = A / A.sum(axis=0, keepdims=True)
    Hs = entropy_row(A)
    print(f"    draw {k}: ln3-H = {log(3)-Hs:+.6f}   DeltaS^EP = {entropy_prod_uniform_pi(A):+.6f}")

print()
print("=" * 72)
print("5/6. anchoring floor and effective generation count")
print("=" * 72)
A_floor = 1 - sqrt(log(2)) / log(2)
print(f"  A(opposite point masses) = 1 - sqrt(ln2)/ln2 = {A_floor:.6f}   (论文 -0.2011)")
print(f"  e^H (relation spectrum)  = {np.exp(H):.4f}")
print(f"  e^H (width spectrum, H=0.7588) = {np.exp(0.7588):.4f}")
print(f"  T_A = 1 + 2*(2 - {abs(A_floor):.4f})/3 = {1 + 2*(2-abs(A_floor))/3:.6f}   (论文 2.1993)")
