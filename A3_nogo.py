# -*- coding: utf-8 -*-
r"""T-A3：谱机制 no-go 的定量部分。
   候选谱: Q5 {2k}, Q/g（代表值）, Hodge（整数）。
   自然映射: e^{-cE}, e^{-c sqrt(E)}，c 由标度律 RMS=0.7999（不引入新参数）。
   判据: 能否覆盖观测比的跨度（u/t=1.3e-5 .. b/tau=2.35）且各比值对上。"""
import numpy as np
RMS=0.7999
obs={'u/t':1.329e-5,'c/t':7.815e-3,'d/s':0.0500,'s/b':0.02234,'e/mu':0.004836,'mu/tau':0.05946,'b/tau':2.3525}
obs_inv={k:1/v for k,v in obs.items()}
# 候选谱
E_q5=np.array([0,2,4,6,8,10],dtype=float)
E_qg=np.array([0.05,0.1,0.15,0.35,0.6],dtype=float)  # Q=g-iF/2 代表谱（f=1）
E_hod=np.array([0,1,2,3,4,5],dtype=float)
def span(vals): 
    v=[x for x in vals if 0<x<=1]
    return max(v)/min(v)
print('=== T-A3.1 谱的可用比值范围 ===')
for name,E in [('Q5',E_q5),('Q-g',E_qg),('Hodge',E_hod)]:
    for mapn,f in [('e^{-cE}',lambda e:np.exp(-RMS*e)),('e^{-c√E}',lambda e:np.exp(-RMS*np.sqrt(e)))]:
        v=f(E)
        print(f'{name:6s} {mapn:9s}: 比值 {v.min():.3e}..{v.max():.3f}  跨度 {span(v):.2e} ({np.log10(span(v)):.2f} 量级)')
# 观测跨度
allv=list(obs.values())
print(f'\n观测 7 比值: {min(allv):.2e} .. {max(allv):.3f}  跨度 {max(allv)/min(allv):.2e} ({np.log10(max(allv)/min(allv)):.2f} 量级)')
# 每个观测比需要的 E（若 m/m0=e^{-cE}）
print('\n=== T-A3.2 各观测比所需 E（c=RMS=0.7999） ===')
for k,v in obs.items():
    if v<=1:
        E=-np.log(v)/RMS
        print(f'  {k:8s} = {v:.4g}  -> 需 E = {E:.2f}')
    else:
        E=-np.log(1/v)/RMS
        print(f'  {k:8s} = {v:.4g}  -> 需 E = {E:.2f} (取倒数)')
print('\nQ5 最大 E=10 -> e^{-8}=3.35e-4; u/t 需 E=14.1, e/mu 需 E=6.68, c/t 需 E=6.06')
print('=== 结论 ===')
print('若只用 Q5 谱 + 标度律映射：最大跨度 3.47 量级 < 观测 5.25 量级；')
print('u/t 需 E=14.1 超出 Q5 上限 10；匹配需 c>=1.28（新参数）或更大 E 谱。')
print('Q-g 谱（E<=0.6）与 Hodge 谱（E<=5）跨度更低，更不可能。')
