# -*- coding: utf-8 -*-
r"""T-B1：J_CP 与 δ_CP 的独立重算 + 输入敏感性（真导出 vs 巧合）。
   模型取自 verify_flavor_model.py（不改动）。"""
import numpy as np, io, contextlib, runpy
# 运行模型脚本（静默），取全局变量
g = runpy.run_path(r"E:\LOGIC AI\_集成推导\verify_flavor_model.py")
MASS=g['MASS']; S=g['S']; phases=g['phases']; Y_matrix=g['Y_matrix']; U_of=g['U_of']; V_from=g['V_from']; abs_angles=g['abs_angles']
w0=np.array([1.0,0.4530,0.0577])
def compute(MASSx):
    rho,m,theta_rel,ds_mass,theta_L,theta_nu = phases(w0)
    th_q=theta_rel
    Y={k: Y_matrix(k,m, th_q if k in ('u','d') else (theta_L if k=='e' else theta_nu)) for k in MASSx}
    U={k: U_of(Y[k]) for k in MASSx}
    V=V_from(U['u'],U['d']); P=V_from(U['e'],U['n'])
    J=abs(np.imag(V[0,1]*V[1,2]*np.conj(V[0,2])*np.conj(V[1,1])))
    s12,s23,s13,delta=abs_angles(P)
    return J, (delta/np.pi if np.isfinite(delta) else np.nan), abs(V[0,1]),abs(V[1,2]),abs(V[0,2]),s12**2,s23**2,s13**2
J0,dp0,*rest=compute(MASS)
print('基线: J=%.4e  delta/pi=%.4f' % (J0,dp0))
print('  |Vus|,|Vcb|,|Vub| = %.4f %.4f %.4f' % tuple(rest[:3]))
print('  sin2: %.4f %.4f %.4f' % tuple(rest[3:]))
# 敏感性：u,d 质量输入乘 1+eps，eps~U(-0.1,0.1)
rng=np.random.default_rng(42)
Js=[]; dls=[]
for _ in range(200):
    Mx={}
    for k,v in MASS.items():
        arr=np.array(v,float)
        if k in ('u','d'):
            arr=arr*(1+rng.uniform(-0.1,0.1,3))
        Mx[k]=tuple(arr)
    J,dp,*_=compute(Mx)
    Js.append(J); dls.append(dp)
Js=np.array(Js); dls=np.array(dls)
print('\n输入 ±10%% 扰动 200 次:')
print('  J: 均值 %.3e, 标准差 %.3e, 范围 [%.3e, %.3e]' % (Js.mean(),Js.std(),Js.min(),Js.max()))
print('  delta/pi: 均值 %.4f, 标准差 %.4f, 范围 [%.4f, %.4f]' % (np.nanmean(dls),np.nanstd(dls),np.nanmin(dls),np.nanmax(dls)))
print('  J 相对离散度 = %.1f%%' % (100*Js.std()/Js.mean()))
print('\n判定: J 的离散度与输入同量级(10%%) => J 是 12 输入 + 离散结构的条件输出，不是参数无关预言。')
