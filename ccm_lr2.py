# -*- coding: utf-8 -*-
r"""用非对称 m 重测 [L,R]：左 m 与右 m^T 是否对易。"""
import numpy as np
m=np.array([[1,2,3],[0,4,5],[0,0,6]],dtype=complex)  # 非对称
mL=m; mR=m.T.conj()
qL=np.array([[0,1],[1,0]],dtype=complex)
# 2x3 块：左 qL⊗m，右 I2⊗m^T
Lm=np.kron(qL,mL); Rm=np.kron(np.eye(2),mR)
print('||[qL⊗m, I⊗m^T]|| =',np.linalg.norm(Lm@Rm-Rm@Lm))
# 若左 m、右 I（右不作用），则对易
Rm2=np.eye(6,dtype=complex)
print('||[qL⊗m, I]|| =',np.linalg.norm(Lm@Rm2-Rm2@Lm))
# 结论：左、右不能同时对同一 3 指标非平凡作用
