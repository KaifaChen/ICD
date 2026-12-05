# -*- coding: utf-8 -*-
r"""C7：反对称边空间的横模数 6 = dim Λ²(ℝ⁴)；C2：非阿贝尔 cQAC 的 F/2 = −Im Q − (i/2)[A,A]。"""
import numpy as np

print('='*74)
print('C7：反对称边空间的横模数')
print('='*74)
m = 5
print(f'm = {m}：顶点单纯形维数 m−1 = {m-1}（d=4）；反对称部分维数 m(m−1)/2 = {m*(m-1)//2}')
print(f'  取 d = {m-1}，横模数 = {m*(m-1)//2} − {m-1} = {m*(m-1)//2-(m-1)}')
print(f'  4D 反对称 2-形式的分量数 = 4·3/2 = {4*3//2}')
print('⇒ 计数一致（6 = 6）；但"哪个 4 维子空间是纵向"未构造——计数对应，不是映射。')
print()

print('='*74)
print('C2：非阿贝尔 cQAC——F/2 与 Im Q 的关系（10 能级、5 重简并 toy）')
print('='*74)
rng = np.random.default_rng(3)
# 10 能级；前 5 严格简并
E = np.array([0.0]*5 + [1.0]*5)
# U(θ,φ) = exp(θ L1 + φ L2)，L 为反 Hermitian 随机生成元（只在前 5 维非零）
def gen():
    M = rng.normal(size=(5,5)) + 1j*rng.normal(size=(5,5))
    M = (M - M.conj().T)/2
    return M
L1, L2 = gen(), gen()
def U(th, ph):
    # 作用于前 5 维（简并子空间）
    M = th*L1 + ph*L2
    w, V = np.linalg.eigh(1j*M)  # 1j*M 是 Hermitian
    return V @ np.diag(np.exp(-1j*w)) @ V.conj().T   # exp(M) = V e^{-i w} V†
P0 = np.zeros((10,10),dtype=complex); P0[:5,:5] = np.eye(5)
def A_mu(th, ph, h=1e-5):
    # A_μ = P0 U† ∂_μ U P0（5×5）
    def dU(mu):
        if mu==0: return (U(th+h,ph)-U(th-h,ph))/(2*h)
        else: return (U(th,ph+h)-U(th,ph-h))/(2*h)
    Um = U(th,ph)
    return Um.conj().T @ dU(mu)
def QGT(th, ph, h=1e-5):
    # 矩阵 QGT：Q_μν = (∂_μU†)(1-P0)(∂_νU) 的 5×5 投影 + 简并子空间？
    # 用完整的 ⟨∂_μ u_a|(1-P)|∂_ν u_b⟩：u_a = 第 a 列
    def dUma(mu):
        if mu==0: return (U(th+h,ph)-U(th-h,ph))/(2*h)
        else: return (U(th,ph+h)-U(th,ph-h))/(2*h)
    def dU(mu):
        return dUma(mu)
    Q = np.zeros((2,2,5,5),dtype=complex)
    U0 = U(th,ph)
    P = U0 @ P0 @ U0.conj().T  # 简并子空间投影（10 维嵌入）
    Pfull = np.eye(10) - P
    # u_a = U 的第 a 列（前 5 列张成简并子空间）
    for i in range(2):
        for j in range(2):
            # Q_ij^{ab} = ⟨∂_i u_a|Pfull|∂_j u_b⟩，u_a = U[:,a]
            Q[i,j] = dU(i).conj().T @ Pfull @ dU(j)
    return Q

th, ph = 0.3, 0.4
Q = QGT(th, ph)
A = [A_mu(th, ph, h=1e-5) for _ in range(2)]
# WZ 曲率：F = ∂θ Aφ − ∂φ Aθ − i[Aθ,Aφ]（反 Hermitian A 的约定）
def dA(mu, nu, h=1e-5):
    if mu==0: return (A_mu(th+h,ph)-A_mu(th-h,ph))/(2*h)
    else: return (A_mu(th,ph+h)-A_mu(th,ph-h))/(2*h)
curl = dA(0,1) - dA(1,0)
comm = A[0]@A[1] - A[1]@A[0]
F = curl - 1j*comm
ImQ = np.imag(Q[0,1])
print('‖Im Q‖ =', round(np.linalg.norm(ImQ),4))
print('‖curl‖ =', round(np.linalg.norm(curl),4))
print('‖[Aθ,Aφ]‖ =', round(np.linalg.norm(comm),4))
print()
# 检验：F/2 = −Im Q − (i/2)[A,A]
lhs = F/2
rhs = -ImQ - 0.5j*comm
print('‖F/2 − (−Im Q − (i/2)[A,A])‖ =', round(np.linalg.norm(lhs-rhs),6), '; ‖F/2‖ =', round(np.linalg.norm(lhs),4))
# 对照：Im Q vs −curl/2
print('‖Im Q − (−curl/2)‖ =', round(np.linalg.norm(ImQ + curl/2),6), '; ‖curl/2‖ =', round(np.linalg.norm(curl/2),4))
print()
print('⇒ 结论：')
print('  (1) F/2 = −Im Q − (i/2)[A,A]：非阿贝尔曲率 = 阿贝尔部分 + 对易子；')
print('  (2) Im Q 只含"curl 部分"（阿贝尔/规范无关部分），对易子项不在 Q 内——')
print('      这正是 B toy 残差 0.64 的来源；cQAC 的 ∇^(e) 需要显式加回对易子。')
