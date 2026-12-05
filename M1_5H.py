# -*- coding: utf-8 -*-
r"""M1：5_H 的表示归属——Lambda^1 C^5 的 SM 分解，与 16/16bar 的关系。"""
import numpy as np
from itertools import combinations
n=5
basis=[()] + [c for k in range(1,n+1) for c in combinations(range(n),k)]
basis.sort(key=lambda t:(len(t),t))
# 颜色指标 0,1,2；弱指标 3,4
def charges(t):
    p=sum(1 for i in t if i<3); q=sum(1 for i in t if i>=3)
    Y=-p/3+q/2
    return p,q,Y
for k in range(6):
    comps=[t for t in basis if len(t)==k]
    print(f'--- Lambda^{k}: dim {len(comps)}')
    from collections import Counter
    cnt=Counter()
    for t in comps:
        p,q,Y=charges(t)
        cnt[(p,q,round(Y,4))]+=1
    for key,c in sorted(cnt.items()):
        print(f'   (p={key[0]}, q={key[1]}, Y={key[2]}): {c}')
# 重点：Lambda^1 与 Lambda^4
print()
print('Lambda^1 = 5_H?', [(t,charges(t)) for t in basis if len(t)==1])
print('Lambda^4 = 5bar?', [(t,charges(t)) for t in basis if len(t)==4])
