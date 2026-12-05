# -*- coding: utf-8 -*-
r"""修正 §6.2.1 的残留旧句与逻辑树的'Fisher=Hess'。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) §6.2.1 旧句
old = '对指数族分布，自由能 $F = -\\ln Z$ 的 Hessian 等于 Fisher 信息矩阵。这一结论的推导如下。设分布为'
new = '推导如下。设分布为'
if old in t:
    t = t.replace(old, new, 1); print('  [OK] §6.2.1 旧句已删')
else:
    print('  [MISS] §6.2.1 旧句')

# 2) 逻辑树
old2 = '  │  Fisher = Hess → 度规             │  X = ∮ f_h                     │'
new2 = '  │  Fisher = −Hess F → 度规          │  X = ∮ f_h                     │'
if old2 in t:
    t = t.replace(old2, new2, 1); print('  [OK] 逻辑树已修正')
else:
    print('  [MISS] 逻辑树行')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
