# -*- coding: utf-8 -*-
r"""P1 R1/R2：5 井 12 态容器（论文 §5.4 构造）
   井尺寸 (4,2,2,2,2)；井内完全图 mu=1；井间相邻井的状态间完全二部图，顺/逆 0.1*(0.6/0.4)。
   R1: NESS、环电流 J、回路亲和 F、sigma=J/F
   R2: 同一 (L,Q) 的核 K(0)=L^T Q^-1 L 在 L 本征基下的谱矩 c0,c2,c4
   R3/R4: 比值/无量纲组合是否与参数无关。"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)

def container(gamma=0.1, fwd=0.6, bwd=0.4, mu=1.0):
    sizes=[4,2,2,2,2]; n=sum(sizes)
    well=[]; k=0
    for s in sizes:
        well.append(list(range(k,k+s))); k+=s
    W=np.zeros((n,n))
    for ws in well:
        for i in ws:
            for j in ws:
                if i!=j: W[i,j]=mu
    for k in range(5):
        A=well[k]; B=well[(k+1)%5]
        for i in A:
            for j in B:
                W[i,j]=gamma*fwd      # 顺 k->k+1
                W[j,i]=gamma*bwd      # 逆
    L=W-np.diag(W.sum(axis=1))
    # NESS: pi L = 0
    M=np.vstack([L.T,np.ones((1,n))]); rhs=np.zeros(n+1); rhs[-1]=1
    pi,*_=np.linalg.lstsq(M,rhs,rcond=None)
    pi=np.abs(pi); pi/=pi.sum()
    # 环电流：每个井间切口的净流
    cuts=[]
    for k in range(5):
        A=well[k]; B=well[(k+1)%5]
        J=sum(W[i,j]*pi[i]-W[j,i]*pi[j] for i in A for j in B)
        cuts.append(J)
    Jm=np.mean(cuts)
    F=5*np.log(fwd/bwd)
    sigma=Jm/F
    # 噪声协方差（对角）
    Q=np.diag([sum(W[i,j]*pi[i]+W[j,i]*pi[j] for j in range(n) if j!=i) for i in range(n)])
    K0=L.T@np.linalg.inv(Q)@L
    # L 本征基下的核对角
    ev,U=np.linalg.eig(L)
    idx=np.argsort(-np.real(ev))  # 从大到小（接近 0 的慢模在前）
    ev=ev[idx]; U=U[:,idx]
    lam=-np.real(ev)   # 衰减率
    km=[]
    for m in range(n):
        u=U[:,m]
        km.append(np.real(u.conj()@K0@u)/np.real(u.conj()@u))
    km=np.array(km)
    return dict(n=n,well=well,pi=pi,J=cuts,F=F,sigma=sigma,lam=lam,km=km,Q=Q,K0=K0)

def fit_moments(lam,km):
    # 去掉零模（lam≈0），用衰减率做“k^2 类比”，拟合 k = c0 + c2 lam + c4 lam^2
    mask=lam>1e-6
    l=lam[mask]; k=km[mask]
    if len(l)<3:
        return None
    X=np.vstack([np.ones_like(l),l,l**2]).T
    coef,*_=np.linalg.lstsq(X,k,rcond=None)
    return coef

print('=== 基线：gamma=0.1, fwd/bwd=0.6/0.4 ===')
r=container()
print(' 井:',r['well'])
print(' pi:',np.round(r['pi'],4))
print(' 切口电流:',np.round(r['J'],6))
print(' F=%.4f  sigma=J/F=%.6e'%(r['F'],r['sigma']))
print(' 非零衰减率:',np.round(r['lam'][1:],4))
print(' 核对角(本征基) k_m:',np.round(r['km'],4))
coef=fit_moments(r['lam'],r['km'])
print(' 拟合 c0,c2,c4 =',np.round(coef,6) if coef is not None else None)
if coef is not None:
    c0,c2,c4=coef
    print(' c2/sigma=%.4f   c0*c4/c2^2=%.4f'%(c2/r['sigma'], c0*c4/c2**2 if c2 else np.nan))

print()
print('=== 参数扫描：fwd/bwd 与 gamma ===')
rows=[]
for fwd,bwd in [(0.6,0.4),(0.7,0.3),(0.55,0.45),(0.8,0.2)]:
    for gamma in [0.05,0.1,0.2]:
        rr=container(gamma=gamma,fwd=fwd,bwd=bwd)
        cc=fit_moments(rr['lam'],rr['km'])
        if cc is None: continue
        c0,c2,c4=cc
        rows.append((fwd,bwd,gamma,rr['sigma'],c0,c2,c4,c2/rr['sigma'],c0*c4/c2**2))
        print(' fwd/bwd=%.2f/%.2f gamma=%.2f: sigma=%.3e c0=%.3e c2=%.3e c4=%.3e  c2/sigma=%.3f  c0c4/c2^2=%.3f'%(
            fwd,bwd,gamma,rr['sigma'],c0,c2,c4,c2/rr['sigma'],c0*c4/c2**2))
print()
print('=== 判定 ===')
import numpy as np
ratio=[x[7] for x in rows]; comb=[x[8] for x in rows]
print(' c2/sigma 范围: %.3f .. %.3f'%(min(ratio),max(ratio)))
print(' c0c4/c2^2 范围: %.3f .. %.3f'%(min(comb),max(comb)))
print(' 若某组合在扫描中不变 => 纯关系候选。')
