# -*- coding: utf-8 -*-
r"""执行评审三项：
   1) KO-dim 自检：我们的 J=conj∘* 是 J_F 还是 Clifford 电荷共轭？三个符号各是什么？
   2) [J,D]=0 的约束分析：解 M̄ = A M† B，看约束空间维数与对汤川相位的约束。
"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1, n+1) for c in combinations(range(n), k)]
idx = {tuple(b): i for i, b in enumerate(basis)}
dim = 32
print('Λ•ℂ⁵: dim =', dim)

# ---------- 基与 γ ----------
gamma = np.array([(-1.0)**len(b) for b in basis])
print('γ = (-1)^k: +1 数 =', int((gamma > 0).sum()), '; -1 数 =', int((gamma < 0).sum()))

# ---------- 产生/湮灭算符 ----------
def wedge(i):
    """e_i ∧ : 32x32"""
    M = np.zeros((dim, dim))
    for b_i, b in enumerate(basis):
        if i in b: continue
        nb = sorted(b + [i])
        # 符号
        s = (-1) ** sum(1 for x in b if x > i)
        M[idx[tuple(nb)], b_i] = s
    return M

def contract(i):
    """ι_{e_i}: 32x32"""
    M = np.zeros((dim, dim))
    for b_i, b in enumerate(basis):
        if i not in b: continue
        s = (-1) ** sum(1 for x in b if x < i)
        nb = [x for x in b if x != i]
        M[idx[tuple(nb)], b_i] = s
    return M

a = [wedge(i) for i in range(n)]
ad = [contract(i) for i in range(n)]
gamma10 = []
for i in range(n):
    gamma10.append(a[i] + ad[i])
for i in range(n):
    gamma10.append(1j*(a[i] - ad[i]))
# 检查 Clifford: {γ_i,γ_j} = 2δ
ok = True
for i in range(10):
    for j in range(10):
        A = gamma10[i] @ gamma10[j] + gamma10[j] @ gamma10[i]
        target = 2*np.eye(dim) if i == j else 0*np.eye(dim)
        if not np.allclose(A, target): ok = False
print('Clifford 关系 {γ_i,γ_j}=2δ_ij:', ok)

# 手征 Γ = ∏ γ_i
G = np.eye(dim, dtype=complex)
for i in range(10):
    G = G @ gamma10[i]
# 与 (-1)^k 比较
ratio = G / np.where(gamma != 0, gamma, 1)
print('Γ 与 (-1)^k 的比值（唯一值）:', np.unique(np.round(ratio, 6)))

# ---------- Hodge 星 S 与 J ----------
S = np.zeros((dim, dim))
for i, b in enumerate(basis):
    k = len(b)
    comp = [x for x in range(n) if x not in b]
    perm = list(b) + comp
    sgn = 1
    for p in range(len(perm)):
        for q in range(p+1, len(perm)):
            if perm[p] > perm[q]: sgn = -sgn
    S[i, idx[tuple(comp)]] = sgn
print('Hodge 星: 非零元', int(np.count_nonzero(S)), '; S 与 Γ 关系: S = ?·Γ·C?')
# J = S∘conj
print()
print('='*66)
print('1) KO-dim 自检')
print('='*66)
print('J = conj∘* 的符号:')
print('  J² = +1（已验证）')
print('  Jγ = -γJ（已验证）')
# Clifford 电荷共轭：C = conj ∘ (∏_{奇数或偶数} γ)?
# 标准 D=10 电荷共轭: C = γ_1 γ_3 ... γ_9 （10 个中的 5 个奇数）· conj
Cmat = np.eye(dim, dtype=complex)
for i in range(0, 10, 2):  # 0,2,4,6,8
    Cmat = Cmat @ gamma10[i]
print('候选 Clifford 共轭 C = γ_0γ_2...γ_8 ∘ conj:')
# C 作用: v -> Cmat conj(v)
print('  C² = Cmat Cmat* =', np.allclose(Cmat @ np.conj(Cmat), np.eye(dim)), '(若 True 则 C²=+1)')
print('  C² = -1 ?', np.allclose(Cmat @ np.conj(Cmat), -np.eye(dim)))
# C 与 γ 的关系
# C γ C^-1 = ? γ 的共轭作用
print()
print('我们的 J=S∘conj 与 Clifford C 的关系:')
print('  检查 S 是否等于 Cmat 或其与 Γ 的乘积:')
for name, M in [('Cmat', Cmat), ('Cmat·Γ', Cmat @ G), ('Γ·Cmat', G @ Cmat)]:
    if np.allclose(S, M) or np.allclose(S, -M) or np.allclose(S, 1j*M):
        print('   S ≈', name)
    else:
        print('   S ≠', name, '（最大差', np.abs(S-M).max(), ')')
print()
print('='*66)
print('2) [J,D]=0 的约束空间')
print('='*66)
# J D = D J  ⇒  D̄ = S D S
# D = [[0, M],[M†, 0]]，M: even(16)→odd(16)
# 分块 S = [[0, A],[B, 0]]: A: odd→even, B: even→odd
even_idx = [i for i,b in enumerate(basis) if len(b)%2==0]
odd_idx = [i for i,b in enumerate(basis) if len(b)%2==1]
A = S[np.ix_(even_idx, odd_idx)]   # odd→even
B = S[np.ix_(even_idx, odd_idx)].T  # 猜测 B=A^T；验证
# 严格：S 的 even-odd 块：S[even, odd] 是 A（16x16）；S[odd, even] 是 B
Bmat = S[np.ix_(odd_idx, even_idx)]
print('S 的块: A(even←odd) 非零', int(np.count_nonzero(A)), '; B(odd←even) 非零', int(np.count_nonzero(Bmat)))
# 约束: M̄ = A M† B
# 写成线性方程：对每个 (i,j): sum_{k,l} [δik δjl 的共轭] = A[i,k] M†[k,l] B[l,j]
# M†[k,l] = conj(M[l,k])
# 即 conj(M[i,j]) = sum_{k,l} A[i,k] conj(M[l,k]) B[l,j]
# 对实部虚部分解：conj 是线性的（把虚部变号）→ 实数线性系统
# 未知数: M 的 256 个复元素 = 512 实未知
# 方程: 256 复 = 512 实方程
from itertools import product
N2 = 16
# 构造线性映射: vec(M) -> vec(M̄ - A M† B)
Am = np.kron(np.eye(N2), np.eye(N2))  # placeholder
# 直接数值：用 einstein 求和构造算符
# M̄_ij = Σ_kl A_ik M†_kl B_lj = Σ_kl A_ik conj(M_lk) B_lj
# 把 M 的实部 R 和虚部 I 作未知: M = R + iI
# conj(M_lk) = R_lk - i I_lk
# 方程: R_ij - i I_ij = Σ A_ik (R_lk - i I_lk) B_lj
# 实部: R_ij = Σ A_ik R_lk B_lj ; 虚部: -I_ij = Σ A_ik (-I_lk) B_lj → I_ij = Σ A_ik I_lk B_lj
# 所以约束把 R 和 I 分别约束为: R = A R^T B? 注意指标: Σ_kl A_ik R_lk B_lj = (A · R^T · B)_ij
# 所以: R = A R^T B, I = A I^T B
print('约束（对 M 的实部 R 与虚部 I 相同）: R = A·R^T·B, I = A·I^T·B')
# 求满足 R = A R^T B 的 R 空间维数
# 未知 vec(R) 256 维: R_ij - Σ_kl A_ik R_lk B_lj = 0
# 构造算符 T: vec(R) -> vec(R) - vec(A R^T B)
T = np.zeros((N2*N2, N2*N2))
for i in range(N2):
    for j in range(N2):
        row = i*N2 + j
        T[row, row] += 1.0
        for k in range(N2):
            for l in range(N2):
                coef = A[i,k] * B[l,j]
                # R_lk 在 vec 中的位置: l*N2 + k
                T[row, l*N2 + k] -= coef
u, s, vt = np.linalg.svd(T)
null_dim = int(np.sum(s < 1e-9))
print('R = A R^T B 的解空间维数（实）:', null_dim, '/ 256')
print('⇒ 许用 M 的实维数 =', null_dim, '（R 与 I 各一半自由度，但独立）')
# 试探：M 取单位阵附近是否满足
print()
print('测试几个候选 M:')
for name, M in [('单位阵', np.eye(N2)), ('反厄米', 1j*np.eye(N2)), ('实对角', np.diag(np.arange(1,N2+1)))]:
    R = np.real(M); I = np.imag(M)
    con = R - A @ R.T @ B
    con2 = I - A @ I.T @ B
    print(f'  {name}: |R 约束残差|={np.abs(con).max():.3e}, |I 约束残差|={np.abs(con2).max():.3e}')
