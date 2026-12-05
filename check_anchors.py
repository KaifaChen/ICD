# -*- coding: utf-8 -*-
# --- 路径解析（可移植）---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_PAPER_NAME = '信息约束动力学初探_论文_v6.0.md'
def _locate():
    for _d in (_os.getcwd(), _HERE, _os.path.dirname(_HERE), _os.path.dirname(_os.path.dirname(_HERE))):
        _p = _os.path.join(_d, _PAPER_NAME)
        if _os.path.exists(_p):
            return _p
    return _os.path.join(_os.path.dirname(_HERE), _PAPER_NAME)
_PAPER = _locate()
_BASE = _os.path.dirname(_PAPER)
# --- 路径解析结束 ---
r"""读取需要插入定理陈述的关键位置文本。"""
p = _PAPER
t = open(p, encoding='utf-8').read()
anchors = [
    ('2.5 井数', '在本框架中，这一关系说明：井的数目可以由谱直接读出。'),
    ('4.3 号差', '诱导度规 (4.1) 自动为洛伦兹号差。'),
    ('4.5 结果', '取 $g^{(0)}_{\\mu\\nu} = \\mathrm{diag}(-1,+1,+1,+1)$，并取横模为类空的。'),
    ('4.6 结果', '用 $\\eta^{BC}$ 缩并，得'),
    ('4.7 结果', '将 (4.22) 写成'),
    ('4.8.1', '在简并子空间上，$F$ 含 Wess-Zumino 项，因此是非阿贝尔的。'),
    ('4.8.2', '慢子空间为复子空间，复结构出现。'),
    ('5.2.2 定义', '定义（景观）。景观是上述分解中的顶点函数 $\\varphi$。'),
    ('6.2.1', '此式正是 Fisher 信息矩阵的定义（推导见附录 D.2）。'),
    ('6.3.1', '这一定理（文献 [2]）给出作用量的形式：'),
]
for name, a in anchors:
    i = t.find(a)
    print(f'--- {name}: {"FOUND" if i>=0 else "MISSING"}')
    if i >= 0:
        print(repr(t[max(0,i-60):i+120]))
    print()
