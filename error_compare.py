# -*- coding: utf-8 -*-
r"""误差比较：两参数拟合 vs 单全局参数（不同锚点）。"""
import numpy as np
Mp = 1.22e19

def r_of(theta):
    return np.arcsin(np.tanh(theta/2))/np.sqrt(2)

def mu(theta, E):
    return Mp*np.exp(-r_of(theta)*np.sqrt(E))

def theta_for(r):
    ths = np.linspace(1.0, 4.0, 400001)
    rs = np.array([r_of(t) for t in ths])
    return np.interp(r, rs, ths)

print('目标：GUT = 1e16（参照）；EW = 246.22')
print()
print('=== 两参数（各容器自拟） ===')
# GUT 拟合到 1e16
rG = np.log(Mp/1e16)/np.sqrt(80); thG = theta_for(rG)
rE = np.log(Mp/246.22)/np.sqrt(2304); thE = theta_for(rE)
print(f'  GUT: r={rG:.6f} θ={thG:.4f} → μ={mu(thG,80):.3e}（误差 {(mu(thG,80)/1e16-1)*100:+.2f}%）')
print(f'  EW : r={rE:.6f} θ={thE:.4f} → μ={mu(thE,2304):.2f}（误差 {(mu(thE,2304)/246.22-1)*100:+.2f}%）')
print()
print('=== 单全局参数：不同锚点 ===')
for name, th in [('锚定 GUT=1e16', thG), ('锚定 EW=246.22', thE)]:
    print(f'  {name}: θ={th:.4f}')
    print(f'    GUT: {mu(th,80):.3e}（误差 {(mu(th,80)/1e16-1)*100:+.2f}%）')
    print(f'    EW : {mu(th,2304):.2f}（误差 {(mu(th,2304)/246.22-1)*100:+.2f}%）')
print()
print('=== 两参数的两个"模型输出"（语料口径）===')
print(f'  GUT: 8.641e15（对 1e16：{(8.641e15/1e16-1)*100:+.2f}%）')
print(f'  EW : 253.81（对 246.22：{(253.81/246.22-1)*100:+.2f}%）')
print(f'  单参数（锚定 EW）的 GUT: {mu(thE,80):.3e}（对 1e16：{(mu(thE,80)/1e16-1)*100:+.2f}%）')
print()
print('=== 最优单参数（最小化最大对数误差）===')
best = None
for th in np.linspace(2.5, 3.5, 20001):
    eG = abs(np.log(mu(th,80)/1e16)); eE = abs(np.log(mu(th,2304)/246.22))
    m = max(eG, eE)
    if best is None or m < best[0]:
        best = (m, th, eG, eE)
m, th, eG, eE = best
print(f'  θ*={th:.4f}: GUT {mu(th,80):.3e}（{eG*100:.2f}% 对数误差）；EW {mu(th,2304):.2f}（{eE*100:.2f}%）')
