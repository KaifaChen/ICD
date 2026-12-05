# -*- coding: utf-8 -*-
r"""按白纸核对补 §6.5.2 的非阿贝尔协变导数状态（待闭合，缺 e-连接）。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

old = '需要标注三点。第一，$f\\mapsto\\mathrm{i}f$ 只 $O(5)$-等变，把 $U(5)$ 破到 $SO(5)$；完整的 $su(5)$ 需要复化（输入）。第二，Berry 曲率与 canonical 映射是两个对象；本文不主张它们逐点相等，只主张它们在简并子空间极限下互相吻合（$F=-2\\,\\mathrm{Im}\\,Q$ 的残差 $6.2\\times10^{-12}$）。第三，在经典侧对象没有连续非阿贝尔冗余，因此非阿贝尔结构需要复化。'
new = '''需要标注四点。第一，$f\\mapsto\\mathrm{i}f$ 只 $O(5)$-等变，把 $U(5)$ 破到 $SO(5)$；完整的 $su(5)$ 需要复化（输入）。第二，Berry 曲率与 canonical 映射是两个对象；本文不主张它们逐点相等，只主张它们在简并子空间极限下互相吻合（$F=-2\\,\\mathrm{Im}\\,Q$ 的残差 $6.2\\times10^{-12}$）。第三，在经典侧对象没有连续非阿贝尔冗余，因此非阿贝尔结构需要复化。第四，**群结构与非阿贝尔协变导数的地位不同**：群结构（$u(5)\\to su(5)$，$\\dim24$；$\\mathbb{CP}^4$ 的等距群 $PU(5)$）成立（给定 5 重纤维）；而非阿贝尔协变导数 $Z=\\nabla^{(e)}(Q)$ 的**指数联络 $e$-连接尚未显式实现**——语料只给了字典结论 $C_{iii}=-2\\mathrm{Re}\\,Z_{i;ii}$（阿贝尔层可核），非阿贝尔层仍待闭合。**⇒ 本文的杨-米尔斯形式建立在"群结构成立、协变导数待闭合"的状态上。**'''
if old in t:
    t = t.replace(old, new, 1)
    print('[OK] §6.5.2 非阿贝尔状态已补')
else:
    print('[MISS] 锚点')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
