# -*- coding: utf-8 -*-
r"""打印 §5.2.2 的精确文本以做替换。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
i = t.find('倾向于停留的位置')
print(repr(t[max(0,i-420):i+220]))
