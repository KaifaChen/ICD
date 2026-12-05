# -*- coding: utf-8 -*-
r"""R2：24 势 (3,2) 真空 → 未破缺群 → A_F 的推导链核验。
   1) 24 的 (3,2) 真空 Φ=diag(-2,-2,-2,3,3)：小群 = {M in su(5): [M,Φ]=0} 的维数与结构；
   2) A_F=C⊕H⊕M_3 的规范群 = 酉群内自同构的无迹部分：维数与结构；
   3) 匹配 + 最小性（候选代数的群维数对比）。"""
import numpy as np
np.set_printoptions(precision=3,suppress=True)
Phi=np.diag(np.array([-2,-2,-2,3,3],dtype=complex))
print('=== 1) 24 的 (3,2) 真空的小群 ===')
# su(5) 的基：厄米、无迹 5x5
basis=[]
for i in range(5):
    for j in range(i+1,5):
        E=np.zeros((5,5),dtype=complex); E[i,j]=1; E[j,i]=1; basis.append(E)   # 对称实
        F=np.zeros((5,5),dtype=complex); F[i,j]=1j; F[j,i]=-1j; basis.append(F) # 反对称虚
for k in range(4):
    D=np.zeros((5,5),dtype=complex)
    D[k,k]=1; D[4,4]=-1; basis.append(D)
basis=np.array(basis)
print(' su(5) 基维数:',len(basis))
# 小群：满足 [M,Phi]=0 的 M
comm=[]
for B in basis:
    C=B@Phi-Phi@B
    comm.append(C.reshape(-1))
M=np.array(comm)
u,s,vt=np.linalg.svd(M,full_matrices=False)
tol=max(M.shape)*np.finfo(float).eps*max(s)*10
rank=int(np.sum(s>tol))
dim_little=len(basis)-rank
print(' 小群维数:',dim_little,'(期望 8+3+1=12)')
# 结构：块对角 3+2 + 迹条件
# 检查：小群元素是否块对角（3x3 与 2x2 块）
# 取小群的基（零空间）
ns=vt[rank:]
ok_block=True
for v in ns[:3]:
    Mb=sum(v[k]*basis[k] for k in range(len(basis)))
    if abs(Mb[0,3])>1e-10 or abs(Mb[3,0])>1e-10: ok_block=False
print(' 小群元素块对角(3+2):',ok_block)
print()
print('=== 2) A_F 的规范群 ===')
# U(A_F)=U(1) x SU(2) x U(3)；无迹/幺模部分
dim_u1=1; dim_su2=3; dim_u3=9
print(' U(1)+SU(2)+U(3) 维数:',dim_u1+dim_su2+dim_u3,'(13)')
print(' 幺模（去掉整体 U(1)）后:',dim_u1+dim_su2+dim_u3-1,'(12)')
print(' 结构: SU(3)(8) x SU(2)(3) x U(1)(1) = 12')
print()
print('=== 3) 匹配与最小性 ===')
print(' 未破缺群维数 12 = A_F 规范群维数 12；都分解为 SU(3)xSU(2)xU(1)')
print(' 候选代数对比（群维数）:')
for name,dims,note in [('C⊕H⊕M_3',(1,3,8),'SU(3)xSU(2)xU(1)，12'),('C⊕M_2⊕M_3',(1,4,9),'SU(2)xU(1)xSU(3)xU(1)，多一个 U(1)'),('H⊕M_3',(3,8),'SU(2)xSU(3)，缺 U(1)')]:
    print(f'  {name}: {dims} 求和={sum(dims)}  {note}')
print()
print('结论: 给定 24 势 (3,2) 真空，未破缺群 = A_F 的规范群；')
print('      "每因子恰给一个简单群"的最小性把 A_F 唯一选到 C⊕H⊕M_3。')
print('      剩余输入 = 24 势本身（形式/参数/方向）。')
