# -*- coding: utf-8 -*-
r"""容器 3-块划分枚举：有向环构造 vs 双向环构造，精确判据。
   有向环：well i -> well i+1 单向，速率 0.1；井内完整图速率 1。
   双向环：两个方向都有，速率 0.1。
"""
import numpy as np

sizes=[4,2,2,2,2]; N=sum(sizes)
well=np.array(sum([[w]*sz for w,sz in enumerate(sizes)],[]))

def build(directed):
    W=np.zeros((N,N))
    for i in range(N):
        for j in range(N):
            if i==j: continue
            if well[i]==well[j]: W[i,j]=1.0
            elif (well[j]-well[i])%5==1: W[i,j]=0.1
            elif (not directed) and (well[i]-well[j])%5==1: W[i,j]=0.1
    return W-np.diag(W.sum(axis=1))

def dev_of(Q, blocks):
    M=Q.copy(); np.fill_diagonal(M,0.0)
    blocks=np.array(blocks); k=blocks.max()+1; d=0.0
    for a in range(k):
        idx=np.where(blocks==a)[0]
        if len(idx)<2: continue
        for bb in range(k):
            bset=np.where(blocks==bb)[0]
            vals=np.array([M[i,bset].sum() for i in idx])
            d=max(d,abs(vals.max()-vals.min()))
    return d

def gen(n,k):
    blocks=[0]*n
    def rec(i,mx):
        if i==n:
            if mx+1==k: yield list(blocks)
            return
        for bb in range(min(mx+1,k-1)+1):
            blocks[i]=bb
            yield from rec(i+1,max(mx,bb))
    yield from rec(0,-1)

for directed, name, paper_val in ((True,'有向环',0.0909),(False,'双向环',0.0202)):
    Q=build(directed)
    best=(1e9,None)
    for b in gen(N,3):
        d=dev_of(Q,b)
        if d<best[0]: best=(d,b)
    print(f'{name}: 最小偏差 = {best[0]:.6f}（论文值 {paper_val}）')
    print(f'   最优划分 = {best[1]}')
    # 若是精确可集总，验证商链
    if best[0]<1e-10:
        blocks=np.array(best[1]); k=3
        print('   → 存在精确可集总的三块划分！')
    else:
        # 找精确划分的数量
        cnt=sum(1 for b in gen(N,3) if dev_of(Q,b)<1e-10)
        print(f'   精确可集总的三块划分个数 = {cnt}')
