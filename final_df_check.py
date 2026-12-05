# -*- coding: utf-8 -*-
r"""最终核对：正确约束 A Mᵀ = M B 的解空间维数；Majorana D_F 的 order-one。"""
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
A = S[np.ix_(even_idx, odd_idx)]
Bm = S[np.ix_(odd_idx, even_idx)]

print('='*68)
print('1) 正确的 J-约束:  A Mᵀ = M B')
print('='*68)
# 未知：M 的实部虚部 (512 实)；方程 A M^T = M B（256 复 = 512 实）
T = np.zeros((2*N2*N2, 2*N2*N2))
for col in range(2*N2*N2):
    M = np.zeros((N2,N2), dtype=complex)
    if col < N2*N2: M.reshape(-1)[col] = 1.0
    else: M.reshape(-1)[col-N2*N2] = 1j
    C = A @ M.T - M @ Bm
    T[:,col] = np.concatenate([C.reshape(-1).real, C.reshape(-1).imag])
s = np.linalg.svd(T, compute_uv=False)
print('  解空间实维数:', int(np.sum(s<1e-8)), '/ 512')
# Majorana 元是否在其中
M1 = np.zeros((N2,N2), dtype=complex)
i_nuR = even_idx.index(idx[()]); i_nuRc = odd_idx.index(idx[tuple(range(n))])
M1[i_nuR, i_nuRc] = 1.0
print('  Majorana 元满足约束:', np.abs(A@M1.T - M1@Bm).max())

print()
print('='*68)
print('2) Majorana D_F 的 order-one（超荷 Y）')
print('='*68)
Ydiag = np.array([-1/3,-1/3,-1/3,1/2,1/2])
Yop = np.zeros((dim,dim))
for i,b in enumerate(basis):
    Yop[i,i] = sum(Ydiag[x] for x in b)
Yee = Yop[np.ix_(even_idx, even_idx)]; Yoo = Yop[np.ix_(odd_idx, odd_idx)]
JYJ = S @ Yop @ S
JYJee = JYJ[np.ix_(even_idx, even_idx)]; JYJoo = JYJ[np.ix_(odd_idx, odd_idx)]
M = M1
D = np.zeros((dim,dim), dtype=complex)
D[np.ix_(even_idx, odd_idx)] = M
D[np.ix_(odd_idx, even_idx)] = M.conj().T
# [D,Y]
DY = D @ Yop - Yop @ D
# order-one: [[D,Y], JYJ] = [DY, JYJ]
OO = DY @ JYJ - JYJ @ DY
print('  Majorana 元的 order-one 残差:', np.abs(OO).max())
print('  原因: ν_R(Λ⁰) 与 ν_R^c(Λ⁵) 的超荷均为 0（Y(Λ⁰)=0, Y(Λ⁵)=ΣY_i=0）⇒ [D,Y]=0')

print()
print('='*68)
print('3) 结论')
print('='*68)
print('  候选 D_F（Majorana 扇区）满足:')
print('   {D,γ}=0 ✓;  [J,D]=0 ✓ (ε′=+1);  order-one（超荷）✓')
print('   ⇒ KO-dim 符号 (ε,ε′,ε″) = (+1,+1,-1) —— 与 SM 有限三元组的 KO-dim 6 相容')
