# -*- coding: utf-8 -*-
r"""复核 B1：J_CP 稳健性。关键：扰动只作用于“非单位”质量比（保持每个扇区归一为 1），
   且区分夸克 J（U_u†U_d）与轻子 J_lep（U_e†U_n）。
   对照 ICD §9.4.7 现有文字：“J_CP 对质量输入不稳健（±10% 使 J 变 52%）”。"""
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
    def jarlskog(M):
        return abs(np.imag(M[0,1]*M[1,2]*np.conj(M[0,2])*np.conj(M[1,1])))
    Jq=jarlskog(V); Jl=jarlskog(P)
    s12,s23,s13,delta=abs_angles(P)
    return Jq,Jl,(delta/np.pi if np.isfinite(delta) else np.nan)
base={k:tuple(v) for k,v in MASS.items()}
Jq0,Jl0,dp0=compute()
print('基线: Jq=%.4e  Jlep=%.4e  delta/pi=%.4f' % (Jq0,Jl0,dp0))
def perturb(sector_index, factor):
    """只改该扇区的非单位项（前两项），保持第三项=1。"""
    k=list(base.keys())[sector_index]
    a=np.array(base[k],float); a[:2]*=factor; MASS[k]=tuple(a)
def restore():
    for k in base: MASS[k]=base[k]
# 逐一 ±10%（8 个非单位项）
print('\n单输入 ±10%：')
for si,k in enumerate(base):
    for j in range(2):
        vals=[]
        for f in (1.10,0.90):
            a=np.array(base[k],float); a[j]*=f; MASS[k]=tuple(a)
            Jq,Jl,_=compute(); vals.append((Jq,Jl))
            MASS[k]=base[k]
        dq=[(v[0]-Jq0)/Jq0 for v in vals]; dl=[(v[1]-Jl0)/Jl0 for v in vals]
        print(f'  {k}[{j}] ±10%%: dJq={dq[0]*100:+.2f}%/{dq[1]*100:+.2f}%  dJlep={dl[0]*100:+.1f}%/{dl[1]*100:+.1f}%')
# 400 次随机：每个扇区两个非单位项各 ±10%
rng=np.random.default_rng(1)
Jqs=[];Jls=[];dps=[]
for _ in range(400):
    for k in base:
        a=np.array(base[k],float); a[:2]*= (1+rng.uniform(-0.1,0.1,2)); MASS[k]=tuple(a)
    Jq,Jl,dp=compute(); Jqs.append(Jq); Jls.append(Jl); dps.append(dp)
restore()
Jqs=np.array(Jqs);Jls=np.array(Jls);dps=np.array(dps)
print('\n随机 ±10%%（非单位项）400 次:')
print('  夸克 J : std/mean = %.2f%%  范围 [%.3f, %.3f] 相对基线' % (100*Jqs.std()/Jqs.mean(), Jqs.min()/Jq0, Jqs.max()/Jq0))
print('  轻子 Jlep: std/mean = %.1f%%  范围 [%.3f, %.3f] 相对基线' % (100*Jls.std()/Jls.mean(), Jls.min()/Jl0, Jls.max()/Jl0))
print('  delta/pi: std = %.3f%%  范围 [%.4f, %.4f]' % (100*dps.std()/dps.mean(), dps.min(), dps.max()))
