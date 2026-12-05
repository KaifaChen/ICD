# -*- coding: utf-8 -*-
r"""SU(5) 张量积：5 ⊗ 50 是否含 75？用维数公式 + 单箱 Littlewood-Richardson。"""
from math import factorial
from itertools import combinations

def dim_SU5(lam):
    # lam: 4 个非增整数（第 5 行为 0）
    l = tuple(lam) + (0,)
    if any(l[i] < l[i+1] for i in range(4)): return 0
    num = 1; den = 1
    for i in range(5):
        for j in range(i+1,5):
            num *= (l[i] - l[j] + (j - i))
    for k in range(1,5):
        den *= factorial(k)
    return num // den if num % den == 0 else num/den

# 找 dim=50 与 dim=75 的分拆
cands = {}
for a in range(0,7):
    for b in range(0,a+1):
        for c in range(0,b+1):
            for d in range(0,c+1):
                if a+b+c+d > 7: continue
                D = dim_SU5((a,b,c,d))
                cands.setdefault(D, []).append((a,b,c,d))
for D in (5,10,15,24,45,50,75,105,175):
    if D in cands:
        print(f'dim {D}: {cands[D]}')
print()
# 5 = (1,0,0,0)；5⊗50 = 对 50 的分拆加一个箱
for d50 in cands.get(50,[]):
    print('50 的分拆 =',d50)
    outs=[]
    # 加一个箱到第 i 行（保持非增）
    l=list(d50)+( [0] )
    for i in range(5):
        mu=l[:]
        mu[i]+=1
        # 检查非增
        if any(mu[k]<mu[k+1] for k in range(4)): continue
        mu4=tuple(mu[:4])
        if sum(mu4)!=sum(d50)+1: continue
        D=dim_SU5(mu4)
        outs.append((mu4,D))
    print('  5⊗50 分解:',outs,'总维数',sum(D for _,D in outs))
