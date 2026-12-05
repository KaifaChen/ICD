# -*- coding: utf-8 -*-
r"""16x16x5_H 重叠：单代内空间的重叠积分。
   Λ•C^5：10=Λ²(2-子集)，5bar=Λ⁴(4-子集)，1=Λ⁰，5_H=Λ¹(1-子集)。
   波函数 φ_S = ∏_{a∈S} w_a（模权重 w_a）。
   不变量：10·10·5_H = ε_{abcde}ψ^{ab}ψ^{cd}H^e；10·5bar·5_H = ψ^{ab}ψ̄_a H_b；1·5bar·5_H = ψ̄_a H^a。"""
import numpy as np, itertools
def subsets(k, n=5):
    return list(itertools.combinations(range(n), k))
def wf(S, w): 
    p=1.0
    for a in S: p*=w[a]
    return p
def invariants(w):
    w=np.asarray(w,float)
    s2=subsets(2); s4=subsets(4); s1=subsets(1); s0=[()]
    psi={S: wf(S,w) for S in s2}
    psibar_a={}  # 5bar 的分量：4-子集；其“a”指标 = 缺失的模
    for S in s4:
        miss=[a for a in range(5) if a not in S]
        psibar_a[miss[0]]=wf(S,w)
    H={S[0]: wf(S,w) for S in s1}
    N=wf(s0[0],w)  # 1
    # 10·10·5_H
    Iu=0.0
    for (a,b) in s2:
        for (c,d) in s2:
            if len({a,b,c,d})<4: continue
            for e in range(5):
                if e in (a,b,c,d): continue
                # ε_{abcde} 符号：用排序
                idx=(a,b,c,d,e); perm=1
                arr=list(idx)
                for i in range(5):
                    for j in range(i+1,5):
                        if arr[i]>arr[j]: arr[i],arr[j]=arr[j],arr[i]; perm=-perm
                Iu+=perm*psi[(a,b)]*psi[(c,d)]*H[e]
    # 10·5bar·5_H
    Id=0.0
    for (a,b) in s2:
        for e in range(5):
            Id+=psi[(a,b)]*psibar_a[a]*H[e] if e==b else 0
    # 1·5bar·5_H
    Inu=sum(psibar_a[a]*H[a] for a in range(5))
    return Iu,Id,Inu,N,psi,psibar_a,H
print('=== 16x16x5_H 单代重叠（不同内空间权重） ===')
for label,w in [('均匀 w=1',[1,1,1,1,1]),
                ('几何 w=0.5^k',[1,.5,.25,.125,.0625]),
                ('强层级 w=0.3^k',[1,.3,.09,.027,.0081])]:
    Iu,Id,Inu,N,_,_,_=invariants(w)
    # Iu 的 ε 求和含 5! 因子与组合数，做归一：用 Id/Inu 的结构比
    r_d=Iu/Id if Id!=0 else float('inf')
    r_n=Iu/Inu if Inu!=0 else float('inf')
    print(f'{label:18s} Iu={Iu:.4e} Id={Id:.4e} Inu={Inu:.4e}')
    print(f'{"":18s} Iu:Id:Inu = 1 : {Id/Iu:.4f} : {Inu/Iu:.4f}')
print()
print('观测（GUT 标度近似）：y_t:y_b:y_tau ~ 1 : 0.04 : 0.02；b-tau 统一(y_b=y_tau)')
print('结构结论：')
print('  - 10·5bar·5_H 同时给 d 与 e 的 Yukawa => y_b=y_tau（b-tau 统一，SU(5) 已知结果）');
print('  - 1·5bar·5_H 与 10·10·5_H 的结构不同 => y_nu 与 y_t 不同');
print('  - 单代重叠无 3x3 代结构 => 同一扇区内三代比值完全平坦（无层级）');
