# -*- coding: utf-8 -*-
r"""CCM C：找可逆 C（R2 = 转置右作用），再迭代投影求 order-one D 空间（实系数）。"""
import numpy as np, time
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

rng=np.random.default_rng(1)
for name,Rfun in [('R2',R2)]:
    null=solve_C(Rfun); print(name,'null dim',null.shape[1])
    t0=time.time(); best=None
    for trial in range(20000):
        z=rng.normal(size=null.shape[1])+1j*rng.normal(size=null.shape[1])
        C=(null@z).reshape(32,32)
        try: cd=np.linalg.cond(C)
        except Exception: continue
        if not np.isfinite(cd) or cd>1e6: continue
        J2=C@C.conj()
        dev=np.linalg.norm(J2-np.eye(32))
        if best is None or dev<best[0]: best=(dev,cd,C.copy())
        if dev<1e-8: break
    print('search time',time.time()-t0,'best J2 dev',best[0],'cond',best[1])
    C=best[2]
    # 检查 R(a) = C pi(a)* C^-1
    Ci=np.linalg.inv(C); mx=0
    for a in gen: mx=max(mx,np.linalg.norm(C@pi32(a).conj()-Rfun(a)@C))
    print('intertwine residual',mx,'||J^2-1||',np.linalg.norm(C@C.conj()-np.eye(32)))
    gam=np.zeros((32,32),dtype=complex); gam[:16,:16]=np.eye(16); gam[16:,16:]=-np.eye(16)
    print('||J gamma + gamma J||',np.linalg.norm(C@gam.conj()+gam@C))
    # 迭代投影 order-one（实系数）
    Herm=[]
    for i in range(32):
        E=np.zeros((32,32),dtype=complex); E[i,i]=1; Herm.append(E)
    for i in range(32):
        for j in range(i+1,32):
            E=np.zeros((32,32),dtype=complex); E[i,j]=1; E[j,i]=1; Herm.append(E)
            E=np.zeros((32,32),dtype=complex); E[i,j]=1j; E[j,i]=-1j; Herm.append(E)
    basis=np.eye(1024,dtype=float)  # 1024 实系数基
    print('start order-one, basis',basis.shape)
    t0=time.time()
    for ia,a in enumerate(gen):
        Pa=pi32(a)
        for ib,b in enumerate(gen):
            Rb=Rfun(b)
            # 对当前基（实系数组合）逐个算约束向量
            cols=[]
            for j in range(basis.shape[1]):
                # 重建 D_j = sum_k basis[k,j] Herm[k]
                coef=basis[:,j]
                D=sum(coef[k]*Herm[k] for k in range(1024) if abs(coef[k])>1e-12)
                Cm=(D@Pa@Rb-Pa@D@Rb)-(Rb@D@Pa-Rb@Pa@D)
                v=Cm.reshape(-1); cols.append(np.concatenate([v.real,v.imag]))
            M=np.array(cols).T
            u,s,vt=np.linalg.svd(M,full_matrices=False)
            tol=max(M.shape)*np.finfo(float).eps*max(s)*10
            rank=int(np.sum(s>tol))
            if rank==basis.shape[1]:
                basis=np.zeros((1024,0)); break
            basis=basis@vt[rank:].T
        if basis.shape[1]==0: break
        print(f'  a={ia+1}/12, dim={basis.shape[1]}, t={time.time()-t0:.1f}s')
    print('order-one D dim =',basis.shape[1])
