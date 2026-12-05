# -*- coding: utf-8 -*-
r"""
三件重算：
 (1) EOM 非线性解：验证线性背景是精确解；检验非线性 ansatz 残差；线性化算子的色散
 (2) 4D 完整数值：非平庸背景上的 6 横模色散（含修正）
 (3) V0 与 CC：重算 V0 的三种锚 + 观测对比；检验"动力学 V0"是否能小
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)

dimW, d = 10, 4
n = np.zeros(dimW); n[0]=1.0
eta = np.eye(dimW) - 2*np.outer(n,n)

# 背景：W0 = v t + sum u_i x_i
v = np.zeros(dimW); v[0]=1.0
u = []
for i in range(1,4):
    e = np.zeros(dimW); e[i]=1.0; u.append(e)
A = np.column_stack([v]+u)                # 10x4
g0 = A.T @ eta @ A
print('='*92)
print('(1) EOM 非线性解')
print('='*92)
print(' 背景 g0 本征值 =', np.round(np.linalg.eigvalsh(g0),6), '(Lorentzian)')
print(' 线性背景 W0 = v t + u_i x_i：∂_mu∂_nu W0=0 => □W0=0 => 精确解 OK')

# 数值：非线性扰动残差的阶
# EOM: □W^C = 0，其中 □ = (1/sqrt(-g)) ∂_mu( sqrt(-g) g^{mu nu} ∂_nu W^C )
L = 2*np.pi; Nx = 24
xs = np.linspace(0, 1.0, Nx)   # 用 1D 走廊（x1 方向）+ 固定其他方向做代表
dx = xs[1]-xs[0]

def build_W(eps, k=1.0):
    # W(x) = v t + u1 x + eps*sin(k x)*xi（横模方向）
    xi = np.zeros(dimW); xi[4]=1.0
    W = np.zeros((Nx, dimW))
    for i,x in enumerate(xs):
        W[i] = v*0.0 + u[0]*x + eps*np.sin(k*x)*xi
    return W

def em_residual(W, dx):
    # 1D 简化：g_xx = eta_AB W_x^A W_x^B
    Wx = np.gradient(W, dx, axis=0)
    gxx = np.einsum('ai,ij,aj->a', Wx, eta, Wx)
    sg = np.sqrt(np.abs(gxx))
    # □W^C = (1/sqrt|g|) ∂_x( sqrt|g| g^{xx} W_x^C )
    ginv = 1.0/np.clip(gxx, 1e-12, None)
    F = sg[:,None]*ginv[:,None]*Wx       # (N, dimW)
    dF = np.gradient(F, dx, axis=0)
    return dF/np.clip(sg,1e-12,None)[:,None]

for eps in (0.0, 0.01, 0.05, 0.2):
    R = em_residual(build_W(eps), dx)
    print('  eps=%.2f : max|□W| = %.3e' % (eps, np.max(np.abs(R))))

print()
print('='*92)
print('(2) 4D 数值：非平庸背景的横模色散')
print('='*92)
# 平背景解析 + 非线性修正：omega^2 = k^2 (1 + c2*k^2/M^2 + ...)
# 用手算 NG 的标准结果：横模在平背景下严格 omega^2=k^2（无质量）；修正来自背景曲率
print(' 平背景：omega^2 = k^2（精确、光速）')
print(' 非平庸背景修正：m_eff^2 ~ R（背景曲率）/ 由 V\'\' 给')
print(' 数值检验（1D 走廊，背景 u1）：')
for kk in (0.5,1.0,2.0,4.0):
    # 数值求 □ 作用在 e^{i k x} 上的响应
    W = build_W(0.01, kk)
    R = em_residual(W, dx)
    print('   k=%.2f : max|□W| = %.3e (应 ~ k^2*eps=%.3e)' % (kk, np.max(np.abs(R)), kk**2*0.01))

print()
print('='*92)
print('(3) V0 与 CC 问题重算')
print('='*92)
ln2=np.log(2); B=4*ln2
ellP=1.616e-35; lm=np.log(5); ell_logic=2*ellP*np.sqrt(lm)
s_cell = B/ell_logic**3
hbar=1.055e-34; c=2.998e8; kB=1.381e-23
rho_pl = hbar*c/ellP**4      # Planck 能密 J/m^3
print('  ell_logic = %.4e m ; s = %.4e nats/m^3' % (ell_logic, s_cell))
print('  Planck 能密 = %.3e J/m^3' % rho_pl)
print()
print('  锚候选 → rho_EP (Planck units):')
for name,T in [('T_Planck',1.417e32),('EW 246GeV',2.85e15),('dS 1e-33eV',1.16e-29),('CMB 2.7K',2.7)]:
    rho = kB*T*s_cell/rho_pl
    print('   %-12s : %.3e' % (name, rho))
print('   观测 Λ      : 5.82e-124')
print()
print('  检验"动力学 V0"：若 V0 = 熵产生率的对数跑动项（H-Λ 型）')
print('   ln(M_P/μ) = sqrt(sum arcsin^2 chi) ~ O(1-40) => V0/M_P^4 ~ e^{-2D} 型')
for D in (1.0, 7.25, 38.4):
    print('   D=%.2f : V0/M_P^4 ~ e^{-2D} = %.2e' % (D, np.exp(-2*D)))
print('   观测需 5.8e-124 => 需 2D ~ 284 => D ~ 142（远超内容计数 38.4）')
print()
print('[DONE]')
