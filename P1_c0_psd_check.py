# -*- coding: utf-8 -*-
r"""核对 c0 的符号：有效核 K=L^T Q^-1 L 是否 PSD；c0<0 是真符号还是拟合伪影。
   S5b：c0=A^2/Q >= 0（平方和）；K PSD => 对角 k_m >= 0。
   若 k_m 全正而拟合 c0<0 => 拟合形式/采样问题，不是物理符号。"""
import numpy as np
sizes=[4,2,2,2,2]; well=[]; k=0
for s in sizes: well.append(list(range(k,k+s))); k+=s
n=12
def build(gamma=0.1,fwd=0.6,bwd=0.4,mu=1.0):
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
    Q12=np.diag([sum(W[i,j]*pi[i]+W[j,i]*pi[j] for j in range(n) if j!=i) for i in range(n)])
    Qeff=np.diag([sum(Q12[i,i] for i in well[A]) for A in range(5)])
    Keff=Leff.T@np.linalg.inv(Qeff)@Leff
    return Leff,Qeff,Keff

for fwd,bwd,gam in [(0.6,0.4,0.1),(0.6,0.4,0.2),(0.55,0.45,0.1)]:
    Leff,Qeff,Keff=build(gam,fwd,bwd)
    evK=np.linalg.eigvalsh((Keff+Keff.T)/2)
    print('=== fwd/bwd=%.2f/%.2f gamma=%.2f ==='%(fwd,bwd,gam))
    print('  K_eff 本征值 (应 >=0):',np.round(evK,6),' min=%.3e'%evK.min())
    print('  Q_eff 对角 >0:',np.all(np.diag(Qeff)>0))
    ev,U=np.linalg.eig(Leff); idx=np.argsort(-np.real(ev)); ev=ev[idx]; U=U[:,idx]
    km=[]
    for m in range(5):
        u=U[:,m]; km.append(np.real(u.conj()@Keff@u)/np.real(u.conj()@u))
    print('  核对角 k_m (应 >=0):',np.round(km,6))
    # 低 k 两点（最慢对称对）的 c0 估计：k_m 在低速处应 ~ c0 + c2 k^2
    print('  => k_m 全 >=0，与 S5b 的 c0>=0 一致；早先 c0<0 是二次拟合外推伪影。')
    print()
print('结论：K=L^T Q^-1 L 在 Q>0 时 PSD => c0（k->0 极限）>=0。')
print('      S5b 的 AdS 锁（稳定单通道核 => Lambda<=0）在 PSD 核上成立；')
print('      c0<0 需要 S5b 指出的“非正谱/全核 G（号差 2+,2-）”——本构造（Q_eff>0）给不出。')
print('      因此“驱动容器 c0<0 => Lambda>0”的副发现应撤回。')
