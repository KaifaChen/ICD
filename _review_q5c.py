# -*- coding: utf-8 -*-
import numpy as np
from math import comb
from itertools import product
import scipy.linalg as sla

n=5; V=1<<n
L=np.zeros((V,V))
for x in range(V):
    for k in range(n):
        L[x,x]+=1; L[x,x^(1<<k)]-=1
E = int(np.count_nonzero(np.triu(L,1)))
print('E =', E, '(paper 80)')
ev=np.sort(np.linalg.eigvalsh(L))
print('spectrum multiplicities:', [int(np.sum(np.abs(ev-2*k)<1e-8)) for k in range(6)])
sgn = np.array([(-1)**bin(x).count('1') for x in range(V)])
print('even/odd vertices:', int(np.sum(sgn>0)), int(np.sum(sgn<0)))
for tt in (0.3,1.0,2.0):
    M = sla.expm(-tt*L)
    tr = float(np.sum(sgn*np.diag(M)))
    print('t=%.1f: vertex-basis graded trace = %.3e ; (1-e^-2t)^5 = %.6f' %
          (tt, tr, (1-np.exp(-2*tt))**5))
# H (2N) H check
H=np.zeros((V,V))
for x in range(V):
    for y in range(V):
        H[x,y]=(-1)**bin(x&y).count('1')/np.sqrt(V)
Nop=np.diag([float(bin(x).count('1')) for x in range(V)])
print('||L - H(2N)H|| =', np.linalg.norm(L - H@(2*Nop)@H))
print('||[L,N]|| =', np.linalg.norm(L@Nop-Nop@L))

# ---- 3-block lumpability enumeration ----
sizes=[4,2,2,2,2]; N=12
well=np.array([a for a,s in enumerate(sizes) for _ in range(s)])
mu,gam=1.0,0.1
def build(fwd,bwd):
    W=np.zeros((N,N))
    for a,s in enumerate(sizes):
        idx=np.where(well==a)[0]
        for i in idx:
            for j in idx:
                if i!=j: W[i,j]=mu/(s-1)
    for a in range(5):
        b=(a+1)%5
        ia=np.where(well==a)[0]; ib=np.where(well==b)[0]
        for i in ia:
            for j in ib: W[i,j]+=gam*fwd/len(ib)
        for i in ib:
            for j in ia: W[i,j]+=gam*bwd/len(ia)
    return W
def block_dev(T, lab, K=3):
    d=0.0
    for A in range(K):
        ia=np.where(lab==A)[0]
        for B in range(K):
            ib=np.where(lab==B)[0]
            s=T[np.ix_(ia,ib)].sum(axis=1)
            d=max(d, float(s.max()-s.min()))
    return d
for name,(fwd,bwd) in [('asym 0.6/0.4',(0.6,0.4)),('sym 0.5/0.5',(0.5,0.5)),('directed',(1.0,0.0))]:
    W=build(fwd,bwd); T=W/W.sum(axis=1,keepdims=True)
    best=(1e9,None); nexact=0; cnt=0; exact_examples=[]
    for tail in product(range(3), repeat=N-1):
        lab=(0,)+tail
        if len(set(lab))<3: continue
        cnt+=1
        d=block_dev(T,np.array(lab))
        if d<1e-12:
            nexact+=1
            if len(exact_examples)<3: exact_examples.append(lab)
        if d<best[0]: best=(d,lab)
    print(f'{name}: partitions={cnt}, exact={nexact}, min dev={best[0]:.6g}')
    print('   argmin:', best[1])
    if exact_examples: print('   exact examples:', exact_examples)
