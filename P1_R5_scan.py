# -*- coding: utf-8 -*-
r"""R5 扫描：12 态→5 态精确 lumping 后，有效核的 k-矩与 sigma 的比值是否稳定；
   同时记录 c0（=S5b 的 A^2/Q —— c0≈0 意味着无隙/Λ=0）。"""
import numpy as np
sizes=[4,2,2,2,2]; well=[]; k=0
for s in sizes: well.append(list(range(k,k+s))); k+=s
n=12
def run(gamma,fwd,bwd,mu=1.0):
    W=np.zeros((n,n))
    for ws in well:
        for i in ws:
            for j in ws:
                if i!=j: W[i,j]=mu
    for k in range(5):
        A=well[k]; B=well[(k+1)%5]
        for i in A:
            for j in B: W[i,j]=gamma*fwd; W[j,i]=gamma*bwd
    Leff=np.zeros((5,5))
    for A in range(5):
        i=well[A][0]
        for B in range(5): Leff[A,B]=sum(W[i,j] for j in well[B])
    for A in range(5): Leff[A,A]=-sum(Leff[A,B] for B in range(5) if B!=A)
    L12=W-np.diag(W.sum(axis=1))
    M=np.vstack([L12.T,np.ones((1,n))]); rhs=np.zeros(n+1); rhs[-1]=1
    pi,*_=np.linalg.lstsq(M,rhs,rcond=None); pi=np.abs(pi); pi/=pi.sum()
    M5=np.vstack([Leff.T,np.ones((1,5))]); r5=np.zeros(6); r5[-1]=1
    p5,*_=np.linalg.lstsq(M5,r5,rcond=None); p5=np.abs(p5); p5/=p5.sum()
    J5=Leff[0,1]*p5[0]-Leff[1,0]*p5[1]
    F=5*np.log(fwd/bwd)
    sigma=J5/F
    Q12=np.diag([sum(W[i,j]*pi[i]+W[j,i]*pi[j] for j in range(n) if j!=i) for i in range(n)])
    Qeff=np.diag([sum(Q12[i,i] for i in well[A]) for A in range(5)])
    Keff=Leff.T@np.linalg.inv(Qeff)@Leff
    ev,U=np.linalg.eig(Leff); idx=np.argsort(-np.real(ev)); ev=ev[idx]; U=U[:,idx]
    lam=-np.real(ev)
    km=[]
    for m in range(5):
        u=U[:,m]; km.append(np.real(u.conj()@Keff@u)/np.real(u.conj()@u))
    km=np.array(km)
    # Fourier k 标签
    ks=[]
    for m in range(5):
        f=np.exp(2j*np.pi*m*np.arange(5)/5)
        ks.append(2*np.pi*np.argmax(np.abs(U.conj().T@f))/5)
    return lam,km,np.array(ks),sigma,p5
print(' fwd/bwd  gamma   sigma      c0        c2        c4       c2/sigma  c0c4/c2^2')
rows=[]
for fwd,bwd in [(0.6,0.4),(0.7,0.3),(0.55,0.45)]:
    for gamma in [0.05,0.1,0.2]:
        lam,km,ks,sigma,p5=run(gamma,fwd,bwd)
        mask=lam>1e-6
        kv=ks[mask]; kk=km[mask]
        X=np.vstack([np.ones_like(kv),kv**2,kv**4]).T
        coef,*_=np.linalg.lstsq(X,kk,rcond=None)
        c0,c2,c4=coef
        rows.append((c0,c2,c4,sigma))
        print(' %.2f/%.2f  %.2f   %.3e  % .4f  % .5f  % .5f   %7.3f   %7.4f'%(
            fwd,bwd,gamma,sigma,c0,c2,c4,c2/sigma,c0*c4/c2**2))
print()
c0s=[r[0] for r in rows]; c2s=[r[1] for r in rows]; sig=[r[3] for r in rows]
print('c0 范围: %.4f .. %.4f  （若≈0 => 有效核无隙 => S5b 的 A≈0 => Lambda=0）'%(min(c0s),max(c0s)))
print('c2/sigma 范围: %.3f .. %.3f'%(min([a/b for a,b in zip(c2s,sig)]),max([a/b for a,b in zip(c2s,sig)])))
