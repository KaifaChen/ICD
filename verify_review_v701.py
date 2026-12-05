# -*- coding: utf-8 -*-
r"""核对 v7.0-1 复核的 3 处错误 + 5 处局部矛盾。"""
import os, re
import numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

print('='*70)
print('E1. 定理 4.1 条件充分性（评审反例）')
print('='*70)
n = np.array([1,0,0,0,0]); eta = np.eye(5) - 2*np.outer(n,n)
W = np.array([[0.5, np.sqrt(3)/2, 0,0,0], [0,0,1,0,0], [0,0,0,1,0], [0,0,0,0,1]]).T
# 列是 dW/dt, dW/dx, dW/dy, dW/dz
g = W.T @ eta @ W
print('  反例 g 矩阵:\n', np.round(g,4))
print('  特征值:', np.round(np.linalg.eigvalsh(g),4))
print('  ⇒ 正定 ⇒ 定理结论不成立，评审反例有效' if np.all(np.linalg.eigvalsh(g)>0) else '  ⇒ 非正定')
# 正确条件验证
Wc = np.array([[0.5, np.sqrt(3)/2,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]]).T
h = Wc.T @ Wc; u = np.array([n @ Wc[:,i] for i in range(4)])
print('  u^T h^-1 u =', np.dot(u, np.linalg.solve(h, u)), '（>1/2 才是洛伦兹）')

print()
print('='*70)
print('E2. §5.3 五个极小 vs §5.4.2 单极小')
print('='*70)
for pat in ['景观的极小为五个', '只有一个严格极小', '五个井']:
    for m in list(re.finditer(re.escape(pat), t))[:2]:
        ln = t[:m.start()].count('\n')+1
        print(f'  L{ln}:', repr(t[max(0,m.start()-90):m.start()+90]))

print()
print('='*70)
print('E3. A.1.3 的 coth 引理')
print('='*70)
i = t.find('A.1.3')
print(t[i:i+700])
print()
print('  coth v <= 1+v 检查:')
for v in [0.1,0.3,0.5,0.66,1.0]:
    print(f'    v={v}: coth={1/np.tanh(v):.4f} vs 1+v={1+v:.3f}')
print('  coth v <= 1/v + v/3 检查:')
for v in [0.1,0.3,0.5,1.0,2.0]:
    print(f'    v={v}: coth={1/np.tanh(v):.4f} vs {1/v+v/3:.4f}')

print()
print('='*70)
print('L1. 0.2 vs 0.12')
print('='*70)
for pat in ['0.2', 'varepsilon_{\\\\min} \\\\approx 0.12']:
    for m in list(re.finditer(re.escape(pat), t))[:3]:
        ln = t[:m.start()].count('\n')+1
        print(f'  L{ln} [{pat}]:', repr(t[max(0,m.start()-70):m.start()+70]))

print()
print('='*70)
print('L2. 四重否证残留')
print('='*70)
for pat in ['四重否证', '四重 no-go', '同样被排除', '被四重']:
    for m in list(re.finditer(pat, t))[:3]:
        ln = t[:m.start()].count('\n')+1
        print(f'  L{ln} [{pat}]:', repr(t[max(0,m.start()-80):m.start()+80]))

print()
print('='*70)
print('L3/L4. 容器描述与 §8.3')
print('='*70)
for pat in ['井间单向环', '非对称环', '三块划分不可集总']:
    for m in list(re.finditer(pat, t))[:3]:
        ln = t[:m.start()].count('\n')+1
        print(f'  L{ln} [{pat}]:', repr(t[max(0,m.start()-80):m.start()+80]))

print()
print('='*70)
print('L5. (3.15)/(3.16) 的 h_2/h_3 与重复句')
print('='*70)
for pat in ['h_2(v)', 'h_3(v)']:
    for m in list(re.finditer(re.escape(pat), t))[:3]:
        ln = t[:m.start()].count('\n')+1
        print(f'  L{ln} [{pat}]:', repr(t[max(0,m.start()-80):m.start()+80]))
