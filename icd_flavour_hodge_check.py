# -*- coding: utf-8 -*-
"""ICD x 味结构 对接数值核对（一次性审计脚本，不改动任何论文文件）

第 1-6 节：泛函口径核对（此前已跑）
第 7 节：味机商链 / K3 上的 Hodge 分解核对
"""
import numpy as np
from math import log, sqrt, acos, exp, factorial

print("=" * 72)
print("7. flavour machine quotient + Hodge decomposition on K3")
print("=" * 72)

# --- 7.1 味机（ICD eq 5.13）与 3 块划分（ICD eq 5.14）
edges = [(0, 1), (1, 0), (2, 3), (3, 2), (1, 4), (4, 2), (3, 0)]
M = {0: 0, 1: 0,   # M1 = {0,1}
     2: 1, 3: 1,   # M2 = {2,3}
     4: 2}         # M3 = {4}
print("  raw edges:", edges)
Q = []
for (u, v) in edges:
    if M[u] != M[v]:
        Q.append((M[u], M[v]))
print("  quotient edges (block level):", Q)
print("  quotient underlying graph: three distinct unordered pairs ->",
      sorted(set(tuple(sorted(e)) for e in Q)))
print("  quotient is a directed 3-cycle:", len(set(Q)) == 3 and all(e[0] != e[1] for e in Q))

# --- 7.2 K3 Hodge: orientations 0->1, 1->2, 2->0
E = [(0, 1), (1, 2), (2, 0)]
print("\n  orientation used: 0->1, 1->2, 2->0  (edge coordinates f01,f12,f20)")
# gradient (d phi)_e = phi_head - phi_tail
def dphi(phi):
    return np.array([phi[v] - phi[u] for (u, v) in E])
G = np.column_stack([dphi(np.eye(3)[k]) for k in range(3)])  # 3x3, rank 2
print("  gradient space dim (rank of d):", np.linalg.matrix_rank(G))
# harmonic space = ker(div), div at vertex = sum of incoming - outgoing
# build divergence matrix D (V x E): for edge (u,v), -1 at u, +1 at v
D = np.zeros((3, 3))
for j, (u, v) in enumerate(E):
    D[u, j] = -1.0
    D[v, j] = +1.0
ns = np.linalg.svd(D)[2]
harm_basis = ns[np.linalg.matrix_rank(D):]
print("  divergence matrix rank:", np.linalg.matrix_rank(D))
print("  harmonic space dim (E-V+1 = 3-3+1):", harm_basis.shape[0])
print("  harmonic basis (rows):", np.round(harm_basis, 12))
print("  check div(f_h)=0:", np.round(D @ harm_basis[0], 12))

# --- 7.3 decompose the locked rank vector r=(r12,r23,r13)=(1,2,0)
# edge coords are f01=+r12, f12=+r23, f20=+r13 (careful: (2,0) is relation 13)
r = np.array([1.0, 2.0, 0.0])
# projection onto gradient space and harmonic space
Pg = G @ np.linalg.pinv(G)
grad = Pg @ r
harm = r - grad
print("\n  r = (r12,r23,r13) =", r)
print("  exact (gradient) part  =", np.round(grad, 6), " <- absorbable into vertex widths")
print("  harmonic part          =", np.round(harm, 6))
print("  harmonic charge        = mean(r) =", r.mean())
print("  consistency: ln m_ij = (vertex part) + r_ij ln rho")

# --- 7.4 phase 1-forms s*theta on the oriented cycle
for name, s in [("s^q", np.array([1.0, 1.0, -1.0])),
                ("s^e", np.array([-1.0, 1.0, -1.0])),
                ("s^nu", np.array([1.0, 1.0, -1.0]))]:
    print(f"  {name:4s} = {s}  cycle sum (holonomy charge) = {s.sum():+.0f}")

print("\n  parameter count check: E = 3 = (V-1) + (E-V+1) = 2 + 1")
print("    -> 2 vertex quantities (w2,w3) + 1 loop quantity (rho) = flavour's 3 strengths")
