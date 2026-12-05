# -*- coding: utf-8 -*-
r"""T-A1 快速检验：Q5 谱能否系统性对上质量比（无新参数）。
   对每个观测比，找最近 Q5 特征值，反推 c；看 c 是否单一。"""
import numpy as np
E=np.array([0,2,4,6,8,10],dtype=float)
obs={'u/t':1.329e-5,'c/t':7.815e-3,'d/s':0.0500,'s/b':0.02234,'e/mu':0.004836,'mu/tau':0.05946,'b/tau':2.3525}
print('比值        需要E    最近E  反推c=Eneed/Enear')
cs=[]
for k,v in obs.items():
    vv=v if v<=1 else 1/v
    need=-np.log(vv)/0.7999
    near=E[np.argmin(np.abs(E-need))]
    c=need/near if near>0 else float('nan')
    cs.append(c)
    print(f'{k:8s} {need:8.2f}  {near:5.1f}  {c:8.3f}' + ('  (E=0 异常)' if near==0 else ''))
cs=np.array(cs); cs=cs[np.isfinite(cs)&(cs>0)]
print('\nc 范围: %.3f .. %.3f  比值 %.2f 倍' % (cs.min(),cs.max(),cs.max()/cs.min()))
print('若固定 c=0.7999（标度律），则只有“需要E≈0.8*Enear”的比才能对上；')
print('实际 c 散布 ±%.0f%% —— 不是单一常数 => Q5 谱不能系统性给质量比（无新参数）。' % (100*(cs.std()/cs.mean())))
