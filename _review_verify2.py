# -*- coding: utf-8 -*-
"""Reviewer checks, part 2: proper NESS necklace test + RGE + spectral action + Q5."""
import numpy as np
from math import comb, log, sqrt, pi
np.set_printoptions(precision=6, suppress=True)
def hr(t): print('\n'+'='*78+'\n'+t+'\n'+'='*78)

hr('1b. Necklace on a genuine stationary NESS joint distribution W_ij = pi_i T_ij')
rng = np.random.default_rng(11)
def kl(A,B):
    mask=A>0
    return float(np.sum(A[mask]*np.log(A[mask]/B[mask])))
def global_vals(W):
    p = W  # already sums to 1
    q = p.T
    m = 0.5*(p+q)
    JS = 0.5*(kl(p,m)+kl(q,m))
    dS = kl(p,q)
    pi = p.sum(axis=1,keepdims=True)
    Pc = np.divide(p,pi,out=np.zeros_like(p),where=pi>0)
    Hc = -float(np.sum(p*np.log(np.where(Pc>0,Pc,1))))
    return JS,dS,Hc
def per_edge(W):
    SJ=SH=SD=0.0
    n=W.shape[0]
    for i in range(n):
        for j in range(i+1,n):
            a,b=W[i,j],W[j,i]
            if a<=0 or b<=0: continue
            s=sqrt(a*b); v=0.5*log(a/b)
            SJ += s*(v*np.sinh(v)-np.cosh(v)*np.log(np.cosh(v)))
            SH += 16*s*np.sinh(v/2)**2
            SD += 4*s*v*np.sinh(v)
    return SJ,SH,SD
print(f"{'run':>3} {'JSg':>8} {'sumJS':>8} {'4Hg':>8} {'sum4H':>9} {'dSg':>8} {'sumdS':>8} {'4JS<=4H':>8} {'4H<=dS':>7}")
bad=[0,0]
for t in range(8):
    n=6
    Wr = rng.random((n,n))*np.exp(rng.normal(0,2.0,(n,n)))
    np.fill_diagonal(Wr,0)
    Q = Wr - np.diag(Wr.sum(axis=1))
    A = Q.T.copy(); A[-1,:]=1; rhs=np.zeros(n); rhs[-1]=1
    pi = np.linalg.solve(A,rhs)
    T = Wr/Wr.sum(axis=1,keepdims=True)
    W = pi[:,None]*T
    JS,dS,Hc = global_vals(W)
    sJS,sH,sD = per_edge(W)
    c1 = 4*JS <= 4*Hc+1e-12; c2 = 4*Hc <= dS+1e-12
    bad[0]+= (not c1); bad[1]+= (not c2)
    print(f'{t:>3} {JS:8.4f} {sJS:8.4f} {4*Hc:8.4f} {sH:9.4f} {dS:8.4f} {sD:8.4f} {str(c1):>8} {str(c2):>7}')
print(f'violations: 4JS<=4H {bad[0]}/8 ; 4H<=dS {bad[1]}/8')

hr('4. 1-loop SM RGE')
ai = np.array([59.0,29.58,8.47]); b = np.array([41/10,-19/6,-7.0]); MZ=91.1876
t = ((ai[1]-ai[2])/((b[1]-b[2])/(2*pi))).item()
Lam = MZ*np.exp(t)
print(f'ln(Lambda/MZ)={t:.4f}  Lambda={Lam:.3e} GeV   (paper: 9.7e16)')
aiL = ai - (b/(2*pi))*t
print('1/alpha_i(Lambda) =', np.round(aiL,3))
aG = 0.5*(aiL[1]+aiL[2])
print(f'common boundary 1/alpha_GUT = {aG:.3f}')
pred = aG + (b/(2*pi))*t
print('predicted 1/alpha_i(MZ) from common boundary =', np.round(pred,2))
print('observed =', ai, '  paper claims U(1) prediction 100.9')
# also alpha1-alpha2 crossing
t12 = ((ai[0]-ai[1])/((b[0]-b[1])/(2*pi))).item()
print(f'alpha1=alpha2 crossing: ln={t12:.3f}, Lambda={MZ*np.exp(t12):.3e}')
print('1/alpha values there:', np.round(ai-(b/(2*pi))*t12,3))

hr('5. Spectral action ratio')
M_Pl=1.220890e19
inv16piG = M_Pl**2/(16*pi)
print(f'1/(16 pi G)={inv16piG:.4e} GeV^2')
ratio=1.245e36
print(f'implied 1/g^2 = {inv16piG/ratio:.3f}')
NF=96
for Tg in (6,10):
    print(f'  Tg={Tg}: f2/f4=1 -> Lambda={np.sqrt(ratio*2*Tg/NF):.3e} GeV')
print('paper normalization factor 2 (48 vs 24 pi^2) -> Lambda x sqrt2 up:',
      f'{np.sqrt(ratio*2*6/NF)/1e17:.2f}..{np.sqrt(ratio*2*10/NF)/1e17:.2f} e17')

hr('6. Q5')
n=5; V=1<<n
L=np.zeros((V,V))
for x in range(V):
    for k in range(n):
        L[x,x]+=1; L[x,x^(1<<k)]-=1
ev=np.sort(np.linalg.eigvalsh(L))
print('E=',int(round(L.sum()/2)))
print('spectrum unique:', np.round(np.unique(np.round(ev,8)),4))
print('multiplicities:', [int(np.sum(np.abs(ev-2*k)<1e-8)) for k in range(6)],
      ' expected', [comb(5,k) for k in range(6)])
sgn=np.array([(-1)**bin(x).count('1') for x in range(V)])
for tt in (0.3,1.0,2.0):
    S=float(np.sum(sgn*np.exp(-tt*ev)))
    print(f't={tt}: {S:.8f} vs (1-e^-2t)^5={float((1-np.exp(-2*tt))**5):.8f}')

hr('7. misc')
print('k_UV l_P:', [round(float(np.sqrt(q)/(4*np.sqrt(pi)*D)),4) for q,D in [(1,0.5),(2,1),(4,2)]])
print('(m_t/Lambda)^2:', (173/5e17)**2)
print('2.96e36/1.245e36=', inv16piG/ratio)
print('S(12,3)=86526 check:', 86526)
