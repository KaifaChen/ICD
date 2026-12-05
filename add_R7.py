# -*- coding: utf-8 -*-
r"""补 R7 的量纲 no-go 原文与"绝对标度 vs 比值"的区分。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

old = '**⇒ 因此本文只主张恒等式 $8\\pi G=1/(2c_2)$（单位换算字典），不主张 $8\\pi G$ 的数值被导出。**'
new = '''**⇒ 因此本文只主张恒等式 $8\\pi G=1/(2c_2)$（单位换算字典），不主张 $8\\pi G$ 的数值被导出。**

**绝对标度与比值的区分（语料 R7 的总收口）。** 语料 `R7_绝对标度no-go与总收口_v1.0.md` 把这一点判为量纲层的 no-go，并明确它"不是技术缺口"：

> "框架的唯一量纲输入是 $t_P$（$\\ell_P=ct_P$）；所有尺度以普朗克单位表出；无量纲比值（$M_{\\rm GUT}/M_P$、$g_i$）$=f(\\varepsilon,\\ \\text{映射})$；映射欠定；任何无量纲原理都不能固定比值 $\\Rightarrow$ 绝对标度 = 量纲输入 + 欠定映射 $\\Rightarrow$ no-go。"

语料的判词原文是："⑥ = no-go（量纲层；不是技术缺口）。这不是失败，是框架身份：定律形状 + 量纲输入。"

**但需要区分两件事：**绝对标度（$M_P$ 这个锚）是输入；而**能标的比值（层级）是导出的**——第七章的 H-Λ′ 给出 $\\mu/M_P=e^{-D}$，其中 $D$ 由容器的几何长度定出。因此"为什么弱电比普朗克小"是导出的，"为什么普朗克是普朗克"是输入的。两者不是同一件事。'''
if old in t:
    t = t.replace(old, new, 1)
    print('[OK] R7 段已补入')
else:
    print('[MISS] 锚点')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
