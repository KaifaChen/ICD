# -*- coding: utf-8 -*-
r"""P1 最终测试（一）：7 井容器 + Q 变体稳健性。
   7 井（4,2,2,2,2,2,2）=16 态；ring；精确 lumping 到 7 态；
   核 K(0)=L_eff^T Q_eff^-1 L_eff；k=2pi m/7；c0,c2,c4 用 6 个非零模拟合。
   Q 变体: (a) 每井对角求和 Q_diag; (b) 均匀 Q=mean(Q_diag)*I。
   看 c2/sigma 是否对 Q 选择稳健。"""
import numpy as np
sizes=[4,2,2,2,2,2,2]; nw=7
well=[]; k=0
for s in sizes: well.append(list(range(k,k+s))); k+=s
n=sum(sizes)
def build(gamma=0.1,fwd=0.6,bwd=0.4,mu=1.0):
    W=np.zeros((n,n))
    for ws in well:
        for i in ws:
            for j in ws:
                if i!=j: W[i,j]=mu
    for k in range(nw):
        A=well[k]; B=well[(k+1)%nw]
        for i in A:
            for j in B: W[i,j]=gamma*fwd; W[j,i]=gamma*bwd
    Leff=np.zeros((nw,nw))
    for A in range(nw):
        i=well[A][0]
        for B in range(nw): Leff[A,B]=sum(W[i,j] for j in well[B])
    for A in range(nw): Leff[A,A]=-sum(Leff[A,B] for B in range(nw) if B!=A)
    L12=W-np.diag(W.sum(axis=1))
    M=np.vstack([L12.T,np.ones((1,n))]); rhs=np.zeros(n+1); rhs[-1]=1
    pi,*_=np.linalg.lstsq(M,rhs,rcond=None); pi=np.abs(pi); pi/=pi.sum()
    Mw=np.vstack([Leff.T,np.ones((1,nw))]); rw=np.zeros(nw+1); rw[-1]=1
    pw,*_=np.linalg.lstsq(Mw,rw,rcond=None); pw=np.abs(pw); pw/=pw.sum()
    J=Leff[0,1]*pw[0]-Leff[1,0]*pw[1]
    F=nw*np.log(fwd/bwd)
    sigma=J/F
    Q12=np.diag([sum(W[i,j]*pi[i]+W[j,i]*pi[j] for j in range(n) if j!=i) for i in range(n)])
    Qdiag=np.array([sum(Q12[i,i] for i in well[A]) for A in range(nw)])
    return Leff,pw,sigma,Qdiag

def moments(Leff,Q,sig,kvals):
    Keff=Leff.T@np.linalg.inv(np.diag(Q))@Leff
    ev,U=np.linalg.eig(Leff); idx=np.argsort(-np.real(ev)); ev=ev[idx]; U=U[:,idx]
    lam=-np.real(ev)
    km=[]
    for m in range(nw):
        u=U[:,m]; km.append(np.real(u.conj()@Keff@u)/np.real(u.conj()@u))
    km=np.array(km)
    mask=lam>1e-6
    kv=kvals[mask]; kk=km[mask]
    if len(kv)<3: return None
    X=np.vstack([np.ones_like(kv),kv**2,kv**4]).T
    coef,*_=np.linalg.lstsq(X,kk,rcond=None)
    return coef,lam,km

kvals=np.array([2*np.pi*m/nw for m in range(nw)])
print('=== 7 井容器（16 态）===')
rows=[]
for fwd,bwd in [(0.6,0.4),(0.7,0.3),(0.55,0.45)]:
    for gamma in [0.05,0.1,0.2]:
        Leff,pw,sigma,Qd=build(gamma,fwd,bwd)
        r1=moments(Leff,Qd,sigma,kvals)
        Qunif=np.full(nw,np.mean(Qd))
        r2=moments(Leff,Qunif,sigma,kvals)
        if r1 is None or r2 is None: continue
        (c0,c2,c4)=r1[0]; (d0,d2,d4)=r2[0]
        rows.append((sigma,c2,c2/sigma,d2,d2/sigma))
        print(' %.2f/%.2f g=%.2f: sigma=%.3e | Qdiag: c0=% .3f c2=% .4f c2/s=%.2f | Qunif: c0=% .3f c2=%.4f c2/s=%.2f'%(
            fwd,bwd,gamma,sigma,c0,c2,c2/sigma,d0,d2,d2/sigma))
print()
r_diag=[r[2] for r in rows]; r_unif=[r[4] for r in rows]
print('c2/sigma (Qdiag): %.2f .. %.2f'%(min(r_diag),max(r_diag)))
print('c2/sigma (Qunif): %.2f .. %.2f'%(min(r_unif),max(r_unif)))
print()
print('判定：若两个 Q 变体都给"参数依赖"且量级不同 => Q 选择敏感，P1 的数值测试不稳健；')
print('      若比值在变体间一致 => Q 不是问题，参数依赖是结构性的。')
