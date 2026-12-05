# -*- coding: utf-8 -*-
r"""判决性检验：Majorana 扇区作为 D_F 的自由部分，检验三公理。"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1,n+1) for c in combinations(range(n),k)]
idx = {tuple(b): i for i,b in enumerate(basis)}
dim = 32; N2 = 16
even_idx = [i for i,b in enumerate(basis) if len(b)%2==0]
odd_idx  = [i for i,b in enumerate(basis) if len(b)%2==1]
gamma = np.array([(-1.0)**len(b) for b in basis])
S = np.zeros((dim,dim))
for i,b in enumerate(basis):
    comp = [x for x in range(n) if x not in b]
    perm = list(b)+comp; sgn=1
    for p in range(len(perm)):
        for q in range(p+1,len(perm)):
            if perm[p]>perm[q]: sgn=-sgn
    S[i, idx[tuple(comp)]] = sgn
A = S[np.ix_(even_idx, odd_idx)]   # even←odd
Bmat = S[np.ix_(odd_idx, even_idx)] # odd←even

print('='*70)
print('判决性检验：Majorana 扇区 D_F（ν_R 的 Majorana 耦合）')
print('='*70)
# 在 16 基中：ν_R = Λ⁰（even 基的第 0 个）；ν_R^c = Λ⁵（odd 基的最后）
# 找出在 even/odd 基中的位置
i_nuR = even_idx.index(idx[()])
print('ν_R = Λ⁰: even 基位置', i_nuR)
i_nuRc_global = idx[tuple(range(n))]  # Λ⁵
i_nuRc = odd_idx.index(i_nuRc_global)
print('ν_R^c = Λ⁵: odd 基位置', i_nuRc)

def check(M, name, m=1.0):
    # M 是 16x16（even 行, odd 列）——即 D[even, odd]
    D = np.zeros((dim,dim), dtype=complex)
    D[np.ix_(even_idx, odd_idx)] = M
    D[np.ix_(odd_idx, even_idx)] = M.conj().T
    # 1) {D,γ}=0
    anti = D @ np.diag(gamma) + np.diag(gamma) @ D
    ok1 = np.allclose(anti, 0)
    # 2) [J,D]=0: D̄ = S D S
    lhs = np.conj(D)
    rhs = S @ D @ S
    res2 = np.abs(lhs - rhs).max()
    ok2 = res2 < 1e-9
    # 3) ε' 符号: JD = +DJ 或 -DJ
    # J D 的矩阵 = S conj(D) = S D̄; D J = D S conj ⇒ 比较 S D̄ 与 D S̄? 
    # 反线性算符复合: (J D)(v) = S conj(D v) = S D̄ conj(v)
    # (D J)(v) = D S conj(v)
    # 所以符号由 S D̄ 与 D S 比较
    eps_prime = None
    if np.allclose(S @ np.conj(D), D @ S, atol=1e-8):
        eps_prime = +1
    elif np.allclose(S @ np.conj(D), -D @ S, atol=1e-8):
        eps_prime = -1
    print(f'  {name}:')
    print(f'    {{D,γ}}=0 : {ok1}')
    print(f'    [J,D]=0 残差: {res2:.3e}  ⇒ {"成立" if ok2 else "不成立"}')
    print(f'    ε′ = {eps_prime}')
    return ok1, ok2, eps_prime

# 候选 1: 单 Majorana 元 M[ν_R, ν_R^c] = m（实数 m）
M1 = np.zeros((N2,N2), dtype=complex)
M1[i_nuR, i_nuRc] = 1.0
check(M1, 'M = 单 Majorana 元（ν_R → ν_R^c，实 m）')

# 候选 2: 复数 m
M2 = np.zeros((N2,N2), dtype=complex)
M2[i_nuR, i_nuRc] = 1j
check(M2, 'M = 单 Majorana 元（复 m = i）')

# 候选 3: 全 Majorana 型（反对角）
M3 = np.zeros((N2,N2), dtype=complex)
M3[i_nuR, i_nuRc] = 1.0
M3[i_nuRc, i_nuR] = 1.0
check(M3, 'M = 对称 Majorana 对')

# 候选 4: 单位阵
check(np.eye(N2), 'M = 单位阵')
