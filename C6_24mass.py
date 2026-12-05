# -*- coding: utf-8 -*-
r"""C6：24 势在 (3,2) 真空的 Hessian 与规范玻色子质量（标准 GG 计算）。"""
import numpy as np

# ---------- SU(5) 生成元（24 个，反 Hermitian，Tr(TT)=1/2）----------
N = 5
def basis():
    T = []
    # 对角（Cartan）：4 个
    for k in range(N-1):
        M = np.zeros((N,N),dtype=complex)
        for i in range(k+1): M[i,i] = 1.0
        M[k+1,k+1] = -(k+1)
        M = M/np.sqrt(2*(k+1)*(k+2))
        T.append(M.astype(complex))
    # 非对角：20 个（对称 + 反对称，实组合）
    for i in range(N):
        for j in range(i+1,N):
            S = np.zeros((N,N),dtype=complex); S[i,j]=0.5; S[j,i]=0.5
            A = np.zeros((N,N),dtype=complex); A[i,j]=-0.5j; A[j,i]=0.5j
            T.append(S); T.append(A)
    return T
T = basis()
assert len(T)==24
# 归一化检查 Tr(T_a T_b) = δ/2
G = np.array([[np.trace(T[a]@T[b]).real for b in range(24)] for a in range(24)])
print('Tr(TT) 矩阵 ≈ 0.5 I:', np.allclose(G, 0.5*np.eye(24), atol=1e-12))

# ---------- VEV：Φ₀ = v diag(2,2,2,-3,-3)/√30 ----------
v = 1.0
Phi0 = v*np.diag([2,2,2,-3,-3])/np.sqrt(30)
print('Tr Φ₀² = v² ?', np.isclose(np.trace(Phi0@Phi0).real, v**2))

# ---------- 势 ----------
def V(phi, m2, a, b):
    Phi = sum(phi[k]*T[k] for k in range(24))
    tr2 = np.trace(Phi@Phi).real
    tr4 = np.trace(Phi@Phi@Phi@Phi).real
    return -0.5*m2*tr2 + 0.25*a*tr2*tr2 + 0.5*b*tr4

# φ₀ 的坐标：Phi0 = Σ φ0_k T_k
phi0 = np.array([2*np.trace(Phi0@T[k]).real for k in range(24)])  # 因 Tr(T_aT_b)=δ/2 ⇒ φ_a = 2Tr(ΦT_a)
Phi_check = sum(phi0[k]*T[k] for k in range(24))
print('φ₀ 重构 Φ 的误差:', np.max(np.abs(Phi_check-Phi0)))

# ---------- 参量选择：使 (3,2) 为极小 ----------
# 条件：∂V/∂φ = 0 在 φ₀；用 ∂V/∂TrΦ² 与 TrΦ⁴ 的关系选 (m2,a,b)
# 解析：V = -m2/2 t2 + a/4 t2² + b/2 t4；在 t2=v²、t4=7v⁴/15 处驻定。
# dV/dφ|φ0 = -m2 Φ + a t2 Φ + b Φ³ = 0（矩阵方程）——在 VEV 上逐元成立，给 m2 与 a,b 的关系。
# 取 a=0.1, b=0.5（保证 3+2 最小，见 §5.5.3），解 m2 使驻定：
a, b = 0.1, 0.5
t2 = v**2
Phi3 = Phi0@Phi0@Phi0
# m2 Φ0 = a t2 Φ0 + b Φ0³ ⇒ 取与 Φ0 的内积：m2 = a t2 + b Tr(Φ0⁴)/Tr(Φ0²)
m2 = a*t2 + b*np.trace(Phi3@Phi0).real/np.trace(Phi0@Phi0).real
print(f'm2 = {m2:.6f}, a={a}, b={b}')
# 驻定检查：梯度
grad = np.array([np.trace(((-m2*Phi0 + a*t2*Phi0 + b*Phi3))@T[k]).real*2 for k in range(24)])
print('梯度最大分量:', np.max(np.abs(grad)))

# ---------- Hessian（数值二阶差分）----------
h = 1e-5
H = np.zeros((24,24))
for i in range(24):
    for j in range(24):
        if i<=j:
            e = np.zeros(24); ei=np.zeros(24); ej=np.zeros(24)
            ei[i]=h; ej[j]=h
            Vpp = V(phi0+ei+ej,m2,a,b); Vpm = V(phi0+ei-ej,m2,a,b)
            Vmp = V(phi0-ei+ej,m2,a,b); Vmm = V(phi0-ei-ej,m2,a,b)
            H[i,j] = (Vpp-Vpm-Vmp+Vmm)/(4*h*h)
            H[j,i] = H[i,j]
ev = np.linalg.eigvalsh(H)
print()
print('Hessian 本征值（排序）:')
for x in np.round(ev,6): print('  ',x)
nzero = np.sum(np.abs(ev)<1e-8)
print(f'零模数 = {nzero}（应为 12：X,Y 方向的 Goldstone，被吃掉）')

# ---------- 规范玻色子质量（X,Y）----------
# M²_ab = 2 g² Tr([T_a,Φ0][T_b,Φ0])（配合 (1/2)M²A² 归约）
M2 = np.zeros((24,24))
for i in range(24):
    for j in range(24):
        M2[i,j] = 2*np.trace((T[i]@Phi0-Phi0@T[i])@(T[j]@Phi0-Phi0@T[j])).real
evM = np.linalg.eigvalsh(M2)
print()
print('规范玻色子质量² 谱（g=1）:')
print('  非零:', np.round([x for x in evM if x>1e-8],6))
print('  （理论 m_X² = (5/6) v² =', 5/6, '）')

# ---------- 质量比 ----------
print()
print('='*70)
print('C6 结论')
print('='*70)
phys = [x for x in ev if x>1e-8]
print('物理标量质量²（v=1, a=0.1, b=0.5）:', np.round(phys,6))
print('规范玻色子 m_X² =', np.round([x for x in evM if x>1e-8][0],6), '（g=1）')
print('标量/规范比:', np.round(np.array(phys)/ (5/6),4))
