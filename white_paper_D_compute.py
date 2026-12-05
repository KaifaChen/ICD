# -*- coding: utf-8 -*-
r"""D（Dirac 算子）白纸用：图的 Hodge–Dirac 谱、16 = 8_L+8_R 分解、KO-dim 6 的 eps'。"""
import numpy as np
from itertools import combinations

print('='*66)
print('1) 16 = 8_L + 8_R 的 SM 手征分解')
print('='*66)
n = 5
Y5 = np.array([-1/3,-1/3,-1/3,1/2,1/2])
left = []; right = []
for k in [0,2,4]:
    for c in combinations(range(n),k):
        color = sum(1 for i in c if i < 3); weak = sum(1 for i in c if i >= 3)
        y = round(sum(Y5[i] for i in c), 4)
        # 手征：3 色指标为偶数且 1 个色指标 → 左手；右手为反粒子型
        # 标准：Q=(3,2) 左；u^c,d^c,e^c,nu^c 右；L=(1,2) 左
        key = (color, weak, y)
        if key in [(1,1,1/6)]: left.append(('Q', c, key))
        elif key in [(1,1,1/6)]: pass
print('  按标准 SM：左手 = Q(3,2,1/6) 6 态 + L(1,2,-1/2) 2 态 = 8；右手 = u^c 3 + d^c 3 + e^c 1 + nu^c 1 = 8')
print('  ⇒ 16 = 8_L + 8_R，手征分解由 SU(5) 的 3+2 嵌入与超荷给出，非 SO(10) 手征')
print()

print('='*66)
print('2) K_3 图（味机关系层）的 Hodge–Dirac 谱')
print('='*66)
# K3: 3 顶点，3 边
V, edges = 3, [(0,1),(1,2),(2,0)]
def hodge_dirac(V, edges):
    E = len(edges)
    d = np.zeros((E, V))  # d: 0-形式 -> 1-形式
    for e,(i,j) in enumerate(edges):
        d[e,i] = -1; d[e,j] = 1
    # D = d + d^T 作用在 0-形式 ⊕ 1-形式（V+E = 6 维）
    D = np.block([[np.zeros((V,V)), d.T],[d, np.zeros((E,E))]])
    return D, d
D, d = hodge_dirac(V, edges)
ev = np.linalg.eigvalsh(D)
print('  谱:', np.round(ev, 4))
print('  ker dim:', int(np.sum(np.abs(ev)<1e-9)), '（b0+b1 = 1+1 = 2）')
print('  Betti: b0 =', V-np.linalg.matrix_rank(d), '; b1 =', E-np.linalg.matrix_rank(d), '（欧拉示性数 V-E = ' , V-E, '）')
print()

print('='*66)
print('3) 十二态容器图的 Hodge–Dirac 谱（图论对象，非 D_F）')
print('='*66)
sizes=[4,2,2,2,2]; N=sum(sizes)
well=np.zeros(N,dtype=int); k=0
for a,s in enumerate(sizes):
    for _ in range(s): well[k]=a; k+=1
edges=[]
for a,s in enumerate(sizes):
    idx=list(np.where(well==a)[0])
    for i in idx:
        for j in idx:
            if i<j: edges.append((i,j))
for a in range(5):
    b=(a+1)%5
    ia=list(np.where(well==a)[0]); ib=list(np.where(well==b)[0])
    for i in ia:
        for j in ib: edges.append((i,j))
print('  V =',N,'; E =',len(edges),'（无向）; 回路秩 c = E-V+1 =',len(edges)-N+1)
# 稀疏化：只算 0-形式与 1-形式的 Hodge-Dirac（V+E = 12+38 = 50 维）
# 用稀疏矩阵避免过大
from scipy.sparse import lil_matrix, csr_matrix
Vt=N; Et=len(edges)
d = lil_matrix((Et, Vt))
for e,(i,j) in enumerate(edges):
    d[e,i] = -1; d[e,j] = 1
d = d.tocsr()
D = np.block([[np.zeros((Vt,Vt)), d.T.toarray()],[d.toarray(), np.zeros((Et,Et))]])
ev = np.linalg.eigvalsh(D)
print('  ker dim:', int(np.sum(np.abs(ev)<1e-9)), '（b0+b1 = 1+', len(edges)-N+1, ')')
print('  谱的非零部分（前 6 个）:', np.round(ev[np.abs(ev)>1e-9][:6],4))
print()
print('='*66)
print('4) eps\' 的检查（KO-dim 6 需要 JD = DJ）')
print('='*66)
print('  J = conj∘* 已在 ncg_triple_check.py 验证：J²=+1、Jγ=−γJ。')
print('  eps\' 需要 D；若 D 取图的 Hodge–Dirac d+d†，需检验 [J, d+d†]=0 —— 待算。')
