# -*- coding: utf-8 -*-
r"""T-B1 修正：模型 Y_matrix 读全局 MASS，扰动须改全局 MASS。"""
import numpy as np, runpy
g = runpy.run_path(r"E:\LOGIC AI\_集成推导\verify_flavor_model.py")
MASS=g['MASS']; phases=g['phases']; Y_matrix=g['Y_matrix']; U_of=g['U_of']; V_from=g['V_from']; abs_angles=g['abs_angles']
w0=np.array([1.0,0.4530,0.0577])
def compute():
    rho,m,theta_rel,ds_mass,theta_L,theta_nu = phases(w0)
    th_q=theta_rel
    Y={k: Y_matrix(k,m, th_q if k in ('u','d') else (theta_L if k=='e' else theta_nu)) for k in MASS}
    U={k: U_of(Y[k]) for k in MASS}
    V=V_from(U['u'],U['d']); P=V_from(U['e'],U['n'])
    J=abs(np.imag(V[0,1]*V[1,2]*np.conj(V[0,2])*np.conj(V[1,1])))
    s12,s23,s13,delta=abs_angles(P)
    return J,(delta/np.pi if np.isfinite(delta) else np.nan),abs(V[0,1]),abs(V[1,2]),abs(V[0,2]),s12**2,s23**2,s13**2
J0,dp0,*rest=compute()
print('基线: J=%.4e  delta/pi=%.4f' % (J0,dp0))
print('  |Vus|,|Vcb|,|Vub| = %.4f %.4f %.4f' % tuple(rest[:3]))
print('  sin2: %.4f %.4f %.4f' % tuple(rest[3:]))
rng=np.random.default_rng(42)
base={k:tuple(v) for k,v in MASS.items()}
Js=[]; dls=[]
for _ in range(200):
    for k in base:
        if k in ('u','d','e','n'):
            MASS[k]=tuple(np.array(base[k],float)*(1+rng.uniform(-0.1,0.1,3)))
    J,dp,*_=compute()
    Js.append(J); dls.append(dp)
for k in base: MASS[k]=base[k]
Js=np.array(Js); dls=np.array(dls)
print('\n四扇区质量输入 ±10%% 扰动 200 次:')
print('  J: 均值 %.3e, 标准差 %.3e, 范围 [%.3e, %.3e]' % (Js.mean(),Js.std(),Js.min(),Js.max()))
print('  delta/pi: 均值 %.4f, 标准差 %.4f, 范围 [%.4f, %.4f]' % (np.nanmean(dls),np.nanstd(dls),np.nanmin(dls),np.nanmax(dls)))
print('  J 相对离散度 = %.1f%%' % (100*Js.std()/Js.mean()))
