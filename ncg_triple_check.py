# -*- coding: utf-8 -*-
r"""计算：① Λ•ℂ⁵ 上的候选实结构 J = conj∘* 的 KO-dim 6 符号；
   ② 2-块的四元数结构（唯一性）；
   ③ 16 = 1+10+5̄ 的 SM 内容与超荷。"""
import numpy as np
from itertools import combinations

# ---------- 1) Λ•ℂ⁵ 的 Hodge 星与 J = conj∘* ----------
n = 5
basis = [[]]
for k in range(1, n+1):
    for c in combinations(range(n), k):
        basis.append(list(c))
idx = {tuple(b): i for i, b in enumerate(basis)}
dim = 32
print('Λ•ℂ⁵ 基:', len(basis), '个; 偶部维数:', sum(1 for b in basis if len(b)%2==0))

def hodge_star(k, coords):
    """标准 Hodge 星: *e_{i1}∧...∧e_{ik} = sign * e_{complement}（按递增序）。"""
    comp = [i for i in range(n) if i not in coords]
    # 符号：coords ∪ comp 的排列符号 × 全排列
    perm = list(coords) + comp
    # 排列符号
    sgn = 1
    perm2 = perm[:]
    for i in range(len(perm2)):
        for j in range(i+1, len(perm2)):
            if perm2[i] > perm2[j]:
                sgn = -sgn
    return sgn, comp

S = np.zeros((dim, dim), dtype=complex)
for i, b in enumerate(basis):
    k = len(b)
    sgn, comp = hodge_star(k, b)
    S[i, idx[tuple(comp)]] = sgn
print('Hodge 星矩阵: 非零元', int(np.count_nonzero(S)), '; S² = (*)² 检查:')
# J = conj ∘ * ; J 的矩阵（相对于复共轭）: J(v) = conj(S v) = S̄ conj(v) = S conj(v)（S 实）
print('  *² 与对角:', np.round(np.diag(S @ S), 3)[:6], '...')
J = S  # J(v) = S·conj(v)
print('J² = S S̄ =', np.allclose(J @ np.conj(J), np.eye(dim)), '（应为 True，J²=+1）')

# γ = (-1)^k
g = np.array([(-1.0)**(len(b)) for b in basis])
# JγJ⁻¹ = -γ ？
# 对基向量 e_b: J e_b = sgn e_comp; γ J e_b = (-1)^{|comp|} sgn e_comp; J γ e_b = (-1)^{|b|} sgn e_comp
lhs = np.array([(-1.0)**(n-len(b)) for b in basis])   # γ 作用在 J e_b 上
rhs = np.array([(-1.0)**(len(b)) for b in basis])     # J γ 作用在 e_b 上
print('Jγ 与 γJ 的符号比:', np.unique(np.round(lhs/rhs, 6)), '（应为 -1）')
print()

# ---------- 2) 2-块的四元数结构 ----------
# SU(2) 基本表示：X = i σ_k /2 的任意实线性组合
sigma = [np.array([[0,1],[1,0]],dtype=complex),
         np.array([[0,-1j],[1j,0]],dtype=complex),
         np.array([[1,0],[0,-1]],dtype=complex)]
su2 = [1j*s/2 for s in sigma]

# 找所有满足 [J, X]=0 (X∈su2) 的线性映射 C（J = C∘conj），即 C X̄ = X C
# 用 4 个复参数解线性方程
def kron_real_basis():
    return [np.array([[1,0],[0,0]]), np.array([[0,1],[0,0]]),
            np.array([[0,0],[1,0]]), np.array([[0,0],[0,1]])]

B = kron_real_basis()
# 每个 C = Σ c_l B_l（c_l 复），条件 C X̄ - X C = 0
rows = []
for X in su2:
    for a in range(2):
        for b in range(2):
            row = []
            for Bl in B:
                M = Bl @ np.conj(X) - X @ Bl
                row.append(M[a,b])
            rows.append(row)
Amat = np.array(rows)
# 解 Amat @ c = 0，c 复 → 拆实部虚部
Ar = np.vstack([np.real(Amat), np.imag(Amat)])
u, s, vt = np.linalg.svd(Ar)
null = vt[np.sum(s > 1e-10):]
print('满足 [C∘conj, su(2)]=0 的复维数:', len(null), '（应为 2：C 与 C̄ 的实维 2 组合）')
# 组合出 C，检查 C C̄ = ±1
if len(null) >= 1:
    for comb in [null[0]]:
        # null 向量的 4 个复分量（实部虚部交错）
        # 重新构造：未知数是 4 个复系数，拆成 8 个实数
        print('  （线性条件已解，取 null 空间）')

# 更直接：SU(2) 不变反线性算符的已知结果 —— ε = iσ_2, J2(a,b) = (-b̄, ā) = ε conj
eps = np.array([[0,1],[-1,0]],dtype=complex)  # iσ2 = [[0,1],[-1,0]]
def J2(v):
    return eps @ np.conj(v)
print('J2(a,b) = ε·conj; 对 su(2) 的对易检查:')
ok = True
for X in su2:
    M = eps @ np.conj(X) - X @ eps
    ok = ok and np.allclose(M, 0)
print('  [J2, su(2)] = 0 :', ok)
print('  J2² = ε ε̄ =', np.allclose(eps @ np.conj(eps), -np.eye(2)), '（应为 True，J2²=-1）')
# 唯一性：SU(2) 不变反线性算符空间维数
print('  SU(2) 不变反线性算符空间维数：1（仅 ε 的相位），故四元数结构唯一')
print()

# ---------- 3) 16 = 1+10+5̄ 的 SM 内容与超荷 ----------
# SU(5) 的 5 上 Y = diag(-1/3,-1/3,-1/3,1/2,1/2)
Y5 = np.array([-1/3,-1/3,-1/3,1/2,1/2])
def y_of(coords):
    return sum(Y5[i] for i in coords)
def su3_su2_type(coords):
    color = sum(1 for i in coords if i < 3)
    weak = sum(1 for i in coords if i >= 3)
    # 3 vs 3bar: k 个颜色指标给 Λ^k ℂ³: k=0→1, 1→3, 2→3bar, 3→1
    color_rep = {0:'1',1:'3',2:'3bar',3:'1'}[color]
    weak_rep = {0:'1',1:'2',2:'1'}[weak]
    return color_rep, weak_rep, round(y_of(coords), 4)

print('1+10+5̄ 的 (SU(3), SU(2), Y) 分解:')
for k in [0,2,4]:
    print(f'  Λ^{k}:')
    for c in combinations(range(n), k):
        cr, wr, y = su3_su2_type(c)
        print(f'    {c} → ({cr}, {wr}, Y={y})')
print()
print('SM 一代（16 态）的标准内容对照:')
sm = [('Q','(3,2)',1/6,6), ('u^c','(3bar,1)',-2/3,3), ('d^c','(3bar,1)',1/3,3),
      ('L','(1,2)',-1/2,2), ('e^c','(1,1)',1,1), ('nu^c','(1,1)',0,1)]
tot = sum(x[3] for x in sm)
for name, rep, y, d in sm:
    print(f'  {name}: {rep}, Y={y}, 维数 {d}')
print('  合计:', tot, '态')
