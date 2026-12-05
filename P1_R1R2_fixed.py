# -*- coding: utf-8 -*-
r"""P1 R1/R2 修正版：
   (1) sigma 用线性响应: sigma = lim_{eps->0} dJ/dF，F = 5 ln((1+eps)/(1-eps))；
   (2) 核矩用慢模局部拟合（lambda < 1），不混入快模；
   (3) 输出与割线 sigma=J/F 的对比。"""
import numpy as np

def build(eps, gamma=0.1, mu=1.0):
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
        wf=gamma*(1+eps); wb=gamma*(1-eps)
        for i in A:
            for j in B:
                W[i,j]=wf; W[j,i]=wb
    L=W-np.diag(W.sum(axis=1))
    M=np.vstack([L.T,np.ones((1,n))]); rhs=np.zeros(n+1); rhs[-1]=1
    pi,*_=np.linalg.lstsq(M,rhs,rcond=None)
    pi=np.abs(pi); pi/=pi.sum()
    J=sum(W[i,j]*pi[i]-W[j,i]*pi[j] for i in well[0] for j in well[1])
    F=5*np.log((1+eps)/(1-eps)) if eps!=0 else 0.0
    Q=np.diag([sum(W[i,j]*pi[i]+W[j,i]*pi[j] for j in range(n) if j!=i) for i in range(n)])
    K0=L.T@np.linalg.inv(Q)@L
    return pi,J,F,L,Q,K0

def sigma_linear(gamma=0.1, h=1e-4):
    # 中心差分 dJ/dF at eps=0
    _,Jp,Fp,_,_,_=build(+h,gamma); _,Jm,Fm,_,_,_=build(-h,gamma)
    return (Jp-Jm)/(Fp-Fm)

def slow_fit(gamma=0.1, eps=0.2):
    pi,J,F,L,Q,K0=build(eps,gamma)
    ev,U=np.linalg.eig(L); idx=np.argsort(-np.real(ev)); ev=ev[idx]; U=U[:,idx]
    lam=-np.real(ev)
    km=[]
    for m in range(len(ev)):
        u=U[:,m]; km.append(np.real(u.conj()@K0@u)/np.real(u.conj()@u))
    km=np.array(km)
    # 慢模: 0<lam<1
    mask=(lam>1e-6)&(lam<1.0)
    l=lam[mask]; k=km[mask]
    out={'lam':l,'km':k,'J':J,'F':F}
    if len(l)>=3:
        X=np.vstack([np.ones_like(l),l,l**2]).T
        coef,*_=np.linalg.lstsq(X,k,rcond=None)
        out['coef']=coef
    return out

print('=== (1) 线性响应 sigma vs 割线 ===')
sl=sigma_linear()
print(' 线性 sigma = dJ/dF|0 = %.6e'%sl)
for eps in [0.05,0.1,0.2]:
    _,J,F,_,_,_=build(eps)
    print(' eps=%.2f: F=%.4f J=%.6e 割线 J/F=%.6e  (割线/线性=%.4f)'%(eps,F,J,J/F, (J/F)/sl))

print()
print('=== (2) 慢模局部拟合（eps=0.2, gamma=0.1） ===')
r=slow_fit()
print(' 慢模 lam:',np.round(r['lam'],4))
print(' 慢模 k_m:',np.round(r['km'],4))
if 'coef' in r:
    c0,c2,c4=r['coef']
    print(' 局部 c0,c2,c4 = %.6f %.6f %.6f'%(c0,c2,c4))
    print(' c2/sigma_lin = %.3f'%(c2/sl))
    print(' c0*c4/c2^2  = %.4f'%(c0*c4/c2**2))
print()
print('=== (3) 修正后的判定 ===')
print(' 若 c2/sigma_lin 在不同参数下仍变 => 无纯关系；若稳定 => P1 有候选。')
