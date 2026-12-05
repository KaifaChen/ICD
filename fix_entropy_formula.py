# -*- coding: utf-8 -*-
r"""修正 (2.8)/(2.8a) 的熵产生口径与 §3.3 的 W 定义。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(a, b):
    global t
    if a in t:
        t = t.replace(a, b, 1); print('  [OK]', a[:40].replace('\n',' '))
    else:
        print('  [MISS]', a[:40].replace('\n',' '))

# 1) (2.8) 与 (2.8a)
rep(r'''\Delta S = \sum_{i<j}J_{ij}\ln\frac{\pi_iW_{ij}}{\pi_jW_{ji}} = \sum_\rho J_\rho\mathcal{A}_\rho > 0,\qquad J_{ij}=\pi_iW_{ij}-\pi_jW_{ji}.''',
    r'''\Delta S = \sum_{i<j}J_{ij}\,f_{ij} = \sum_\rho J_\rho\mathcal{A}_\rho > 0,\qquad J_{ij}=\pi_iW_{ij}-\pi_jW_{ji},\quad f_{ij}=\ln\frac{W_{ij}}{W_{ji}}.''')
rep(r'''\Delta S = \sum_{i,j}W_{ij}\ln\frac{W_{ij}}{W_{ji}}.
\tag{2.8a}''',
    r'''\Delta S = \sum_{i,j}\pi_iW_{ij}\ln\frac{W_{ij}}{W_{ji}}.
\tag{2.8a}''')
rep('按无序对分组，每一对的两项之和为 $(W_{ij}-W_{ji})\\ln(W_{ij}/W_{ji}) = J_{ij}f_{ij}$，其中 $J_{ij}$ 为净流。',
    '按无序对分组，每一对的两项之和为 $(\\pi_iW_{ij}-\\pi_jW_{ji})\\ln(W_{ij}/W_{ji}) = J_{ij}f_{ij}$，其中 $J_{ij}$ 为净流。')

# 2) §3.3 的 W 定义
rep('设系统的转移率矩阵为 $W$，平稳分布为 $\\pi$，满足 $\\pi W = 0$。为避免混淆，本文区分两个对象：生成元记 $Q$（$Q=W-\\mathrm{diag}(\\text{行和})$，满足 $\\pi Q=0$），联合分布记 $F$（$F_{ij}=\\pi_iT_{ij}$，其中 $T_{ij}$ 为从 $i$ 到 $j$ 的转移概率）。',
    '本章的四个泛函定义在联合分布上。设系统的联合分布为 $W$（$W_{ij}=\\pi_iT_{ij}$，其中 $T_{ij}$ 为从 $i$ 到 $j$ 的转移概率，$\\pi$ 为平稳分布），并记生成元 $Q=W-\\mathrm{diag}(\\text{行和})$（满足 $\\pi Q=0$）。因此本章的 $W$ 是联合概率，不是转移率矩阵；下一章的逐边参数 $a=W_{ij}$、$b=W_{ji}$ 也按联合概率理解。')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
