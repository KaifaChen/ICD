# -*- coding: utf-8 -*-
r"""[J,D]=0 与 order-one 的联合约束分析。"""
import numpy as np
from itertools import combinations

n = 5
basis = [[]] + [list(c) for k in range(1,n+1) for c in combinations(range(n),k)]
idx = {tuple(b): i for i,b in enumerate(basis)}
dim = 32
N2 = 16
even_idx = [i for i,b in enumerate(basis) if len(b)%2==0]
odd_idx  = [i for i,b in enumerate(basis) if len(b)%2==1]

def hodge():
    S = np.zeros((dim,dim))
    for i,b in enumerate(basis):
        comp = [x for x in range(n) if x not in b]
        perm = list(b)+comp; sgn=1
        for p in range(len(perm)):
            for q in range(p+1,len(perm)):
                if perm[p]>perm[q]: sgn=-sgn
        S[i, idx[tuple(comp)]] = sgn
    return S
S = hodge()
A = S[np.ix_(even_idx, odd_idx)]   # even←odd
Bmat = S[np.ix_(odd_idx, even_idx)] # odd←even

print('='*70)
print('1) [J,D]=0 的约束：R = A Rᵀ B, I = A Iᵀ B')
print('='*70)
def op_dim(Mmat):
    # 解空间维数
    T = np.zeros((N2*N2, N2*N2))
    for i in range(N2):
        for j in range(N2):
            row = i*N2+j; T[row,row] += 1.0
            for k in range(N2):
                for l in range(N2):
                    T[row, l*N2+k] -= A[i,k]*Bmat[l,j]
    s = np.linalg.svd(T, compute_uv=False)
    return int(np.sum(s<1e-9))
dR = op_dim(None)
print(f'  实部 R 空间维数: {dR}/256；虚部 I 同 ⇒ 总实维数 {2*dR}/512')
print(f'  ⇒ 约束把 16×16 复矩阵从 512 实维压到 {2*dR} 实维')

print()
print('='*70)
print('2) order-one：取超荷 Y 作为 A 的生成元，检验 [[D,Y],JYJ⁻¹]=0')
print('='*70)
# 超荷 Y=diag(-1/3,-1/3,-1/3,1/2,1/2) 作用在 Λ•ℂ⁵ 上（作为导子）
Ydiag = np.array([-1/3,-1/3,-1/3,1/2,1/2])
Yop = np.zeros((dim,dim))
for i,b in enumerate(basis):
    Yop[i,i] = sum(Ydiag[x] for x in b)
print('超荷 Y 在 32 维空间上的本征值分布:')
print('  唯一值:', np.unique(np.round(np.diag(Yop),4)))
# J Y J^{-1}: J 反线性，Y 实对角 ⇒ J Y J^{-1} 作用在 Λ^k 上: S Y S^{-1}（实）
JYJ = S @ Yop @ S   # 因为 J = S∘conj，Y 实 ⇒ J Y J^{-1} = S Y S^{-1} = S Y S（S²=1）
print('  JYJ⁻¹ 与 Y 的关系: 差的最大元 =', np.abs(JYJ - Yop).max())
# order-one: [[D,a], J b J^{-1}] = 0，a=b=Y
# D = [[0,M],[M†,0]]
# [D,Y] = D Y - Y D；先看 Y 在偶/奇部的块
Yee = Yop[np.ix_(even_idx, even_idx)]
Yoo = Yop[np.ix_(odd_idx, odd_idx)]
Yeo = Yop[np.ix_(even_idx, odd_idx)]
Yoe = Yop[np.ix_(odd_idx, even_idx)]
print('  Y 的块: Yee 非零', int(np.count_nonzero(Yee)), '; Yoo 非零', int(np.count_nonzero(Yoo)),
      '; Yeo 非零', int(np.count_nonzero(Yeo)), '; Yoe 非零', int(np.count_nonzero(Yoe)))
# [D,Y] 的块：
# (even-even): -Yee-block? 先算 D@Y - Y@D
def build_D(M):
    D = np.zeros((dim,dim), dtype=complex)
    D[np.ix_(even_idx, odd_idx)] = M
    D[np.ix_(odd_idx, even_idx)] = M.conj().T
    return D
M0 = np.zeros((N2,N2), dtype=complex)
D0 = build_D(M0)
# 对一般的 M：线性算符 L(M) = [D,Y] 的 (even,odd) 块等
# 先算 M 的贡献：[[D,Y]] 的块 = M·Yoo - Yee·M （even-odd 块）等
# order-one: [[D,Y], JYJ⁻¹]=0
JYJee = JYJ[np.ix_(even_idx, even_idx)]
JYJoo = JYJ[np.ix_(odd_idx, odd_idx)]
JYJeo = JYJ[np.ix_(even_idx, odd_idx)]
JYJoe = JYJ[np.ix_(odd_idx, even_idx)]
print('  JYJ⁻¹ 的块: JYJee 非零', int(np.count_nonzero(JYJee)), '; JYJoo 非零', int(np.count_nonzero(JYJoo)),
      '; JYJeo 非零', int(np.count_nonzero(JYJeo)), '; JYJoe 非零', int(np.count_nonzero(JYJoe)))
# [D,Y] = [[-Yee? ...]] 具体：
# [[0,M],[M†,0]] · [[Yee,Yeo],[Yoe,Yoo]] - [[Yee,Yeo],[Yoe,Yoo]]·[[0,M],[M†,0]]
# = [[M Yeo, M Yoo - Yee M],[M† Yee - Yoo M†, M† Yeo? ...]]
def comm_DY(M):
    E = M @ Yeo
    F = M @ Yoo - Yee @ M
    G = M.conj().T @ Yee - Yoo @ M.conj().T
    H = M.conj().T @ Yeo
    return np.block([[E, F],[G, H]])
# 再右乘 JYJ⁻¹：C = [D,Y]·JYJ - JYJ·[D,Y] = 0
def order_one_matrix(M):
    C = comm_DY(M)
    return C @ JYJ - JYJ @ C
# 构造线性算符: M -> vec(order_one(M))，找核
N2c = N2*N2
Tm = np.zeros((dim*dim, N2c*2), dtype=complex)  # M 的实部虚部作未知
for a_ in range(N2c):
    e = np.zeros(N2c, dtype=complex); e[a_] = 1.0
    Mr = e.reshape(N2,N2).real
    Mi = e.reshape(N2,N2).imag
    for part, M_ in [('r', e.reshape(N2,N2))]:
        pass
# 直接用实线性系统：未知 = Re(M) 的 256 维与 Im(M) 的 256 维
T = np.zeros((2*dim*dim, 2*N2c))
for col in range(2*N2c):
    M = np.zeros((N2,N2), dtype=complex)
    if col < N2c:
        M.reshape(-1)[col] = 1.0
    else:
        M.reshape(-1)[col-N2c] = 1j
    C = order_one_matrix(M)
    v = np.concatenate([C.reshape(-1).real, C.reshape(-1).imag])
    T[:, col] = v
s = np.linalg.svd(T, compute_uv=False)
null_dim = int(np.sum(s < 1e-8))
print(f'  order-one（仅超荷）：解空间实维数 = {null_dim}/512')

# 合并两个约束
print()
print('='*70)
print('3) 联合约束：J-约束 + order-one')
print('='*70)
TJ = np.zeros((2*N2c, 2*N2c))
for col in range(2*N2c):
    M = np.zeros((N2,N2), dtype=complex)
    if col < N2c: M.reshape(-1)[col] = 1.0
    else: M.reshape(-1)[col-N2c] = 1j
    R, I = M.real, M.imag
    con = np.concatenate([(R - A@R.T@Bmat).reshape(-1), (I - A@I.T@Bmat).reshape(-1)])
    TJ[:, col] = con
Tall = np.vstack([TJ, T])
s = np.linalg.svd(Tall, compute_uv=False)
print(f'  联合解空间实维数 = {int(np.sum(s<1e-8))}/512')
print()
print('='*70)
print('4) 检验：SM 型汤川（3×3 代块对角）是否落在解空间内')
print('='*70)
# 16 基的顺序：even = [Λ0(1), Λ2(10), Λ4(5)]；取一个简单的 SM 型 M：
# M: even→odd，其中 even 的 16 态与 odd 的 16 态按 Hodge 配对
# 更直接：检验 M = 单位阵是否满足约束（前面已测单位阵满足 J-约束）
Meye = np.eye(N2, dtype=complex)
print('  M = 单位阵: J-约束残差 =', np.abs(Meye.real - A@Meye.real.T@Bmat).max(),
      '; order-one 残差 =', np.abs(order_one_matrix(Meye)).max())
Mdiag = np.diag(np.arange(1,N2+1)).astype(complex)
print('  M = 实对角: J-约束残差 =', np.abs(Mdiag.real - A@Mdiag.real.T@Bmat).max(),
      '; order-one 残差 =', np.abs(order_one_matrix(Mdiag)).max())
Mexpi = np.diag(np.exp(1j*np.arange(1,N2+1))).astype(complex)
print('  M = 复对角(相位): J-约束残差 =', np.abs(Mexpi.real - A@Mexpi.real.T@Bmat).max(),
      '; order-one 残差 =', np.abs(order_one_matrix(Mexpi)).max())
