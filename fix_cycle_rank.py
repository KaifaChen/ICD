# -*- coding: utf-8 -*-
r"""修正 §5.6.4 边界句中的回路秩数值错误（12 态容器：E=38, V=12, c=27，非 3）。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

old = '此外，回路秩 $c=E-V+1=3$ 与因果态数 $N=3$ 数值相同，但不得互证——前者是图论计数，后者是 Myhill–Nerode 类数。'
new = '此外，图论的回路秩与 Myhill–Nerode 类数是两套计数，不得互证：十二态容器图有 $E=38$ 条边、$V=12$ 个顶点，回路秩 $c=E-V+1=27$，而因果态数是 $5$——两者不相等，也不应相等。'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('字符:', len(t))
