# -*- coding: utf-8 -*-
r"""T-A1 剩下机制（A1.1 景观占据 / A1.3 谐波模式）的快速判定。"""
import numpy as np
print('=== A1.1 五井景观的占据数比（代表构造：5 态环，井间 0.1×(0.6 顺/0.4 逆)） ===')
# 5 态环：i -> i+1 顺 0.6*0.1，i -> i-1 逆 0.4*0.1；对角 = 流出
W=np.zeros((5,5))
for i in range(5):
    j=(i+1)%5; k=(i-1)%5
    W[i,j]=0.06; W[i,k]=0.04
    W[i,i]=-0.10
# 平稳: pi W = 0, sum pi = 1
A=np.vstack([W.T,np.ones(5)]); b=np.array([0,0,0,0,0,1.0])
pi,*_=np.linalg.lstsq(A,b,rcond=None)
print('  占据:',np.round(pi,4))
print('  最大/最小比:',f'{pi.max()/pi.min():.3f}')
print('  质量比需要 1e-5..2.35（5 量级）=> 占据数比 O(1)，不匹配')
print()
print('=== A1.3 三个最低谐波模式的比值 ===')
for n in range(3): print(f'  E_{n} = {n+0.5:.1f}ω')
print('  比值 E1/E0=3, E2/E0=5 => 质量比应为 1:3:5；观测 u/c/t 为 1:0.0078:0.000013（反向层级）')
print('  => 谐波模式给整数比，与质量层级方向相反，不匹配')
print()
print('=== A1.2 味机器反向 ===')
print('  模型：m_ij = ρ^{r_ij}√(w_i w_j)（离散 r 与 3 权重 w）；对角质量 = 12 个输入')
print('  反向未知: 3 个 w + 离散 r、s -> 12 个连续质量；方程数 << 未知数 => 欠定，无机制')
print()
print('=== A1 总结 ===')
print('  A1.1 五井: 5≠3（两机 no-go）+ 占据比 O(1)  => no-go')
print('  A1.2 构型反向: 欠定（3 权重 vs 12 质量）    => no-go')
print('  A1.3 谐波: 整数比 1:3:5，方向相反            => no-go')
print('  A1.4 Λ•/谱: T-A3 已证跨度不足                => no-go')
print('  => 四类机制全部 no-go；质量比在“无新参数”下无 ICD 来源。')
