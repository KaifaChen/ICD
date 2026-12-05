# -*- coding: utf-8 -*-
r"""D 白纸用：图的 Hodge–Dirac 谱（K3 与十二态容器图）。"""
import numpy as np

def hodge_dirac_spec(V, edges, name):
    E = len(edges)
    d = np.zeros((E, V))
    for e,(i,j) in enumerate(edges):
        d[e,i] = -1; d[e,j] = 1
    D = np.block([[np.zeros((V,V)), d.T],[d, np.zeros((E,E))]])
    ev = np.linalg.eigvalsh(D)
    b0 = V - np.linalg.matrix_rank(d)
    b1 = E - np.linalg.matrix_rank(d)
    print(f'{name}: V={V}, E={E}, c=E-V+1={E-V+1}')
    print(f'  ker dim = {int(np.sum(np.abs(ev)<1e-9))}（b0+b1 = {b0}+{b1} = {b0+b1}）')
    nz = ev[np.abs(ev)>1e-9]
    print(f'  非零谱（前 8）: {np.round(nz[:8],4)}')
    return D, ev

print('='*66)
print('K_3（味机关系层）的 Hodge–Dirac')
print('='*66)
hodge_dirac_spec(3, [(0,1),(1,2),(2,0)], 'K3')

print()
print('='*66)
print('十二态容器图的 Hodge–Dirac')
print('='*66)
sizes=[4,2,2,2,2]; N=sum(sizes)
well=np.zeros(N,dtype=int); k=0
for a,s in enumerate(sizes):
    for _ in range(s): well[k]=a; k+=1
edges=[]
for a,s in enumerate(sizes):
    idx=list(np.where(well==a)[0])
    for i in idx:
        for j in idx:
            if i<j: edges.append((i,j))
for a in range(5):
    b=(a+1)%5
    ia=list(np.where(well==a)[0]); ib=list(np.where(well==b)[0])
    for i in ia:
        for j in ib: edges.append((i,j))
hodge_dirac_spec(N, edges, '容器图')
