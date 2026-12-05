# _*_ coding: utf-8 _*_
r"""补一句：多通道单参数的正确读法。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '因此这是两个构造参数下 RMS 的数值接近，不是一个全局参数。'
new = '''因此这是两个构造参数下 RMS 的数值接近，不是一个全局驱动参数。

若把"单参数"改读为"两个通道共享的一个经验不变量"，则说法成立：两个容器（超立方体与环面、驱动 $0.5$ 与 $3.0$）都落在 $\mathrm{RMS}\approx0.81$ 上（$0.43\%$ 内）。但这是观测到的巧合，不是原理：$0.43\%$ 的 RMS 差在能标上被放大为 GUT 的 $3.1\%$ 与弱电的 $15.5\%$（$\delta\mu/\mu=-\sqrt E\,\delta r$，$\sqrt{80}=8.94$、$\sqrt{2304}=48$）。因此本文的会计是：能标依赖两个容器各自的驱动参数（两参数）��而"共享 RMS"是一条经验观察，不是单参数预言。'''
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
