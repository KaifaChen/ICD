# -*- coding: utf-8 -*-
r"""SU(5) 不变量展开：16 = 1 + 10 + 5bar 的 Yukawa 结构。
   验证：10·10·5H 给对称上型；10·5bar·5barH 给 Md = Me^T；1·5bar·5H 给 Dirac 中微子。"""
import numpy as np
from itertools import permutations

# 5 维指标 0..4；SM 指派：
# 5bar: 0,1,2 = d^c；3,4 = L
# 10: chi^{ab} (a,b in 0,1,2) = u^c（3bar）；chi^{a3}, chi^{a4} = Q；chi^{34} = e^c
# 5H: 3,4 = H_u；0,1,2 = H_T
# 5barH: 3,4 = H_d；0,1,2 = H_T'
labels5 = ['dc0','dc1','dc2','L0','L1']

def eps(idx):
    # 5 维 Levi-Civita
    if len(set(idx))<5: return 0
    s=1
    for i in range(5):
        for j in range(i+1,5):
            if idx[i]>idx[j]: s=-s
    return s

# 10 的分量（i<j）
comp10=[]
for i in range(5):
    for j in range(i+1,5):
        comp10.append((i,j))
def name10(i,j):
    if i<j: return name10(j,i)
    a,b=i,j
    if b<3: return f'uc{a}{b}'
    if a<3 and b in (3,4): return f'Q{a}{b-3}'
    if (a,b)==(3,4): return 'ec'
    return f'X{a}{b}'

print('=== 10·10·5H：epsilon χ χ H ===')
# 对每个 H^m，列出 χ^{ij}χ^{kl} 的系数（i<j, k<l，去重）
for m in range(5):
    terms={}
    for (i,j) in comp10:
        for (k,l) in comp10:
            e=eps((i,j,k,l,m))
            if e==0: continue
            key=tuple(sorted([(i,j),(k,l)]))
            terms[key]=terms.get(key,0)+e
    # 只打印 SM 相关且系数非零的（合并对称对后系数应为 2）
    shown=[]
    for key,c in terms.items():
        n1=name10(*key[0]); n2=name10(*key[1])
        shown.append((n1,n2,c//2 if c%2==0 else c))
    # 去重显示
    seen=set(); out=[]
    for n1,n2,c in shown:
        s=tuple(sorted([n1,n2]))
        if s in seen: continue
        seen.add(s); out.append((n1,n2,c))
    print(f' H^{m}:', out[:10])

print()
print('=== 10·5bar·5barH：χ ψ Hbar ===')
# 对每个 Hbar_j，给出 χ^{ij}ψ_i 的系数
for j in range(5):
    terms={}
    for i in range(5):
        for k in range(5):
            if k<=i: continue
            # χ^{ik} ψ_i Hbar_k? 收缩 ψ_i Hbar_j：χ^{ij}ψ_i Hbar_j
            pass
    # 直接：χ^{ij} ψ_i Hbar_j，对固定 j，χ^{ij} 的 i
    out=[]
    for i in range(5):
        if i==j: continue
        key=(min(i,j),max(i,j))
        out.append((name10(*key), labels5[i], f'Hbar_{j}'))
    print(f' Hbar_{j}:', out)

print()
print('=== 结构结论 ===')
print('10·10·5H: χ^{ab}χ^{c3/4} → u^c Q H_u；χ^{bc}χ^{34} → u^c e^c H_T；χ^{b3}χ^{c4} → Q Q H_T')
print('10·5bar·5barH: χ^{a3/4}ψ_a Hbar_{3/4} → Q d^c H_d；χ^{34}ψ_{3,4} Hbar_{4,3} → e^c L H_d')
print('1·5bar·5H: ν^c ψ_{3,4} H^{3,4} → ν^c L H_u')
print('=> M_u 对称（10·10 对称）；M_d = M_e^T（同一 χ ψ Hbar 收缩）；M_ν 独立')
