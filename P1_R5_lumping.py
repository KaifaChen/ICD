# -*- coding: utf-8 -*-
r"""P1 R5：图 → 粗粒化（5 井精确 lumping）→ 连续核的 k-矩。
   论文 §2.6.3：12 态容器的井划分精确可集总 => 5 态有效链是精确的（不是近似）。
   步骤：
   1) 12 态图的 lumping 到 5 井（精确）；
   2) 5 态有效链的 NESS、环电流、sigma；
   3) 5 态环的模（Fourier 投影给 k=2pi m/5）；核 K_eff(0)=L_eff^T Q_eff^-1 L_eff 的模对角；
   4) 对 k^2 展开拟合 c0,c2,c4 —— 与 S5b 的 c2 同层级。"""
import numpy as np
np.set_printoptions(precision=4,suppress=True)
sizes=[4,2,2,2,2]; well=[]; k=0
for s in sizes: well.append(list(range(k,k+s))); k+=s
n=12

def W12(gamma=0.1, fwd=0.6, bwd=0.4, mu=1.0):
    W=np.zeros((n,n))
    for ws in well:
        for i in ws:
            for j in ws:
                if i!=j: W[i,j]=mu
    for k in range(5):
        A=well[k]; B=well[(k+1)%5]
        for i in A:
            for j in B: W[i,j]=gamma*fwd; W[j,i]=gamma*bwd
    return W

def lump(W):
    # 精确 lumping：L_eff[A,B] = sum_{j in B} W_ij （对任意 i in A，条件成立时）
    # 先检查 lumpability
    Leff=np.zeros((5,5))
    for A in range(5):
        i=well[A][0]
        for B in range(5):
            val=sum(W[i,j] for j in well[B])
            Leff[A,B]=val
    # 检查：同井不同 i 是否一致
    ok=True
    for A in range(5):
        for i in well[A]:
            for B in range(5):
                if abs(sum(W[i,j] for j in well[B])-Leff[A,B])>1e-12: ok=False
    for A in range(5): Leff[A,A]=-sum(Leff[A,B] for B in range(5) if B!=A)
    return Leff,ok

def run(gamma=0.1,fwd=0.6,bwd=0.4,mu=1.0):
    W=W12(gamma,fwd,bwd,mu)
    Leff,ok=lump(W)
    # 12 态 NESS
    L12=W-np.diag(W.sum(axis=1))
    M=np.vstack([L12.T,np.ones((1,n))]); rhs=np.zeros(n+1); rhs[-1]=1
    pi,*_=np.linalg.lstsq(M,rhs,rcond=None); pi=np.abs(pi); pi/=pi.sum()
    piA=np.array([sum(pi[i] for i in well[A]) for A in range(5)])
    # 5 态有效链的 NESS 应 = piA
    M5=np.vstack([Leff.T,np.ones((1,5))]); r5=np.zeros(6); r5[-1]=1
    p5,*_=np.linalg.lstsq(M5,r5,rcond=None); p5=np.abs(p5); p5/=p5.sum()
    # sigma：5 态环的电流/亲和
    J5=Leff[0,1]*p5[0]-Leff[1,0]*p5[1]
    F=5*np.log((fwd/bwd)) if fwd!=bwd else 0.0
    sigma=J5/F if F!=0 else np.nan
    # Q_eff：每井的噪声（对 12 态 Q 按井求和）
    Q12=np.diag([sum(W[i,j]*pi[i]+W[j,i]*pi[j] for j in range(n) if j!=i) for i in range(n)])
    Qeff=np.zeros((5,5))
    for A in range(5):
        Qeff[A,A]=sum(Q12[i,i] for i in well[A])
    Keff=Leff.T@np.linalg.inv(Qeff)@Leff
    ev,U=np.linalg.eig(Leff); idx=np.argsort(-np.real(ev)); ev=ev[idx]; U=U[:,idx]
    lam=-np.real(ev)
    # 模的 k 标签：Fourier 投影（模 m 与 e^{i 2pi m A/5} 的重叠）
    ks=[]
    for m in range(5):
        f=np.exp(2j*np.pi*m*np.arange(5)/5)
        # 找与 f 最吻合的 U 列
        proj=np.abs(U.conj().T@f)
        ks.append(2*np.pi*np.argmax(proj)/5)
    # 核对角（5 态模式）
    km=[]
    for m in range(5):
        u=U[:,m]; km.append(np.real(u.conj()@Keff@u)/np.real(u.conj()@u))
    km=np.array(km); lam=np.array(lam)
    return dict(ok=ok,Leff=Leff,piA=piA,p5=p5,J5=J5,F=F,sigma=sigma,lam=lam,km=km,Qeff=Qeff)

def fit_k(lam,km,kvals):
    # 用非零模（4 个）对 k^2 拟合 c0+c2 k^2+c4 k^4
    mask=lam>1e-6
    kv=kvals[mask]; kk=km[mask]
    X=np.vstack([np.ones_like(kv),kv**2,kv**4]).T
    coef,*_=np.linalg.lstsq(X,kk,rcond=None)
    return coef

print('=== R5：12 态精确 lumping → 5 态有效链 ===')
r=run()
print(' lumpable:',r['ok'])
print(' 12态井占据 piA:',np.round(r['piA'],4))
print(' 5态链 NESS p5:',np.round(r['p5'],4),' (应等于 piA)')
print(' Leff:'); print(np.round(r['Leff'],4))
print(' 环电流 J5=%.6e, F=%.4f, sigma=%.6e'%(r['J5'],r['F'],r['sigma']))
print(' 5 态链衰减率 lam:',np.round(r['lam'],4))
print(' 核对角 km:',np.round(r['km'],4))
ks=np.array([0,2*np.pi/5,4*np.pi/5,6*np.pi/5,8*np.pi/5])
print(' 模的 Fourier k 标签:',np.round(ks,4))
coef=fit_k(r['lam'],r['km'],ks)
print(' k^2 展开拟合 c0,c2,c4 =',np.round(coef,6))
if coef is not None:
    c0,c2,c4=coef
    print(' c2/sigma=%.4f  c0c4/c2^2=%.4f'%(c2/r['sigma'], c0*c4/c2**2 if c2 else np.nan))
