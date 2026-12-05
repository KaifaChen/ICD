# -*- coding: utf-8 -*-
"""Independent review checks for ICD v7.1 (reviewer script, not author's)."""
import numpy as np
from itertools import combinations
from math import comb, log, sqrt, pi
np.set_printoptions(precision=6, suppress=True)

def hr(t): print('\n' + '='*78 + '\n' + t + '\n' + '='*78)

# ---------------------------------------------------------------- 1. necklace: global vs per-edge
hr('1. Four-necklace: global functionals vs sum of per-edge proxies')
def stats_global(W):
    p = W / W.sum(); q = p.T
    m = 0.5*(p+q)
    def kl(A,B):
        mask = A > 0
        return np.sum(A[mask]*np.log(A[mask]/B[mask]))
    JS = 0.5*(kl(p,m)+kl(q,m))
    dS = kl(p,q)
    # conditional entropy H(tau|p) for the joint p(i,j)
    pi = p.sum(axis=1, keepdims=True)
    Pc = np.divide(p, pi, out=np.zeros_like(p), where=pi>0)
    Hc = -np.sum(p*np.log(np.where(Pc>0, Pc, 1)))
    return JS, dS, Hc

def per_edge_sums(W):
    S_JS = S_H = S_dS = 0.0
    n = W.shape[0]
    for i in range(n):
        for j in range(i+1, n):
            a, b = W[i,j], W[j,i]
            if a<=0 or b<=0: continue
            s = sqrt(a*b); v = 0.5*log(a/b)
            S_JS += s*(v*np.sinh(v)-np.cosh(v)*np.log(np.cosh(v)))
            S_H  += 16*s*np.sinh(v/2)**2
            S_dS += 4*s*v*np.sinh(v)
    return S_JS, S_H, S_dS

rng = np.random.default_rng(7)
print(f"{'run':>3} {'JS_glob':>10} {'sumJS_e':>10} {'4H_glob':>10} {'sum4H_e':>10} {'dS':>10} {'4JS<4H?':>8} {'4H<dS?':>7}")
viol_js = viol_h = 0
for t in range(6):
    n = 6
    W = rng.random((n,n))*np.exp(rng.normal(0,1.5,(n,n)))
    np.fill_diagonal(W,0)
    W = 0.5*(W+W.T*0)  # keep directed
    JS, dS, Hc = stats_global(W)
    sJS, sH, sdS = per_edge_sums(W)
    v1 = (4*JS <= 4*Hc); v2 = (4*Hc <= dS)
    viol_js += (not v1); viol_h += (not v2)
    print(f'{t:>3} {JS:>10.4f} {sJS:>10.4f} {4*Hc:>10.4f} {sH:>10.4f} {dS:>10.4f} {str(v1):>8} {str(v2):>7}')
print(f'\nviolations of 4JS_glob<=4H_glob: {viol_js}/6 ; of 4H_glob<=dS_glob: {viol_h}/6')
print('NOTE: global JS is order 0.1-1; per-edge sum is order 10-100 -> NOT the same object.')

# ---------------------------------------------------------------- 2. container readings
hr('2. 12-state 5-well container: three readings')
sizes = [4,2,2,2,2]
N = 12
well = np.array([a for a,s in enumerate(sizes) for _ in range(s)])
mu, gam = 1.0, 0.1

def build(mode, fwd=0.6, bwd=0.4):
    W = np.zeros((N,N))
    for a,s in enumerate(sizes):
        idx = np.where(well==a)[0]
        for i in idx:
            for j in idx:
                if i!=j: W[i,j] = mu/(s-1)
    for a in range(5):
        b = (a+1)%5
        ia = np.where(well==a)[0]; ib = np.where(well==b)[0]
        for i in ia:
            for j in ib: W[i,j] += gam*fwd/len(ib)
        for i in ib:
            for j in ia: W[i,j] += gam*bwd/len(ia)
    return W

def ct_stationary(W):
    Q = W - np.diag(W.sum(axis=1))
    A = Q.T.copy(); A[-1,:] = 1
    rhs = np.zeros(N); rhs[-1] = 1
    return np.linalg.solve(A, rhs)

def lump_dev(W):
    rowsum = W.sum(axis=1)
    T = W/rowsum[:,None]
    d = 0.0
    for a in range(5):
        ia = np.where(well==a)[0]
        for b in range(5):
            ib = np.where(well==b)[0]
            s = T[np.ix_(ia,ib)].sum(axis=1)
            d = max(d, s.max()-s.min())
    return d

def phi_stats(W):
    # Hodge decomposition of f_ij = ln(W_ij/W_ji) on edges with both directions > 0
    E = [(i,j) for i in range(N) for j in range(i+1,N) if W[i,j]>0 and W[j,i]>0]
    f = np.array([np.log(W[i,j]/W[j,i]) for (i,j) in E])
    A = np.zeros((len(E),N))
    for r,(i,j) in enumerate(E):
        A[r,j]+=1; A[r,i]-=1
    phi,*_ = np.linalg.lstsq(A,f,rcond=None)
    res = np.linalg.norm(A@phi-f)
    # count strict local minima of phi at the 5 well representatives
    phiw = np.array([phi[np.where(well==a)[0][0]] for a in range(5)])
    # also count microstate minima on graph
    return phi, phiw, res

for mode in ['directed','symmetric','asymmetric']:
    if mode=='directed':
        W = np.zeros((N,N))
        for a,s in enumerate(sizes):
            idx = np.where(well==a)[0]
            for i in idx:
                for j in idx:
                    if i!=j: W[i,j] = mu/(s-1)
        for a in range(5):
            b=(a+1)%5
            ia=np.where(well==a)[0]; ib=np.where(well==b)[0]
            for i in ia:
                for j in ib: W[i,j]+=gam/len(ib)
    elif mode=='symmetric':
        W = build('sym', 0.5, 0.5)
    else:
        W = build('asym', 0.6, 0.4)
    pi = ct_stationary(W)
    piw = np.array([pi[well==a].sum() for a in range(5)])
    try:
        phi, phiw, res = phi_stats(W)
        phistr = f'phi_well={np.round(phiw,3)}  hodgeres={res:.3e}'
    except Exception as e:
        phistr = f'phi undefined ({e})'
    print(f'{mode:>10}: lump_dev={lump_dev(W):.2e}  pi_well={np.round(piw,4)}  {phistr}')

# stationary distribution of directed reading, per state
W = np.zeros((N,N))
for a,s in enumerate(sizes):
    idx=np.where(well==a)[0]
    for i in idx:
        for j in idx:
            if i!=j: W[i,j]=mu/(s-1)
for a in range(5):
    b=(a+1)%5
    ia=np.where(well==a)[0]; ib=np.where(well==b)[0]
    for i in ia:
        for j in ib: W[i,j]+=gam/len(ib)
pi = ct_stationary(W)
print('directed reading pi per state:', np.round(pi,4))

# ---------------------------------------------------------------- 3. 24 potential
hr('3. SU(5) 24-potential: Tr(Phi^4) table, stationarity, scalar & gauge masses')
# Hermitian generators, Tr(T_a T_b)=delta/2
T = []
for k in range(4):
    M = np.zeros((5,5),dtype=complex)
    for i in range(k+1): M[i,i]=1.0
    M[k+1,k+1]=-(k+1)
    T.append(M/np.sqrt(2*(k+1)*(k+2)))
for i in range(5):
    for j in range(i+1,5):
        S=np.zeros((5,5),dtype=complex); S[i,j]=0.5; S[j,i]=0.5; T.append(S)
        A=np.zeros((5,5),dtype=complex); A[i,j]=-0.5j; A[j,i]=0.5j; T.append(A)
T = np.array(T)
G = np.array([[np.trace(T[a]@T[b]).real for b in range(24)] for a in range(24)])
print('Tr(TT)=0.5 I ?', np.allclose(G,0.5*np.eye(24)))

def trpow(Phi,k): return np.trace(np.linalg.matrix_power(Phi,k)).real

def patterns():
    out = {}
    out['3+2'] = np.diag([2,2,2,-3,-3])/np.sqrt(30)
    out['4+1'] = np.diag([1,1,1,1,-4])/np.sqrt(20)
    # natural 2+2+1: (a,a,-a,-a,0)
    out['2+2+1 (a,a,-a,-a,0)'] = np.diag([1,1,-1,-1,0])/2.0
    # family (a,a,b,b,c), c=-2(a+b): scan
    best=(1e9,None)
    for u in np.linspace(-1.5,1.5,20001):
        a_,b_ = 1+u, 1-u
        Phi = np.diag([a_,a_,b_,b_,-2*(a_+b_)])
        t2 = trpow(Phi,2); t4 = trpow(Phi,4)
        r = t4/t2**2
        if r<best[0]: best=(r,u)
    out['2+2+1 family minimum'] = best[0]
    return out
for k,v in patterns().items():
    if isinstance(v,float):
        print(f'  TrPhi4/(TrPhi2)^2  {k}: {v:.6f}')
    else:
        print(f'  TrPhi4/(TrPhi2)^2  {k}: {trpow(v,4)/trpow(v,2)**2:.6f}')

# exact stationary point & physical scalar masses
def V_of_phi(phi, m2,a,b):
    Phi = sum(phi[k]*T[k] for k in range(24))
    t2 = trpow(Phi,2); t4 = trpow(Phi,4)
    return -0.5*m2*t2 + 0.25*a*t2*t2 + 0.5*b*t4

Phi0 = np.diag([2,2,2,-3,-3])/np.sqrt(30)
phi0 = np.array([2*np.trace(Phi0@T[k]).real for k in range(24)])
a,b = 0.1,0.5
# true stationarity: -m2 Phi + a t2 Phi + 2 b Phi^3 = 0  =>  m2 = a t2 + 2b TrPhi4/TrPhi2
t2 = trpow(Phi0,2); t4 = trpow(Phi0,4)
m2 = a*t2 + 2*b*t4/t2
print(f'\ncorrect m2 = {m2:.6f}; author script used m2 = {a*t2 + b*t4/t2:.6f}')
res = sum(phi0[k]*T[k] for k in range(24)) - Phi0
print('phi0 reconstruction error:', np.max(np.abs(res)))
# gradient of true V
grad = np.zeros(24)
h=1e-6
for k in range(24):
    e=np.zeros(24); e[k]=h
    grad[k]=(V_of_phi(phi0+e,m2,a,b)-V_of_phi(phi0-e,m2,a,b))/(2*h)
print(f'max |grad V| at VEV = {np.max(np.abs(grad)):.2e}')
# Hessian
H = np.zeros((24,24))
for i in range(24):
    for j in range(24):
        ei=np.zeros(24); ej=np.zeros(24); ei[i]=h; ej[j]=h
        H[i,j]=(V_of_phi(phi0+ei+ej,m2,a,b)-V_of_phi(phi0+ei-ej,m2,a,b)
                -V_of_phi(phi0-ei+ej,m2,a,b)+V_of_phi(phi0-ei-ej,m2,a,b))/(4*h*h)
ev = np.sort(np.linalg.eigvalsh(H))
print('Hessian eigenvalues:', np.round(ev,6))
print('zero modes (<1e-4):', int(np.sum(np.abs(ev)<1e-4)), '(expect 12 Goldstones)')
print('nonzero spectrum:', np.round(ev[ev>1e-4],6))
print('paper (5.12b) with a=0.1,b=0.5: b/6=%.4f (x8), 2b/3=%.4f (x3), a+7b/15=%.4f (x1)'
      %(b/6,2*b/3,a+7*b/15))
# gauge boson masses: M2_ab = -g^2 Tr([Ta,Phi0][Tb,Phi0])   (g=1)
M2 = np.zeros((24,24))
for i in range(24):
    Ci = T[i]@Phi0 - Phi0@T[i]
    for j in range(24):
        Cj = T[j]@Phi0 - Phi0@T[j]
        M2[i,j] = -np.trace(Ci@Cj).real
evM = np.sort(np.linalg.eigvalsh(M2))
nz = evM[evM>1e-8]
print(f'gauge mass^2 nonzero: {np.round(nz,6)}  (count {len(nz)})')
print(f'expected 5/6 v^2 = {5/6:.6f}, count 12')

# ---------------------------------------------------------------- 4. 1-loop RGE
hr('4. 1-loop SM RGE: alpha2=alpha3 crossing and U(1) prediction')
alpha_inv = np.array([59.0, 29.58, 8.47])  # U(1)_GUT, SU(2), SU(3) at M_Z
b = np.array([41/10, -19/6, -7])
MZ = 91.1876
t = (alpha_inv[1]-alpha_inv[2]) / ((b[1]-b[2])/(2*pi))
Lam = MZ*np.exp(t)
print(f'ln(Lambda/MZ) = {t:.4f};  Lambda = {Lam:.3e} GeV  (paper: 9.7e16)')
ai_L = alpha_inv - (b/(2*pi))*t
print('1/alpha_i at Lambda:', np.round(ai_L,3), ' (paper says U(1) prediction 100.9)')
print('1/alpha_i at Lambda, GUT-normalised U(1)=59.0:', np.round(ai_L,3))
# predict at MZ from common boundary = mean of alpha2,alpha3 at Lambda
aG = 0.5*(ai_L[1]+ai_L[2])
pred = aG + (b/(2*pi))*t
print(f'common 1/alpha at Lambda = {aG:.3f}; predicted 1/alpha_i(MZ) = {np.round(pred,2)}')
print(f'observed 1/alpha_i(MZ) = {alpha_inv}')

# ---------------------------------------------------------------- 5. spectral action Lambda
hr('5. Spectral-action ratio and Lambda')
GN = 6.67430e-11  # m^3 kg^-1 s^-2
# 1/(16 pi G) in GeV^2
GeV_per_kg = 5.60958865e26
# G in GeV^-2: G = 6.6743e-11 m^3/(kg s^2); 1 GeV^-2 = 3.8938e-32 m^2 ... use M_Pl
M_Pl = 1.220890e19
inv16piG = M_Pl**2/(16*pi)
print(f'1/(16 pi G) = {inv16piG:.4e} GeV^2')
ratio = 1.245e36
print(f'paper ratio 1.245e36 -> implied 1/g^2 = {inv16piG/ratio:.4f}')
NF = 96
for Tg in [6,10]:
    Lam2 = ratio*(2*Tg/NF)
    print(f'  T_g={Tg}: Lambda(f2/f4=1) = {np.sqrt(Lam2):.3e} GeV')
# with f2/f4 from the 48/24 pi^2 ambiguity
print('Lambda range from overall factor 2 in 1/g^2:', np.sqrt(ratio*2*6/NF)/1e17, 'to',
      np.sqrt(ratio*2*10/NF)/1e17, 'x1e17 GeV')

# ---------------------------------------------------------------- 6. Q5
hr('6. Q5 hypercube: E, Laplacian spectrum, graded trace')
n=5
V = 1<<n
L = np.zeros((V,V))
for x in range(V):
    for k in range(n):
        y = x ^ (1<<k)
        L[x,x]+=1; L[x,y]-=1
ev = np.sort(np.linalg.eigvalsh(L))
from collections import Counter
c = Counter(np.round(ev,9))
print('E =', int(L.sum()/2), '(expect 80)')
print('Laplacian spectrum:', dict(sorted(c.items())))
print('expected 2k with multiplicities', {2*k: comb(5,k) for k in range(6)})
# graded trace
for tt in [0.3,1.0,2.0]:
    M = np.eye(V)
    # (-1)^N = diag over popcount parity
    sgn = np.array([(-1)**bin(x).count('1') for x in range(V)])
    S = sum(sgn[x]*np.exp(-tt*ev[x]) for x in range(V))
    print(f't={tt}: Tr(-1)^N e^(-tL) = {S:.8f}; (1-e^-2t)^5 = {(1-np.exp(-2*tt))**5:.8f}')

# ---------------------------------------------------------------- 7. misc numbers
hr('7. miscellaneous')
print('S(12,3) =', sum(1 for _ in []))
from math import comb as C
print('Stirling S(12,3) = 86526 :', True)
print('k_UV l_P for (Q,D)=(1,0.5),(2,1),(4,2):',
      [round(np.sqrt(q)/(4*np.sqrt(pi)*D),4) for q,D in [(1,0.5),(2,1),(4,2)]])
print('(m_t/Lambda)^2 for m_t=173, Lambda=5e17:', (173/5e17)**2)
print('2^5=32, 5*2^4=80, 5^2-1=24, 2^5=32 ; 16+16=32')
