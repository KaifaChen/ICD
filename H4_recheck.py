# -*- coding: utf-8 -*-
r"""H4 复算：Λ•ℂ⁵ 上的外代数 Dirac——用"新的"实结构（粒子-空穴共轭 J=Πγ·conj）重测 NCG 七公理。"""
import numpy as np

n = 5; N = 2**n
I2 = np.eye(2); sz = np.array([[1,0],[0,-1]],dtype=complex); sm = np.array([[0,1],[0,0]],dtype=complex)
def jw(k):
    out = np.array([[1]],dtype=complex)
    for j in range(n):
        if j < k: out = np.kron(out, sz)
        elif j == k: out = np.kron(out, sm)
        else: out = np.kron(out, I2)
    return out
a = [jw(k) for k in range(n)]
ad = [x.T.conj() for x in a]
num = [np.diag([bin(x).count('1') for x in range(N)])]
# 检查：a_k 的占据基是否与 |S> 一致（a_k 作用在基上下降占据）
# 用费米子数 N = Σ a†a
Nop = sum(x.T.conj() @ x for x in a)
print('Nop 对角?', np.allclose(Nop, np.diag(np.diag(Nop))))
print('Nop 谱:', sorted(set(np.round(np.diag(Nop),6))))
# gamma_j = a_j + a_j^dag
gam = [a[k] + ad[k] for k in range(n)]
print('gamma 反对易 {γ_i,γ_j}=2δ:', all(np.allclose(gam[i]@gam[j]+gam[j]@gam[i], 2*(i==j)*np.eye(N)) for i in range(n) for j in range(n)))
# 左作用：π(E_ij) = a_i^† a_j（一体外代数作用）
def pi(ai, aj):  # E_{ij}
    return ad[ai] @ a[aj]
# 粒子-空穴共轭：U = Π γ_j；J = U ∘ conj
U = np.eye(N, dtype=complex)
for g in gam: U = U @ g
U2 = U @ U
print('U² = I ?', np.allclose(U2, np.eye(N)))
J2 = U @ U.conj()   # J² = U·K U·K = U·U* 
print('J² = I ?', np.allclose(J2, np.eye(N)))
# 算符的 J 变换：J X J^{-1} = U X* U^{-1}（U 实正交）
def Jx(X):
    return U @ X.conj() @ U.T.conj()
print()
print('='*72)
print('H4 复算：Λ•ℂ⁵、A=M₅ 外幂作用、D=Σ(a_j+a_j^†)、γ=(−1)^k、J=U∘conj')
print('='*72)
# D
D = sum(gam)
print('{γ,D} 残差:', np.linalg.norm(((-1)**Nop)@D + D@((-1)**Nop)))
# 公理 (4) [γ,π(a)]=0
Npar = (-1)**Nop
r4 = max(np.linalg.norm(Npar@pi(i,j)-pi(i,j)@Npar) for i in range(n) for j in range(n))
print('[γ,π(a)] 最大残差:', r4)
# 公理 (1) order-zero：对每个 E_ij, E_kl
r0 = 0.0
for i in range(n):
    for j in range(n):
        for k in range(n):
            for l in range(n):
                c = pi(i,j) @ Jx(pi(k,l)) - Jx(pi(k,l)) @ pi(i,j)
                r0 = max(r0, np.linalg.norm(c))
print('order-zero 最大残差:', r0)
# 公理 (2) order-one：[[D,π(a)], Jπ(b)J^{-1}]
r1 = 0.0
for i in range(n):
    for j in range(n):
        for k in range(n):
            for l in range(n):
                c = (D@pi(i,j)-pi(i,j)@D) @ Jx(pi(k,l)) - Jx(pi(k,l)) @ (D@pi(i,j)-pi(i,j)@D)
                r1 = max(r1, np.linalg.norm(c))
print('order-one 最大残差:', r1)
# 公理 (3) {γ,D}=0 已算；JD=±DJ
JD = np.linalg.norm(U@D.conj() - D@U)
JDm = np.linalg.norm(U@D.conj() + D@U)
print('JD=-DJ 残差:', min(JD,JDm))
# Jγ=±γJ
Jg = np.linalg.norm(U@Npar.conj() - Npar@U); Jgm = np.linalg.norm(U@Npar.conj() + Npar@U)
print('Jγ=±γJ 残差:', min(Jg,Jgm))
print()
print('='*72)
print('对照：旧结果（J=conj）')
print('='*72)
def Jx_conj(X):
    return X.conj()
r0b = 0.0
for i in range(n):
    for j in range(n):
        for k in range(n):
            for l in range(n):
                c = pi(i,j) @ Jx_conj(pi(k,l)) - Jx_conj(pi(k,l)) @ pi(i,j)
                r0b = max(r0b, np.linalg.norm(c))
print('旧 J=conj: order-zero 最大残差:', r0b)
