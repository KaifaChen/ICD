# -*- coding: utf-8 -*-
r"""TOE 当前状态：第 1 项补 P1 no-go。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\TOE主要问题_当前状态_v2.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '| **剩余核心问题** | **两个耦合**（$1/16\\pi G$ 与 $1/g^2$）仍是两个独立输入；$\\nabla^{(e)}$ 未构造；混合态字典失败（scope=经典态） |'
new = '| **剩余核心问题** | **两个耦合**（$1/16\\pi G$ 与 $1/g^2$）仍是两个独立输入；**P1 已判定 no-go**（$c_2/\\sigma$ 依赖 $(A,D,v)$ 中至少两个参数；纯数情形有量纲矛盾；SM 层级 $10^{36}$ GeV$^2$ 未解释）；$\\nabla^{(e)}$ 未构造；混合态字典失败（scope=经典态） |'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
