# -*- coding: utf-8 -*-
r"""修正版：Yukawa 块必须是 SM 不变的（色 δ、弱 ε），不是随机满块。
   重算 one-form 空间与 Higgs 投影。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\B1_inner_fluct.py", encoding="utf-8").read().split("print('内涨落 one-form 空间维数")[0])
# SM 不变的 Yukawa 质量矩阵：Q(c,i)-uc(c') = delta_cc' vu_i；Q-dc 同；L-ec = ve_i；L-nuc = vnu_i；nuc-nuc = mR
vu=np.array([0.7,0.3]); vd=np.array([0.2,0.9]); ve=np.array([0.4,0.6]); vnu=np.array([0.8,0.1])
mR=0.5
M16=np.zeros((16,16),dtype=complex)
for c in range(3):
    for i in range(2):
        M16[idx(('Q',c,i)),idx(('uc',c))]=vu[i]
        M16[idx(('Q',c,i)),idx(('dc',c))]=vd[i]
for i in range(2):
    M16[idx(('L',i)),idx(('ec',))]=ve[i]
    M16[idx(('L',i)),idx(('nuc',))]=vnu[i]
M16[idx(('nuc',)),idx(('nuc',))]=mR
D=np.zeros((32,32),dtype=complex); D[:16,16:]=M16; D[16:,:16]=M16.conj().T
# 代数元素
algs=[]
for g in gen: algs.append(pi32(g)); algs.append(1j*pi32(g))
forms=[]
for A in algs:
    for B in algs:
        forms.append(A@(D@B-B@D))
F=np.array([f.reshape(-1) for f in forms]).T
u,s,vt=np.linalg.svd(F,full_matrices=False)
tol=max(F.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol)); basis=vt[:rank].conj().T
print('SM 不变 D：one-form 空间（复）=',rank)
# Higgs 投影
def proj_rank(positions):
    cols=[]
    for k in range(rank):
        C=(F@basis[:,k]).reshape(32,32)[:16,16:]
        v=np.array([C[i,j] for i,j in positions])
        cols.append(np.concatenate([v.real,v.imag]))
    Mm=np.array(cols).T
    return np.linalg.matrix_rank(Mm,tol=1e-8)
pos_up=[(idx(('L',i)),idx(('ec',))) for i in range(2)]+[(idx(('ec',)),idx(('L',i))) for i in range(2)]
pos_dn=[(idx(('L',i)),idx(('nuc',))) for i in range(2)]+[(idx(('nuc',)),idx(('L',i))) for i in range(2)]
print('H_u 投影（实）=',proj_rank(pos_up))
print('H_d 投影（实）=',proj_rank(pos_dn))
# 也看 Q-uc 与 Q-dc 位置（上型/下型场的 Higgs 通道）
pos_qu=[(idx(('Q',c,i)),idx(('uc',c2))) for c in range(3) for i in range(2) for c2 in range(3)]
pos_qd=[(idx(('Q',c,i)),idx(('dc',c2))) for c in range(3) for i in range(2) for c2 in range(3)]
print('Q-uc 块投影（实）=',proj_rank(pos_qu))
print('Q-dc 块投影（实）=',proj_rank(pos_qd))
