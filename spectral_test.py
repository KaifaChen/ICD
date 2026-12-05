# -*- coding: utf-8 -*-
r"""候选谱检验：Q5 图 + 标度律 / Q-g 谱 能否给出质量比。"""
import numpy as np
RMS=0.7999  # 论文的条件性 universal RMS (R*)
# (a) Q5 超立方体谱 E=2k, k=0..5
E=np.array([2*k for k in range(6)],dtype=float)
D=RMS*np.sqrt(E)
m=np.exp(-D)
print('Q5+标度律: E=',E)
print('  D=',np.round(D,3))
print('  m/m0=',np.round(m,4))
# 观测质量比（PDG 2024/25）
obs={'u/t':1.329e-5,'c/t':7.815e-3,'d/s':0.05,'s/b':0.02234,'e/mu':0.004836,'mu/tau':0.05946,'b/tau':2.3525}
print('观测比值:',obs)
print('Q5 给出的比值范围:',f'{m.min():.4f} .. {m.max():.4f}')
print('观测范围:',f'{min(obs.values()):.2e} .. {max(obs.values()):.2f}')
# (b) Q=g-iF/2 的代表谱：g 迹=1/2（论文 tr g=1/2），F 反对称 rank4 强度 f
trg=0.5
for f in [0.0,0.1,0.5,1.0]:
    g=np.eye(5)*trg/5
    F=np.zeros((5,5),complex)
    # 两个 2x2 块 + 0
    for a,b in [(0,1),(2,3)]:
        F[a,b]=f; F[b,a]=-f
    Q=g-0.5j*F
    ev=np.linalg.eigvals(Q)
    print(f'f={f}: Q 谱 |λ| =',np.round(np.abs(ev),4))
