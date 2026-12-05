# _*_ coding: utf-8 _*_
r"""定稿前最后修正：会计数字与第四泛函命名。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(a, b):
    global t
    if a in t:
        t = t.replace(a, b, 1); print('  [OK]', a[:30].replace('\n',' '))
    else:
        print('  [MISS]', a[:30].replace('\n',' '))

# 1) 核心定理十项 -> 十一项
rep('第一类是定理：核心定理十项，另有基础定理四项。', '第一类是定理：核心定理十一项，另有基础定理四项。')

# 2) 四项链排序句中的第四泛函命名
rep('它说的是：四个泛函按这一顺序排列，且相邻两个之间由 Jensen-Shannon、条件熵、熵产生与 Fisher 距离依次控制。',
    '它说的是：四个泛函按这一顺序排列，且相邻两个之间由 Jensen-Shannon、条件熵、熵产生与 Fisher–Hessian 依次控制。')
rep('第二，四项链。四个泛函按 Jensen-Shannon、条件熵、熵产生、Fisher 距离的顺序排列，逐边满足不等式。',
    '第二，四项链。四个泛函按 Jensen-Shannon、条件熵、熵产生、Fisher–Hessian 的顺序排列，逐边满足不等式。')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
