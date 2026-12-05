# -*- coding: utf-8 -*-
"""PMNS/CKM 信道容量的独立复核：单纯形暴力扫描 + 多起点 Blahut-Arimoto

结论（2026-12-05）：
  PMNS（输入=质量态）：chi = 0.297286，最优输入 q* = (0.4533, 0, 0.5467)
  —— 与味结构论文 §3.4 记为"Nelder-Mead 优化伪影"并撤回的 0.2973 四位吻合。
  论文报出的 0.1991 等于均匀互信息 I(u) = ln3 - Hbar，不是容量。
"""
import numpy as np
from math import pi, sin, cos, sqrt, log

def mi(P, q):
    P = np.asarray(P, float); q = np.asarray(q, float)
    p = P @ q
    with np.errstate(divide='ignore', invalid='ignore'):
        L = np.where(P > 0, np.log(P / p[:, None]), 0.0)
    return float(np.sum((q[None, :] * P) * L))

def ba(P, q0, iters=30000):
    P = np.asarray(P, float); q = q0.copy(); cur = mi(P, q)
    for _ in range(iters):
        p = P @ q
        with np.errstate(divide='ignore', invalid='ignore'):
            D = np.where(P > 0, P * np.log(P / p[:, None]), 0.0).sum(axis=0)
        qn = q * np.exp(D - D.max()); qn /= qn.sum()
        new = mi(P, qn)
        if np.max(np.abs(qn - q)) < 1e-15:
            return new, qn
        q, cur = qn, new
    return cur, q

def pmns(t12, t23, t13, d):
    s12, s23, s13 = sin(t12), sin(t23), sin(t13)
    c12, c23, c13 = cos(t12), cos(t23), cos(t13)
    U = np.zeros((3, 3), complex)
    U[0,0]=c12*c13; U[0,1]=s12*c13; U[0,2]=s13*np.exp(-1j*d)
    U[1,0]=-s12*c23-c12*s23*s13*np.exp(1j*d); U[1,1]=c12*c23-s12*s23*s13*np.exp(1j*d); U[1,2]=s23*c13
    U[2,0]=s12*s23-c12*c23*s13*np.exp(1j*d); U[2,1]=-c12*s23-s12*c23*s13*np.exp(1j*d); U[2,2]=c23*c13
    return U

U = pmns(np.arcsin(sqrt(0.3205)), np.arcsin(sqrt(0.5479)), np.arcsin(sqrt(0.0214)), 0.9866*pi)
P = np.abs(U)**2                      # P[y,x]: input = mass state x
print("|U|^2 ="); print(np.round(P, 6))
print("I(uniform) = %.6f  (= ln3 - Hbar = %.6f)" % (mi(P, np.ones(3)/3), log(3) - np.mean(-np.sum(P*np.log(P), axis=1))))

N = 1200
best, bq = -1.0, None
for i in range(N+1):
    for j in range(N+1-i):
        q = np.array([i/N, j/N, 1 - i/N - j/N])
        v = mi(P, q)
        if v > best:
            best, bq = v, q
print("brute force over simplex (grid %d): chi = %.6f at q = %s" % (N, best, np.round(bq, 5)))

rng = np.random.default_rng(1)
best2, bq2 = -1.0, None
for _ in range(200):
    v, q = ba(P, rng.dirichlet(np.ones(3)))
    if v > best2:
        best2, bq2 = v, q
print("multistart BA (200 starts):      chi = %.6f at q = %s" % (best2, np.round(bq2, 5)))
print("paper: early 0.2973 (labelled artifact) ; reported 0.1991 ; I(width) = 0.0998")
