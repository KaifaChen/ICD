# -*- coding: utf-8 -*-
r"""P1 重导 R1+R2（最小模型）：同一张 3 态不对称环上算
   R1: NESS 电流 J、回路亲和 F、sigma = J/F（Onsager 响应）
   R2: 同一 (L,Q) 的 MSR 核 K(0)=L^T Q^-1 L 的谱矩 c0,c2,c4
   R3/R4: 比值与无量纲组合是否与 (a,b) 无关。
   选择说明：3 态环是能同时定义"图上 sigma"与"核矩"的最简对象。"""
import numpy as np
rng=np.random.default_rng(0)

def ring(a,b):
    W=np.zeros((3,3))
    for i in range(3):
        W[i,(i+1)%3]=a      # 顺
        W[(i+1)%3,i]=b      # 逆
    L=W-np.diag(W.sum(axis=1))
    # NESS: pi L = 0
    A=np.vstack([L.T,np.ones((1,3))]); rhs=np.array([0,0,0,1.0])
    pi,*_=np.linalg.lstsq(A,rhs,rcond=None)
    pi=np.abs(pi); pi=pi/pi.sum()
    # 电流（边 0->1）
    J=a*pi[0]-b*pi[1]
    # 回路亲和（3 条边：顺/逆比 = a/b）
    Fcycle=3*np.log(a/b)
    sigma=J/Fcycle
    # 噪声协方差（每态对角）：Q_ii = sum_j (W_ij pi_i + W_ji pi_j)
    Q=np.diag([sum(W[i,j]*pi[i]+W[j,i]*pi[j] for j in range(3) if j!=i) for i in range(3)])
    # 核 K(0)=L^T Q^-1 L
    K0=L.T@np.linalg.inv(Q)@L
    # 谱矩：以 L 的本征值 mu 为"模态"，K0 在 mu 基下的投影谱
    ev,U=np.linalg.eig(L)
    idx=np.argsort(np.abs(ev))
    ev=ev[idx]; U=U[:,idx]
    # K0 在模态基下的对角元 k_m = <u_m|K0|u_m>/<u_m|u_m>
    km=[]
    for m in range(3):
        u=U[:,m]
        km.append(np.real(u.conj()@K0@u)/np.real(u.conj()@u))
    km=np.array(km)
    # 把非零模态的衰减率 lam=-Re(mu) 作为 k^2 的类比，拟合 k_m = c0 + c2*(lam)
    # 只对快模态（两个复共轭）做：用 lam 与 k_m 的对应
    lam=-np.real(ev)
    # 拟合 c0,c2,c4：用三个点 (lam_m, km_m)
    M=np.vstack([np.ones(3),lam,lam**2]).T
    try:
        coef,*_=np.linalg.lstsq(M,km,rcond=None)
        c0,c2,c4=coef
    except Exception:
        c0=c2=c4=np.nan
    return dict(pi=pi,J=J,F=Fcycle,sigma=sigma,Q=Q,km=km,lam=lam,c0=c0,c2=c2,c4=c4,K0=K0)

print('=== R1/R2：3 态环（a 顺, b 逆） ===')
print(' a     b    pi0     J        F       sigma       c0       c2       c4      c2/sigma  c0c4/c2^2')
rows=[]
for a,b in [(1.0,0.5),(1.0,0.8),(1.0,0.2),(2.0,1.0),(0.5,0.25),(1.0,0.1)]:
    r=ring(a,b); rows.append((a,b,r))
    print(' %.2f  %.2f  %.4f  %.4e  %.4f  %.4e  %.4e % .4e % .4e  %.4f  %.4f' % (
        a,b,r['pi'][0],r['J'],r['F'],r['sigma'],r['c0'],r['c2'],r['c4'],
        r['c2']/r['sigma'] if r['sigma'] else np.nan,
        r['c0']*r['c4']/r['c2']**2 if r['c2'] else np.nan))
print()
print('=== R3/R4 判定 ===')
sig=[r['sigma'] for _,_,r in rows]; c2=[r['c2'] for _,_,r in rows]
comb=[r['c0']*r['c4']/r['c2']**2 for _,_,r in rows]
import numpy as np
print('sigma 范围: %.3e .. %.3e'%(min(sig),max(sig)))
print('c2/sigma 范围: %.3f .. %.3f'%(min([x/y for x,y in zip(c2,sig)]),max([x/y for x,y in zip(c2,sig)])))
print('c0c4/c2^2 范围: %.3f .. %.3f'%(min(comb),max(comb)))
print()
print('说明：模型参数 a,b 变，若某组合保持常数/简单关系 => 可能是"同一对象的纯关系"。')
print('      当前最小模型只用来判"图上 sigma 与核矩能不能连起来"，不直接等同物理耦合。')
