# -*- coding: utf-8 -*-
r"""费米子 D 白纸：Cl(10) 结构核对（5 γ 是 Cl(5) 的一半；完整 Cl(10) 是偶维、有手征）。"""
import numpy as np

n = 5; N = 2**n
# Jordan-Wigner: a_k = (prod_{j<k} Z_j) ⊗ σ_- ; 用 2^n 维
I2 = np.eye(2)
sx = np.array([[0,1],[1,0]],dtype=complex)
sy = np.array([[0,-1j],[1j,0]])
sz = np.array([[1,0],[0,-1]],dtype=complex)
sm = np.array([[0,1],[0,0]],dtype=complex)
sp = sm.T

def op_at(k, op):
    # qubit k 在最高位（与二进制态对应：位 k = 1 表示占据）
    mats = [I2]*n
    mats[k] = op
    out = np.array([[1]],dtype=complex)
    for m in mats[::-1]:
        out = np.kron(out, m)
    return out

def jw(k):
    # a_k = (prod_{j<k} Z_j) s_-^{(k)}
    out = np.array([[1]],dtype=complex)
    for j in range(n):
        if j < k: out = np.kron(out, sz)
        elif j == k: out = np.kron(out, sm)
        else: out = np.kron(out, I2)
    return out

A = [jw(k) for k in range(n)]
Ad = [a.T.conj() for a in A]
# Cl(10) gamma: Gamma_k = a_k + a_k^dag, Gamma_{k+5} = i(a_k - a_k^dag)
Gam = []
for k in range(n):
    Gam.append(A[k] + Ad[k])
for k in range(n):
    Gam.append(1j*(A[k] - Ad[k]))
G = np.array(Gam)
print('='*72)
print('Cl(10) 核对：Γ_A (A=1..10)')
print('='*72)
ok = True
for i in range(10):
    for j in range(10):
        anti = Gam[i] @ Gam[j] + Gam[j] @ Gam[i]
        target = 2*(1 if i==j else 0)*np.eye(N)
        if not np.allclose(anti, target):
            ok = False
print('反对易 {Γ_A,Γ_B}=2δ_AB:', ok)
# 手征算子：体积元 Γ = Γ_1...Γ_10
vol = np.eye(N, dtype=complex)
for g in Gam: vol = vol @ g
print('体积元 Γ_1...Γ_10 = (−1)^N ?', np.allclose(vol, np.diag([(-1)**bin(x).count('1') for x in range(N)])))
print('Γ² = I ?', np.allclose(vol@vol, np.eye(N)))
print()
print('='*72)
print('5 γ（Q5 邻接）与 10 γ 的关系')
print('='*72)
Aop = sum(Gam[:5])   # Q5 邻接 = Σ_{k} (a_k + a_k^dag)
ev = np.linalg.eigvalsh(Aop)
print('邻接 A = Σ γ_k 的谱:', sorted(set(np.round(ev,6))))
print('⇒ 5 个 γ 生成 Cl(5)（奇维、无手征）；10 个 Γ 生成 Cl(10)（偶维、有手征）')
print('⇒ Q5 的邻接只是 Cl(10) 的"位置"半部，不是 Dirac 算子本身。')
print()
print('='*72)
print('结论')
print('='*72)
print('  评审的"奇维无指标"针对的是 5-γ 的图邻接；完整的 Cl(10) 有手征算子（体积元）。')
print('  但 Cl(10) 的 Dirac 算子需要 10 个内禀坐标/质量矩阵，不是 Q5 的邻接；')
print('  "费米子动力学"的正确对象是：有限三元组的 D_F（32×32 Hermitian）或 4D 旋量丛上的 D_4⊗16。')
