import numpy as np
from math import comb
import scipy.linalg as sla
for n in (1,2,5):
    V=1<<n
    L=np.zeros((V,V))
    for x in range(V):
        for k in range(n):
            L[x,x]+=1; L[x,x^(1<<k)]-=1
    N=np.diag([float(bin(x).count("1")) for x in range(V)])
    sgn=np.array([(-1)**bin(x).count("1") for x in range(V)])
    print("n=",n,"  ||L-2N||=",np.linalg.norm(L-2*N))
    for t in (0.5,1.0):
        M=sla.expm(-t*L)
        tr=float(np.sum(sgn*np.diag(M)))
        binom=float(sum(comb(n,k)*(-1)**k*np.exp(-2*t*k) for k in range(n+1)))
        print("   t=%.1f  trace(-1)^N e^-tL = %.6e ; binomial (1-e^-2t)^n = %.6f"%(t,tr,binom))
    print("   diag(e^-tL) at t=1:", np.round(np.diag(sla.expm(-L))[:4],6), " (constant by vertex transitivity)")
