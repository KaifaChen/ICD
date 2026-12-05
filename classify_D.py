# -*- coding: utf-8 -*-
r"""分类 16 维 D 空间：12 维对角块的结构 + 4 维非对角块的支撑；并逐块测试夸克/轻子 Yukawa 是否被 order-one 禁止。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\recheck3.py", encoding="utf-8").read().split("w,V=np.linalg.eigh")[0])
w,V=np.linalg.eigh(G)
dim=int(np.sum(w<1e-8*max(w)))
basis=V[:,:dim]
Dmats=[(basis[:,k]@Harr).reshape(32,32) for k in range(dim)]
labels=[]
for c in range(3):
    for i in range(2): labels.append(f'Q{c}{i}')
for c in range(3): labels.append(f'uc{c}')
for c in range(3): labels.append(f'dc{c}')
for i in range(2): labels.append(f'L{i}')
labels+=['ec','nuc']
# 12 维对角部分：D11 的对角元支撑
diag_sols=[D for D in Dmats if np.linalg.norm(D[:16,16:])+np.linalg.norm(D[16:,:16])<1e-9]
print('对角解个数',len(diag_sols))
# 投影到 D11 对角元（16 个）与 D22 对角元
B=np.array([np.concatenate([np.diag(D[:16,:16]).real, np.diag(D[16:,16:]).real]) for D in diag_sols]).T
print('D11/D22 对角元矩阵秩',np.linalg.matrix_rank(B, tol=1e-8))
# 每个 sector 的 D11 对角值是否一致
sectors={'Q':range(0,6),'uc':range(6,9),'dc':range(9,12),'L':range(12,14),'ec':[14],'nuc':[15]}
for name,rng in sectors.items():
    vals=B[list(rng),:]
    print(name,'D11 对角行的秩',np.linalg.matrix_rank(vals, tol=1e-8),'  D22 行',np.linalg.matrix_rank(B[[i+16 for i in rng],:], tol=1e-8))
# 逐块测试：D = [[0,M],[M^dag,0]]，M 在指定块
P=[pi32(g) for g in gen]
def orderone_res(D):
    mx=0
    for A in P:
        for Bm in P:
            RB=R(gen[P.index(Bm)]) if False else None
    return None
# 更直接：用完整约束矩阵 G 的二次型检验
def res(D):
    v=D.reshape(-1)
    return float(np.real(v.conj()@G@v))
blocks={'Q-uc':(range(0,6),range(6,9)),'Q-dc':(range(0,6),range(9,12)),'L-ec':(range(12,14),[14]),'L-nuc':(range(12,14),[15]),
        'ec-ec':([14],[14]),'nuc-nuc':([15],[15]),'Q-Q':(range(0,6),range(0,6)),'uc-dc':(range(6,9),range(9,12))}
for name,(ri,rj) in blocks.items():
    D=np.zeros((32,32),dtype=complex)
    # 取块中一个元素
    i=list(ri)[0]; j=list(rj)[0]
    D[i,16+j]=1; D[16+j,i]=1
    print(f'{name}: order-one 残差 = {res(D):.3e}')
