# -*- coding: utf-8 -*-
r"""核对 order_one.py 的 '0'：朴素 J 下 D=I 与 D=Y 是否满足 [[D,pi(a)],pi(b)]=0。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\order_one.py", encoding="utf-8").read().split("# ---------- order-one")[0])

def pi32(g):
    M = np.zeros((32, 32), dtype=complex)
    M[:16, :16] = g
    M[16:, 16:] = g.conj()
    return M
def R(g):
    M = pi32(g)
    return Jm @ M.conj() @ Jm

algs = []
for g in gen:
    algs.append(g); algs.append(1j*g)
P = [pi32(a) for a in algs]
Rl = [R(a) for a in algs]
I32 = np.eye(32)
Y16 = np.diag([Y[l[0]] for l in labels]).astype(complex)
Y32 = np.zeros((32,32),dtype=complex); Y32[:16,:16]=Y16; Y32[16:,16:]=Y16
for name, D in [('I', I32), ('Y', Y32)]:
    mx = 0
    for a in range(len(algs)):
        for b in range(len(algs)):
            C = D@P[a]@Rl[b] - P[a]@D@Rl[b] - Rl[b]@D@P[a] + Rl[b]@P[a]@D
            mx = max(mx, np.linalg.norm(C))
    print(f'D={name}: max ||[[D,pi(a)],R(b)]|| = {mx:.3e}')
# 也直接检查 D=I 是否被 order_one.py 的约束矩阵接受
print('pi(ig) 第二块 = conj(1j g) =', np.allclose(pi32(1j*gen[0])[16:,16:], (1j*gen[0]).conj()),
      '; 正确应为 1j*conj(g) =', np.allclose(pi32(1j*gen[0])[16:,16:], 1j*gen[0].conj()))
