# -*- coding: utf-8 -*-
r"""核对 √2 约定：容器 A（R12b 超立方体, eps=theta=0.5）与容器 B（U1 环面, theta=3）的实际 RMS。"""
import math

C = math.pi / 2

def make(nbits):
    NS = 1 << nbits
    PC = [bin(s).count("1") for s in range(NS)]
    cc = [[0.0]*nbits for _ in range(nbits)]
    for i in range(nbits):
        for j in range(nbits):
            if i != j: cc[i][j] = C*(1 if i<j else -1)
    return NS, PC, cc

def build(nbits, eps, theta):
    NS, PC, cc = make(nbits)
    E = [eps*PC[s] for s in range(NS)]
    th = [theta]*nbits
    T = [[0.0]*NS for _ in range(NS)]
    for s in range(NS):
        for i in range(nbits):
            if s >> i & 1: continue
            t = s | (1 << i)
            A = 0.5*(th[i] + sum(cc[i][j] for j in range(nbits) if (s >> j & 1)))
            T[s][t] = math.exp(-(E[t]-E[s])/2 + A)
            T[t][s] = math.exp(-(E[s]-E[t])/2 - A)
    for s in range(NS):
        z = sum(T[s])
        for t in range(NS): T[s][t] /= z
    return T

def solve_pi(T):
    n = len(T)
    A = [[0.0]*(n+1) for _ in range(n)]
    for j in range(n):
        for i in range(n):
            A[j][i] = T[i][j] - (1.0 if i==j else 0.0)
    for j in range(n): A[n-1][j] = 1.0
    A[n-1][n] = 1.0
    for c in range(n):
        piv = max(range(c,n), key=lambda r: abs(A[r][c]))
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        if abs(pv) < 1e-300: continue
        for k in range(c,n+1): A[c][k] /= pv
        for r in range(n):
            if r != c and A[r][c] != 0.0:
                f = A[r][c]
                for k in range(c,n+1): A[r][k] -= f*A[c][k]
    return [max(A[i][n],0.0) for i in range(n)]

def measure(nbits, eps, theta):
    NS, PC, cc = make(nbits)
    T = build(nbits, eps, theta)
    pi = solve_pi(T)
    E = 0; s2 = 0.0; DS = 0.0; chis = []
    for s in range(NS):
        for i in range(nbits):
            if s >> i & 1: continue
            t = s | (1 << i)
            a = pi[s]*T[s][t]; b = pi[t]*T[t][s]
            if a <= 0 or b <= 0: continue
            E += 1
            chi = (a-b)/(a+b)
            chis.append(abs(chi))
            s2 += math.asin(abs(chi))**2
            DS += (a-b)*math.log(a/b)
    Deq = math.sqrt(s2)
    rms = Deq/math.sqrt(E) if E else 0
    return E, Deq, rms, DS, chis

print('='*74)
print('容器 A：R12b 5-bit 超立方体，eps=theta=0.5, c=pi/2')
print('='*74)
E,D,rms,DS,chis = measure(5, 0.5, 0.5)
print(f'  E = {E}（应为 80）; D_geo = {D:.4f}（语料 7.2534）; RMS = D/√E = {rms:.4f}（语料 0.8110）')
print(f'  DeltaS = {DS:.4f}（语料 0.7281）')
print(f'  实际驱动参数: eps = theta = 0.5（不是 3！）')
print()
print('='*74)
print('容器 B：U1 36x32 环面，theta=3.0')
print('='*74)
# 用解析式核对：RMS = arcsin(tanh(theta/2))/√2 ?
th = 3.0
r_analytic = math.asin(math.tanh(th/2))/math.sqrt(2)
print(f'  arcsin(tanh(theta/2))/√2 = {r_analytic:.4f}（S7: 0.8003；AA1: 0.8075）')
print(f'  arcsin(tanh(theta/2))    = {math.asin(math.tanh(th/2)):.4f}（第三容器表的值：1.130）')
print()
print('='*74)
print('对照：容器 A 用同一个解析式（theta=0.5）')
print('='*74)
r_analytic_A = math.asin(math.tanh(0.5/2))/math.sqrt(2)
print(f'  arcsin(tanh(0.5/2))/√2 = {r_analytic_A:.4f}  vs  实测 RMS = {rms:.4f}')
print('  ⇒ 解析式不适用容器 A（差 4.6 倍）')
print()
print('='*74)
print('结论')
print('='*74)
print('  · 两容器的驱动参数不同：A 用 eps=theta=0.5，B 用 theta=3.0')
print('  · 两容器的 RMS 接近（0.811 vs 0.8075）是测量值的巧合，不是"同一 global theta"')
print('  · 解析式 r(theta)=arcsin(tanh(theta/2))/√2 只对环面族成立（其 √2 是 2D 约定）')
print('  · 因此论文 §7.1a 的"单全局 theta≈3"是公式外推的产物——必须修正')
