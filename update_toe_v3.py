# -*- coding: utf-8 -*-
r"""更新 TOE 当前状态 v2.0（两项执行后）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\TOE主要问题_当前状态_v2.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(a,b):
    global t
    if a in t:
        t=t.replace(a,b,1); print('  [OK]',a[:30])
    else:
        print('  [MISS]',a[:30])

rep('**依据**：`TOE路线评估_v1.0.md`（七项硬要求）',
    '**依据**：`TOE路线评估_v1.0.md`（七项硬要求）')
# 第 1 项更新
rep('| 种子 B（一个 Hessian / 一个 QGT 的两部分） | **K1 no-go**：驱环上 $\\mathrm{Re}\\,Q$ 与 $g_{\\rm Fisher}$ 不在同一共形类（残差与矩阵元同量级） |',
    '| 种子 B（QGT 路线） | **K1 no-go**：驱环上 $\\mathrm{Re}\\,Q$ 与 $g_{\\rm Fisher}$ 不在同一共形类 |\n| 种子 B（MSR 核路线） | **K1 条件通过**：$g_{\\mu\\nu}=H_{AB}\\partial_\\mu W^A\\partial_\\nu W^B$ 与 $F_{\\mu\\nu}=\\Omega_{AB}\\partial_\\mu W^A\\partial_\\nu W^B$ 是同一个核的两个拉回（数值自洽）；三障碍未解：量纲桥、非阿贝尔完成、与 QGT 等同 |')
# 剩余行动更新
rep('| 1 | **Seed B 的 K1**（MSR 核路线） | 1 天 | 核的 $\\Omega$ 能否给出 $F_{\\mu\\nu}$ 的矩 | 低 |\n| 2 | **O1（4D 自旋结构接口）** | 1–2 周 | 统计标架号差 + 两副本 $\\mathbb Z_2$ → 自旋结构？（条件，不是导出） | 低–中 |\n| 3 | EW 的 $36$ 结构 | 2–3 天 | $36=3\\times12$ / $4\\times9$ / $6^2$ 能否唯一化 | 低 |',
    '| 1 | ~~Seed B 的 K1（MSR 核路线）~~ | **已完成** | 条件通过：两支 = 一个核的两个拉回；三障碍（量纲、非阿贝尔、QGT 等同）未解 | — |\n| 2 | ~~O1（4D 自旋结构）~~ | **已完成** | 条件成立：$M^4$ 上 $w_2=0$ 允许自旋结构；费米子 $=\\mathbf{16}\\otimes$ 旋量丛；输入/条件，非导出；无新预言 | — |\n| 3 | EW 的 $36$ 结构 | 2–3 天 | $36=3\\times12$ / $4\\times9$ / $6^2$ 能否唯一化 | 低 |\n| 4 | MSR 核的完成（量纲桥、非阿贝尔） | 开放研究 | — | 低 |')
open(p,'w',encoding='utf-8').write(t)
print('完成;',n0,'->',len(t))
