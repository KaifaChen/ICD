# -*- coding: utf-8 -*-
r"""验证 order-one 公式（两点空间玩具）+ 找超荷约束的 2 维解。"""
import numpy as np

print('='*66)
print('A) 两点空间玩具：A=C⊕C, H=C², D=[[0,m],[m,0]], J=标准实结构')
print('='*66)
# 标准两点空间：H = C²，γ = diag(1,-1)，J = conj（反线性），D = [[0,m],[m̄,0]]
# A = C⊕C 对角作用；order-one: [[D,a], JbJ⁻¹]=0
m = 1.0
D = np.array([[0,m],[m,0]], dtype=complex)
J = np.eye(2)  # J(v)=conj(v)
gamma = np.diag([1.0,-1.0])
a = np.diag([1.0, 0.0])  # a = (1,0)∈C⊕C
b = np.diag([0.0, 1.0])  # b = (0,1)
# J b J⁻¹ = conj(b) = b（实）
DY = D@a - a@D
JbJ = b
C = DY@JbJ - JbJ@DY
print('[[D,a],JbJ⁻¹] =', C, '（应 = 0 使 order-one 成立）')
# 检查：两点空间的 order-one 要求 [[D,a],JbJ⁻¹]=0 对所有 a,b
# D=[[0,m],[m,0]], a=diag(1,0): [D,a] = [[0, -m],[m, 0]]·? 
print('  实际计算: [D,a] =', D@a-a@D)
print('  ⇒ 两点空间的标准 D 满足 order-one? ', np.allclose(C, 0))
print()

print('='*66)
print('B) 超荷约束的 2 维解空间')
print('='*66)
import numpy as np
from itertools import combinations
n = 5
basis = [[]] + [list(c) for k in range(1,n+1) for c in combinations(range(n),k)]
idx = {tuple(b): i for i,b in enumerate(basis)}
dim = 32; N2 = 16
even_idx = [i for i,b in enumerate(basis) if len(b)%2==0]
odd_idx  = [i for i,b in enumerate(basis) if len(b)%2==1]
S = np.zeros((dim,dim))
for i,b in enumerate(basis):
    comp = [x for x in range(n) if x not in b]
    perm = list(b)+comp; sgn=1
    for p in range(len(perm)):
        for q in range(p+1,len(perm)):
            if perm[p]>perm[q]: sgn=-sgn
    S[i, idx[tuple(comp)]] = sgn
Ydiag = np.array([-1/3,-1/3,-1/3,1/2,1/2])
Yop = np.zeros((dim,dim))
for i,b in enumerate(basis):
    Yop[i,i] = sum(Ydiag[x] for x in b)
Yee = Yop[np.ix_(even_idx, even_idx)]; Yoo = Yop[np.ix_(odd_idx, odd_idx)]
JYJ = S @ Yop @ S
JYJee = JYJ[np.ix_(even_idx, even_idx)]; JYJoo = JYJ[np.ix_(odd_idx, odd_idx)]
def order_one(M):
    K = M@Yoo - Yee@M
    C1 = K@JYJoo - JYJee@K
    K2 = M.conj().T@Yee - Yoo@M.conj().T
    C2 = K2@JYJee - JYJoo@K2
    return np.concatenate([C1.reshape(-1), C2.reshape(-1)])
T = np.zeros((2*N2*N2, 2*N2*N2))
for col in range(2*N2*N2):
    M = np.zeros((N2,N2), dtype=complex)
    if col < N2*N2: M.reshape(-1)[col] = 1.0
    else: M.reshape(-1)[col-N2*N2] = 1j
    v = order_one(M)
    T[:,col] = np.concatenate([v.real, v.imag])
u,s,vt = np.linalg.svd(T)
null = vt[np.sum(s>1e-8):]
print(f'  解空间实维数 = {len(null)}')
for k,vec in enumerate(null):
    # vec 是 512 实向量: 前 256 实部，后 256 虚部
    R = vec[:N2*N2].reshape(N2,N2); I = vec[N2*N2:].reshape(N2,N2)
    M = R + 1j*I
    print(f'  解 {k}: |M| 非零元 = {int(np.count_nonzero(np.abs(M)>1e-6))}; 对角元前 4 = {np.round(np.diag(M)[:4],4)}')
    # 检查是否与 S 的 even-odd 块相关
    print(f'     M 与 单位阵的差 = {np.abs(M-np.eye(N2)).max():.3e}')
