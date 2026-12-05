# -*- coding: utf-8 -*-
r"""补两句链条限定：因果态定义；景观=φ 的非平衡范围（顺带修 §5.2.2 的重复句）。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(old, new, label, expect=1):
    global t
    c = t.count(old)
    if c != expect:
        print(f'[SKIP] {label}: count={c}')
        return
    t = t.replace(old, new)
    print(f'[OK] {label}')

# 1) 定理 2.5 末：因果态与 future-equivalence 的关系
rep('谱聚类只给近似簇，不给出精确因果态。',
    '谱聚类只给近似簇，不给出精确因果态。本文的"因果态"指慢过程的状态（商过程的等价类）；"对未来预测相同"（future-equivalence）是这一定义的动机，二者的等同在本框架内不另证。',
    '定理2.5 因果态限定')

# 2) §5.2.2：去重复 + 非平衡范围
old5 = '。因为 $\\varphi$ 的局部极小就是系统倾向于停留的位置（全文统一采用这一符号约定）。因此，$\\varphi$ 的局部极小就是系统倾向于停留的位置。'
new5 = '。因此 $\\varphi$ 的局部极小就是系统倾向于停留的位置（全文统一采用这一符号约定）。在非平衡驱动下这一对应是结构性的：$\\varphi$ 的极小给出系统倾向于停留的位置，但不保证与严格势的极小逐点相同；详细平衡情形下二者精确一致。'
rep(old5, new5, '§5.2.2 景观范围')

open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
