# -*- coding: utf-8 -*-
r"""CCM A_LR：E^0 用"对偶"作用（H 取四元数共轭、M_3 取转置），检验 order-zero / order-one。"""
import numpy as np
np.set_printoptions(precision=3, suppress=True)

NL,NQ,NR,NU=2,6,2,6; NE=16
sizes=[NL,NQ,NR,NU]; offs=np.cumsum([0]+sizes)
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex); I2=np.eye(2,dtype=complex)
lam=[np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex),
     np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex),
     np.diag([1,-1,0]).astype(complex),
     np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex),
     np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex),
     np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex),
     np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex),
     np.diag([1,1,-2]).astype(complex)/np.sqrt(3)]
I3=np.eye(3,dtype=complex)

# E 上：L(2) Q(2x3) R(2) U(2x3)
def hL_E(S):
    M=np.zeros((NE,NE),dtype=complex)
    M[offs[0]:offs[0]+NL, offs[0]:offs[0]+NL]+=S
    M[offs[1]:offs[1]+NQ, offs[1]:offs[1]+NQ]+=np.kron(S,I3)
    return M
def hR_E(S):
    M=np.zeros((NE,NE),dtype=complex)
    M[offs[2]:offs[2]+NR, offs[2]:offs[2]+NR]+=S
    M[offs[3]:offs[3]+NU, offs[3]:offs[3]+NU]+=np.kron(S,I3)
    return M
def m3_E(M3):
    M=np.zeros((NE,NE),dtype=complex)
    M[offs[1]:offs[1]+NQ, offs[1]:offs[1]+NQ]+=np.kron(I2,M3)
    M[offs[3]:offs[3]+NU, offs[3]:offs[3]+NU]+=np.kron(I2,M3.T)
    return M
QL,QQ,QR,QU=-1,1/3,1,-1/3
B=np.diag([QL]*NL+[QQ]*NQ+[QR]*NR+[QU]*NU).astype(complex)
# 四元数共轭
def qbar(S):
    a,b,c,d=S[0,0].real,S[0,0].imag,S[0,1].real,S[0,1].imag
    return np.array([[a-1j*b, -c-1j*d],[c-1j*d, a+1j*b]],dtype=complex)
# E^0 上：H 取 qbar，M_3 取转置（Q 块 M3^T，U 块 M3），B 取共轭（实）
def hL_E0(S):
    return hL_E(qbar(S))
def hR_E0(S):
    return hR_E(qbar(S))
def m3_E0(M3):
    M=np.zeros((NE,NE),dtype=complex)
    M[offs[1]:offs[1]+NQ, offs[1]:offs[1]+NQ]+=np.kron(I2,M3.T)
    M[offs[3]:offs[3]+NU, offs[3]:offs[3]+NU]+=np.kron(I2,M3)
    return M
# 生成元对 (E 上的, E^0 上的)
pairs=[]
for S in [I2,1j*s1,1j*s2,1j*s3]:
    pairs.append((hL_E(S),hL_E0(S)))
for S in [I2,1j*s1,1j*s2,1j*s3]:
    pairs.append((hR_E(S),hR_E0(S)))
for M3 in [I3]+lam:
    pairs.append((m3_E(M3),m3_E0(M3)))
pairs.append((B,B)); pairs.append((1j*B,1j*B))
print('生成元对:',len(pairs))
# 32 维 pi(a) = diag(E_action, E0_action)
def pi32(pair):
    A,A0=pair; M=np.zeros((32,32),dtype=complex); M[:16,:16]=A; M[16:,16:]=A0; return M
Jm=np.zeros((32,32),dtype=complex); Jm[:16,16:]=np.eye(16); Jm[16:,:16]=np.eye(16)
def Rof(M): return Jm@M.conj()@Jm
P=[pi32(p) for p in pairs]
mx=0
for A in P:
    for Bm in P:
        RB=Rof(Bm); mx=max(mx,np.linalg.norm(A@RB-RB@A))
print('order-zero max =',mx)
# 检查 R(b) 是否等于转置/对偶
if mx<1e-8:
    print('order-zero 通过，跑 order-one')
    Herm=[]
    for i in range(32):
        E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
    for i in range(32):
        for j in range(i+1,32):
            E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
            E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
    Harr=np.array([X.reshape(-1) for X in Herm])
    coef=np.eye(len(Herm))
    for ia,A in enumerate(P):
        for ib,Bm in enumerate(P):
            RB=Rof(Bm)
            cols=[]
            for j in range(coef.shape[1]):
                c=coef[:,j]; D=(c@Harr).reshape(32,32)
                Cm=(D@A@RB-A@D@RB)-(RB@D@A-RB@A@D)
                v=Cm.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
            M=np.array(cols).T
            u,s,vt=np.linalg.svd(M,full_matrices=False)
            tol=max(M.shape)*np.finfo(float).eps*max(s)*10
            rank=int(np.sum(s>tol))
            if rank==coef.shape[1]: coef=np.zeros((len(Herm),0)); break
            coef=coef@vt[rank:].T
        if coef.shape[1]==0: break
        print('  a',ia+1,'dim',coef.shape[1])
    print('order-one D dim =',coef.shape[1])
