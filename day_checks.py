# -*- coding: utf-8 -*-
r"""两个天级判定：
   A) 3+2 分裂是否由五井结构强制？（井大小 (4,2,2,2,2)、有向环、自同构 S4×(S2)^4）
   B) A_F 在 32 维上的交换子（模 γ）。"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1,n+1) for c in combinations(range(n),k)]
idx = {tuple(b): i for i,b in enumerate(basis)}
dim = 32

# ---------- A) 3+2 分裂的结构问题 ----------
print('='*70)
print('A) 3+2 分裂是否由五井强制？')
print('='*70)
print('五井大小: (4,2,2,2,2)——不含 3；有向环 5 个井。')
print('可能的 3+2 分裂: 3 个井 vs 2 个井: 大小和 4+2+2=8 vs 2+2=4（不等 12? 5 井是 5 个块，不是 5 维空间！）')
print('  注意: 5 井 = 5 个宏观状态 → ℂ⁵ 的 5 个坐标（因果态）；井大小 (4,2,2,2,2) 是微观状态数。')
print('  3+2 分裂 = ℂ⁵ = ℂ³⊕ℂ² 的 3 个坐标 vs 2 个坐标——需要指定"哪 3 个因果态是颜色、哪 2 个是弱"。')
print('  五井结构给出的信息: 井大小、有向环、自同构群 S4×(S2)^4。')
print('  井大小 (4,2,2,2,2) 的划分: 4+1 vs 2+2+2 等，没有 3+2 的大小划分。')
print('  自同构群 S4×(S2)^4 是有限群，作用在 5 个井上不区分"3+2"。')
print('  ⇒ 3+2 分裂不是五井结构强制的；它是标准 SU(5)→SM 嵌入的输入。')
print('  ⇒ 双分级(Λ•ℂ³⊗Λ•ℂ²)的漂亮是"若选 3+2，量子数就对"——是字典，不是推导。')
print()

# ---------- B) A_F 在 32 维上的交换子 ----------
print('='*70)
print('B) A_F = C⊕H⊕M3 在 32 维上的作用与交换子')
print('='*70)
# 色: u(3) 在色指标 {0,1,2} 上；弱: u(2) 在弱指标 {3,4} 上；C: 超荷导子
def lie_action(X, coords):
    """Lie 代数元素 X（在 ℂ⁵ 上的 5x5 矩阵）在 Λ·ℂ⁵ 上的作用矩阵。"""
    M = np.zeros((dim,dim))
    for i,b in enumerate(basis):
        k = len(b)
        for r in range(k):
            # 替换第 r 个指标: e_{b_r} -> X e_{b_r} = Σ_a X[a, b_r] e_a
            for a_ in range(n):
                c = X[a_, b[r]]
                if abs(c) < 1e-14: continue
                nb = list(b); nb[r] = a_
                # 符号: 重排
                perm = nb[:]  # 需要排序并算符号
                sgn = 1
                p2 = perm[:]
                for p in range(len(p2)):
                    for q in range(p+1,len(p2)):
                        if p2[p] > p2[q]: sgn = -sgn
                sgn *= (-1)**0  # placeholder
                nb_sorted = sorted(nb)
                # 若重排后与自身指标重复 → 0
                if len(set(nb_sorted)) != k: continue
                M[idx[tuple(nb_sorted)], i] += c * sgn
    return M

# u(3) 生成元: E_ab - E_ba? 用复数基: E_ab (a,b<3)
color_gens = []
for a_ in range(3):
    for b_ in range(3):
        X = np.zeros((5,5), dtype=complex)
        X[a_,b_] = 1.0
        color_gens.append(lie_action(X, None))
weak_gens = []
for a_ in range(3,5):
    for b_ in range(3,5):
        X = np.zeros((5,5), dtype=complex)
        X[a_,b_] = 1.0
        weak_gens.append(lie_action(X, None))
# 超荷
Ydiag = np.array([-1/3,-1/3,-1/3,1/2,1/2])
Yop = np.zeros((dim,dim))
for i,b in enumerate(basis):
    Yop[i,i] = sum(Ydiag[x] for x in b)

# 交换子: 求所有 32x32 矩阵 M 满足 [M, X]=0 对所有 X
gens = color_gens + weak_gens + [Yop]
# 构造线性系统: 未知 M (1024 实? 用复: 1024 个复未知 → 2048 实)
Ng = dim*dim
rows = []
for X in gens:
    if np.abs(X).max() < 1e-12: continue
    # [M,X]=0: MX - XM = 0
    # vec(MX - XM) = (X^T ⊗ I - I ⊗ X) vec(M)
    op = np.kron(X.T, np.eye(dim)) - np.kron(np.eye(dim), X)
    rows.append(op)
T = np.vstack(rows)
# 复数矩阵 → 实系统
Tr = np.vstack([T.real, T.imag])
# 未知: vec(M) 的实部与虚部各 1024
Big = np.hstack([Tr, np.hstack([-T.imag, T.real])]) if False else None
# 直接: 未知 2048 实 = [Re(vec M), Im(vec M)]; 方程 MX-XM=0 的实部虚部
T_real = np.vstack([np.hstack([T.real, -T.imag]), np.hstack([T.imag, T.real])])
u,s,vt = np.linalg.svd(T_real)
null_dim = int(np.sum(s < 1e-8))
print('交换子代数（模 γ）实维数:', null_dim, '（32x32 复矩阵 = 2048 实维）')
# 交换子包含 I 与 γ? 检查
# 构造几个候选: I, γ, Y
cands = {'I': np.eye(dim), 'γ': np.diag([(-1.0)**len(b) for b in basis]), 'Y': Yop}
for name, M in cands.items():
    res = max(np.abs(M@X - X@M).max() for X in gens)
    print(f'  {name} 在交换子中: 残差 {res:.2e}')
print()
print('⇒ 若交换子远大于"每不可约表示一个标量"的预期，说明表示含额外对称性（如 B−L、轻子数）。')
print('  预期（SM 16 分解为 6 个不可约表示 + 反粒子 6 个）: 交换子至少 12 维（每irrep 一个标量）。')
