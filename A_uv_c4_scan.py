# -*- coding: utf-8 -*-
r"""A 类第一项：c4 参数扫描 → 无量纲 UV 比值 k_UV*ell_P = 1/sqrt(16 pi c4) = sqrt(Q)/(4 D sqrt(pi)) 的稳健性。
   S5b 核矩：K_eff=(L*+iν)Q^-1(L-iν)，L=A-Dk^2+ivk；
   c0=A^2/Q, c2=(v^2-2AD)/Q, c4=D^2/Q；8πG=1/(2c2)；k_UV=sqrt(c2/c4)。"""
import numpy as np
def moments(A,D,v,Q):
    c0=A*A/Q; c2=(v*v-2*A*D)/Q; c4=D*D/Q
    return c0,c2,c4
def uv_ratio(c4):
    return 1.0/np.sqrt(16*np.pi*c4)
rows=[]
for A in [-2,-1,-0.5,0,0.5,1,2]:
    for D in [0.1,0.25,0.5,1.0,2.0]:
        for v in [0.1,0.3,0.5,1.0,2.0]:
            for Q in [0.5,1.0,2.0]:
                c0,c2,c4=moments(A,D,v,Q)
                if c2<=0: continue
                r=uv_ratio(c4)
                rows.append((A,D,v,Q,r,c4/(c2*c2)))
rows=np.array(rows)
print('有效参数点:',len(rows))
r=rows[:,4]
print('k_UV*ell_P: min %.3f  max %.3f  中位 %.3f' % (r.min(),r.max(),np.median(r)))
print('  跨 %.1f 倍' % (r.max()/r.min()))
t=rows[:,5]
print('c4/c2^2: min %.3f  max %.3f  中位 %.3f' % (t.min(),t.max(),np.median(t)))
print('\n参考点(A=-1,D=0.5,v=0.3,Q=1): r=%.3f, c4/c2^2=%.3f' % (uv_ratio(moments(-1,0.5,0.3,1)[2]), moments(-1,0.5,0.3,1)[2]**0))
c0,c2,c4=moments(-1,0.5,0.3,1); print('  c0=%.3f c2=%.3f c4=%.3f' % (c0,c2,c4))
print('\n解析依赖: r = sqrt(Q)/(4 D sqrt(pi)) —— 只依赖 Q/D；扫描中 Q/D 跨 %.1f 倍' %
      ((rows[:,3]/rows[:,1]).max()/(rows[:,3]/rows[:,1]).min()))
print('\n判定: 定义通过（r 可算），但 r 是模型参数 (Q/D) 的函数，扫描跨 %.1f 倍 => 不是无参数预言。' % (r.max()/r.min()))
print('若把 S5b 参考参数当基准，r=0.28 意味着 UV 修正标度约 0.28 M_P（在 ell_P=sqrt(G) 的识别下）。')
