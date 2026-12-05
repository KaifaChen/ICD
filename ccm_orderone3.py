# -*- coding: utf-8 -*-
r"""order-one 作为对 M1,M3 的线性约束：求解空间维数（N=1 与 N=3）。"""
import numpy as np
def build(N):
    n=[1,1,2,2,3,3]
    blocks=[(2,0),(2,4),(3,0),(3,4)]
    def bd(a,b): return n[a]*N*n[b]
    offs={}; s=0
    for (a,b) in blocks: offs[(a,b)]=s; s+=bd(a,b)
    D=s
    def Lop(a_rep,mat):
        M=np.zeros((D,D),dtype=complex)
        for (a,b) in blocks:
            if a!=a_rep: continue
            o=offs[(a,b)]; na=n[a]; nb=n[b]
            M[o:o+na*N*nb,o:o+na*N*nb]=np.kron(np.kron(mat,np.eye(N)),np.eye(nb))
        return M
    def Rop(b_rep,mat):
        M=np.zeros((D,D),dtype=complex)
        for (a,b) in blocks:
            if b!=b_rep: continue
            o=offs[(a,b)]; na=n[a]; nb=n[b]
            M[o:o+na*N*nb,o:o+na*N*nb]=np.kron(np.kron(np.eye(na),np.eye(N)),mat.T)
        return M
    # D 基：M1, M3 各 (2N)^2 复
    Dlist=[]
    for which in ['M1','M3']:
        for i in range(2*N):
            for j in range(2*N):
                for im in [0,1]:
                    M=np.zeros((D,D),dtype=complex)
                    X=np.zeros((2*N,2*N),dtype=complex); X[i,j]=1j**im
                    if which=='M1':
                        o1=offs[(2,0)]; o2=offs[(3,0)]
                        M[o2:o2+2*N,o1:o1+2*N]=X; M[o1:o1+2*N,o2:o2+2*N]=X.conj().T
                    else:
                        o3=offs[(2,4)]; o4=offs[(3,4)]
                        B=np.kron(X,np.eye(3))
                        M[o4:o4+6*N,o3:o3+6*N]=B; M[o3:o3+6*N,o4:o4+6*N]=B.conj().T
                    Dlist.append(M)
    # A_F 生成元
    s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex)
    lam=[np.array([[0,1,0],[1,0,0],[0,0,0]],dtype=complex),
         np.array([[0,-1j,0],[1j,0,0],[0,0,0]],dtype=complex),
         np.diag([1,-1,0]).astype(complex),
         np.array([[0,0,1],[0,0,0],[1,0,0]],dtype=complex),
         np.array([[0,0,-1j],[0,0,0],[1j,0,0]],dtype=complex),
         np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=complex),
         np.array([[0,0,0],[0,0,-1j],[0,1j,0]],dtype=complex),
         np.diag([1,1,-2]).astype(complex)/np.sqrt(3)]
    tests=[]
    for z in [1,1j]:
        M=np.zeros((D,D),dtype=complex)
        for (a,b) in blocks:
            o=offs[(a,b)]; M[o:o+bd(a,b),o:o+bd(a,b)]=z*np.eye(bd(a,b))
        tests.append(M)
    for q in [np.eye(2,dtype=complex),1j*s1,1j*s2,1j*s3]:
        tests.append(Lop(2,q))
    for lamv in [1,1j]:
        tests.append(Lop(3,np.diag([lamv,lamv.conjugate()])))
    for mm in [np.eye(3,dtype=complex)]+lam:
        tests.append(Rop(4,mm))
    return D,Dlist,tests
for N in [1,3]:
    D,Dlist,tests=build(N)
    blocks_rows=[]
    for a in tests:
        for b in tests:
            cols=[]
            for Dm in Dlist:
                C=(Dm@a-a@Dm)@b - b@(Dm@a-a@Dm)
                v=C.reshape(-1)
                cols.append(np.concatenate([v.real,v.imag]))
            blocks_rows.append(np.array(cols).T)
    A=np.vstack(blocks_rows)
    u,s,vt=np.linalg.svd(A,full_matrices=False)
    tol=max(A.shape)*np.finfo(float).eps*max(s)*10
    rank=int(np.sum(s>tol))
    print(f'N={N}: D dim {D}, 参数 {len(Dlist)} 实, 约束秩 {rank}, 解空间 {len(Dlist)-rank}')
