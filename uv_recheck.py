# -*- coding: utf-8 -*-
r"""复核：k_UV*ell_P 是 Q/D 的函数，还是 sqrt(Q)/D 的函数？
   (1) 数值核矩验证 c0,c2,c4；
   (2) 同一 Q/D、不同 (Q,D) 的 r 对比；
   (3) 波动耗散 Q=2D 假设下的 r；
   (4) 解析式与敏感性。"""
import numpy as np
def kernel_moments(A,D,v,Q,kmax=2.0,pts=4001):
    k=np.linspace(-kmax,kmax,pts)
    L=(A-D*k**2)+1j*v*k
    K=(np.abs(L)**2)/Q           # nu=0 静态核
    # 拟合 K = c0 + c2 k^2 + c4 k^4
    M=np.vstack([np.ones_like(k),k**2,k**4]).T
    coef,*_=np.linalg.lstsq(M,K,rcond=None)
    return coef
A,D,v,Q=-1.0,0.5,0.3,1.0
c=kernel_moments(A,D,v,Q)
print('数值拟合 c0,c2,c4 =',np.round(c,6))
print('解析     A^2/Q,(v^2-2AD)/Q,D^2/Q =',[A*A/Q,(v*v-2*A*D)/Q,D*D/Q])
print()
r=lambda Q,D: np.sqrt(Q)/(4*np.sqrt(np.pi)*D)
print('=== (2) 同一 Q/D=2，不同 (Q,D)： ===')
for Q,D in [(1.0,0.5),(2.0,1.0),(4.0,2.0)]:
    print(f'  Q={Q}, D={D}: Q/D={Q/D:.1f}, r=1/sqrt(16 pi c4)={r(Q,D):.4f}')
print('  => r 随 (Q,D) 改变：不是 Q/D 的函数！')
print()
print('=== (3) 波动耗散 Q=2D 假设： ===')
for D in [0.1,0.5,1.0,2.0]:
    Q=2*D
    print(f'  D={D}, Q=2D: r={r(Q,D):.4f}')
print('  => 若 Q=2D，r 只剩 D 依赖。')
print()
print('=== (4) 解析式 ===')
print('  k_UV=sqrt(c2/c4)=(sqrt(v^2-2AD))/D ; ell_P=1/sqrt(16 pi c2)=sqrt(Q)/sqrt(16 pi (v^2-2AD))')
print('  r=k_UV*ell_P=sqrt(Q)/(4 sqrt(pi) D)  —— 依赖 sqrt(Q) 与 D，不是 Q/D。')
print('  敏感性: r ∝ sqrt(Q)/D；Q 减半 r 变 1/sqrt2；D 减半 r 变 2 倍。')
