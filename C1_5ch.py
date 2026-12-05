# -*- coding: utf-8 -*-
r"""C1：EH 核的 k^0 矩——c0 = LᵀG⁻¹L 的符号（5 通道模型）。"""
import numpy as np

def model(x):
    # 语料的 5 通道模型：F = ¼Σ(x_i²−1)² + 0.1 Σ x_i x_{i+1}
    n = len(x)
    V = 0.25*np.sum((np.array(x)**2-1)**2) + 0.1*np.sum(np.array(x)*np.roll(x,-1))
    return V

def hess(x, h=1e-5):
    n = len(x); H = np.zeros((n,n))
    for i in range(n):
        for j in range(i,n):
            ei = np.zeros(n); ej = np.zeros(n); ei[i]=h; ej[j]=h
            x0 = np.array(x)
            H[i,j] = (model(x0+ei+ej)-model(x0+ei-ej)-model(x0-ei+ej)+model(x0-ei-ej))/(4*h*h)
            H[j,i] = H[i,j]
    return H

rng = np.random.default_rng(0)
print('='*74)
print('C1：EH 核的 k⁰ 矩 c₀ = LᵀG⁻¹L（G = 5 通道自由能 Hessian）')
print('='*74)
# 三类求值点
points = {
    '井（真空 |x|=1）': np.ones(5),
    '势垒（x=0）': np.zeros(5),
    '混合（非凸）': np.array([1.0, 1.0, 1.0, -1.0, -1.0]),
}
for name, x in points.items():
    G = hess(x)
    ev = np.linalg.eigvalsh(G)
    print(f'\n{name}: G 本征值 = {np.round(ev,4)}，号差 = ({int(np.sum(ev>1e-8))}+,{int(np.sum(ev<-1e-8))}−)')
    if abs(np.linalg.det(G)) < 1e-12:
        print('  G 奇异，跳过')
        continue
    Ginv = np.linalg.inv(G)
    # 随机源 L（10 组），统计 c0 符号
    neg = 0; tot = 0; vals = []
    for s in range(200):
        L = rng.normal(size=5)
        c0 = L @ Ginv @ L
        vals.append(c0); tot += 1
        if c0 < 0: neg += 1
    vals = np.array(vals)
    print(f'  c₀ = LᵀG⁻¹L：均值 {vals.mean():.4f}，范围 [{vals.min():.4f}, {vals.max():.4f}]')
    print(f'  c₀<0 的比例：{neg}/{tot} = {neg/tot:.1%}')
print()
print('='*74)
print('C1 结论')
print('='*74)
print('  · 井（真空）：G 正定 ⇒ c₀>0 ⇒ Λ 为 AdS；')
print('  · 势垒/混合（非凸）：G 不定 ⇒ c₀ 可为负 ⇒ Λ 可正；')
print('  · 单通道 Schur 投影：c₀ = A²/Q_noise > 0（恒正）——两种核给相反符号；')
print('  · "EH 的 c₀ 用哪个核"仍未由计算决定——这是物理选择（单通道模型 vs 全 MSR 核）。')
