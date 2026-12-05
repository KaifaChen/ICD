# _*_ coding: utf-8 _*_
r"""③ EW 的 36：写入论文与报告。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '''即 $Q_5$ 的谱分解逐阶对应外代数分级。"内容 $\\to$ 容器"因此不只是边数上的对应，也是谱结构上的对应。'''
new = '''即 $Q_5$ 的谱分解逐阶对应外代数分级。"内容 $\\to$ 容器"因此不只是边数上的对应，也是谱结构上的对应。

弱电容器（$36\\times32$ 环面）的 $1152=32\\times36$ 中，$32=2^5$ 是 Fock 维（结构），$36$ 是环面的另一维。$36=1152/32=3\\cdot16\\cdot24/32=3\\cdot12$，即"代数数 $\\times$ 规范群维数"；但这一读法与 $36=4\\times9$（时空维 $\\times\\dim u(3)$）、$36=6^2$ 无法区分——**因此 $36$ 仍记为输入**，只有 $32$ 这一因子有结构来源。'''
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
