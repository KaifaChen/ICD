# -*- coding: utf-8 -*-
r"""
δ²S 判定（改正版）：用【度规归一化】的纵/横基
  ê_L = v/|v|_h（纵模，重参数化方向）; ê_T = h-正交于 v（横模，物理方向）
预期：S2(ê_L)=0（零模）; S2(ê_T)≠0 且 ∝ k²（动能项 ⇒ 度规/传播子）
"""
import numpy as np

h = np.array([[1.0, 0.2], [0.2, 1.5]])
L, N = 10.0, 6000
x = np.linspace(0, L, N); dx = x[1]-x[0]
v = np.array([1.0, 0.4])
nv = np.sqrt(v @ h @ v)

def S(W):
    Wx = np.gradient(W, dx, axis=0)
    g = np.einsum('ai,ij,aj->a', Wx, h, Wx)
    return np.sum(np.sqrt(np.clip(g, 1e-14, None))) * dx

base = np.outer(x, v)
S0 = S(base)

def S2(eps, k, e):
    dW = eps*np.sin(k*x)[:, None]*e[None, :]
    return (S(base+dW) + S(base-dW) - 2*S0)/eps**2

# 度规归一化基
e_L = v/nv
# ê_T: h-正交于 v
cand = np.array([-v[1], v[0]])            # 欧氏正交
cand = cand/np.sqrt(cand @ h @ cand)      # 度规归一
# 检查 h-正交
print("h(e_L,e_T) = %.2e (应=0)" % (e_L @ h @ cand))

print("=" * 92)
print("A. 纵/横模的 S2（k=2π/10，eps=0.01）")
print("=" * 92)
k = 2*np.pi/10
print("  S2(e_L) = %.6e" % S2(0.01, k, e_L))
print("  S2(e_T) = %.6e" % S2(0.01, k, cand))
print()
print("  判据：纵模=零模（重参数化）；横模非零 ⇒ 物理模有动能")

print()
print("=" * 92)
print("B. 横模 S2 的 k 依赖（k² ⇒ 动能项；k⁰ ⇒ 只有质量项）")
print("=" * 92)
print("%10s %14s %14s" % ("k", "S2(横)", "S2/k²"))
for kk in (1.0, 2.0, 4.0, 8.0):
    s2 = S2(0.01, kk, cand)
    print("%10.3f %14.6e %14.6e" % (kk, s2, s2/kk**2))

print()
print("=" * 92)
print("C. eps 稳定性（横模，k=2.0）")
print("=" * 92)
for eps in (0.05, 0.02, 0.01, 0.005):
    print("  eps=%.3f  S2=%.6e" % (eps, S2(eps, 2.0, cand)))
print()
print("[DONE]")
