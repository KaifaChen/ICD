# -*- coding: utf-8 -*-
import numpy as np
from math import comb, pi
n=5; V=1<<n
L=np.zeros((V,V))
for x in range(V):
    for k in range(n):
        L[x,x]+=1; L[x,x^(1<<k)]-=1
ev=np.sort(np.linalg.eigvalsh(L))
print('E =', int(round(L.sum()/2)), '(paper 80)')
print('unique eigenvalues:', np.round(np.unique(np.round(ev,8)),4))
print('multiplicities:', [int(np.sum(np.abs(ev-2*k)<1e-8)) for k in range(6)],
      'expected', [comb(5,k) for k in range(6)])
sgn=np.array([(-1)**bin(x).count('1') for x in range(V)])
for tt in (0.3,1.0,2.0):
    print('t=%.1f: Tr(-1)^N e^{-tL} = %.8f ; (1-e^-2t)^5 = %.8f' %
          (tt, float(np.sum(sgn*np.exp(-tt*ev))), float((1-np.exp(-2*tt))**5)))
# check L = H (2N) H with Hadamard
H=np.zeros((V,V))
for x in range(V):
    for y in range(V):
        H[x,y]=(-1)**bin(x&y).bit_count()/np.sqrt(V)
Nop=np.diag([bin(x).count('1') for x in range(V)])
print('||L - H 2N H|| =', np.linalg.norm(L - H@(2*Nop)@H))
print('||[L,N]|| =', np.linalg.norm(L@Nop-Nop@L))

print()
print('spectral action: 1/(16 pi G) =', 1.220890e19**2/(16*pi))
for Tg in (6,10):
    for fac in (1,2):
        print('Tg=%d fac=%d: Lambda=%.3e' % (Tg,fac,np.sqrt(1.245e36*2*Tg/96*fac)))
print('(m_t/Lambda)^2 =', (173/5e17)**2)
print('k_UV l_P:', [round(float(np.sqrt(q)/(4*np.sqrt(pi)*D)),4) for q,D in [(1,0.5),(2,1),(4,2)]])
