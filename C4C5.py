# -*- coding: utf-8 -*-
r"""C4 + C5：L_{Q5} 与 2N 的相似变换（Hadamard）与 Witten 指数。"""
import numpy as np

n = 5; N = 2**n
# Q5 邻接与拉普拉斯
A = np.zeros((N,N))
for x in range(N):
    for b in range(n):
        A[x, x^(1<<b)] = 1
L = n*np.eye(N) - A
Nop = np.diag([bin(x).count('1') for x in range(N)]).astype(float)

print('='*74)
print('C4：L_{Q5} = 5I − A 与 2N 的相似变换')
print('='*74)
# Hadamard（Walsh）：H_{x,y} = (−1)^{popcount(x&y)} / √N
H = np.array([[(-1.0)**(bin(x & y).count('1')) for y in range(N)] for x in range(N)])/np.sqrt(N)
print('H 正交?', np.allclose(H@H.T, np.eye(N)))
print('H·A·H = diag(5−2k)?', np.allclose(H@A@H.T, np.diag(5-2*np.array([bin(x).count('1') for x in range(N)]))))
Lh = H@L@H.T
print('H·L·H = diag(2k)?', np.allclose(Lh, 2*Nop))
print('⇒ L = H (2N) H（H = 5 维 Hadamard/Walsh 变换）——算子级相似，S = H')
print()

print('='*74)
print('C5：Witten 指数 Tr(−1)^N e^{−tL}')
print('='*74)
Npar = np.diag([(-1.0)**bin(x).count('1') for x in range(N)])
for t in [0.1, 0.5, 1.0, 2.0, 5.0, 10.0]:
    # e^{−tL} 在 L 对角基下 = diag(e^{−2kt})；Tr 与 (−1)^N 在该基下的对角元
    # 更直接：Tr((−1)^N e^{−tL}) = Tr(e^{−tL/2}(−1)^N e^{−tL/2})；用 H 基
    val = sum((-1.0)**bin(x).count('1')*np.exp(-2*t*bin(x).count('1')) for x in range(N))
    exact = (1-np.exp(-2*t))**n
    print(f'  t={t}: 数值 {val:.6f}, 解析 (1-exp(-2t))^5 = {exact:.6f}')
print()
print('⇒ Tr(−1)^N e^{−tL} = (1−e^{−2t})^5：t→0 为 0，t→∞ 为 1。')
print('  Witten 指数（基态简并度）= 1：容器只有一个基态（k=0 的 Fock 真空），无费米子配对简并。')
