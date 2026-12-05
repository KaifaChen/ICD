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
r"""组装《信息约束动力学初探》正文全文：
   标题摘要 + §0 全景逻辑树 + §1 引言 + 第1/2/3部分（完整推导）+ 附录
"""
import os

base = _BASE
def rd(fn):
    return open(os.path.join(base, fn), encoding='utf-8').read()

# --- 标题与摘要 ---
paper = rd('信息约束动力学_从HF到引力与规范场的形式_v3.0.md')
abs_start = paper.find('## 摘要')
abs_end = paper.find('---', abs_start)
abstract = paper[abs_start:abs_end].strip()

# --- §0 逻辑树（v2.0 的图与图注）---
tree = rd('全景逻辑树_Master_Logic_Tree_v2.0.md')
s = tree.find('```'); e = tree.find('```', s+3)+3
fig = tree[s:e]
cap_s = tree.find('## 图注'); cap_e = tree.find('---', cap_s)
cap = tree[cap_s:cap_e].replace('## 图注（论文正文用）', '').strip()

# --- 第1部分（去掉其重复的标题行）---
p1 = rd('理论_v1.0_第1部分_底座与运动学.md')
i = p1.find('# 第 1 部分'); p1 = p1[i:]
p1 = p1.replace('# 第 1 部分　底座与结构运动学（描述层）', '# 2 底座与结构运动学（描述层）')

# --- 第2部分 ---
p2 = rd('理论_v1.0_第2部分_pi动力学景观与两支.md')
i = p2.find('## 第 2 部分'); p2 = p2[i:]
p2 = p2.replace('## 第 2 部分　π 场动力学、景观与两支', '# 3 π 场动力学、景观与两支')
# 章节号前缀：原 7/8/9/10 -> 3.1/3.2/3.3/3.4
p2 = p2.replace('## 7 π 场动力学', '## 3.1 π 场动力学')
p2 = p2.replace('## 8 景观与驱动', '## 3.2 景观与驱动')
p2 = p2.replace('## 9 两支', '## 3.3 两支')
p2 = p2.replace('## 10 会计', '## 3.4 会计')

# --- 第3部分 ---
p3 = rd('理论_v1.0_第3部分_讨论与边界.md')
i = p3.find('## 第 3 部分'); p3 = p3[i:]
p3 = p3.replace('## 第 3 部分　讨论与边界', '# 4 讨论与边界')
p3 = p3.replace('## 11 与广义相对论的地位比较', '## 4.1 与广义相对论的地位比较')
p3 = p3.replace('## 12 $\\Lambda$ 的定位', '## 4.2 $\\Lambda$ 的定位')
p3 = p3.replace('## 13 开放问题', '## 4.3 开放问题')
p3 = p3.replace('## 14 不可声称事项', '## 4.4 不可声称事项')
p3 = p3.replace('## 15 结论', '## 4.5 结论')
p3 = p3.replace('## 附录　数值验证', '## 附录 A　数值验证')
p3 = p3.replace('## 附录　修订记录', '## 附录 B　修订记录')

intro = '''# 1 引言

## 1.1 问题

统一引力与规范场的主要路线均预设了要被统一的对象。本文从可操作的信息约束出发，使群、度规与作用量成为推论而非预设。

## 1.2 底座

本文的底座是两个物理原语：保守能量 $H(x)$ 与环境梯度 $F$。给定 $(H,F)$、噪声标度 $D$、有限因子条件与微观不可逆性，系统的粗粒化描述自动获得条件独立、平稳性、有限性与正熵产生。因此"条件独立/平稳性"不是公设，而是定理。

## 1.3 主要结果

共 12 条定理、1 个假设（H-Λ′）、8 项输入、2 项开放问题（$\\Lambda$ 符号、宇宙学常数量级）。

## 1.4 结构

§2 底座与结构运动学；§3 π 场动力学、景观与两支；§4 讨论与边界；附录给出数值验证与修订记录。§0 的全景逻辑树为全文的结构索引。

'''

title = '''# 信息约束动力学初探：从 $(H,F)$ 到引力与规范场的形式

**单行摘要**：以保守能量与环境梯度为原语，推导出包含四泛函、π 场动力学、景观与两支的形式化框架，共 12 定理、1 假设、8 输入、2 开放。

**关键词**：信息几何；Fisher 度规；Nambu-Goto 作用量；Berry 曲率；爱因斯坦-希尔伯特；杨-米尔斯；宇宙学常数

'''

out = title + '\n## 摘要\n\n' + abstract.split('## 摘要',1)[-1].strip() + '\n\n---\n\n'
out += '# 0 全景逻辑树（The Master Logic Tree）\n\n' + fig + '\n\n' + cap + '\n\n---\n\n'
out += intro + '\n---\n\n'
out += p1 + '\n\n---\n\n'
out += p2 + '\n\n---\n\n'
out += p3 + '\n'

fn = os.path.join(base, '信息约束动力学初探_正文全文_v1.0.md')
open(fn, 'w', encoding='utf-8').write(out)
print('written:', fn)
print('len =', len(out))
print('sections:', [l for l in out.split('\n') if l.startswith('# ')][:20])
