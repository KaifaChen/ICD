# -*- coding: utf-8 -*-
import numpy as np
from math import comb
from itertools import product

# ---- Q5 graded trace done correctly ----
n=5; V=1<<n
L=np.zeros((V,V))
for x in range(V):
    for k in range(n):
        L[x,x]+=1; L[x,x^(1<<k)]-=1
E = int(round(-L.sum()/2))
print('E =', E, '(paper 80)')
ev=np.sort(np.linalg.eigvalsh(L))
print('spectrum multiplicities:', [int(np.sum(np.abs(ev-2*k)<1e-8)) for k in range(6)])
import scipy.linalg as sla
for tt in (0.3,1.0,2.0):
    M = sla.expm(-tt*L)
    sgn = np.array([(-1)**bin(x).count('1') for x in range(V)])
    tr = float(np.sum(sgn*np.diag(M)))
    print('t=%.1f graded trace = %.8f ; (1-e^-2t)^5 = %.8f' % (tt, tr, (1-np.exp(-2*tt))**5))

# ---- 12-state container, 3-block exact lumpability enumeration ----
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
# enumerate surjective labellings of 12 items into 3 blocks, fix first item = 0
from itertools import combinations
def partitions_k(n,k):
    # generate restricted growth strings
    a=[0]*n
    def rec(i, mx):
        if i==n:
            yield tuple(a); return
        for v in range(min(mx+1,k-1)+1):
            a[i]=v
            yield from rec(i+1, max(mx,v))
    yield from rec(1,0)

for name,(fwd,bwd) in [('asym 0.6/0.4',(0.6,0.4)),('sym 0.5/0.5',(0.5,0.5))]:
    W=build(fwd,bwd); T=W/W.sum(axis=1,keepdims=True)
    best=(1e9,None); nexact=0; cnt=0
    for lab in partitions_k(N,3):
        cnt+=1
        d=block_dev(T,np.array(lab))
        if d<1e-12: nexact+=1
        if d<best[0]: best=(d,lab)
    print(f'{name}: partitions={cnt}, exact={nexact}, min dev={best[0]:.4f}, argmin={best[1]}')
