# -*- coding: utf-8 -*-
r"""检查味结构模型的质量矩阵：对角输入 vs 本征值。用 §2.4 的 Y_u 例。"""
import numpy as np
Y=np.array([[1.97e-5, 0.795+0.148j, 0.236-0.044j],
            [0.795+0.148j, 5.90e-3, 0.229+0.043j],
            [0.236-0.044j, 0.229+0.043j, 0.983]], dtype=complex)
ev=np.linalg.eigvalsh(Y@Y.conj().T)
ev=np.sqrt(np.sort(np.abs(ev)))
print('对角输入 (m_u/m_t, m_c/m_t, 1) =', (2e-5, 6e-3, 1))
print('Y_u 奇异值 =', ev)
print('奇异值比 =', ev/ev[-1])
# 若把对角元当成质量比，本征值应近似对角；检查偏差
print('最大奇异值 / 对角最大 =', ev[-1]/0.983)
