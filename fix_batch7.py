# -*- coding: utf-8 -*-
r"""批次 7：修正替换造成的两处语义混乱，然后写完成报告。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

t = t.replace('这一不等式称为三项链。原来的三项链中还有第四环 $\\Delta\\mathcal{S}\\le\\frac12d_F^2$，但该环只在 $v$ 较小时成立',
              '这一不等式称为三项链。原来的四项链中还有第四环 $\\Delta\\mathcal{S}\\le\\frac12d_F^2$，但该环只在 $v$ 较小时成立')
t = t.replace('原三项链的第四环撤回，定理 3.1 改称三项链。',
              '原四项链的第四环撤回，定理 3.1 改称三项链。')
t = t.replace('它们不列入核心十二项', '它们不列入核心定理')
open(p, 'w', encoding='utf-8').write(t)
print('语义修正完成;', n0, '->', len(t))
