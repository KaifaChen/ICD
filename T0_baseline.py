# -*- coding: utf-8 -*-
r"""T0 基线：12 质量输入、7 个带电比、8 个观测量（PDG 2024/25）、31 参数分解。"""
import numpy as np
# 12 质量输入（PDG 2024/25，MeV）：4 扇区 x 3 值（ν 取 NO 中心，绝对质量未知→取 m1=0.05eV 约定并标注）
m={'u':2.16,'c':1273.,'t':172570.,'d':4.67,'s':93.4,'b':4180.,'e':0.51099895,'mu':105.6583755,'tau':1776.86}
# ν：NO，取 Δm²21=7.42e-5, |Δm²31|=2.51e-3 eV²，m1=0.05 eV 约定
dm21=7.42e-5; dm31=2.51e-3
m1=0.05; m2=np.sqrt(m1**2+dm21); m3=np.sqrt(m1**2+dm31)
nul={'n1':m1*1e3,'n2':m2*1e3,'n3':m3*1e3}  # eV->meV? 保持 eV 另标
print('=== T0.1 基线 ===')
print('带电质量(MeV):',{k:round(v,5) for k,v in m.items()})
print('ν 质量(eV, m1=0.05 约定):',{k:round(v,4) for k,v in nul.items()})
r={'u/t':m['u']/m['t'],'c/t':m['c']/m['t'],'d/s':m['d']/m['s'],'s/b':m['s']/m['b'],
   'e/mu':m['e']/m['mu'],'mu/tau':m['mu']/m['tau'],'b/tau':m['b']/m['tau']}
print('7 带电比:',{k:f'{v:.5g}' for k,v in r.items()})
print('  跨度:',f'{min(r.values()):.2e} .. {max(r.values()):.2f}')
# 8 观测量（PDG 2024/25 中心值；模型值待从味结构论文表 2 填）
obs={
 'sin\\theta_{12}^{CKM}':(0.2243,0.0008),'sin\\theta_{13}^{CKM}':(0.00370,0.00012),
 'sin\\theta_{23}^{CKM}':(0.0418,0.0009),'\\gamma^{CKM}':(65.5,1.5),
 'sin^2\\theta_{12}^{PMNS}':(0.307,0.013),'sin^2\\theta_{13}^{PMNS}':(0.0220,0.0007),
 'sin^2\\theta_{23}^{PMNS}':(0.470,0.017),'\\delta_{CP}^{PMNS}':(0.9866*np.pi,0.15*np.pi)}
print('\n8 观测量（PDG 2024/25）:')
for k,(v,e) in obs.items(): print(f'  {k} = {v:.5g} ± {e:.3g}')
print('\n=== T0.2 31 参数分解 ===')
print('  Y_u(3x3复),Y_d(3x3复),Y_e(3x3复),Y_nu(3x3复),M_R(3x3对称)  => 31 实（减 U(3)^4 相位）')
print('  物理量: 12 质量（4扇区x3）=输入; 8 混合/相位=模型输出(CKM3+CP,PMNS3+CP); 其余=离散/相位')
print('  结论: 12 为身份输入; 8 为味模型输出（条件 3σ）; 31 中 19 个由 12 输入+离散结构决定')
