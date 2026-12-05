# -*- coding: utf-8 -*-
r"""P2：在 A_LR 双模上搜索 E^0 的正确作用（使 order-zero 成立），再跑 order-one 与 Yukawa 块投影。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_ALR.py", encoding="utf-8").read().split("for mode in")[0])
# gen_E: 19 个生成元（H_L 4、H_R 4、M_3 9、B-L 2）
print('gen_E', len(gen_E))
cands = {
 'conj':  lambda A: A.conj(),
 'neg':   lambda A: -A,
 'T':     lambda A: A.T,
 'negT':  lambda A: -A.T,
 'dag':   lambda A: A.conj().T,
 'negdag':lambda A: -A.conj().T,
 'qbar':  None,
}
# 四元数共轭（对 2x2 块）；对非 2x2 的生成元（M_3、B-L）不适用——只对 H 生成元
def qbar_block(A):
    # 只处理 2x2 块嵌入：H 生成元在 L/Q 或 R/U 块
    M=A.copy()
    # 找 2x2 子块
    for off,n in [(0,2),(2,6),(8,2),(10,6)]:
        pass
    return M
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def pi32(A,A0):
    M=np.zeros((32,32),dtype=complex); M[:16,:16]=A; M[16:,16:]=A0; return M
best=None
for name,f in cands.items():
    if f is None: continue
    P=[pi32(A,f(A)) for A in gen_E]
    Rl=[Jm@M.conj()@Jm for M in P]
    mx=max(np.linalg.norm(A@RB-RB@A) for A in P for RB in Rl)
    print(f'{name}: order-zero max = {mx:.3e}')
    if best is None or mx<best[0]: best=(mx,name)
print('best:',best)
