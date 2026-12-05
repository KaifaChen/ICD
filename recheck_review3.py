# -*- coding: utf-8 -*-
r"""复核评审三项：① 自同构对象；② 生成规范代数维数与额外 U(1)；③ 左作用的复合/共轭对比。"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1,n+1) for c in combinations(range(n),k)]
idx = {tuple(b): i for i,b in enumerate(basis)}
dim = 32
Ydiag = np.array([-1/3,-1/3,-1/3,1/2,1/2])

def lie_action(X):
    M = np.zeros((dim,dim), dtype=complex)
    for i,b in enumerate(basis):
        k = len(b)
        for r in range(k):
            for a_ in range(n):
                c = X[a_, b[r]]
                if abs(c) < 1e-14: continue
                nb = list(b); nb[r] = a_
                if len(set(nb)) != k: continue
                perm = nb[:]; sgn = 1
                for p in range(len(perm)):
                    for q in range(p+1,len(perm)):
                        if perm[p] > perm[q]: sgn = -sgn
                M[idx[tuple(sorted(nb))], i] += c * sgn
    return M

print('='*70)
print('复核 1: Y 是否等于 -1/3·p + 1/2·q（p,q 为色/弱度数）')
print('='*70)
p_op = np.diag([sum(1 for x in b if x<3) for b in basis]).astype(complex)
q_op = np.diag([sum(1 for x in b if x>=3) for b in basis]).astype(complex)
Y = -1/3*p_op + 1/2*q_op
print('Y = -p/3 + q/2 与超荷导子之差:', np.abs(Y - np.diag([sum(Ydiag[x] for x in b) for b in basis])).max())

print()
print('='*70)
print('复核 2: 生成规范代数的维数')
print('='*70)
gens = []
for a_ in range(3):
    for b_ in range(3):
        X = np.zeros((5,5), dtype=complex); X[a_,b_] = 1.0
        gens.append(lie_action(X))
for a_ in range(3,5):
    for b_ in range(3,5):
        X = np.zeros((5,5), dtype=complex); X[a_,b_] = 1.0
        gens.append(lie_action(X))
gens.append(Y)
# 生成代数维数：对生成元做矩阵的线性组合闭包（反复对易）
algebras = [g for g in gens if np.abs(g).max()>1e-12]
def span_dim(mats):
    M = np.array([m.reshape(-1) for m in mats])
    return np.linalg.matrix_rank(M)
d0 = span_dim(algebras)
print('初始生成元张成维数:', d0)
# 对易闭包
changed = True
for it in range(3):
    new = list(algebras)
    for i in range(len(algebras)):
        for j in range(i+1, len(algebras)):
            C = algebras[i]@algebras[j] - algebras[j]@algebras[i]
            if np.abs(C).max() > 1e-10:
                new.append(C)
    d = span_dim(new)
    print(f'  第 {it+1} 轮对易后: {d}')
    if d == span_dim(algebras):
        break
    algebras = new
print('  ⇒ 生成代数维数:', span_dim(algebras), '（u(3)⊕u(2)=13；SM=12）')

print()
print('='*70)
print('复核 3: 额外 U(1) 在 ν_R 与 ν_R^c 上的作用')
print('='*70)
# ν_R = Λ⁰, ν_R^c = Λ⁵；p,q 本征值
i0 = idx[()]; i5 = idx[tuple(range(n))]
print(f'  ν_R=Λ⁰: p={p_op[i0,i0].real:.0f}, q={q_op[i0,i0].real:.0f}')
print(f'  ν_R^c=Λ⁵: p={p_op[i5,i5].real:.0f}, q={q_op[i5,i5].real:.0f}')
print('  ⇒ 额外 U(1)（p 与 q 的任意组合）在 ν_R 上为 0，在 ν_R^c 上为 (3,2) 的相位')
print('  ⇒ SM 中两者都是严格单态——不匹配')

print()
print('='*70)
print('复核 4: 左作用的复合 vs 共轭（Λ²ℂ³）')
print('='*70)
# Λ² 的基: (0,1),(0,2),(1,2)
b2 = [(0,1),(0,2),(1,2)]
def compound2(a):
    M = np.zeros((3,3), dtype=complex)
    for j,(i1,i2) in enumerate(b2):
        # a e_{i1} ∧ a e_{i2}
        v1 = a[:,i1]; v2 = a[:,i2]
        for p_ in range(3):
            for q_ in range(3):
                if p_ == q_: continue
                val = v1[p_]*v2[q_] - v1[q_]*v2[p_]
                if abs(val) < 1e-14: continue
                key = tuple(sorted([p_,q_]))
                sgn = 1 if (p_,q_) == key else -1
                M[b2.index(key), j] += sgn*val
    return M
for name, a in [('对角实数 diag(1,2,3)', np.diag([1,2,3]).astype(complex)),
                ('SU(3) 元 diag(e^{iθ})', np.diag([np.exp(0.3j),np.exp(0.5j),np.exp(-0.8j)]).astype(complex))]:
    lam2 = compound2(a)
    conj_a = np.conj(a)
    print(f'  {name}:')
    print(f'    Λ²(a) 与 ā 的差（在 Λ² 基上）:')
    # ā 在 Λ² 上的作用 = Λ²(ā)
    lam2_conj = compound2(conj_a)
    print(f'    |Λ²(a) − Λ²(ā)| =', np.abs(lam2 - lam2_conj).max())
    # 注: 共轭表示在 Λ² 上的作用就是 Λ²(ā)（逐元素共轭）
    print(f'    Λ²(a) =', np.round(lam2,3).tolist())
    print(f'    Λ²(ā) =', np.round(lam2_conj,3).tolist())
