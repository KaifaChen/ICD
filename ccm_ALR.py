# -*- coding: utf-8 -*-
r"""CCM A_LR 双模：E = 2L⊗1^0 + 2R⊗1^0 + 2L⊗3^0 + 2R⊗3^0，M_F = E ⊕ E^0，J = swap∘conj。
   检验 order-zero [pi(a), J pi(b) J^-1] = 0 对两种 E^0 作用约定（共轭 / 转置）。"""
import numpy as np
np.set_printoptions(precision=3, suppress=True)

# 块：L(2), Q(6=2x3), R(2), U(6=2x3)
NL, NQ, NR, NU = 2, 6, 2, 6
NE = NL+NQ+NR+NU  # 16
sizes = [NL, NQ, NR, NU]
offs = np.cumsum([0]+sizes)
print('E dim', NE, 'blocks', sizes, 'offsets', offs)

# 单块内的嵌入
def blk(i, M):
    N = sizes[i]; out = np.zeros((NE, NE), dtype=complex)
    out[offs[i]:offs[i]+N, offs[i]:offs[i]+N] = M
    return out
# 2x2 Pauli
s1 = np.array([[0,1],[1,0]], dtype=complex)
s2 = np.array([[0,-1j],[1j,0]])
s3 = np.diag([1,-1]).astype(complex)
I2 = np.eye(2, dtype=complex)
# 3x3 Gell-Mann
lam = []
lam.append(np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex))
lam.append(np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex))
lam.append(np.diag([1,-1,0]).astype(complex))
lam.append(np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex))
lam.append(np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex))
lam.append(np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex))
lam.append(np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex))
lam.append(np.diag([1,1,-2]).astype(complex)/np.sqrt(3))
I3 = np.eye(3, dtype=complex)

# E 上的左作用（B-L 电荷：L -1, Q 1/3, R +1, U -1/3）
QL, QQ, QR, QU = -1, 1/3, 1, -1/3
def left_action(lam_c=0.0, qL=None, qR=None, m=None):
    """返回 E 上的 16x16 左作用矩阵。qL/qR: 2x2 复矩阵；m: 3x3 复矩阵（作用在 Q 的 3 与 U 的 3bar）"""
    M = np.zeros((NE, NE), dtype=complex)
    # L: lambda^QL * qL
    if qL is not None:
        M[offs[0]:offs[0]+NL, offs[0]:offs[0]+NL] += np.exp(1j*0) * qL  # 相位稍后加
    # Q: lambda^QQ * qL ⊗ m
    if qL is not None and m is not None:
        M[offs[1]:offs[1]+NQ, offs[1]:offs[1]+NQ] += np.kron(qL, m)
    # R: lambda^QR * qR
    if qR is not None:
        M[offs[2]:offs[2]+NR, offs[2]:offs[2]+NR] += qR
    # U: lambda^QU * qR ⊗ m^T (3bar)
    if qR is not None and m is not None:
        M[offs[3]:offs[3]+NU, offs[3]:offs[3]+NU] += np.kron(qR, m.T)
    return M

# 生成元：24 个（H_L 4、H_R 4、M_3 9、B-L 1，均为实/厄米生成元，另加 i 倍）
gen_E = []
# H_L: 1, iσ1, iσ2, iσ3（反厄米）作用于 L 与 Q
for S in [I2, 1j*s1, 1j*s2, 1j*s3]:
    M = blk(0, S) + np.kron(S, I3) @ np.eye(NE)[offs[1]:offs[1]+NQ, offs[1]:offs[1]+NQ] if False else None
# 手工：H_L 对 L 作用 S，对 Q 作用 S⊗I3
def hL(S):
    M = np.zeros((NE, NE), dtype=complex)
    M[offs[0]:offs[0]+NL, offs[0]:offs[0]+NL] += S
    M[offs[1]:offs[1]+NQ, offs[1]:offs[1]+NQ] += np.kron(S, I3)
    return M
def hR(S):
    M = np.zeros((NE, NE), dtype=complex)
    M[offs[2]:offs[2]+NR, offs[2]:offs[2]+NR] += S
    M[offs[3]:offs[3]+NU, offs[3]:offs[3]+NU] += np.kron(S, I3)
    return M
def m3(M3):
    M = np.zeros((NE, NE), dtype=complex)
    M[offs[1]:offs[1]+NQ, offs[1]:offs[1]+NQ] += np.kron(I2, M3)
    M[offs[3]:offs[3]+NU, offs[3]:offs[3]+NU] += np.kron(I2, M3.T)
    return M
for S in [I2, 1j*s1, 1j*s2, 1j*s3]: gen_E.append(hL(S))
for S in [I2, 1j*s1, 1j*s2, 1j*s3]: gen_E.append(hR(S))
for M3 in [I3]+lam: gen_E.append(m3(M3))
# B-L
B = np.diag([QL]*NL + [QQ]*NQ + [QR]*NR + [QU]*NU).astype(complex)
gen_E.append(B); gen_E.append(1j*B)
print('E 生成元:', len(gen_E))

# E^0 上的左作用：两种约定
def pi32(mode):
    P = []
    for A in gen_E:
        if mode == 'conj':
            M = np.zeros((32,32),dtype=complex); M[:16,:16]=A; M[16:,16:]=A.conj()
        elif mode == 'trans':
            M = np.zeros((32,32),dtype=complex); M[:16,:16]=A; M[16:,16:]=A.T
        elif mode == 'dag':
            M = np.zeros((32,32),dtype=complex); M[:16,:16]=A; M[16:,16:]=A.conj().T
        P.append(M)
    return P
Jm = np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def Rof(M): return Jm @ M.conj() @ Jm

for mode in ['conj','trans','dag']:
    P = pi32(mode)
    mx = 0
    for A in P:
        for B in P:
            RB = Rof(B)
            mx = max(mx, np.linalg.norm(A@RB - RB@A))
    print(f'mode={mode}: max ||[pi(a),J pi(b) J^-1]|| = {mx:.3e}')
