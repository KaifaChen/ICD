# -*- coding: utf-8 -*-
r"""更正：TOE 第 1 项与 Seed B K1 记录（cQAC 已解决分解与两作用量）。"""
import os
D = r'E:\LOGIC AI\_集成推导\信息约束动力学'
def patch(path, pairs, name=''):
    t = open(path, encoding='utf-8').read()
    for a, b in pairs:
        if a in t:
            t = t.replace(a, b, 1); print(f'  [OK] {name}: {a[:26]}')
        else:
            print(f'  [MISS] {name}: {a[:26]}')
    open(path, 'w', encoding='utf-8').write(t)

# TOE 当前状态 v2.0：第 1 项
patch(os.path.join(D, 'TOE主要问题_当前状态_v2.0.md'), [
 ('### 1. 单一原理同时给出引力与规范场 —— ✗（无路线）',
  '### 1. 单一原理同时给出引力与规范场 —— △（分解已解决、耦合合一未完成；2026-12-05 更正）'),
 ('| 种子 B（QGT 路线） | **K1 no-go**：驱环上 $\\mathrm{Re}\\,Q$ 与 $g_{\\rm Fisher}$ 不在同一共形类 |\n| 种子 B（MSR 核路线） | **K1 条件通过**：$g_{\\mu\\nu}=H_{AB}\\partial_\\mu W^A\\partial_\\nu W^B$ 与 $F_{\\mu\\nu}=\\Omega_{AB}\\partial_\\mu W^A\\partial_\\nu W^B$ 是同一个核的两个拉回（数值自洽）；三障碍未解：量纲桥、非阿贝尔完成、与 QGT 等同 |',
  '| **语料 cQAC（$Q=g-\\mathrm iF$）** | **已解决分解与两作用量**：纯态 $Q=g-\\tfrac{\\mathrm i}{2}F$（定理）；非阿贝尔矩阵层 $F=-2\\,\\mathrm{Im}\\,Q$（残差 $10^{-15}$）；$S_{\\rm YM}=-\\tfrac1{g^2}\\mathrm{tr}(\\mathrm{Im}\\,Q)^2$；经典极限 $\\mathrm{Re}\\,Q=\\tfrac14\\mathrm{Fisher}=g_{\\mu\\nu}$（$10^{-15}$） |\n| **剩余核心问题** | **两个耦合**（$1/16\\pi G$ 与 $1/g^2$）仍是两个独立输入；$\\nabla^{(e)}$ 未构造；混合态字典失败（scope=经典态） |\n| 本轮 seed B（QGT 路线）K1 | **原判"no-go"是错误归因**（测错族：慢模本征向量族 vs NESS 分布族） |\n| 本轮 seed B（MSR 核路线）K1 | 条件通过：$g_{\\mu\\nu}=H_{AB}\\partial_\\mu W^A\\partial_\\nu W^B$ 与 $F_{\\mu\\nu}=\\Omega_{AB}\\partial_\\mu W^A\\partial_\\nu W^B$ 是同一核的两个拉回；三障碍（量纲、非阿贝尔、QGT 等同）——与 cQAC 的剩余问题同类 |')])

# 两项执行报告：Seed B 段更正
patch(os.path.join(D, '两项执行报告_SeedB_K1_与_O1_v1.0.md'), [
 ('**⇒ K1 = 条件通过（非 no-go、非全通过）。**',
  '**⇒ K1 = 条件通过（非 no-go、非全通过）。**\n\n**2026-12-05 更正**：语料 `cQAC / Q=g-\\mathrm iF` 已把"分解"解决到定理级——纯态 $Q=g-\\tfrac{\\mathrm i}{2}F$、非阿贝尔矩阵层 $F=-2\\,\\mathrm{Im}\\,Q$（残差 $10^{-15}$）、$S_{\\rm YM}=-\\tfrac1{g^2}\\mathrm{tr}(\\mathrm{Im}\\,Q)^2$、经典极限 $\\mathrm{Re}\\,Q=\\tfrac14\\mathrm{Fisher}$（$10^{-15}$）。本轮"QGT 路线 K1 no-go"是错误归因（测错族）；MSR 核路线的三个障碍与 cQAC 的剩余问题（耦合合一、$\\nabla^{(e)}$、混合态）同类。详见 `两支合一_白纸清单_cQAC_v1.0.md`。')])
