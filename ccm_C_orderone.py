# -*- coding: utf-8 -*-
r"""在 C 的零空间里找可逆、J^2=1 的 CCM 实结构；然后跑 order-one。"""
import numpy as np
exec(open(r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\ccm_C.py", encoding="utf-8").read().split("for name,Rfun")[0])

def solve_C(Rfun):
    rows=[]
    for a in gen:
        P=pi32(a); Ra=Rfun(a)
        A=np.kron(P.conj().T,np.eye(32))-np.kron(np.eye(32),Ra)
        rows.append(A)
    A=np.vstack(rows); u,s,vt=np.linalg.svd(A)
    tol=max(A.shape)*np.finfo(float).eps*max(s)*10
    rank=int(np.sum(s>tol)); return vt[rank:].conj().T

rng=np.random.default_rng(0)
for name,Rfun in [('R1',R1),('R2',R2),('R3',R3)]:
    null=solve_C(Rfun)
    best=None
    for trial in range(4000):
        z=rng.normal(size=null.shape[1])+1j*rng.normal(size=null.shape[1])
        C=(null@z).reshape(32,32)
        try: cd=np.linalg.cond(C)
        except Exception: continue
        if not np.isfinite(cd): continue
        dev=np.linalg.norm(C@C.conj()-np.eye(32))
        score=dev+1e-3*np.log10(cd)
        if best is None or score<best[0]: best=(score,cd,dev,C.copy())
    if best is None:
        print(f'{name}: no candidate'); continue
    score,cd,dev,C=best
    print(f'\n=== {name}: best cond={cd:.3e}, ||J^2-1||={dev:.2e} ===')
    # 用相位/转置微调 J^2=1：C -> C * e^{i phi} 不改 ||J^2-1|| 的量级；先接受
    U=C
    J2=U@U.conj()
    print('  ||J^2-1|| =', np.linalg.norm(J2-np.eye(32)))
    # 检查 J gamma = - gamma J
    gam=np.zeros((32,32),dtype=complex); gam[:16,:16]=np.eye(16); gam[16:,16:]=-np.eye(16)
    print('  ||J gamma + gamma J|| =', np.linalg.norm(U@gam.conj()+gam@U))
    # 检查 R(a) = J pi(a) J^-1
    maxdev=0
    for a in gen:
        lhs=U@pi32(a).conj()
        rhs=Rfun(a)@U
        maxdev=max(maxdev,np.linalg.norm(lhs-rhs))
    print('  ||C pi(a)* - R(a) C|| max =', maxdev)
    # order-one: D Hermitian 实系数，R(b)=J pi(b) J^-1 = C pi(b)* C^-1
    Herm=[]
    for i in range(32):
        E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
    for i in range(32):
        for j in range(i+1,32):
            E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
            E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
    rows=[]
    for a in gen:
        Pa=pi32(a)
        for b in gen:
            Rb=Rfun(b)
            for H in Herm:
                Cm=(H@Pa@Rb-Pa@H@Rb)-(Rb@H@Pa-Rb@Pa@H)
                v=Cm.reshape(-1)
                rows.append(np.concatenate([v.real,v.imag]))
    A2=np.array(rows); u2,s2,vt2=np.linalg.svd(A2,full_matrices=False)
    tol2=max(A2.shape)*np.finfo(float).eps*max(s2)*10
    rank2=int(np.sum(s2>tol2)); dim=1024-rank2
    print(f'  order-one D 空间维数（实系数）= {dim}')
    if dim>0:
        coef=vt2[rank2:].T[:,0]
        D=sum(coef[j]*Herm[j] for j in range(1024))
        print(f'    解 D: ||D11||={np.linalg.norm(D[:16,:16]):.2e} ||D22||={np.linalg.norm(D[16:,16:]):.2e} ||D12||={np.linalg.norm(D[:16,16:]):.2e}')
