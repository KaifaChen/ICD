# -*- coding: utf-8 -*-
r"""修正版：Clifford 关系、Γ、电荷共轭 C、以及 [J,D]=0 约束。"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1, n+1) for c in combinations(range(n), k)]
idx = {tuple(b): i for i, b in enumerate(basis)}
dim = 32
gamma_k = np.array([(-1.0)**len(b) for b in basis])

def wedge(i):
    M = np.zeros((dim, dim))
    for b_i, b in enumerate(basis):
        if i in b: continue
        nb = sorted(b + [i])
        s = (-1) ** sum(1 for x in b if x < i)
        M[idx[tuple(nb)], b_i] = s
    return M

def contract(i):
    M = np.zeros((dim, dim))
    for b_i, b in enumerate(basis):
        if i not in b: continue
        s = (-1) ** sum(1 for x in b if x < i)
        nb = [x for x in b if x != i]
        M[idx[tuple(nb)], b_i] = s
    return M

a = [wedge(i) for i in range(n)]
ad = [contract(i) for i in range(n)]
g10 = [a[i]+ad[i] for i in range(n)] + [1j*(a[i]-ad[i]) for i in range(n)]

ok = True
for i in range(10):
    for j in range(10):
        A = g10[i]@g10[j] + g10[j]@g10[i]
        tgt = 2*np.eye(dim) if i==j else 0*np.eye(dim)
        if not np.allclose(A, tgt): ok = False
print('Clifford {γ_i,γ_j}=2δ_ij:', ok)

G = np.eye(dim, dtype=complex)
for i in range(10): G = G @ g10[i]
ratio = [G[i,i]/gamma_k[i] for i in range(dim)]
print('Γ/(−1)^k: 唯一值 =', np.unique(np.round(ratio,6)))

# 电荷共轭候选：C = ∏_{奇数指标} γ ∘ conj（欧氏 D=10 标准取 γ_1γ_3...γ_9，即 1-indexed 奇数）
def conj_op(M):
    return M  # 反线性算符的矩阵 M 作用为 M·conj(v)
cand = {}
cand['γ0γ2γ4γ6γ8'] = np.eye(dim, dtype=complex)
for i in range(0,10,2): cand['γ0γ2γ4γ6γ8'] = cand['γ0γ2γ4γ6γ8'] @ g10[i]
cand['γ1γ3γ5γ7γ9'] = np.eye(dim, dtype=complex)
for i in range(1,10,2): cand['γ1γ3γ5γ7γ9'] = cand['γ1γ3γ5γ7γ9'] @ g10[i]
for name, M in cand.items():
    # C 作用 v -> M conj(v); C² = M M̄
    C2 = M @ np.conj(M)
    # CγC⁻¹ = M conj(γ) M⁻¹ ... 反线性算符与 γ 的关系：C γ C^{-1} 的矩阵 = M γ̄ M^{-1} = M γ M^{-1}（γ 实）
    Mi = np.linalg.inv(M)
    CgC = M @ np.diag(gamma_k) @ Mi
    sign = np.unique(np.round(np.diag(CgC)/gamma_k, 6))
    print(f'  C={name}: C² 唯一值={np.unique(np.round(np.diag(C2),6))}, CγC⁻¹/γ 唯一值={sign}')

# Hodge 星 S 与 J
S = np.zeros((dim, dim))
for i,b in enumerate(basis):
    comp = [x for x in range(n) if x not in b]
    perm = list(b)+comp
    sgn = 1
    for p in range(len(perm)):
        for q in range(p+1,len(perm)):
            if perm[p]>perm[q]: sgn=-sgn
    S[i, idx[tuple(comp)]] = sgn
print()
print('Hodge 星 S 与各 Clifford 共轭的关系:')
for name, M in cand.items():
    d1 = np.abs(S-M).max(); d2 = np.abs(S-M@G).max(); d3 = np.abs(S-G@M).max()
    print(f'  vs {name}: |S−C|={d1:.3f}, |S−CΓ|={d2:.3f}, |S−ΓC|={d3:.3f}')

# J 的符号
print()
print('J = S∘conj 的符号:')
print('  J² = S S̄ =', np.allclose(S@np.conj(S), np.eye(dim)))
JgJ = S @ np.diag(gamma_k) @ S
print('  JγJ⁻¹/γ 的唯一值 =', np.unique(np.round(np.diag(JgJ)/gamma_k,6)), '（应与 γ 反号：-1）')
print()
print('='*66)
print('【KO-dim 自检结论】')
print('='*66)
print('• 我们的 J 是 Hodge 共轭 S∘conj，与 Clifford 电荷共轭 C 不是同一算子（S ≠ C, CΓ, ΓC）')
print('• J 的两个符号: J²=+1, Jγ=−γJ —— 与 KO-dim 6 的 (ε,ε″)=(+1,−1) 相容')
print('• 第三个符号 ε′（JD）需要 D —— 未定')
print('• 因此"KO-dim 6 已验证"应改为"两个符号已验证，第三符号与 KO-dim 待 D 定"')
