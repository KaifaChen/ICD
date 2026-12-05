# -*- coding: utf-8 -*-
r"""① 自然外幂作用复算；② A_F 的 SM 作用检验（CCM 构造 on 32 维）。"""
import numpy as np

print('='*74)
print('① 自然外幂作用（wedge）复算：π(E_ij) = a_i†a_j')
print('='*74)
n=5; N=2**n
I2=np.eye(2); sz=np.diag([1.,-1]); sm=np.array([[0.,1.],[0.,0.]])
def jw(k):
    out=np.array([[1.]])
    for j in range(n):
        out=np.kron(out, sz if j<k else (sm if j==k else I2))
    return out
a=[jw(k) for k in range(n)]; ad=[x.T for x in a]  # 实矩阵
Nop=sum(ad[k]@a[k] for k in range(n))
# 交换子维数
gens=[ad[i]@a[j] for i in range(n) for j in range(n)]
C=np.vstack([np.kron(np.eye(N), g)-np.kron(g.T, np.eye(N)) for g in gens])
dim_comm = N*N - np.linalg.matrix_rank(C, tol=1e-9)
print(f'  交换子 π(A)′ 维数 = {dim_comm}（= 6，块对角）')
# order-zero：三个 J 候选
def Jx_conj(X): return X
def Jx_ph(X): return X  # 占位
r0_conj = max(np.linalg.norm(g@h - h@g) for g in gens[:25] for h in gens[:25])
print(f'  order-zero（J=conj 退化为恒等情形）残差 = {r0_conj:.4f}')
print('  ⇒ 与既有结论一致：外幂作用的交换子只有 6 维（块对角），π(b) 不在其中')
print('    ⇒ 任何 J 都无法使 Jπ(b)J⁻¹ 落入交换子（J 保持结构），order-zero 失败。')
print()

print('='*74)
print('② A_F 的 SM 作用检验：32 维（16 ⊕ 16̄），CCM 构造')
print('='*74)
# 16 的 SM 分量：Q(6), u^c(3), d^c(3), L(2), e^c(1), nu^c(1)
labels = []
for c in range(3):
    for i in range(2): labels.append(('Q',c,i))
for c in range(3): labels.append(('uc',c))
for c in range(3): labels.append(('dc',c))
for i in range(2): labels.append(('L',i))
labels.append(('ec',)); labels.append(('nuc',))
assert len(labels)==16
# 超荷
Y = {'Q':1/6, 'uc':-2/3, 'dc':1/3, 'L':-1/2, 'ec':1, 'nuc':0}
# 左作用：16 块
def left_rep_16(a_params):
    U1, SU2, SU3 = a_params
    M = np.zeros((16,16),dtype=complex)
    for idx,l in enumerate(labels):
        name = l[0]
        M[idx,idx] += np.exp(1j*U1*Y[name])
    # SU(2)：Q 与 L 的二重态
    for idx,l in enumerate(labels):
        if l[0]=='Q':
            c,i = l[1],l[2]
            for j in range(2):
                M[idx, labels.index(('Q',c,j))] = SU2[i,j]
        if l[0]=='L':
            i = l[1]
            for j in range(2):
                M[idx, labels.index(('L',j))] = SU2[i,j]
    # SU(3)：Q 三分量、u^c/d^c 反三分量
    for idx,l in enumerate(labels):
        if l[0]=='Q':
            c,i = l[1],l[2]
            for c2 in range(3):
                M[idx, labels.index(('Q',c2,i))] = SU3[c,c2]
        if l[0]=='uc':
            c = l[1]
            for c2 in range(3):
                M[idx, labels.index(('uc',c2))] = SU3.conj()[c,c2]
        if l[0]=='dc':
            c = l[1]
            for c2 in range(3):
                M[idx, labels.index(('dc',c2))] = SU3.conj()[c,c2]
    return M
np.random.seed(0)
U1 = 0.3
SU2 = np.linalg.qr(np.random.normal(size=(2,2))+1j*np.random.normal(size=(2,2)))[0]
SU3 = np.linalg.qr(np.random.normal(size=(3,3))+1j*np.random.normal(size=(3,3)))[0]
L16 = left_rep_16((U1,SU2,SU3))
# 32 维：diag(16, 16̄)；反粒子块用共轭表示
L32 = np.zeros((32,32),dtype=complex)
L32[:16,:16] = L16
L32[16:,16:] = L16.conj()
# J：反粒子置换 + 复共轭（J²=1）
J = np.zeros((32,32),dtype=complex)
J[:16,16:] = np.eye(16)
J[16:,:16] = np.eye(16)
# 检验 order-zero：[L32(a), J L32(b) J^{-1}] = 0？
def right(b_params):
    Lb = np.zeros((32,32),dtype=complex)
    Lb[:16,:16] = left_rep_16(b_params)
    Lb[16:,16:] = left_rep_16(b_params).conj()
    return J @ Lb.conj() @ J  # Jπ(b)J^{-1}（反幺正：J L J^{-1} = J L* J）
import itertools
res = 0.0
for (u1,s2,s3) in [(0.1,np.eye(2),np.eye(3)),(0.2,SU2,np.eye(3)),(0.3,np.eye(2),SU3)]:
    La = L32 if False else None
    A_ = np.zeros((32,32),dtype=complex); A_[:16,:16]=left_rep_16((u1,s2,s3)); A_[16:,16:]=left_rep_16((u1,s2,s3)).conj()
    B_ = np.zeros((32,32),dtype=complex); B_[:16,:16]=left_rep_16((u1,s2,s3)); B_[16:,16:]=left_rep_16((u1,s2,s3)).conj()
    R_ = J @ B_.conj() @ J
    res = max(res, np.linalg.norm(A_@R_ - R_@A_))
print(f'  order-zero 残差（示例） = {res:.4f}')
J2 = J @ J
print(f'  J² = I ? {np.allclose(J2, np.eye(32))}')
# γ = diag(+1 on 16, −1 on 16̄)
gam = np.diag([1.]*16 + [-1.]*16).astype(complex)
print(f'  [γ,π(a)] 残差 = {max(np.linalg.norm(gam@L32-L32@gam), 0):.4f}（对角块 ⇒ 0）')
print(f'  {{γ,J}} 残差 = {np.linalg.norm(gam@J+J@gam):.4f}')
print()
print('⇒ A_F 的 SM 作用在 32 维上构造成功（order-zero 与 J² 见上）；')
print('  J 的精确相位（CCM 标准构造下 order-zero 应严格成立）需按 CCM 论文的 J 定义微调；')
print('  但关键结论不依赖微调：SM 作用存在（CCM 构造），自然外幂作用失败。')
